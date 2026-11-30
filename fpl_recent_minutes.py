"""Fetch public FPL live minutes for the last five *fully finished* gameweeks.
One API request per GW. Do not treat unplayed current-GW fixtures as DNPs.
"""
import json, urllib.request
from datetime import datetime,timezone
from pathlib import Path
from fpl_forward_risk import DATA

API="https://fantasy.premierleague.com/api"
def fetch(path):
    req=urllib.request.Request(API+path,headers={"User-Agent":"FPL-risk-monitor/1.0","Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=30) as response:
        return json.load(response)

def provisional_finished_gws(fixtures, as_of=None):
    """Completed-looking fixture rounds (scores and kickoff >=3h), NOT officially final."""
    as_of=as_of or datetime.now(timezone.utc)
    grouped={}
    for fixture in fixtures:
        gw=fixture.get("event")
        if not isinstance(gw,int): continue
        grouped.setdefault(gw,[]).append(fixture)
    eligible=[]
    for gw,items in grouped.items():
        if not items: continue
        valid=True
        for fixture in items:
            if fixture.get("team_h_score") is None or fixture.get("team_a_score") is None:
                valid=False
                break
            kickoff=fixture.get("kickoff_time")
            if not kickoff:
                valid=False
                break
            try: kt=datetime.fromisoformat(kickoff.replace("Z","+00:00"))
            except ValueError:
                valid=False
                break
            if (as_of-kt).total_seconds()<10800:
                valid=False
                break
        if valid: eligible.append(gw)
    return sorted(eligible)

def collect(bootstrap, getter=fetch, fixtures=None, as_of=None):
    officially_finished=set(int(e["id"]) for e in bootstrap["events"] if e.get("finished"))
    provisional=set(provisional_finished_gws(fixtures,as_of)) if fixtures is not None else set()
    finished=sorted(officially_finished|provisional)
    target=next((int(e["id"]) for e in bootstrap["events"] if e.get("is_next")),None)
    weeks=[gw for gw in finished if target is None or gw<target][-5:]
    records={}
    for gw in weeks:
        live=getter(f"/event/{gw}/live/")
        for element in live.get("elements",[]):
            pid=str(element["id"])
            records.setdefault(pid,[]).append({"gw":gw,"minutes":int(element.get("stats",{}).get("minutes") or 0)})
    return {"updated_at_utc":datetime.now(timezone.utc).isoformat(),"completed_gws":weeks,
            "provisional_gws":[gw for gw in weeks if gw not in officially_finished],
            "players":records,"source":"official FPL live with fixture-score-based provisional completions",
            "note":"A 60+ minute match is NOT proof of starting; shorter appearance may be a substitute or injury."}

def main():
    boot=json.loads((DATA/"bootstrap.json").read_text(encoding="utf-8"))
    fixtures_path=DATA/"fixtures.json"
    fixtures=json.loads(fixtures_path.read_text(encoding="utf-8")) if fixtures_path.exists() else None
    result=collect(boot, fixtures=fixtures)
    (DATA/"recent_live_minutes.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"finished_gws":result["completed_gws"],"players":len(result["players"])}))
if __name__=="__main__":main()
