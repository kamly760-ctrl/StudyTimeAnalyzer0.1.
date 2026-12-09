<p align="center"><img src="icon.png" width="120" alt="Infinity Team"></p>

<h1 align="center">Student Study-Time Performance Analyzer</h1>
<p align="center"><b>Made by Infinity Team</b> · Calculus Level One · Data Science mini-project</p>

A small desktop app that uses calculus to explore how study time relates to a modeled practice score.

- Model (simulated educational data): `y(x) = -2x² + 16x + 35`, where x is study time in hours (0 to 7) and y is the score out of 100
- Derivative: `y′(x) = -4x + 16`, the rate of change (points per extra hour)
- Stationary point: `y′(x) = 0` gives x = 4 hours, and `y″(x) = -4 < 0` shows it is a maximum (score 67)
- Interactive chart with the tangent, the chosen point, the peak and a hover tooltip
- English and Arabic interface

> Educational model only. The values are simulated and are not a real academic or psychological guarantee.

## Run

Windows: double-click `run.bat`, or:

```
pip install -r requirements.txt
python main.py
```

## Download the exe

Open the **Actions** tab, run **Build Windows EXE**, then download `StudyTimeAnalyzer-windows` from the finished run. Pushing a tag such as `v1.0` also attaches the exe to a GitHub Release.

## Fonts

Montserrat and Tajawal are bundled in `fonts/` under the SIL Open Font License (see `fonts/OFL-notice.txt`).
