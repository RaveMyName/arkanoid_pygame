import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

import settings as cfg
from game.entities import Ball, Bonus, Paddle
from screens.game_screen import _apply_bonus


NEW_POWERUPS = {"shrink", "speed_up", "speed_down"}


class PowerUpDefinitionsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.init()

    @classmethod
    def tearDownClass(cls) -> None:
        pygame.quit()

    def test_new_powerups_are_in_spawn_list(self) -> None:
        self.assertTrue(NEW_POWERUPS.issubset(cfg.BONUS_TYPES))

    def test_new_powerups_have_unique_icons_and_valid_colors(self) -> None:
        letters = [props["letter"] for props in Bonus.TYPES.values()]
        self.assertEqual(len(letters), len(set(letters)))

        for powerup in NEW_POWERUPS:
            props = Bonus.TYPES[powerup]
            self.assertEqual(len(props["color"]), 3)
            self.assertTrue(all(0 <= channel <= 255 for channel in props["color"]))
            self.assertEqual(Bonus((100, 100), powerup).letter, props["letter"])


class PowerUpBehaviorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.paddle = Paddle()
        self.balls = [Ball(200, 300), Ball(400, 300)]
        self.lives = 3

    def apply(self, powerup: str) -> int:
        return _apply_bonus(powerup, self.paddle, self.balls, self.lives)

    def test_shrink_reduces_paddle_width_and_preserves_center(self) -> None:
        original_width = self.paddle.rect.width
        original_center = self.paddle.rect.centerx

        lives = self.apply("shrink")

        self.assertEqual(self.paddle.rect.width, original_width // 2)
        self.assertEqual(self.paddle.rect.centerx, original_center)
        self.assertEqual(lives, self.lives)

    def test_shrink_does_not_make_paddle_too_small(self) -> None:
        self.apply("shrink")
        self.apply("shrink")
        self.assertEqual(self.paddle.rect.width, cfg.PADDLE_MIN_WIDTH)

    def test_speed_up_increases_every_ball_speed(self) -> None:
        before = [(abs(ball.vx), abs(ball.vy)) for ball in self.balls]

        lives = self.apply("speed_up")

        after = [(abs(ball.vx), abs(ball.vy)) for ball in self.balls]
        self.assertTrue(all(new_x > old_x and new_y > old_y for (old_x, old_y), (new_x, new_y) in zip(before, after)))
        self.assertEqual(lives, self.lives)

    def test_speed_down_decreases_every_ball_speed(self) -> None:
        before = [(abs(ball.vx), abs(ball.vy)) for ball in self.balls]

        lives = self.apply("speed_down")

        after = [(abs(ball.vx), abs(ball.vy)) for ball in self.balls]
        self.assertTrue(all(new_x < old_x and new_y < old_y for (old_x, old_y), (new_x, new_y) in zip(before, after)))
        self.assertEqual(lives, self.lives)

    def test_speed_changes_keep_direction_and_respect_limits(self) -> None:
        ball = self.balls[0]
        original_signs = (ball.vx > 0, ball.vy > 0)

        for _ in range(20):
            self.apply("speed_up")
        self.assertLessEqual(abs(ball.vx), cfg.MAX_BALL_SPEED_COMPONENT)
        self.assertLessEqual(abs(ball.vy), cfg.MAX_BALL_SPEED_COMPONENT)

        for _ in range(20):
            self.apply("speed_down")
        self.assertGreaterEqual(abs(ball.vx), cfg.MIN_BALL_SPEED_COMPONENT)
        self.assertGreaterEqual(abs(ball.vy), cfg.MIN_BALL_SPEED_COMPONENT)
        self.assertEqual((ball.vx > 0, ball.vy > 0), original_signs)


if __name__ == "__main__":
    unittest.main()
