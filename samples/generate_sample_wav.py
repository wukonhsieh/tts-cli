#!/usr/bin/env python3
"""Regenerate samples/reference.wav (440Hz sine wave, 4 seconds, 22050 Hz mono)."""
import math
import struct
import wave
from pathlib import Path

OUTPUT = Path(__file__).parent / "reference.wav"
SAMPLE_RATE = 22050
DURATION = 4.0
FREQ = 440.0

n = int(SAMPLE_RATE * DURATION)
with wave.open(str(OUTPUT), "w") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SAMPLE_RATE)
    for i in range(n):
        v = int(32767 * 0.5 * math.sin(2 * math.pi * FREQ * i / SAMPLE_RATE))
        wf.writeframes(struct.pack("<h", v))

print(f"Generated {OUTPUT} ({n} frames, {DURATION}s @ {SAMPLE_RATE}Hz)")
