import unittest
from datetime import datetime, timezone
from fpl_forward_risk import past_fixtures
from fpl_deadline_decision import evaluate_xi, transfer_studies

class DeadlineDecisionTests(unittest.TestCase):
    def test_unfinished_old_scored_match_is_provisional(self):
        f=[{"event":12,"finished":False,"kickoff_time":"2026-11-29T14:00:00Z",
            "team_h_score":1,"team_a_score":0}]
        past, provisional=past_fixtures(f,13,datetime(2026,11,30,tzinfo=timezone.utc))
        self.assertEqual(len(past),1)
        self.assertEqual(len(provisional),1)
        empty,_=past_fixtures(f,12,datetime(2026,11,30,tzinfo=timezone.utc))
        self.assertFalse(empty)
        early,_=past_fixtures(f,13,datetime(2026,11,29,15,tzinfo=timezone.utc))
        self.assertFalse(early)
    def test_completed_match_remains_counted_without_kickoff(self):
        f=[{"event":1,"finished":True,"team_h_score":0,"team_a_score":1}]
        past, provisional=past_fixtures(f,2)
        self.assertEqual(len(past),1)
        self.assertEqual(len(provisional),0)
    def test_formation_and_cameo_score(self):
        squad=[]
        i=0
        for pos,count in [(1,2),(2,5),(3,5),(4,3)]:
            for ix in range(count):
                i+=1
                squad.append({"id":i,"name":str(i),"position":pos,"club":str(i),
                              "expected_points_proxy":10-ix,
                              "conservative_score":10-ix, "status":"a"})
        options=evaluate_xi(squad)
        self.assertTrue(all(sum(map(int,r["formation"].split("-")))==10 for r in options))
        self.assertEqual(len(options),8)
        self.assertTrue(all(len(x["starting_xi"])==11 for x in options))
    def test_no_fourth_player_from_same_club(self):
        squad=[]
        i=0
        for pos,count in [(1,2),(2,5),(3,5),(4,3)]:
            for ix in range(count):
                i+=1
                squad.append({"id":i,"name":str(i),"position":pos,
                    "club":"AAA" if i in (1,3,9) else str(i),
                    "expected_points_proxy":float(4+ix),
                    "conservative_score":float(4+ix),"status":"a"})
        candidate={"id":30,"name":"Candidate","position":3,
                   "club":"AAA","expected_points_proxy":11.0,
                   "conservative_score":10.0,"status":"a"}
        studies=transfer_studies(squad+[candidate],[p["id"] for p in squad],[30])
        self.assertFalse(any(x["in"]=="Candidate" and x["out"] not in ("1","3","9") for x in studies))

if __name__=="__main__": unittest.main()
