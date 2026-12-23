from pathlib import Path
import requests

BASE_URL = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data"
TABLES = ["players", "player_valuations", "appearances", "clubs", "competitions",  "games", "club_games"]
RAW_DIR = Path("data/raw")


def download_table(name: str, dest_dir: Path) -> Path:
    """Download one table as .csv.gz, unless it already exists."""
    url = f"{BASE_URL}/{name}.csv.gz"
    dest = dest_dir / f"{name}.csv.gz"
    if dest.exists():
        print(f"[skip] {dest} already exists")
        return dest
    print(f"[download] {url}")
    response = requests.get(url, timeout=120)
    response.raise_for_status()  # stops with an error if the download fails (404, etc.)
    dest.write_bytes(response.content)
    return dest


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for name in TABLES:
        download_table(name, RAW_DIR)


if __name__ == "__main__":
    main()