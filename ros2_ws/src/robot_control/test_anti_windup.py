"""Unit test anti-windup. Jalankan: python -m unittest -v"""

import unittest

import params
from pid import PID
from simulate import overshoot_percent, step_response


class TestAntiWindup(unittest.TestCase):
    def test_integral_beku_saat_jenuh_atas(self):
        pid = PID(kp=1.0, ki=1.0)
        for _ in range(100):
            self.assertEqual(pid.update(100, 0, 0.1), 12.0)
        self.assertEqual(pid.integral, 0.0)

    def test_integral_beku_saat_jenuh_bawah(self):
        pid = PID(kp=1.0, ki=1.0)
        for _ in range(100):
            self.assertEqual(pid.update(-100, 0, 0.1), -12.0)
        self.assertEqual(pid.integral, 0.0)

    def test_integral_boleh_berkurang_saat_jenuh(self):
        pid = PID(kp=0.0, ki=1.0)
        pid.integral = 20.0
        pid.update(-1, 0, 1.0)
        self.assertEqual(pid.integral, 19.0)

    def test_overshoot_lebih_kecil_dengan_anti_windup(self):
        gains = (params.KP, params.KI, params.KD)
        tanpa = overshoot_percent(step_response(PID(*gains, anti_windup=False)))
        dengan = overshoot_percent(step_response(PID(*gains, anti_windup=True)))
        self.assertGreater(tanpa, 10.0)
        self.assertLess(dengan, 1.0)


if __name__ == "__main__":
    unittest.main()
