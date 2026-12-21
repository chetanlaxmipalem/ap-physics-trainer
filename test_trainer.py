import random
import unittest
from unittest.mock import patch
import trainer


class TrainerTests(unittest.TestCase):
    def fixed(self, function, level, numbers):
        with patch("trainer.random.randint", side_effect=numbers):
            return function(level)

    def test_kinematics_by_hand(self):
        # v0 = 10, a = 2, t = 5
        for level, answer, unit in [(1, 20, "m/s"), (2, 75, "m"), (3, 25, "m")]:
            _, got, got_unit, _ = self.fixed(trainer.kinematics_problem, level, [10, 2, 5])
            self.assertAlmostEqual(got, answer)
            self.assertEqual(got_unit, unit)

    def test_projectile_by_hand(self):
        # v = 10, h = 19.6 gives t = 2 s exactly
        for level, answer in [(1, 2), (2, 20), (3, (100 + 19.6**2) ** 0.5)]:
            _, got, _, _ = self.fixed(trainer.projectile_problem, level, [10, 19.6])
            self.assertAlmostEqual(got, answer)

    def test_checking(self):
        self.assertEqual(trainer.check("75 m", 75, "m"), "correct")
        self.assertEqual(trainer.check("20 M / S", 20, "m/s"), "correct")
        self.assertEqual(trainer.check("75", 75, "m"), "wrong unit")
        self.assertEqual(trainer.check("80 m", 75, "m"), "wrong number")
        for bad in ["", "abc", "nan m", "inf m"]:
            self.assertEqual(trainer.check(bad, 75, "m"), "not a number")

    def test_every_topic_and_level(self):
        random.seed(1)
        for make in trainer.TOPICS.values():
            for level in trainer.LEVELS:
                for _ in range(200):
                    question, answer, unit, steps = make(level)
                    self.assertGreater(answer, 0)
                    self.assertTrue(question.endswith("?") and steps)
                    self.assertEqual(trainer.check(f"{answer:.2f} {unit}", answer, unit), "correct")

    def test_full_run(self):
        with patch("builtins.input", return_value="0 m"), patch("builtins.print"):
            self.assertEqual(trainer.practice(3, "mixed", 2, True), 0)


if __name__ == "__main__":
    unittest.main()
