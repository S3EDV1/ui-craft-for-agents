#!/usr/bin/env bash
# Builds the README showcase thumbnails: every example image is fitted onto the same 2.2:1 canvas
# (1600x727) over a blurred, stretched copy of itself, so all four cells have the same height.
# The full-size originals in skills/ui-design-engineer/assets/examples/ are not changed.
# Needs ImageMagick. Run from the repo root.
set -eu
for i in 1 2 3 4; do
  src="skills/ui-design-engineer/assets/examples/design-$i.png"
  out="assets/showcase/design-$i-thumb.jpg"
  magick "$src" \( +clone -resize 1600x727^ -gravity center -extent 1600x727 -blur 0x40 \) \
    \( -clone 0 -resize 1500x670 \) -delete 0 -gravity center -composite -quality 90 "$out"
done
