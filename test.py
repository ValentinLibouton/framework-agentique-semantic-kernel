from server_basex import run_basex
from pathlib import Path
import os
from dotenv import load_dotenv
load_dotenv("variables.env")
xml_dir_str = os.getenv("XML_DIR")
if not xml_dir_str:
    raise RuntimeError("XML_DIR environment variable not set.")
XML_DIR = Path(xml_dir_str)

print(run_basex(str(XML_DIR / "plantes.xml"), "name(/*)"))