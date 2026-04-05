import io
from flask import Blueprint, request, send_file, jsonify

from app.config import DATA_FORMATS, IMAGES_FORMATS, DOC_FORMATS
from app.utils import get_extension, get_output_name, get_mime, validate_conversion
from app.services import convert_data, convert_document, convert_image, image_to_pdf

conversion_bp = Blueprint("conversion", __name__)


def _dispatch(data: bytes, fmt_origen: str, fmt_destino: str) -> bytes:
    if fmt_origen in DATA_FORMATS and fmt_destino in DATA_FORMATS:
        return convert_data(data, fmt_origen, fmt_destino)

    if fmt_origen in IMAGES_FORMATS and fmt_destino == "pdf":
        return image_to_pdf(data)

    if fmt_origen in IMAGES_FORMATS and fmt_destino in IMAGES_FORMATS:
        return convert_image(data, fmt_origen, fmt_destino)

    if fmt_origen in DOC_FORMATS and fmt_destino in DOC_FORMATS:
        return convert_document(data, fmt_origen, fmt_destino)

    raise ValueError(f"Sin manejador para: '{fmt_origen}' → '{fmt_destino}'")


@conversion_bp.post("/convertir")
def convertir():
    if "archivo" not in request.files:
        return jsonify({"error": "Falta el campo 'archivo'"}), 400

    fmt_destino = request.form.get("destino", "").lower().strip(".")
    if not fmt_destino:
        return jsonify({"error": "Falta el campo 'destino'"}), 400

    archivo = request.files["archivo"]
    fmt_origen = get_extension(archivo.filename)
    data = archivo.read()

    valido, mensaje = validate_conversion(fmt_origen, fmt_destino)
    if not valido:
        return jsonify({"error": mensaje}), 415

    try:
        resultado = _dispatch(data, fmt_origen, fmt_destino)
    except (ValueError, RuntimeError) as e:
        return jsonify({"error": str(e)}), 500

    nombre_salida = get_output_name(archivo.filename, fmt_destino)
    return send_file(
        io.BytesIO(resultado),
        mimetype=get_mime(fmt_destino),
        as_attachment=True,
        download_name=nombre_salida,
    )
