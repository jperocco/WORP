"""Which NFL seasons the app uses. Rule: always the newest ones Sleeper has.

Everything derives from Sleeper's /state/nfl, so no year needs editing by hand.
"""
FIRST_SEASON = 2021  # oldest season offered in a historical window
FIRST_LEAGUE_SEASON = 2023
FULL_SEASON_WEEKS = 18
# Used only when /state/nfl is unreachable: last season known to be complete.
FALLBACK_COMPLETE_SEASON = 2025


def weeks_completed(state):
    """Regular-season weeks fully played in state's season (0 if not started)."""
    kind = state.get("season_type")
    if kind == "regular":
        return max(0, min(FULL_SEASON_WEEKS, int(state["week"]) - 1))
    if kind == "post" or (kind == "off" and state.get("season_has_scores")):
        return FULL_SEASON_WEEKS
    return 0


def season_plan(state):
    """Describe the seasons to offer and the defaults to use."""
    if state:
        current = int(state["season"])
        weeks = weeks_completed(state)
        create = max(current, int(state.get("league_create_season") or current))
    else:
        current, weeks = FALLBACK_COMPLETE_SEASON, FULL_SEASON_WEEKS
        create = current + 2
    complete = current if weeks >= FULL_SEASON_WEEKS else current - 1
    newest = current if weeks > 0 else current - 1
    windows = {
        f"{end - 2}–{end}": (end - 2, end - 1, end)
        for end in range(newest, FIRST_SEASON + 1, -1)
    }
    return {
        "newest": newest,
        "newest_weeks": weeks if newest == current else FULL_SEASON_WEEKS,
        "windows": windows,
        "default_window": f"{complete - 2}–{complete}",
        "lineup_seasons": (complete - 2, complete - 1, complete),
        "league_seasons": list(range(create, FIRST_LEAGUE_SEASON - 1, -1)),
        "default_league_season": current if state else current + 1,
    }
