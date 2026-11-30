#!/bin/bash
# render_kannada_audio.sh — render edge-tts Kannada audio for every Kannada
# story text that doesn't already have a matching mp3. Each story keeps its own
# files (see docs/STORY-FOLDERS.md):
#     <kingdom>/text/<story-id>.kn.txt   ->   <kingdom>/audio/<story-id>.kn.mp3
# Idempotent: re-run as new translations are added.
set -euo pipefail
cd "$(dirname "$0")/.."
VOICE="${1:-kn-IN-SapnaNeural}"
find content -path '*/text/*.kn.txt' | sort | while read -r f; do
  base=$(basename "$f" .kn.txt)
  out="$(dirname "$(dirname "$f")")/audio"
  mp3="$out/$base.kn.mp3"
  if [[ -f "$mp3" ]]; then
    echo "skip (exists): $base"
    continue
  fi
  echo "render: $base"
  mkdir -p "$out"
  python3 -m edge_tts --voice "$VOICE" -f "$f" --write-media "$mp3"
done
echo "done."
