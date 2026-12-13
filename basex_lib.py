import re
from pathlib import Path


_ELEMENT_NAME_PATTERN = re.compile(r"^[A-Za-z_][\w.\-]*$")

def resolve_xml(xml_dir, xml_file: str) -> Path:
    path = Path(xml_file)
    if not path.is_absolute():
        path = xml_dir / path
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}. Use list_xml_files to see available files.")
    return path


def safe_element_name(element: str) -> str:
    """Validate an XML element name before embedding it in an XQuery string."""
    if not _ELEMENT_NAME_PATTERN.fullmatch(element):
        raise ValueError(f"Invalid element name: {element!r}")
    return element

