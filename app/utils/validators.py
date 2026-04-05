from app.config import IMAGES_FORMATS, DATA_FORMATS, DOC_FORMATS

_VALID_ROUTES = [
    (DATA_FORMATS, DATA_FORMATS),
    (IMAGES_FORMATS, IMAGES_FORMATS),
    (IMAGES_FORMATS, {"pdf"}),
    (DOC_FORMATS, DOC_FORMATS),
]


def validate_conversion(fmt_origin: str, fmt_output: str) -> tuple[bool, str]:
    for origins, outputs in _VALID_ROUTES:
        if fmt_origin in origins and fmt_output in outputs:
            return True, ""
    return False, (
        f"Conversión no soportada: '{fmt_origin}' → '{fmt_output}'. "
        f"Consulta GET /formatos para ver combinaciones válidas."
    )
