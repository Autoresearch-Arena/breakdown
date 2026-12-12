#!/bin/zsh
# Author: Claude Opus 5.5 High
# Date: 21-November-2026
# PURPOSE: Cut the App Store preview video from the clips store-video.sh recorded. Each beat below is one stretch of one
#          clip, joined with hard cuts, a caption laid over its top (store/screenshots/video-captions.swift draws them
#          from the screenshots' translated captions) and the game's own title music ("Pool Table Take", App/Audio)
#          under all of it, fading out at the end.
#          Two files per language, in /Volumes/Team 4TB/breakdown-build/store-video/final/<language>/:
#            app-preview-iphone-6.9.mov  886x1920, 30 fps, H.264 High ~10 Mbit/s, AAC 256k 48 kHz stereo: the App Store
#                                        preview for 6.9-inch iPhones, as Apple's preview page asks
#            breakdown-gameplay.mp4      the same cut, smaller, for the site and sharing
#          Usage: store-video-cut.sh <language> [language...]
# Edited: Claude Opus 5.5 Medium, 12-December-2026 (1.0.1: the preview is rebuilt for how the store shows it. It
#          autoplays muted at the top of the page and its poster frame is the first picture a visitor sees, so it now
#          opens on the cue ball jumping the 8 (the poster is that frame, set by scripts/store-preview-upload.py), cuts
#          every three to four seconds between moving shots, carries a large caption on every beat, and ends on play
#          instead of a still menu. Beat times are counted from the moment each recording's launch black ends, found
#          by ffmpeg's blackdetect, so one set of times fits every language however long the launch took.)
# SRP/DRY check: Pass - cutting only; recording is store-video.sh, captions video-captions.swift, upload
#          store-preview-upload.py. The beat times live here and nowhere else.
set -e
here=${0:A:h}
clips="/Volumes/Team 4TB/breakdown-build/store-video/clips"
final="/Volumes/Team 4TB/breakdown-build/store-video/final"
caps="/Volumes/Team 4TB/breakdown-build/store-video/captions"
music="$here/../App/Audio/PoolTableTake.mp3"
[[ -d "/Volumes/Team 4TB" ]] || { echo "The Team 4TB drive is not mounted."; exit 1 }

# clip       from  to    speed caption key  - what the viewer sees (seconds after the launch black ends)
beats=(
  01-jump    1.94  2.45  1    10-jump       # behind the cue ball, the 8 in the way
  01-jump    2.45  2.95  0.35 10-jump       # the jump itself, slowed down; the poster frame is in here
  01-jump    2.95  4.94  1    10-jump       # landing and riding on
  02-masse   2.40  5.90  1    09-ride       # the full massé on tournament cloth, riding with the cue ball
  03-lens    2.30  6.90  1    01-lens       # the break, freezing and melting into the Physics Lens
  06-bumper  2.00  4.60  1    08-tables     # a bumper pool game against the computer
  05-moon    0.71  3.91  1    07-surfaces   # the massé on the Moon
)

for lang in "$@"; do
  keys=(); for (( i = 5; i <= ${#beats}; i += 5 )); do keys+=(${beats[i]}); done
  keys=(${(u)keys})
  swift "$here/../store/screenshots/video-captions.swift" "$caps" "$lang" ${keys[@]}
  inputs=(); filters=""; labels=""; n=0; total=0
  for (( i = 1; i <= ${#beats}; i += 5 )); do
    name=${beats[i]}; speed=${beats[i+3]}; key=${beats[i+4]}; src="$clips/$lang/$name.mp4"
    # Where this recording's launch black ends: the beats count from there.
    zero=$(ffmpeg -hide_banner -i "$src" -vf "blackdetect=d=0.3:pix_th=0.12" -an -f null - 2>&1 \
           | grep -o "black_end:[0-9.]*" | head -1 | cut -d: -f2)
    [[ -n $zero ]] || { echo "$lang $name: no launch black found"; exit 1 }
    s=$(( zero + ${beats[i+1]} )); e=$(( zero + ${beats[i+2]} ))
    inputs+=(-i "$src" -loop 1 -i "$caps/$lang/$key.png")
    v=$(( 2 * n )); c=$(( 2 * n + 1 ))
    filters+="[${v}:v]trim=start=${s}:end=${e},setpts=(PTS-STARTPTS)/${speed},fps=30,scale=886:-2:flags=lanczos,crop=886:1920:0:0,setsar=1[b$n];"
    filters+="[${c}:v]trim=duration=$(( (e - s) / speed )),setpts=PTS-STARTPTS,fps=30,format=rgba[c$n];"
    filters+="[b$n][c$n]overlay=0:0:shortest=1,format=yuv420p[v$n];"
    labels+="[v$n]"
    total=$(( total + (e - s) / speed )); n=$(( n + 1 ))
  done
  out="$final/$lang"; mkdir -p "$out"
  m=$(( 2 * n ))
  filters+="${labels}concat=n=$n:v=1:a=0[v];[${m}:a]atrim=0:${total},afade=t=out:st=$(( total - 1.5 )):d=1.5,volume=0.9[a]"
  ffmpeg -v error -y "${inputs[@]}" -i "$music" -filter_complex "$filters" -map "[v]" -map "[a]" \
    -r 30 -c:v libx264 -profile:v high -level 4.0 -pix_fmt yuv420p -b:v 10M -maxrate 12M -bufsize 20M \
    -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart "$out/app-preview-iphone-6.9.mov"
  ffmpeg -v error -y -i "$out/app-preview-iphone-6.9.mov" -c:v libx264 -crf 22 -preset slow -c:a copy \
    -movflags +faststart "$out/breakdown-gameplay.mp4"
  printf "%s: %.1f seconds\n" "$lang" "$total"
done
