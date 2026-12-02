import requests
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

def download_data(day: int) -> str:
    session_token = os.getenv("AOC_SESSION")

    if not session_token:
        raise ValueError("Missing AOC_SESSION in .env file")

    url = "https://adventofcode.com/2026/day/" + str(day) + "/input"

    try:
        response = requests.get(
            url,
            cookies={"session": session_token},
            timeout=10
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Download failed {error}") from error

    return response.text

def save_data(day: int, data: str) -> None:
    file_path = Path(__file__).parent.parent / f"Day{day:02d}" / "input.txt"
    file_path.write_text(data)
