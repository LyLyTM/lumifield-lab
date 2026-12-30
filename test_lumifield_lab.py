import math
import unittest
from fractions import Fraction

import lumifield_lab as lab


class TestLumiFieldLab(unittest.TestCase):
    def test_psnr_gain_to_mse(self):
        self.assertAlmostEqual(
            lab.mse_ratio_from_db(lab.PSNR_GAIN_DB), 0.28774, places=5)
        self.assertAlmostEqual(
            1 - lab.mse_ratio_from_db(lab.PSNR_GAIN_DB), 0.71226, places=5)

    def test_rmse_ratio(self):
        self.assertAlmostEqual(
            lab.rmse_ratio_from_db(lab.PSNR_GAIN_DB), 0.53641, places=5)
        self.assertAlmostEqual(
            lab.rmse_ratio_from_db(lab.PSNR_GAIN_DB) ** 2,
            lab.mse_ratio_from_db(lab.PSNR_GAIN_DB), places=12)

    def test_rounding_interval(self):
        lo, hi, mse_lo, mse_hi = lab.rounding_interval_db()
        self.assertEqual((lo, hi), (Fraction(5405, 1000), Fraction(5415, 1000)))
        self.assertLess(mse_lo, lab.mse_ratio_from_db(lab.PSNR_GAIN_DB))
        self.assertGreater(mse_hi, lab.mse_ratio_from_db(lab.PSNR_GAIN_DB))

    def test_absolute_cut_depends_on_base(self):
        cut20 = lab.absolute_mse_cut(20)
        cut35 = lab.absolute_mse_cut(35)
        self.assertAlmostEqual(cut20, 0.0071226, places=7)
        self.assertAlmostEqual(cut20 / cut35, 10 ** 1.5, places=6)

    def test_rpde_only_lower_bound(self):
        self.assertEqual(lab.rpde_remaining_upper(), Fraction(1, 2))
        # Còn 49% và còn 1% đều thỏa "giảm hơn 50%".
        self.assertGreater(1 - Fraction(49, 100), lab.RPDE_REDUCTION_LOWER)
        self.assertGreater(1 - Fraction(1, 100), lab.RPDE_REDUCTION_LOWER)

    def test_best_baseline_logic(self):
        self.assertTrue(lab.best_baseline_margins_hold_vs_every_baseline())

    def test_flat_beats_inverted_toy(self):
        flat, inv, gain = lab.flat_vs_inverted_toy()
        self.assertEqual(flat, Fraction(9, 100))
        self.assertEqual(inv, Fraction(36, 100))
        self.assertAlmostEqual(gain, 10 * math.log10(4), places=9)
        self.assertGreater(gain, float(lab.PSNR_GAIN_DB))

    def test_hidden_axis_toy(self):
        psnr5, rpde5 = lab.hidden_axis_toy()
        self.assertEqual(psnr5, Fraction(-95, 100))
        self.assertEqual((4 * 7 + psnr5) / 5, lab.PSNR_GAIN_DB)
        self.assertEqual(rpde5, 14)
        self.assertEqual((4 * -66 + rpde5) / 5, -50)

    def test_hidden_video_toy(self):
        fifth = lab.hidden_video_toy()
        self.assertEqual(fifth, Fraction(451, 10))
        self.assertEqual((9 * 1 + fifth) / 10, lab.PSNR_GAIN_DB)

    def test_lambertian_scale(self):
        scale, thresh = lab.lambertian_scale()
        self.assertAlmostEqual(scale, 1 / math.pi, places=12)
        self.assertAlmostEqual(thresh, math.pi, places=12)
        self.assertAlmostEqual(scale * thresh, 1.0, places=12)

    def test_census(self):
        self.assertEqual(lab.census_cells(), (2, 10))
        self.assertEqual(lab.EDIT_AXES, 5)
        self.assertEqual(lab.METRICS, 2)


if __name__ == "__main__":
    unittest.main()
