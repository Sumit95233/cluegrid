from pathlib import Path


def route_file(path: str) -> str:
    suffix = Path(path).suffix.lower()
    return {
        ".pdf": "pdf",
        ".png": "image",
        ".jpg": "image",
        ".jpeg": "image",
        ".mp3": "audio",
        ".wav": "audio",
        ".txt": "whatsapp",
        ".csv": "csv",
    }.get(suffix, "unsupported")
