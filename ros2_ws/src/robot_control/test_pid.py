"""Unit test PID. Jalankan: python -m unittest -v"""

import unittest

import params
from pid import PID
from simulate import step_response


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(kp=0.5).update(10, 4, 0.01), 3.0)

    def test_integral_terakumulasi(self):
        pid = PID(kp=0, ki=1.0)
        pid.update(2, 0, 0.5)
        self.assertAlmostEqual(pid.update(2, 0, 0.5), 2.0)

    def test_derivatif_meredam_kenaikan(self):
        pid = PID(kp=0, kd=0.1)
        pid.update(0, 0, 0.1)
        self.assertAlmostEqual(pid.update(0, 1, 0.1), -1.0)

    def test_keluaran_tersaturasi(self):
        pid = PID(kp=100)
        self.assertEqual(pid.update(100, 0, 0.01), 12.0)
        self.assertEqual(pid.update(-100, 0, 0.01), -12.0)

    def test_reset_menghapus_integral(self):
        pid = PID(kp=0, ki=1.0)
        pid.update(5, 0, 1.0)
        pid.reset()
        self.assertEqual(pid.update(0, 0, 1.0), 0.0)

    def test_dt_tidak_valid_ditolak(self):
        with self.assertRaises(ValueError):
            PID(kp=1).update(1, 0, 0)

    def test_motor_mencapai_setpoint(self):
        history = step_response(PID(params.KP, params.KI, params.KD))
        self.assertAlmostEqual(history[-1], 100.0, delta=1.0)


if __name__ == "__main__":
    unittest.main()
