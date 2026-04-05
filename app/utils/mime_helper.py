from app.config import MIME_TYPES

def get_mime(ext: str) -> str:
    return MIME_TYPES.get(ext.lower(), "application/octet-stream")