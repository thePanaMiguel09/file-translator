import sys, os, requests

BASE_URL = "http://localhost:5000"
OUTPUT_DIR = "output"


def convertir(ruta_archivo: str, fmt_destino: str) -> str | None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    nombre = os.path.basename(ruta_archivo)

    with open(ruta_archivo, "rb") as f:
        resp = requests.post(
            f"{BASE_URL}/convertir",
            files={"archivo": (nombre, f)},
            data={"destino": fmt_destino},
            timeout=30,
        )

    if resp.status_code == 200:
        nombre_salida = nombre.rsplit(".", 1)[0] + f".{fmt_destino}"
        ruta_salida = os.path.join(OUTPUT_DIR, nombre_salida)
        with open(ruta_salida, "wb") as f:
            f.write(resp.content)
        print(f"  ✅ {nombre} → {nombre_salida}  ({len(resp.content):,} bytes)")
        return ruta_salida
    else:
        print(f"  ❌ Error {resp.status_code}: {resp.json().get('error', resp.text)}")
        return None


def _verificar_servidor():
    try:
        r = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"🟢 Servidor activo — {r.json()}\n")
    except requests.ConnectionError:
        print("🔴 Servidor no disponible. Ejecuta: python server.py")
        sys.exit(1)


def _crear_ejemplos():
    from PIL import Image, ImageDraw
    import json

    os.makedirs("input", exist_ok=True)
    datos = [
        {"id": "1", "nombre": "Ana", "rol": "Redes"},
        {"id": "2", "nombre": "Luis", "rol": "Seguridad"},
    ]
    with open("input/usuarios.json", "w") as f:
        json.dump(datos, f, indent=2)
    img = Image.new("RGB", (400, 180), (20, 60, 120))
    ImageDraw.Draw(img).text((60, 70), "Capa 6 OSI Lab", fill=(255, 255, 255))
    img.save("input/imagen.png")
    with open("input/informe.md", "w") as f:
        f.write("# Informe\n\nLaboratorio **Capa de Presentación**.\n")
    print("📁 Archivos creados en input/\n")


def demo():
    _verificar_servidor()
    _crear_ejemplos()
    pruebas = [
        ("input/usuarios.json", "csv"),
        ("input/usuarios.json", "xml"),
        ("input/usuarios.json", "yaml"),
        ("input/imagen.png", "jpg"),
        ("input/imagen.png", "webp"),
        ("input/imagen.png", "pdf"),
        ("input/informe.md", "html"),
        ("input/informe.md", "txt"),
    ]
    for origen, destino in pruebas:
        convertir(origen, destino)
    print(f"\n🎉 Demo completada. Archivos en {OUTPUT_DIR}/")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        _verificar_servidor()
        convertir(sys.argv[1], sys.argv[2])
    else:
        demo()
