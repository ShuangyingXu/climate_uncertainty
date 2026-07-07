from __future__ import annotations

import argparse
import ast
import logging
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib import error, parse, request


DEFAULT_URL_FILE = "metadata/gdex_file_urls.txt"
DEFAULT_OUTPUT_DIR = "data/raw"
DEFAULT_FAILURE_LOG = "metadata/gdex_download_failures.txt"


@dataclass
class DownloadResult:
	url: str
	destination: Path
	status: str
	bytes_downloaded: int
	attempts: int
	error: str = ""


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Download MMLEAv2 NetCDF files listed in metadata/gdex_file_urls.txt")
	parser.add_argument("--url-file", default=DEFAULT_URL_FILE, help="Text file containing GDEx file URLs")
	parser.add_argument("--output-dir", default=DEFAULT_OUTPUT_DIR, help="Directory where NetCDF files are downloaded")
	parser.add_argument("--failure-log", default=DEFAULT_FAILURE_LOG, help="Path to write failed URLs")
	parser.add_argument("--chunk-size-mb", type=int, default=8, help="Streaming chunk size in megabytes")
	parser.add_argument("--timeout", type=int, default=120, help="Network timeout in seconds")
	parser.add_argument("--retries", type=int, default=4, help="Retry attempts per file")
	parser.add_argument("--backoff", type=float, default=2.0, help="Exponential backoff base in seconds")
	parser.add_argument("--overwrite", action="store_true", help="Redownload even when target file already exists")
	parser.add_argument("--limit", type=int, default=0, help="Only process first N URLs (0 means all)")
	parser.add_argument("--dry-run", action="store_true", help="Print planned downloads without transferring files")
	return parser.parse_args()


def parse_url_line(raw_line: str, line_number: int) -> str | None:
	line = raw_line.strip()
	if not line or line.startswith("#"):
		return None

	# Supports lines formatted like: 'https://...file.nc',
	if line.endswith(","):
		line = line[:-1].strip()

	if line and line[0] in {"'", '"'}:
		try:
			parsed = ast.literal_eval(line)
		except (SyntaxError, ValueError) as exc:
			raise ValueError(f"Invalid quoted URL on line {line_number}: {exc}") from exc
		if not isinstance(parsed, str):
			raise ValueError(f"Line {line_number} did not parse to a string URL")
		line = parsed.strip()

	parsed_url = parse.urlparse(line)
	if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
		raise ValueError(f"Invalid URL on line {line_number}: {line}")

	return line


def load_urls(url_file: Path) -> list[str]:
	if not url_file.exists():
		raise FileNotFoundError(f"URL file not found: {url_file}")

	urls: list[str] = []
	seen: set[str] = set()
	invalid_lines = 0

	with url_file.open("r", encoding="utf-8") as f:
		for idx, raw in enumerate(f, start=1):
			try:
				url = parse_url_line(raw, idx)
			except ValueError as exc:
				invalid_lines += 1
				logging.warning("Skipping line %d in %s: %s", idx, url_file, exc)
				continue

			if url is None:
				continue

			if url not in seen:
				seen.add(url)
				urls.append(url)

	if invalid_lines:
		logging.warning("Ignored %d invalid URL lines", invalid_lines)

	if not urls:
		raise ValueError(f"No valid URLs found in {url_file}")

	return urls


def infer_output_filename(url: str) -> str:
	path_name = parse.unquote(parse.urlparse(url).path)
	name = Path(path_name).name
	if not name:
		raise ValueError(f"Could not infer output filename from URL: {url}")
	return name


def stream_to_file(
	source,
	output_path: Path,
	chunk_size_bytes: int,
	mode: str,
) -> int:
	bytes_written = 0
	with output_path.open(mode) as handle:
		while True:
			chunk = source.read(chunk_size_bytes)
			if not chunk:
				break
			handle.write(chunk)
			bytes_written += len(chunk)
	return bytes_written


def download_once(
	url: str,
	destination: Path,
	chunk_size_bytes: int,
	timeout_seconds: int,
	overwrite: bool,
) -> tuple[str, int]:
	if destination.exists() and not overwrite:
		return "skipped", 0

	destination.parent.mkdir(parents=True, exist_ok=True)

	part_path = destination.with_suffix(destination.suffix + ".part")
	if overwrite:
		if destination.exists():
			destination.unlink()
		if part_path.exists():
			part_path.unlink()

	resume_size = part_path.stat().st_size if part_path.exists() else 0
	req = request.Request(url)
	if resume_size > 0:
		req.add_header("Range", f"bytes={resume_size}-")

	with request.urlopen(req, timeout=timeout_seconds) as response:
		status_code = getattr(response, "status", None)
		append_mode = status_code == 206 and resume_size > 0
		file_mode = "ab" if append_mode else "wb"

		if file_mode == "wb" and resume_size > 0:
			logging.info(
				"Server did not accept byte-range resume for %s; restarting from beginning",
				destination.name,
			)

		content_length_header = response.headers.get("Content-Length")
		expected_length = int(content_length_header) if content_length_header else None

		bytes_written = stream_to_file(
			source=response,
			output_path=part_path,
			chunk_size_bytes=chunk_size_bytes,
			mode=file_mode,
		)

		if expected_length is not None and bytes_written != expected_length:
			raise IOError(
				f"Incomplete transfer for {destination.name}: "
				f"expected {expected_length} bytes, got {bytes_written} bytes"
			)

	part_path.replace(destination)
	return "downloaded", bytes_written


def download_with_retries(
	url: str,
	destination: Path,
	chunk_size_bytes: int,
	timeout_seconds: int,
	retries: int,
	backoff: float,
	overwrite: bool,
) -> DownloadResult:
	for attempt in range(1, retries + 1):
		try:
			status, transferred = download_once(
				url=url,
				destination=destination,
				chunk_size_bytes=chunk_size_bytes,
				timeout_seconds=timeout_seconds,
				overwrite=overwrite,
			)
			return DownloadResult(
				url=url,
				destination=destination,
				status=status,
				bytes_downloaded=transferred,
				attempts=attempt,
			)
		except KeyboardInterrupt:
			raise
		except (OSError, error.URLError, error.HTTPError, TimeoutError) as exc:
			if attempt >= retries:
				return DownloadResult(
					url=url,
					destination=destination,
					status="failed",
					bytes_downloaded=0,
					attempts=attempt,
					error=str(exc),
				)

			wait_seconds = backoff * (2 ** (attempt - 1))
			logging.warning(
				"Download attempt %d/%d failed for %s: %s; retrying in %.1fs",
				attempt,
				retries,
				destination.name,
				exc,
				wait_seconds,
			)
			time.sleep(wait_seconds)

	return DownloadResult(
		url=url,
		destination=destination,
		status="failed",
		bytes_downloaded=0,
		attempts=retries,
		error="Unexpected retry loop termination",
	)


def write_failure_log(path: Path, failed_results: Iterable[DownloadResult]) -> None:
	failed = list(failed_results)
	path.parent.mkdir(parents=True, exist_ok=True)
	with path.open("w", encoding="utf-8") as handle:
		for item in failed:
			handle.write(f"{item.url}\t{item.error}\n")


def main() -> None:
	logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
	args = parse_args()

	url_file = Path(args.url_file)
	output_dir = Path(args.output_dir)
	failure_log = Path(args.failure_log)
	chunk_size_bytes = max(1, args.chunk_size_mb) * 1024 * 1024
	retries = max(1, args.retries)

	urls = load_urls(url_file)
	if args.limit > 0:
		urls = urls[: args.limit]

	logging.info("Loaded %d URLs from %s", len(urls), url_file)
	logging.info("Output directory: %s", output_dir)

	planned_files = [output_dir / infer_output_filename(url) for url in urls]
	if args.dry_run:
		for idx, file_path in enumerate(planned_files, start=1):
			logging.info("[DRY-RUN %d/%d] %s", idx, len(planned_files), file_path)
		logging.info("Dry run complete")
		return

	results: list[DownloadResult] = []
	total_downloaded_bytes = 0

	for idx, (url, destination) in enumerate(zip(urls, planned_files), start=1):
		logging.info("[%d/%d] Processing %s", idx, len(urls), destination.name)
		result = download_with_retries(
			url=url,
			destination=destination,
			chunk_size_bytes=chunk_size_bytes,
			timeout_seconds=args.timeout,
			retries=retries,
			backoff=args.backoff,
			overwrite=args.overwrite,
		)
		results.append(result)

		if result.status == "downloaded":
			total_downloaded_bytes += result.bytes_downloaded
			logging.info(
				"Downloaded %s (%.2f MB in %d attempt(s))",
				destination.name,
				result.bytes_downloaded / (1024 * 1024),
				result.attempts,
			)
		elif result.status == "skipped":
			logging.info("Skipped existing file: %s", destination)
		else:
			logging.error("Failed %s after %d attempt(s): %s", destination.name, result.attempts, result.error)

	downloaded = sum(1 for r in results if r.status == "downloaded")
	skipped = sum(1 for r in results if r.status == "skipped")
	failed = [r for r in results if r.status == "failed"]

	if failed:
		write_failure_log(failure_log, failed)
		logging.warning("Wrote %d failed URL(s) to %s", len(failed), failure_log)

	logging.info(
		"Summary: downloaded=%d skipped=%d failed=%d bytes=%.2f GB",
		downloaded,
		skipped,
		len(failed),
		total_downloaded_bytes / (1024 * 1024 * 1024),
	)

	if failed:
		raise SystemExit(1)


if __name__ == "__main__":
	main()
