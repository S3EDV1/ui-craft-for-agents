#!/usr/bin/env bash
# Builds the README showcase thumbnails: each example image is scaled to 880 px wide.
# All four examples have the same size (1200x896), so no cropping or padding is needed.
# The thumbnails link to the full-size originals in skills/ui-design-engineer/assets/examples/.
# Needs ImageMagick. Run from the repo root.
set -eu
EX=skills/ui-design-engineer/assets/examples
for i in 1 2 3 4; do
  magick "$EX/design-$i.png" -resize 880x -quality 88 "assets/showcase/design-$i-thumb.jpg"
done
