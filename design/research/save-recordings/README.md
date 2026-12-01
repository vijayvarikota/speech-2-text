# POC 2: Save recordings

## Question

Can the page send a recording to a local server that saves it as a file?

## What was tried

`server.py` serves the page from [POC 1](../record-audio/README.md) and saves what the Save
button sends to `data/`, which git ignores. It uses only Python's
[`http.server`](https://docs.python.org/3/library/http.server.html).

## Run it

From the repo root:

```sh
python3 design/research/save-recordings/server.py
```

Open <http://localhost:8000>, record, stop and press Save. Check a saved file with:

```sh
python3 design/research/read_audio.py data/*.wav
```

## Findings

One recording from the browser on a Mac, 2026-11-30:

- The page reported `audio/webm;codecs=opus` at 48,000 Hz, mono, with echo cancellation, noise
  suppression and auto gain control all on.
- Save stored `data/20261130-215922-795476.wav`, 1,791,404 bytes. That is the WAV size the page
  reported.
- `read_audio.py` read it: 48,000 Hz, mono, 16-bit, 895,680 samples, 18.660 s.
- `git status` did not list it, so `data/` is ignored.
- The saved file played with `afplay` and sounded clear.

## Decision

Recordings are saved as WAV files in `data/`, named by date and time. A database is left out until
we have data to query.
