"""Parameter PID kecepatan motor."""

# Hasil simulate.py dengan anti-windup: overshoot 0%, waktu menetap 1,16 s.
# Tanpa anti-windup: overshoot 17,8%, waktu menetap 2,82 s.
KP = 0.30
KI = 0.90
KD = 0.0
