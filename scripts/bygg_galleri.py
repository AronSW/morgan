#!/usr/bin/env python3
"""Build the concert gallery from the konserter/ folder.

Usage: python3 scripts/bygg_galleri.py KONSERTER_DIR OUT_DIR
  KONSERTER_DIR  one subfolder per concert, e.g. "2026-11-28 Hvaltorvet, Tønsberg"
  OUT_DIR        the gallery folder of the built site (e.g. _site/konserter)

Each concert folder may hold:
  pictures   .jpg .jpeg .png .webp .gif .heic .heif  (resized for the web, EXIF rotation applied)
  videos     .mp4 .webm .mov  (copied as is; GitHub rejects files over 100 MB)
  videoer.txt  YouTube or Vimeo links, one per line, optional text after the link
  info.txt     optional description shown under the title
Writes OUT_DIR/media.js and OUT_DIR/media/<concert>/... Needs Pillow (and pillow-heif for HEIC).
"""
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

from PIL import Image, ImageOps

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

BILDE = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic", ".heif"}
VIDEO = {".mp4", ".webm", ".mov", ".m4v"}
STOR, LITEN = 2000, 600


def slug(tekst):
    t = tekst.lower().replace("æ", "ae").replace("ø", "o").replace("å", "a")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "konsert"


def les_tekst(fil):
    for enc in ("utf-8-sig", "cp1252"):
        try:
            return fil.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
    return ""


def video_fra_lenke(linje):
    linje = linje.strip()
    if not linje or linje.startswith("#"):
        return None
    deler = linje.split(None, 1)
    url, tekst = deler[0], (deler[1].strip() if len(deler) > 1 else "")
    m = re.search(r"(?:youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})", url)
    if m:
        return {"youtube": m.group(1), "tekst": tekst}
    m = re.search(r"vimeo\.com/(?:video/)?(\d+)", url)
    if m:
        return {"vimeo": m.group(1), "tekst": tekst}
    print(f"  ! skjønte ikke lenken: {url}", file=sys.stderr)
    return None


def lagre_bilde(kilde, mal, maks):
    with Image.open(kilde) as im:
        im = ImageOps.exif_transpose(im)
        im.thumbnail((maks, maks))
        if im.mode not in ("RGB", "L"):
            im = im.convert("RGB")
        im.save(mal, "JPEG", quality=82, optimize=True, progressive=True)


def main(kilde_dir, ut_dir):
    kilde_dir, ut_dir = Path(kilde_dir), Path(ut_dir)
    media_dir = ut_dir / "media"
    if media_dir.exists():
        shutil.rmtree(media_dir)
    konserter = []
    brukt = set()
    mapper = sorted(p for p in kilde_dir.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
    for mappe in mapper:
        navn = mappe.name.strip()
        m = re.match(r"(\d{4}-\d{2}-\d{2})[\s_-]*(.*)", navn)
        dato, tittel = (m.group(1), m.group(2).strip()) if m else ("", navn)
        s = slug(navn)
        while s in brukt:
            s += "-x"
        brukt.add(s)
        mal = media_dir / s
        mal.mkdir(parents=True)
        k = {"tittel": tittel or "Konsert", "dato": dato, "beskrivelse": "", "videoer": [], "bilder": []}
        info = mappe / "info.txt"
        if info.exists():
            k["beskrivelse"] = les_tekst(info).strip()
        lenker = mappe / "videoer.txt"
        if lenker.exists():
            k["videoer"] += [v for v in map(video_fra_lenke, les_tekst(lenker).splitlines()) if v]
        for fil in sorted(mappe.iterdir(), key=lambda p: p.name.lower()):
            ext = fil.suffix.lower()
            if not fil.is_file():
                continue
            if ext in BILDE:
                stamme = slug(fil.stem)
                while (mal / f"{stamme}.jpg").exists():
                    stamme += "-x"
                try:
                    lagre_bilde(fil, mal / f"{stamme}.jpg", STOR)
                    lagre_bilde(fil, mal / f"{stamme}-liten.jpg", LITEN)
                except Exception as e:  # a broken picture must not stop the deploy
                    print(f"  ! hoppet over {fil}: {e}", file=sys.stderr)
                    continue
                k["bilder"].append({"src": f"media/{s}/{stamme}.jpg", "liten": f"media/{s}/{stamme}-liten.jpg"})
            elif ext in VIDEO:
                navn_ut = slug(fil.stem) + ext
                shutil.copy2(fil, mal / navn_ut)
                k["videoer"].append({"fil": f"media/{s}/{navn_ut}", "tekst": ""})
        print(f"{navn}: {len(k['bilder'])} bilder, {len(k['videoer'])} videoer")
        konserter.append(k)
    ut_dir.mkdir(parents=True, exist_ok=True)
    (ut_dir / "media.js").write_text(
        "// Laget automatisk av scripts/bygg_galleri.py. Ikke rediger.\nwindow.KONSERTER = "
        + json.dumps(konserter, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
