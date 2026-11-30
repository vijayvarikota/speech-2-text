# Audio file formats

How the bytes are laid out in common audio files. Diagrams read top to bottom, from the first
byte of the file to the last. Box heights are not to scale.

A **sample** is one measurement of air pressure. **Metadata** is information about the audio,
such as the sample rate.

## WAV

Example: `samples/7_george_0.wav` (10,306 bytes). To see its first bytes, run this from the repo root:

```sh
xxd -l 64 design/research/samples/7_george_0.wav
```

```
byte 0   +------------------------------------------+
         | "RIFF" | size: 10,298 | "WAVE"           |  container
byte 12  +------------------------------------------+
         | "fmt " | size: 16                        |
         |   encoding: 1 (PCM, uncompressed)        |
         |   channels: 1                            |
         |   sample rate: 8,000                     |  metadata
         |   bytes per second: 16,000               |
         |   bytes per sample, all channels: 2      |
         |   bit depth: 16                          |
byte 36  +------------------------------------------+
         | "data" | size: 10,262                    |
byte 44  +------------------------------------------+
         | sample 1 | sample 2 | ... | sample 5131  |  audio
         +------------------------------------------+
```

Other WAV files can have extra sections, so the audio does not always start at byte 44.
A WAV file can also hold compressed audio; the encoding field says which.

In a stereo file, left and right samples alternate: `L1 R1 L2 R2 L3 R3 ...`

Source: [WAVE format description](https://www.mmsp.ece.mcgill.ca/Documents/AudioFormats/WAVE/WAVE.html)

## FLAC

Compressed with no loss: decoding gives back the exact original samples.

```
         +------------------------------------------+
         | "fLaC"                                   |  marker
         +------------------------------------------+
         | STREAMINFO: sample rate, channels,       |
         |   bit depth, total samples               |  metadata
         +------------------------------------------+
         | more metadata blocks (optional)          |
         +------------------------------------------+
         | frame 1: header | compressed samples     |
         | frame 2: header | compressed samples     |  audio
         | ...                                      |
         +------------------------------------------+
```

A **frame** is a short, separately decodable piece of the audio.

Source: [RFC 9639](https://www.rfc-editor.org/rfc/rfc9639.html)

## MP3

Compressed with loss: detail is thrown away, so decoded samples differ from the original.

```
         +------------------------------------------+
         | ID3v2 tag (optional): title, artist, ... |  descriptive metadata
         +------------------------------------------+
         | frame 1: header | compressed audio       |
         | frame 2: header | compressed audio       |  audio
         | ...                                      |
         +------------------------------------------+
         | ID3v1 tag (optional, last 128 bytes)     |  descriptive metadata
         +------------------------------------------+
```

There is no single header for the whole file. Each frame header repeats facts such as the
sample rate.

Sources: [MP3 on Wikipedia](https://en.wikipedia.org/wiki/MP3), [ID3 on Wikipedia](https://en.wikipedia.org/wiki/ID3)

## Raw PCM

```
         +------------------------------------------+
         | sample 1 | sample 2 | sample 3 | ...     |  audio only
         +------------------------------------------+
```

There is no metadata. The reader must be told the sample rate, bit depth, channel count and
byte order.

## What this means for speech-to-text

Every format has to end up as the same two things: a list of samples and a sample rate.
`read_audio.py` does this for uncompressed WAV only. FLAC and MP3 need a decoder first.
