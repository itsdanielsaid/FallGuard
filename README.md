# FallGuard

FallGuard is a student project supported by a Sears think[box] Embedded AI Microgrant at Case Western Reserve University. The goal is to explore whether a Raspberry Pi 5 can process camera input locally and sound an alert after a possible fall.

## Current scope

This repository starts with a small Python simulation of one design question: once an upstream detector reports that someone may be down, when should an alert fire? The simulation takes invented posture labels and timestamps. It does not read a camera, recognize falls, or measure detection accuracy.

Run the demonstration with Python 3:

```sh
python3 demo.py
```

The example checks three cases: a brief low posture, a sustained low posture, and loss of tracking. An unknown posture resets the timer. The three-second threshold is an arbitrary value for the demonstration. Output is a printed timestamp.

## Planned work

- Connect a Raspberry Pi Camera Module 3 and inspect pose landmarks locally.
- Explore whether movement before a low posture helps distinguish sitting or lying down intentionally from a possible fall.
- Evaluate false alerts and missed events on labeled examples before connecting a speaker.

This is an experimental software project. It has no validated emergency-monitoring capability.
