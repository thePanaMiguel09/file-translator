import io
from PIL import Image
import img2pdf

_NO_ALPHA = {"jpg", "jpeg", "bmp"}
_PILLOW_FMT = {
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "png": "PNG",
    "webp": "WEBP",
    "bmp": "BMP",
    "gif": "GIF",
    "tiff": "TIFF",
}


def _normalize_modo(img: Image.Image, fmt: str) -> Image.Image:
    if fmt in _NO_ALPHA and img.mode in ("RGBA", "P", "LA"):
        fondo = Image.new("RGB", img.size, (255, 255, 255))
        fondo.paste(img, mask=img.split()[-1] if img.mode == "RGBA" else None)
        return fondo
    return img


def convert_image(data: bytes, fmt_origen: str, fmt_destino: str) -> bytes:
    img = Image.open(io.BytesIO(data))
    img = _normalize_modo(img, fmt_destino)
    fmt = _PILLOW_FMT.get(fmt_destino, fmt_destino.upper())
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    buf.seek(0)
    return buf.read()


def image_to_pdf(data: bytes) -> bytes:
    return img2pdf.convert(data)
