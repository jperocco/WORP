import unittest
from worp_seasons import season_plan


def state(season, kind, week=0, create=None, scores=True):
    return {"season": str(season), "season_type": kind, "week": week,
            "league_create_season": str(create or season), "season_has_scores": scores}


class SeasonPlanTests(unittest.TestCase):
    def test_in_progress_season_is_offered_but_not_default(self):
        p = season_plan(state(2026, "regular", 17, 2027))
        self.assertEqual(list(p["windows"])[0], "2024–2026")
        self.assertEqual((p["newest"], p["newest_weeks"]), (2026, 16))
        self.assertEqual(p["default_window"], "2023–2025")
        self.assertEqual(p["lineup_seasons"], (2023, 2024, 2025))
        self.assertEqual(p["league_seasons"], [2027, 2026, 2025, 2024, 2023])

    def test_last_week_still_open_is_not_complete(self):
        p = season_plan(state(2026, "regular", 18))
        self.assertEqual(p["newest_weeks"], 17)
        self.assertEqual(p["lineup_seasons"], (2023, 2024, 2025))

    def test_closed_season_becomes_default_everywhere(self):
        for s in (state(2026, "post", 1), state(2026, "off"),
                  state(2027, "off", scores=False), state(2027, "pre", 1), state(2027, "regular", 1)):
            p = season_plan(s)
            self.assertEqual(p["default_window"], "2024–2026", s)
            self.assertEqual(p["lineup_seasons"], (2024, 2025, 2026), s)
            self.assertEqual((p["newest"], p["newest_weeks"]), (2026, 18), s)

    def test_next_year_needs_no_code_change(self):
        p = season_plan(state(2027, "post", 1, 2028))
        self.assertEqual(p["lineup_seasons"], (2025, 2026, 2027))
        self.assertEqual(p["league_seasons"][0], 2028)

    def test_unreachable_state_falls_back_to_complete_seasons(self):
        p = season_plan(None)
        self.assertEqual(p["default_window"], "2023–2025")
        self.assertIn(2027, p["league_seasons"])
        self.assertIn(p["default_window"], p["windows"])


if __name__ == "__main__":
    unittest.main()
