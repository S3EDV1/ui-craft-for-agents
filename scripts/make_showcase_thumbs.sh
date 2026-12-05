#!/usr/bin/env bash
# Builds the README showcase thumbnails: every example image is fitted onto the same 2.2:1 canvas
# (1600x727) over a blurred, stretched copy of itself, so all four cells have the same height.
# Designs 3 and 4 are wide strips with three app windows each. For the thumbnail only one window is
# cropped out (assets/showcase/design-N-crop.png) so its text stays readable; the thumbnails still link
# to the full-size originals in skills/ui-design-engineer/assets/examples/, which are not changed.
# Needs ImageMagick. Run from the repo root.
set -eu
EX=skills/ui-design-engineer/assets/examples
# crop windows: design 3 = first window (x=25, 930 wide), design 4 = middle window (x=955, 935 wide); neighbouring windows stay outside
magick "$EX/design-3.png" -crop 930x700+25+40 +repage assets/showcase/design-3-crop.png
magick "$EX/design-4.png" -crop 935x700+955+40 +repage assets/showcase/design-4-crop.png
for i in 1 2 3 4; do
  src="$EX/design-$i.png"
  [ -f "assets/showcase/design-$i-crop.png" ] && src="assets/showcase/design-$i-crop.png"
  out="assets/showcase/design-$i-thumb.jpg"
  magick "$src" \( +clone -resize 1600x727^ -gravity center -extent 1600x727 -blur 0x40 \) \
    \( -clone 0 -resize x670 \) -delete 0 -gravity center -composite -quality 90 "$out"
done
