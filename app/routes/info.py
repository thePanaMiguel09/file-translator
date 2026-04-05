from flask import Blueprint, jsonify
from app.config import DATA_FORMATS, IMAGES_FORMATS, DOC_FORMATS

info_bp = Blueprint("into", __name__)


@info_bp.get("/")
def index():
    return jsonify(
        {
            "laboratorio": "Capa 6 OSI — Capa de Presentación",
            "version": "2.0",
            "endpoints": {
                "GET  /": "Información general",
                "GET  /health": "Estado del servidor",
                "GET  /formatos": "Formatos soportados",
                "POST /convertir": "Convierte un archivo",
            },
        }
    )


@info_bp.get("/health")
def health():
    return jsonify({"estado": "activo"})


@info_bp.get("/formatos")
def formatos():
    return jsonify(
        {
            "datos": sorted(DATA_FORMATS),
            "imagenes": sorted(IMAGES_FORMATS),
            "documentos": sorted(DOC_FORMATS),
        }
    )
