import unittest
from datetime import datetime,timezone
from fpl_recent_minutes import provisional_finished_gws, collect

class RecentMinutesTests(unittest.TestCase):
    def setUp(self):
        self.now=datetime(2026,11,30,17,tzinfo=timezone.utc)
        self.fixtures=[
            {"event":12,"team_h":1,"team_a":2,
             "kickoff_time":"2026-11-29T14:00:00Z",
             "team_h_score":1,"team_a_score":1,"finished":False}]
    def test_fully_scored_is_provisional(self):
        self.assertEqual(provisional_finished_gws(self.fixtures,self.now),[12])
        self.assertEqual(provisional_finished_gws(self.fixtures,datetime(2026,11,29,15,tzinfo=timezone.utc)),[])
    def test_unplayed_fixture_blocks_provisional_gw(self):
        other={**self.fixtures[0],"team_h":3,"team_a":4,"team_h_score":None}
        self.assertEqual(provisional_finished_gws(self.fixtures+[other],self.now),[])
    def test_public_live_minutes_included_after_provisional(self):
        boot={"events":[{"id":11,"finished":True},{"id":12,"finished":False},{"id":13,"is_next":True}]}
        observed=[]
        def getter(path):
            observed.append(path)
            return {"elements":[{"id":427,"stats":{"minutes":45 if path.startswith("/event/12/") else 21}}]}
        result=collect(boot,getter,fixtures=self.fixtures,as_of=self.now)
        self.assertEqual(result["completed_gws"],[11,12])
        self.assertEqual(result["provisional_gws"],[12])
        self.assertEqual(result["players"]["427"],[{"gw":11,"minutes":21},{"gw":12,"minutes":45}])
        self.assertEqual(len(observed),2)

if __name__=="__main__":unittest.main()
