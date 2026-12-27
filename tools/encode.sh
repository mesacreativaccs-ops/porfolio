#!/usr/bin/env bash
# Codifica los vídeos del porfolio para web.
#   encode.sh h264   -> MP4 H.264 con faststart (lo reproduce cualquier navegador)
#   encode.sh av1    -> WebM AV1 + Opus (unos 40-50 % más ligero, para navegadores compatibles)
#   encode.sh movil prodalva-bpm -> MP4 ligero para móvil (-movil.mp4, ~0,7 Mbps), solo para los vídeos que lo usan
#   encode.sh h264 guaco   -> solo ese vídeo
# Lee de SRC y escribe en OUT. Para añadir un vídeo, añade una línea a JOBS.
set -u
MODE=${1:-h264}
ONLY=${2:-}
SRC=${SRC:-originales}
OUT=${OUT:-assets/video}
LOG=${LOG:-encode.log}
mkdir -p "$OUT"

# nombre | filtro de vídeo | CRF H.264 | maxrate H.264 | CRF AV1
JOBS=(
"demo-reel|hqdn3d=2:1.5:4:4,scale=1280:720:flags=lanczos|23|2.5M|34"
"multicam-premiere|null|24|2.5M|34"
"proyecto-fotografico|scale=-2:1080:flags=lanczos|22|3M|32"
"fitven-2015|crop=1280:544:0:88|23|2.5M|33"
"multicam-davinci|null|23|2M|33"
"promo-rrss-ia|crop=1080:1920,scale=720:1280:flags=lanczos|23|2.5M|33"
"thunderbird|scale=720:1280:flags=lanczos|23|2.5M|33"
"guaco|transpose=2|23|1.2M|33"
"neson-arrieta|transpose=2|23|1.2M|33"
"prodalva-bpm|null|24|0.9M|35"
"el-tiempo|null|23|2.5M|33"
"sigo-en-gratitud|null|26|2.5M|33"
)

for j in "${JOBS[@]}"; do
  IFS='|' read -r n vf crf mr acrf <<< "$j"
  [ -n "$ONLY" ] && [ "$ONLY" != "$n" ] && continue
  echo "[$(date +%T)] $MODE $n" >> "$LOG"
  if [ "$MODE" = h264 ]; then
    buf=$(awk -v m="${mr%M}" 'BEGIN{print m*2}')M
    ffmpeg -v error -y -i "$SRC/$n.mp4" -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 \
      -vf "$vf" -c:v libx264 -preset slow -crf "$crf" -profile:v high -pix_fmt yuv420p \
      -maxrate "$mr" -bufsize "$buf" \
      -c:a aac -b:a 128k -ac 2 -movflags +faststart "$OUT/$n.mp4" 2>> "$LOG"
  elif [ "$MODE" = movil ]; then
    ffmpeg -v error -y -i "$SRC/$n.mp4" -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 \
      -vf "$vf" -c:v libx264 -preset slow -crf 27 -profile:v main -pix_fmt yuv420p \
      -maxrate 1400k -bufsize 2800k -g 60 -keyint_min 30 \
      -c:a aac -b:a 96k -ac 2 -movflags +faststart "$OUT/$n-movil.mp4" 2>> "$LOG"
  else
    ffmpeg -v error -y -i "$SRC/$n.mp4" -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 \
      -vf "$vf" -c:v libsvtav1 -preset 8 -crf "$acrf" -g 240 -pix_fmt yuv420p10le -svtav1-params tune=0 \
      -c:a libopus -b:a 96k -ac 2 "$OUT/$n.webm" 2>> "$LOG"
  fi
done
echo "[$(date +%T)] FIN $MODE" >> "$LOG"
