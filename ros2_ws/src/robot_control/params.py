"""Parameter PID kecepatan motor."""

# Hasil simulate.py: waktu menetap 5,51 s -> 2,82 s dibanding Kp=0,1 Ki=0,1,
# tetapi overshoot naik dari 0% ke 17,8% karena integral windup.
KP = 0.30
KI = 0.90
KD = 0.0
