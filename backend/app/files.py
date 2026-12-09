from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile

from .database import DOCUMENT_DIR, IMAGE_DIR

ALLOWED_IMAGES = {".jpg", ".jpeg", ".png", ".webp"}
ALLOWED_DOCUMENTS = {".pdf", ".jpg", ".jpeg", ".png", ".webp"}
MAX_IMAGE_BYTES = 8 * 1024 * 1024
MAX_DOCUMENT_BYTES = 15 * 1024 * 1024

DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)
IMAGE_DIR.mkdir(parents=True, exist_ok=True)


async def save_upload(
    file: UploadFile,
    directory: Path,
    allowed_extensions: set[str],
    max_bytes: int,
) -> tuple[str, int, str]:
    original = file.filename or "upload"
    extension = Path(original).suffix.lower()

    if extension not in allowed_extensions:
        allowed = ", ".join(sorted(allowed_extensions))
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed types: {allowed}",
        )

    stored_name = f"{uuid4().hex}{extension}"
    destination = directory / stored_name
    size = 0

    try:
        with destination.open("wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                size += len(chunk)
                if size > max_bytes:
                    raise HTTPException(
                        status_code=413,
                        detail=f"File is too large. Maximum size is {max_bytes // (1024 * 1024)} MB.",
                    )
                buffer.write(chunk)
    except HTTPException:
        destination.unlink(missing_ok=True)
        raise
    finally:
        await file.close()

    if size == 0:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    mime = file.content_type or "application/octet-stream"
    return stored_name, size, mime


def delete_file(directory: Path, name: str | None) -> None:
    if not name:
        return
    target = directory / Path(name).name
    target.unlink(missing_ok=True)


def delete_asset_files(image_path: str | None, documents: list[str]) -> None:
    if image_path:
        delete_file(IMAGE_DIR, Path(image_path).name)
    for stored_name in documents:
        delete_file(DOCUMENT_DIR, stored_name)
