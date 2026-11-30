# Audio file formats

How the bytes are laid out in common audio files. Diagrams read top to bottom, from the first
byte of the file to the last. Box heights are not to scale.

A **sample** is one measurement of air pressure. **Metadata** is information about the audio,
such as the sample rate.

## From sound to file

```
sound            air pressure vibrating
  |
microphone       turns vibration into a changing voltage (still continuous)
  |
converter        measures the voltage at equal intervals  <- sample rate (8,000 per second)
(ADC)            rounds each measurement to a number      <- bit depth (16 bits)
  |
samples          -47, -112, 5, 62, ...
  |
file             header (sample rate, channels, bit depth) + samples
```

ADC means analog-to-digital converter.

**Sample rate** is the number of measurements per second. It is not the number of vibrations.
**Frequency** is the number of vibrations per second, a property of the sound. A 440 Hz tone
recorded at 8,000 Hz gets about 18 measurements per vibration (8,000 / 440).

Source: [Sampling](https://en.wikipedia.org/wiki/Sampling_(signal_processing))

## Why the sample rate limits the frequency

### Hz, cycle and period

- **Hz** means "per second".
- A **cycle** is one full vibration: up, down, and back to the start.
- The **period** is the time one cycle takes: 1 / frequency.

### The rule

To capture a wave, there must be **more than two measurements per cycle**. Said another way,
the gap between measurements must be shorter than half the period.

```
measurements per cycle = sample rate / frequency      must be more than 2
frequency              < sample rate / 2
```

At 8,000 Hz the gap between measurements is 0.125 ms:

| Tone | Period | Half period | Measurements per cycle | Result |
|---|---|---|---|---|
| 1,000 Hz | 1 ms | 0.5 ms | 8 | captured |
| 4,000 Hz | 0.25 ms | 0.125 ms | 2 | the limit |
| 6,000 Hz | 0.167 ms | 0.083 ms | 1.33 | wrong |

### Pictures

Each picture covers the same 1 ms, measured at 8,000 Hz.
`.` is the real wave, `O` is a measurement, `^` is a clock tick.

**1,000 Hz: captured.** The measurements trace the shape.

```
O.....                                                     .....O
      ..O..                                           ..O..
           ....                                   ....
               .O.                             .O.
                  ....                     ....
                      ..O..           ..O..
                           .....O.....
^       ^       ^       ^       ^       ^       ^       ^       ^
```

**4,000 Hz: the limit.** These measurements hit the peaks and dips. If every tick came a quarter
of a cycle later, all of them would read zero, which looks like silence.

```
O.             .O.             .O.             .O.             .O
  .           .   .           .   .           .   .           .
   .         .     .         .     .         .     .         .
    .       .       .       .       .       .       .       .
     .     .         .     .         .     .         .     .
      .   .           .   .           .   .           .   .
       .O.             .O.             .O.             .O.
^       ^       ^       ^       ^       ^       ^       ^       ^
```

**6,000 Hz: wrong.** The `~` line is a 2,000 Hz wave. Every measurement sits on both waves.
Only the measurements are saved, so the recording plays back as 2,000 Hz.

```
O~~       ..         ..       ~~O~~       ..         ..       ~~O
 . ~~~   .  .       .  .   ~~~ . . ~~~   .  .       .  .   ~~~ .
  .   ~~     .     .     ~~   .   .   ~~     .     .     ~~   .
        O               O               O               O
   .     ~~   .   .   ~~     .     .     ~~   .   .   ~~     .
    .  .   ~~~ . . ~~~   .  .       .  .   ~~~ . . ~~~   .  .
     ..       ~~O~~       ..         ..       ~~O~~       ..
^       ^       ^       ^       ^       ^       ^       ^       ^
```

### Aliasing

A tone that is too high showing up as a lower one is called **aliasing**. Frequencies above half
the sample rate fold back below it by the same distance:

```
real tone:     3000      3500      4000      4500      5000 Hz
                                    |  <- fold line
recorded as:   3000      3500      4000      3500      3000 Hz
```

Once recorded, the false tone cannot be told apart from a real one. So high frequencies are
filtered out **before** measuring.

### Period and wavelength

Period is the length of one cycle in **time**. **Wavelength** is its length in **distance**:

```
wavelength = speed of sound / frequency
1,000 Hz  ->  343 m/s / 1,000 = about 0.34 m
```

A microphone measures at one spot, so audio processing works with time.

Sources: [Nyquist-Shannon sampling theorem](https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem),
[Aliasing](https://en.wikipedia.org/wiki/Aliasing),
[Speed of sound](https://en.wikipedia.org/wiki/Speed_of_sound)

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
