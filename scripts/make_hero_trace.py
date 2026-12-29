"""Home page strip: Fetal Twin (labor_sim) beat-to-beat output -> _includes/hero-trace.svg.

Usage: python3 scripts/make_hero_trace.py path/to/uco_1to2p5_complete_RR.csv
Scenario (configs/uco_1to2p5_complete.yaml): 60 s cord occlusion, 150 s recovery, from minute 0.
"""
import csv, sys

START, MINUTES = 20, 12              # window, minutes
PX_MIN, TOP, BOTTOM = 100, 10, 250   # px per minute; y of 160 and 60 bpm
CYCLE, OCCLUDED = 3.5, 1.0           # minutes

def x(minute): return (minute - START) * PX_MIN
def y(bpm): return TOP + (160 - bpm) * (BOTTOM - TOP) / 100

with open(sys.argv[1]) as f:
    beats = [(float(r["t_beat_s"]) / 60, 60000 / float(r["RR_ms"])) for r in csv.DictReader(f)]
beats = [b for b in beats if START <= b[0] <= START + MINUTES]
assert len(beats) > 1000 and all(60 <= bpm <= 160 for _, bpm in beats), "trace leaves the 60-160 bpm strip"

W = MINUTES * PX_MIN
grid = lambda xs, ys: "".join(f"M{v} {TOP}V{BOTTOM}" for v in xs) + "".join(f"M0 {v:g}H{W}" for v in ys)
minor = grid(range(0, W + 1, 25), [y(b) for b in range(60, 161, 10)])
major = grid(range(0, W + 1, 100), [y(b) for b in range(60, 161, 20)])
labels = "".join(f'<text x="6" y="{y(b) - 5:g}">{b}</text>' for b in (80, 100, 120, 140))
bars, n = "", 0
while n * CYCLE < START + MINUTES:
    a, b = max(n * CYCLE, START), min(n * CYCLE + OCCLUDED, START + MINUTES)
    if b > a:
        bars += f'<rect x="{x(a):g}" y="266" width="{x(b) - x(a):g}" height="14"/>'
    n += 1
line = "M" + "L".join(f"{x(m):.1f} {y(bpm):.1f}" for m, bpm in beats)

open("_includes/hero-trace.svg", "w").write(
    f'<svg class="strip" viewBox="0 0 {W} 290" role="img" aria-label="Simulated fetal heart rate over {MINUTES} minutes. '
    'It falls from about 125 to about 90 beats per minute during each one-minute cord occlusion and then recovers.">'
    f'<path class="strip-minor" d="{minor}"/><path class="strip-major" d="{major}"/>'
    f'<g class="strip-bars">{bars}</g><path class="strip-line" pathLength="1" d="{line}"/>'
    f'<g class="strip-labels">{labels}</g></svg>\n')
print(len(beats), "beats")
