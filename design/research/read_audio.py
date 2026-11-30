"""Read WAV files as numbers and print basic facts about each one.

Usage: python3 design/research/read_audio.py FILE.wav [FILE.wav ...]
"""

import sys
import wave


def read_samples(path):
    with wave.open(path, "rb") as f:
        params = f.getparams()
        raw = f.readframes(params.nframes)

    width = params.sampwidth
    # 8-bit WAV stores unsigned values (0 to 255). Wider formats store signed values.
    signed = width > 1
    samples = [
        int.from_bytes(raw[i : i + width], "little", signed=signed)
        for i in range(0, len(raw), width)
    ]
    return params, samples


def main(paths):
    if not paths:
        sys.exit(__doc__)
    for path in paths:
        params, samples = read_samples(path)
        print(path)
        print(f"  sample rate: {params.framerate} Hz")
        print(f"  channels:    {params.nchannels}")
        print(f"  bit depth:   {params.sampwidth * 8}")
        print(f"  samples:     {len(samples)} ({params.nframes} per channel)")
        print(f"  duration:    {params.nframes / params.framerate:.3f} s")


if __name__ == "__main__":
    main(sys.argv[1:])
