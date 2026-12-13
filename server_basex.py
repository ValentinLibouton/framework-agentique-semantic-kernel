from mcp.server.fastmcp import FastMCP
from pathlib import Path
import subprocess
import os
import inspect
import logging
from dotenv import load_dotenv
from basex_lib import resolve_xml, safe_element_name

load_dotenv("variables.env")
BASEX_CMD = os.getenv("BASEX_CMD", "basex")
xml_dir_str = os.getenv("XML_DIR")
if not xml_dir_str:
    raise RuntimeError("XML_DIR environment variable not set.")
XML_DIR = Path(xml_dir_str)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("basex")

mcp = FastMCP("BaseX")


def run_basex(xml_file: str, query: str) -> str:
    tool = inspect.stack()[1].function
    try:
        path = resolve_xml(XML_DIR, xml_file)
    except FileNotFoundError as e:
        return f"File not found: {e}"
    result = subprocess.run(
        [
            BASEX_CMD,
            "-i", str(path),
            "-q", query
        ],
        capture_output=True,
        text=True,
        timeout=10
    )

    #logger.info("Fichier: %s\nRequête: %s\nRéponse: %s", path, query.strip(), result.stdout.strip() or result.stderr.strip())
    logger.info("Outil: %s | Fichier: %s\nRequête: %s\nRéponse: %s", tool, path, query.strip(), result.stdout.strip() or result.stderr.strip())
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "BaseX returned an error")
    return result.stdout.strip()


@mcp.tool()
def list_xml_files() -> str:
    """List the XML files available for querying."""
    if not XML_DIR.exists():
        return f"XML directory not found: {XML_DIR}"
    files = sorted(XML_DIR.glob("*.xml"))
    if not files:
        return "No XML files found."
    return "\n".join(file.name for file in files)


@mcp.tool()
def validate_xml(xml_file: str) -> str:
    """Check whether an XML document can be parsed by BaseX."""
    try:
        path = resolve_xml(XML_DIR, xml_file)
    except FileNotFoundError as e:
        return f"File not found: {e}"
    try:
        result = run_basex(str(path), "name(/*)")
        return f"Valid XML. Root element: {result}"
    except Exception as e:
        return f"Invalid XML: {e}"


@mcp.tool()
def get_xml_structure(xml_file: str) -> str:
    """Return the structure of an XML document."""
    query = """
    distinct-values(
        for $e in //*
        return string-join(
            $e/ancestor-or-self::*/name(),
            "/"
        )
    )
    """
    return run_basex(str(xml_file), query)


@mcp.tool()
def execute_xquery(xml_file: str, query: str) -> str:
    """Execute a read-only XQuery on an XML document."""
    return run_basex(str(xml_file), query)


@mcp.tool()
def get_xml_metadata(xml_file: str) -> str:
    """Return basic metadata about an XML document."""
    query = """
    concat(
        "Root: ", name(/*),
        codepoints-to-string(10),
        "Elements: ", count(//*),
        codepoints-to-string(10),
        "Attributes: ", count(//@*)
    )
    """
    return run_basex(str(xml_file), query)


@mcp.tool()
def get_element_values(xml_file: str, element: str) -> str:
    """Return distinct values for an XML element."""
    element = safe_element_name(element)
    query = f"""
    distinct-values(//*[name() = "{element}"]/text())
    """
    return run_basex(str(xml_file), query)


@mcp.tool()
def count_elements(xml_file: str, element: str) -> str:
    """Count occurrences of an XML element."""
    element = safe_element_name(element)
    query = f"""
    count(//*[name() = "{element}"])
    """

    return run_basex(str(xml_file), query)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
    # http://127.0.0.1:8000/mcp