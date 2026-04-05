DATA_FORMATS = {"json", "csv", "xml", "yaml", "yml"}
IMAGES_FORMATS = {"png", "jpg", "jpeg", "webp", "bmp", "gif", "tiff"}
DOC_FORMATS = {"pdf", "docx", "txt", "md", "html"}

ALL_FORMATS = DATA_FORMATS | IMAGES_FORMATS | DOC_FORMATS

MIME_TYPES = {
    "json": "application/json",
    "csv": "text/csv",
    "xml": "application/xml",
    "yaml": "text/yaml",
    "png": "image/png",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "webp": "image/webp",
    "bmp": "image/bmp",
    "gif": "image/gif",
    "tiff": "image/tiff",
    "pdf": "application/pdf",
    "txt": "text/plain",
    "html": "text/html",
    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "md": "text/markdown",
}
