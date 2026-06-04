#!/usr/bin/env bash
# Sample: synthesize speech with IndexTTS2 engine (voice cloning)
# Requirements: pip install git+https://github.com/index-labs/indextts.git
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"

TEXT="Hello! This is a voice cloning demo using IndexTTS2."
VOICE_SAMPLE="$SCRIPT_DIR/reference.wav"
OUTPUT="$SCRIPT_DIR/output_indextts2.wav"

echo "Running IndexTTS2 synthesis..."
echo "  Text        : $TEXT"
echo "  Voice sample: $VOICE_SAMPLE"
echo "  Output      : $OUTPUT"
echo ""

python -m tts_cli \
  --engine indextts2 \
  --voice-sample "$VOICE_SAMPLE" \
  --text "$TEXT" \
  --output "$OUTPUT"

echo ""
echo "Done! Output saved to: $OUTPUT"
