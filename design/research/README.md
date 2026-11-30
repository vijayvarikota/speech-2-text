# Research

Experiments and notes that feed the design.

## The idea being tested

A browser page records speech. A service turns it into text, recognizes who is speaking, and
shows speech patterns, such as the words a person uses most.

## Planned POCs

A POC (proof of concept) is a small experiment that answers one question.

| # | POC | Question | Done when | Status |
|---|-----|----------|-----------|--------|
| 1 | Record | Can the browser capture audio, and what format and sample rate do we get? | A saved file has been inspected | next |
| 2 | Transcribe | How accurate and how fast is a pretrained model on our recordings? | Errors and time measured on a few recordings | not started |
| 3 | Word stats | Are the words, including "um" and "uh", reliable enough to count? | Counts compared with a hand count | not started |
| 4 | Stream | Can we send audio while recording, and how long is the delay? | Delay measured | not started |
| 5 | Speaker | Can it tell one voice from another? | Tested with a second person who agreed to it | not started |

Each POC records its question, what was tried, what was found and the decision.

## Rules for voice data

- Record only people who agreed to it.
- Keep personal recordings out of git.
- Deleting a person must also delete everything derived from their audio.

## Notes so far

- [Audio basics and file formats](audio-formats.md)
- [`read_audio.py`](read_audio.py): reads WAV files as numbers
- [Sample recordings](samples/README.md)
