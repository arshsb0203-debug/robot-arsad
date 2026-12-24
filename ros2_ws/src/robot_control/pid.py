"""Pengendali kecepatan motor."""


class PID:
    """Pengendali PID dengan batas keluaran (tegangan motor)."""

    def __init__(self, kp, ki=0.0, kd=0.0, out_min=-12.0, out_max=12.0):
        if out_min >= out_max:
            raise ValueError("out_min harus lebih kecil dari out_max")
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.reset()

    def reset(self):
        """Hapus keadaan internal, misalnya setelah emergency stop."""
        self.integral = 0.0
        self.last_measurement = None

    def update(self, setpoint, measurement, dt):
        """Hitung keluaran untuk satu langkah kendali selama dt detik."""
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari nol")

        error = setpoint - measurement
        self.integral += self.ki * error * dt

        # Turunan dihitung dari pengukuran, bukan error, supaya keluaran
        # tidak melonjak saat setpoint berubah mendadak.
        derivative = 0.0
        if self.last_measurement is not None:
            derivative = -(measurement - self.last_measurement) / dt
        self.last_measurement = measurement

        output = self.kp * error + self.integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, output))
