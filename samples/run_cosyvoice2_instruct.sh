#!/usr/bin/env bash
# Sample: synthesize speech with CosyVoice2 using natural-language emotion instruction
# Requirements: see README.md — CosyVoice2 Installation section
#
# Usage:
#   bash run_cosyvoice2_instruct.sh                  # default instruction
#   bash run_cosyvoice2_instruct.sh "speak slowly"   # custom instruction
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

TEXT="This is an emotion-guided synthesis demo using CosyVoice 2.0."
VOICE_SAMPLE="$SCRIPT_DIR/reference.wav"
OUTPUT="$SCRIPT_DIR/output_cosyvoice2_instruct.wav"
INSTRUCT="${1:-用輕鬆愉快的語氣說}"

echo "Running CosyVoice2 instruct synthesis..."
echo "  Text        : $TEXT"
echo "  Voice sample: $VOICE_SAMPLE"
echo "  Instruction : $INSTRUCT"
echo "  Output      : $OUTPUT"
echo ""

python -m tts_cli \
  --engine cosyvoice2 \
  --voice-sample "$VOICE_SAMPLE" \
  --text "$TEXT" \
  --instruct "$INSTRUCT" \
  --output "$OUTPUT"

echo ""
echo "Done! Output saved to: $OUTPUT"
