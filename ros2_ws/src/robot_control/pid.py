"""Pengendali kecepatan motor."""


class PID:
    """Pengendali proporsional dengan batas keluaran (tegangan motor)."""

    def __init__(self, kp, out_min=-12.0, out_max=12.0):
        if out_min >= out_max:
            raise ValueError("out_min harus lebih kecil dari out_max")
        self.kp = kp
        self.out_min = out_min
        self.out_max = out_max

    def update(self, setpoint, measurement):
        """Hitung keluaran untuk satu langkah kendali."""
        error = setpoint - measurement
        return max(self.out_min, min(self.out_max, self.kp * error))
