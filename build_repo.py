#!/usr/bin/env python3
"""Build a Kodi addon repository from addon source folders.

Usage:
  1. Put each addon source folder in ./addons_src/<addon.id>/ (must contain addon.xml)
  2. Run: python3 build_repo.py
  3. Upload the contents of ./repo/ to your web host (keep the same folder structure)

Kodi reads addons.xml + addons.xml.md5 from the repo root and downloads
<addon.id>/<addon.id>-<version>.zip for installs and updates.
"""
import hashlib, os, re, shutil, zipfile

SRC = "addons_src"
OUT = "repo"

def addon_version(xml_path):
    with open(xml_path, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r'<addon[^>]*\bversion="([^"]+)"', text)
    return m.group(1) if m else "0.0.0"

def main():
    os.makedirs(OUT, exist_ok=True)
    entries = []
    os.makedirs(SRC, exist_ok=True)
    candidates = sorted(os.listdir(SRC))
    if os.path.isdir("repository.neilfamily") and "repository.neilfamily" not in candidates:
        candidates.append("repository.neilfamily")
    for addon_id in candidates:
        src_dir = os.path.join(SRC, addon_id) if os.path.isdir(os.path.join(SRC, addon_id)) else addon_id
        xml_path = os.path.join(src_dir, "addon.xml")
        if not os.path.isfile(xml_path):
            continue
        version = addon_version(xml_path)
        out_dir = os.path.join(OUT, addon_id)
        os.makedirs(out_dir, exist_ok=True)
        zip_name = f"{addon_id}-{version}.zip"
        with zipfile.ZipFile(os.path.join(out_dir, zip_name), "w", zipfile.ZIP_DEFLATED) as z:
            for root, _dirs, files in os.walk(src_dir):
                for fn in files:
                    full = os.path.join(root, fn)
                    arc = os.path.relpath(full, os.path.dirname(src_dir))
                    z.write(full, arc)
        shutil.copy(xml_path, os.path.join(out_dir, "addon.xml"))
        with open(xml_path, encoding="utf-8") as f:
            entry = f.read().strip()
        # Strip the XML declaration and leading comments: addons.xml wraps each
        # addon in one document, and a nested <?xml ...?> makes it invalid.
        entry = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", entry)
        entry = re.sub(r"^\s*(<!--.*?-->\s*)+", "", entry, flags=re.S)
        entries.append(entry.strip())
        print(f"packaged {addon_id} {version}")
    addons_xml = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n' + "\n".join(entries) + "\n</addons>\n"
    with open(os.path.join(OUT, "addons.xml"), "w", encoding="utf-8") as f:
        f.write(addons_xml)
    md5 = hashlib.md5(addons_xml.encode("utf-8")).hexdigest()
    with open(os.path.join(OUT, "addons.xml.md5"), "w", encoding="utf-8") as f:
        f.write(md5)
    print(f"repo built: {len(entries)} addon(s), md5 {md5}")

if __name__ == "__main__":
    main()
