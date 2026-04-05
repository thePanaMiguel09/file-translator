import os, tempfile


def get_extension(filename: str) -> str:
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def get_output_name(filename: str, new_ext: str) -> str:
    base = filename.rsplit(".", 1)[0]
    return f"{base}.{new_ext}"


def save_temp(data: bytes, suffix: str) -> str:
    with tempfile.NamedTemporaryFile(suffix=f".{suffix}", delete=False) as f:
        f.write(data)
        return f.name


def clean_temp(*rutas: str) -> None:
    for ruta in rutas:
        try:
            if ruta and os.path.exists(ruta):
                os.unlink(ruta)
        except OSError:
            pass
