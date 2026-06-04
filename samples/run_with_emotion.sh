#!/usr/bin/env bash
# Sample: synthesize speech with emotion audio prompt (IndexTTS2 or F5-TTS)
# This demo uses reference.wav as both voice sample and emotion prompt.
# In real usage, provide separate audio files for each.
# Requirements: pip install f5-tts   (or indextts2)
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

TEXT="This is a demonstration of emotion-guided voice synthesis."
VOICE_SAMPLE="$SCRIPT_DIR/reference.wav"
EMO_PROMPT="$SCRIPT_DIR/reference.wav"   # replace with a real emotion audio clip
OUTPUT="$SCRIPT_DIR/output_with_emotion.wav"
ENGINE="${1:-f5tts}"   # default: f5tts; pass "indextts2" as first arg to switch

echo "Running $ENGINE synthesis with emotion prompt..."
echo "  Text        : $TEXT"
echo "  Voice sample: $VOICE_SAMPLE"
echo "  Emo prompt  : $EMO_PROMPT"
echo "  Output      : $OUTPUT"
echo "  Engine      : $ENGINE"
echo ""

python -m tts_cli \
  --engine "$ENGINE" \
  --voice-sample "$VOICE_SAMPLE" \
  --emo-prompt "$EMO_PROMPT" \
  --text "$TEXT" \
  --output "$OUTPUT"

echo ""
echo "Done! Output saved to: $OUTPUT"
