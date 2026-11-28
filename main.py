#!/usr/bin/env python3
"""news-27-b19-numbers -- Friday 27 November 2026 front page (make.fun).

One image that sums up the world's news of Friday 27 November 2026:
a newspaper front page, 1024x1024, drawn at build time by gen.py
(Pillow) and shipped here as entry.png. This program only copies
that image into the grader's output directory.

Layout (top to bottom):
  * kicker "THE WORLD IN ONE DAY" + "36 STORIES - 6 REGIONS"
  * giant serif date title "Friday 27 November 2026" (27 Nov in red)
  * strip of 6 numbers: 155 drones, 110 shot down, 27 locations hit,
    EU45bn loan stalled, 65-65 NZ parliament, $97.71 Brent crude
  * region bar: EUROPE 18, MIDDLE EAST 5, AMERICAS 5, OCEANIA 4,
    ASIA-PAC 3, AFRICA 1
  * three equal hero columns (art on top, headline, deck, WHY IT
    MATTERS): NZ hung parliament 65-65 (left), EU summit ends with
    no deal on the EU45bn loan (centre), Russia fires 155 drones at
    Ukraine (right)
  * 12 picture cards in a 6x2 grid, each with art, source and a
    confidence badge (O official, C confirmed, R reported, CL claim)
  * ALSO: 21 more numbered stories (16-36), three columns
  * dotted tan world map (bottom right) with numbered pins matching
    story numbers: 1 Wellington, 2 Brussels, 3 Kyiv, 4 Hormuz,
    7 Beijing, 10 Kinshasa
  * DATE CHECK in a red-border box: stories deliberately left out
    because they happened on other days, plus what has not happened
    yet (COP31 final vote, NZ re-election)
  * HOW SURE legend + source footer

Facts verified against the 27 Nov 2026 canon (Reuters / AP / BBC /
RNZ / Electoral Commission NZ / Kyiv Post / Argus / Brief Daily /
OpenChronicle). Stories from 25-26 Nov (Houthi Jazan strike, Gaza
deaths, Trump troop announcement, NFL games) are labelled with
their day. Nothing here happened before 27 Nov except where the
DATE CHECK says so. All text is English; all scenes are drawn
illustrations, not photographs.

Stdlib only: os + shutil + hashlib. The grader runs with no
network and a read-only repository, so the image is copied, not
re-rendered. The destination file is written with shutil.copyfile
straight onto the final path (mode 0644, readable by every user);
the output directory itself is never chmodded.
"""
import hashlib
import os
import shutil
import struct

SRC_NAME = "entry.png"
DST_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG: %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, DST_NAME)
    if not os.path.isfile(src):
        raise SystemExit("missing %s next to main.py" % SRC_NAME)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if sha256_of(src) != sha256_of(dst):
        raise SystemExit("copy mismatch: %s != %s" % (src, dst))
    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % size)
    width, height = png_size(dst)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png over 1024px: %dx%d" % (width, height))
    print("wrote %s (%d bytes, %dx%d, sha256 %s)"
          % (dst, size, width, height, sha256_of(dst)))


if __name__ == "__main__":
    main()
