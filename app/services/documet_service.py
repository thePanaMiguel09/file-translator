import pypandoc
from app.utils.file_helpers import save_temp, clean_temp

_PANDOC_READ = {"md", "txt", "html", "docx", "rst"}
_PANDOC_WRITE = {"md", "txt", "html", "docx", "pdf"}
_PANDOC_ALIAS = {
    "md": "markdown",
    "txt": "plain",
    "html": "html",
    "docx": "docx",
    "pdf": "pdf",
    "rst": "rst",
}


def convert_document(data: bytes, fmt_origin: str, fmt_output: str) -> bytes:
    if fmt_origin not in _PANDOC_READ:
        raise ValueError(f"Formato origen no soportado: '{fmt_origin}'")
    if fmt_output not in _PANDOC_WRITE:
        raise ValueError(f"Formato destino no soportado: '{fmt_output}'")

    ruta_in = save_temp(data, fmt_origin)
    ruta_out = ruta_in.replace(f".{fmt_origin}", f".{fmt_output}")

    try:
        pypandoc.convert_file(ruta_in, _PANDOC_ALIAS[fmt_output], outputfile=ruta_out)
        with open(ruta_out, "rb") as f:
            return f.read()
    except OSError as e:
        raise RuntimeError(
            "Pandoc no está instalado. " "Instálalo con: sudo apt install pandoc"
        ) from e
    finally:
        clean_temp(ruta_in, ruta_out)
