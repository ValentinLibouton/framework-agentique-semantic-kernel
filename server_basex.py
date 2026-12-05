from mcp.server.fastmcp import FastMCP
from pathlib import Path
import subprocess
import os
from dotenv import load_dotenv
load_dotenv("variables.env")
xml_dir_str = os.getenv("XML_DIR")
if not xml_dir_str:
    raise RuntimeError("XML_DIR environment variable not set.")
XML_DIR = Path(xml_dir_str)
BASEX_CMD = os.getenv("BASEX_CMD", "basex")


mcp = FastMCP("BaseX")

def resolve_xml(xml_file: str) -> Path:
    path = Path(xml_file)
    if not path.is_absolute():
        path = XML_DIR / path
    return path

def run_basex(xml_file: str, query: str) -> str:
    xml_file = resolve_xml(xml_file)
    if not xml_file.exists():
        return f"File not found: {xml_file}. Use list_xml_files to see available files."

    result = subprocess.run(
        [
            BASEX_CMD,
            "-i", str(xml_file),
            "-q", query
        ],
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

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

    xml_file = resolve_xml(xml_file)
    if not xml_file.exists():
        return f"File not found: {xml_file}. Use list_xml_files to see available files."

    try:
        result = run_basex(str(xml_file), "name(/*)")
        return f"Valid XML. Root element: {result}"

    except Exception as e:
        return f"Invalid XML: {e}"



@mcp.tool()
def get_xml_structure(xml_file: str) -> str:
    """Return the structure of an XML document."""

    xml_file = resolve_xml(xml_file)
    if not xml_file.exists():
        return f"File not found: {xml_file}. Use list_xml_files to see available files."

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

    xml_file = resolve_xml(xml_file)
    if not xml_file.exists():
        return f"File not found: {xml_file}. Use list_xml_files to see available files."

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

    xml_file = resolve_xml(xml_file)
    if not xml_file.exists():
        return f"File not found: {xml_file}. Use list_xml_files to see available files."

    query = f"""
    distinct-values(//*[name() = "{element}"]/text())
    """

    return run_basex(str(xml_file), query)



@mcp.tool()
def count_elements(xml_file: str, element: str) -> str:
    """Count occurrences of an XML element."""

    xml_file = resolve_xml(xml_file)
    if not xml_file.exists():
        return f"File not found: {xml_file}. Use list_xml_files to see available files."

    query = f"""
    count(//*[name() = "{element}"])
    """

    return run_basex(str(xml_file), query)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
    # http://127.0.0.1:8000/mcp