"""Simulasi respon step motor DC orde satu.

Jalankan: python simulate.py
"""

import params
from pid import PID

GAIN = 10.0  # kecepatan tunak per volt (rad/s/V)
TAU = 0.5  # konstanta waktu motor (s)
DT = 0.01  # periode kendali (s)


def step_response(pid, setpoint=100.0, duration=10.0):
    """Kembalikan daftar kecepatan motor (rad/s) pada setiap langkah."""
    speed = 0.0
    history = []
    for _ in range(round(duration / DT)):
        voltage = pid.update(setpoint, speed, DT)
        speed += (GAIN * voltage - speed) / TAU * DT
        history.append(speed)
    return history


def overshoot_percent(history, setpoint=100.0):
    """Lonjakan maksimum di atas setpoint, dalam persen."""
    return max(0.0, (max(history) - setpoint) / setpoint * 100)


def settling_time(history, setpoint=100.0, band=0.02):
    """Waktu (s) sejak respon menetap dalam pita 2% dari setpoint.

    Mengembalikan None bila respon belum menetap sampai akhir simulasi.
    """
    for i in range(len(history) - 1, -1, -1):
        if abs(history[i] - setpoint) > band * setpoint:
            return None if i == len(history) - 1 else (i + 2) * DT
    return DT


if __name__ == "__main__":
    result = step_response(PID(params.KP, params.KI, params.KD))
    settled = settling_time(result)
    print(f"Kp={params.KP} Ki={params.KI} Kd={params.KD}")
    print(f"Kecepatan akhir : {result[-1]:.2f} rad/s (setpoint 100)")
    print(f"Overshoot       : {overshoot_percent(result):.1f} %")
    print(f"Waktu menetap   : {'belum menetap' if settled is None else f'{settled:.2f} s'}")
