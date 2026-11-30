import unittest
from datetime import datetime,timezone
from fpl_streak_rotation_audit import histories,schedule_gaps,team_scoring,recent_match_minutes

class StreakRotationAuditTest(unittest.TestCase):
    def test_only_previous_season_gws_enter_current_streak(self):
        h={"players":{"2":[
          {"gw":10,"minutes":90,"goals_scored":0,"expected_goals":"0.4","expected_assists":"0.1"},
          {"gw":11,"minutes":75,"goals_scored":0,"expected_goals":"0.5","expected_assists":"0.1"},
          {"gw":12,"minutes":80,"goals_scored":0,"expected_goals":"0.6","expected_assists":"0.2"},
          {"gw":13,"minutes":90,"goals_scored":4,"expected_goals":"4.5","expected_assists":"0.3"}]}}
        before=histories(h,2,13)
        self.assertEqual(before["last_archived_gw"],12)
        self.assertEqual(before["last_three_xg"],1.5)
        self.assertTrue(before["three_goal_blanks"])
        self.assertTrue(before["long_blanks_with_good_xg"])
        self.assertFalse(before["last_archive_stale"])
    def test_schedule_last_kickoff_and_next(self):
        f=[{"event":12,"team_h":1,"team_a":2,"kickoff_time":"2026-11-29T14:00:00Z"},
           {"event":13,"team_h":1,"team_a":3,"kickoff_time":"2026-12-02T20:00:00Z"},
           {"event":14,"team_h":1,"team_a":4,"kickoff_time":"2026-12-05T15:00:00Z"}]
        r=schedule_gaps(f,13)[1]
        self.assertEqual(r["rest_before_hours"],78.0)
        self.assertTrue(r["short_rest_before"])
        self.assertTrue(r["short_rest_after"])
    def test_future_match_score_never_enters_form(self):
        f=[{"event":12,"team_h":1,"team_a":2,"kickoff_time":"2026-11-29T14:00:00Z",
             "team_h_score":2,"team_a_score":0,"finished":False},
           {"event":13,"team_h":1,"team_a":2,"kickoff_time":"2026-12-02T20:00:00Z",
             "team_h_score":10,"team_a_score":0,"finished":True}]
        ans=team_scoring(f,13,datetime(2026,11,30,tzinfo=timezone.utc))
        self.assertEqual(ans[1]["gf_last_five"],2)
        self.assertEqual(ans[2]["ga_last_five"],2)
    def test_current_minutes_stale_flag_is_explicit(self):
        r=recent_match_minutes({"completed_gws":[9,10],
                                "players":{"2":[{"gw":9,"minutes":90},{"gw":10,"minutes":25}]}},2,13)
        self.assertTrue(r["minutes_archive_stale"])
        self.assertEqual(r["cameos_under_60_last_five"],1)

if __name__=="__main__": unittest.main()
