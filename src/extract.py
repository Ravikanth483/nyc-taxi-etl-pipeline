"""Step 1 - EXTRACT: download the raw files. Skips a file that is already downloaded."""
import requests

from src import config


def download(url, dest):
    if dest.exists():
        print(f"  already have {dest.name}, skipping download")
        return
    print(f"  downloading {url}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        with requests.get(url, stream=True, timeout=60) as r:
            r.raise_for_status()
            tmp = dest.with_suffix(dest.suffix + ".part")
            with open(tmp, "wb") as f:
                for chunk in r.iter_content(chunk_size=1024 * 1024):
                    f.write(chunk)
            tmp.rename(dest)  # only rename when the download finished
    except requests.RequestException as e:
        raise SystemExit(
            f"\nDownload failed: {e}\n"
            "Fix: download the file by hand from "
            "https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page\n"
            f"and save it as {dest}"
        )
    print(f"  saved {dest.name} ({dest.stat().st_size / 1e6:.1f} MB)")


def run():
    print("[1/5] Extract")
    download(config.TRIPS_URL, config.RAW_TRIPS)
    download(config.ZONES_URL, config.RAW_ZONES)


if __name__ == "__main__":
    run()
