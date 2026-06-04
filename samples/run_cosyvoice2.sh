#!/usr/bin/env bash
# Sample: synthesize speech with CosyVoice2 engine (zero-shot voice cloning)
# Requirements: see README.md — CosyVoice2 Installation section
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

TEXT="Hello! This is a voice cloning demo using CosyVoice 2.0."
VOICE_SAMPLE="$SCRIPT_DIR/reference.wav"
OUTPUT="$SCRIPT_DIR/output_cosyvoice2.wav"

echo "Running CosyVoice2 zero-shot synthesis..."
echo "  Text        : $TEXT"
echo "  Voice sample: $VOICE_SAMPLE"
echo "  Output      : $OUTPUT"
echo ""

python -m tts_cli \
  --engine cosyvoice2 \
  --voice-sample "$VOICE_SAMPLE" \
  --text "$TEXT" \
  --output "$OUTPUT"

echo ""
echo "Done! Output saved to: $OUTPUT"
