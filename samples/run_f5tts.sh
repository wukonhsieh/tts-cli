#!/usr/bin/env bash
# Sample: synthesize speech with F5-TTS engine (voice cloning)
# Requirements: pip install f5-tts
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$SCRIPT_DIR")"

TEXT="Hello! This is a voice cloning demo using F5-TTS."
VOICE_SAMPLE="$SCRIPT_DIR/reference.wav"
OUTPUT="$SCRIPT_DIR/output_f5tts.wav"

echo "Running F5-TTS synthesis..."
echo "  Text        : $TEXT"
echo "  Voice sample: $VOICE_SAMPLE"
echo "  Output      : $OUTPUT"
echo ""

python -m tts_cli \
  --engine f5tts \
  --voice-sample "$VOICE_SAMPLE" \
  --text "$TEXT" \
  --output "$OUTPUT"

echo ""
echo "Done! Output saved to: $OUTPUT"
