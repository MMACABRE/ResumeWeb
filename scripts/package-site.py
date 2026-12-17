"""Package the single-file website and extract its two public résumé downloads."""
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile

site = Path(__file__).resolve().parents[1] / "index.html"
output = Path(sys.argv[1]) if len(sys.argv) > 1 else site.parent / "release"
output.mkdir(parents=True, exist_ok=True)
html = site.read_bytes()
pair = re.search(rb"const documentsENFA=\['([^']+)',\s*'([^']+)'\]", html)
if not pair:
    raise ValueError("Both résumé downloads are required")
files = {}
for lang, data in zip(("EN", "FA"), pair.groups()):
    pdf = b64decode(data, validate=True)
    if not pdf.startswith(b"%PDF-") or len(re.findall(rb"/Type\s*/Page\b", pdf)) != 1:
        raise ValueError(f"Invalid one-page PDF for {lang}")
    files[f"Hossein-Hoveysi-{lang}.pdf"] = pdf
for name, data in files.items():
    (output / name).write_bytes(data)
archive = output / "ResumeWeb.zip"
with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as package:
    package.write(site, "index.html")
with ZipFile(archive) as package:
    if package.namelist() != ["index.html"] or package.read("index.html") != html:
        raise ValueError("Archive verification failed")
files[archive.name] = archive.read_bytes()
(output / "SHA256SUMS").write_text("".join(f"{sha256(data).hexdigest()}  {name}\n" for name, data in files.items()))
