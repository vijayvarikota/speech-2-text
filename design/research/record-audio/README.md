# POC 1: Record audio in the browser

## Question

Can the browser capture audio, and what format and sample rate do we get?

## What was tried

`index.html` records from the microphone with
[`getUserMedia`](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia) and
[`MediaRecorder`](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder), using the
browser's default settings. The sentences on the page are
[Harvard sentences](https://en.wikipedia.org/wiki/Harvard_sentences).

## Run it

From the repo root:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory design/research/record-audio
```

Open <http://localhost:8000>. Stop the server with Ctrl+C.

The browser records compressed audio. The page then converts it to 16-bit WAV for download.
Conversion does not restore detail lost in compression.

The recording stays in the browser until you download it. Keep your recordings out of git.

## Findings

One recording on a Mac, 2026-11-30. Browser: not noted.

| Fact | Page reported | `afinfo` on the downloaded file |
|---|---|---|
| Container | `audio/mp4` | MP4 |
| Compression | `mp4a.40.2` (AAC-LC) | AAC |
| Sample rate | 48,000 Hz | 48,000 Hz |
| Channels | not reported | 1 (mono) |
| Duration | 13.3 s (approx) | 13.268 s |
| Bit rate | not shown | about 186 kbit/s |

- The page also reported echo cancellation as on. Noise suppression and auto gain control were not
  reported, which does not tell us whether they were on.
- `afinfo` is built into macOS: `afinfo ~/Downloads/recording.mp4`
- The recording is compressed, so `read_audio.py`, which reads only WAV, cannot use it directly.
- A second recording, made in Chrome, was saved as `recording.webm`. `afinfo` could not open it
  (`Fail: AudioFileOpenURL failed`). Its codec and sample rate have not been checked.
- After adding conversion in the page, a downloaded `recording.wav` read by `afinfo` was 48,000 Hz,
  mono, 16-bit, 11.1 s, with 1,065,600 bytes of audio after a 44-byte header (768 kbit/s).
  This run used Chrome, and the audio sounded good on playback.

## Decision

- The page converts recordings to WAV before download.
- The service still checks each file's sample rate and converts it to what the model needs.
- Echo cancellation stays as the browser sets it until transcription can be measured.

Not tested: the WAV conversion in browsers other than Chrome.
