import json, csv, yaml
import xml.etree.ElementTree as ET
from io import StringIO


def _from_json(data: bytes) -> list[dict]:
    payload = json.loads(data.decode("utf-8"))
    return payload if isinstance(payload, list) else [payload]


def _from_csv(data: bytes) -> list[dict]:
    return list(csv.DictReader(StringIO(data.decode("utf-8"))))


def _from_xml(data: bytes) -> list[dict]:
    root = ET.fromstring(data.decode("utf-8"))
    return [{c.tag: c.text for c in hijo} for hijo in root]


def _from_yaml(data: bytes) -> list[dict]:
    payload = yaml.safe_load(data.decode("utf-8"))
    return payload if isinstance(payload, list) else [payload]


def _to_json(r: list[dict]) -> bytes:
    return json.dumps(r, indent=4, ensure_ascii=False).encode("utf-8")


def _to_csv(r: list[dict]) -> bytes:
    if not r:
        return b""
    buf = StringIO()
    w = csv.DictWriter(buf, fieldnames=list(r[0].keys()))
    w.writeheader()
    w.writerows(r)
    return buf.getvalue().encode("utf-8")


def _to_xml(r: list[dict]) -> bytes:
    root = ET.Element("registros")
    for item in r:
        hijo = ET.SubElement(root, "registro")
        for k, v in item.items():
            ET.SubElement(hijo, str(k)).text = str(v) if v else ""
    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    buf = StringIO()
    tree.write(buf, encoding="unicode", xml_declaration=True)
    return buf.getvalue().encode("utf-8")


def _to_yaml(r: list[dict]) -> bytes:
    return yaml.dump(r, allow_unicode=True, default_flow_style=False).encode("utf-8")


_READERS = {
    "json": _from_json,
    "csv": _from_csv,
    "xml": _from_xml,
    "yaml": _from_yaml,
    "yml": _from_yaml,
}
_WRITERS = {
    "json": _to_json,
    "csv": _to_csv,
    "xml": _to_xml,
    "yaml": _to_yaml,
    "yml": _to_yaml,
}


def convert_data(data: bytes, fmt_origen: str, fmt_destino: str) -> bytes:
    if fmt_origen not in _READERS:
        raise ValueError(f"Formato origen no soportado: '{fmt_origen}'")
    if fmt_destino not in _WRITERS:
        raise ValueError(f"Formato destino no soportado: '{fmt_destino}'")
    registros = _READERS[fmt_origen](data)
    return _WRITERS[fmt_destino](registros)
