"""Streak and rest-time evidence for GW decision, with strict chronology.

Observational diagnostics only. Do not convert observed 'goal drought' into
a 'due to score' boost, or invent individual rotation penalties.
"""
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

DATA=Path(__file__).resolve().parent/"data"
WATCH_IDS=(427,453,183,366,68,411,166,154,156,115,112)

def dt(ts):
    if not ts: return None
    try: return datetime.fromisoformat(ts.replace("Z","+00:00"))
    except (TypeError,ValueError):return None

def schedule_gaps(fixtures,target):
    schedule=defaultdict(list)
    for f in fixtures:
        when=dt(f.get("kickoff_time"))
        gw=f.get("event")
        if when is None or not isinstance(gw,int): continue
        for tid in (f.get("team_h"),f.get("team_a")):
            if tid is not None:schedule[int(tid)].append((gw,when))
    gaps={}
    for team,rows in schedule.items():
        here=sorted(t for g,t in rows if g==target)
        before=sorted((t for g,t in rows if g<target),reverse=True)
        after=sorted(t for g,t in rows if g>target)
        if not here:continue
        gap_before=(here[0]-before[0]).total_seconds()/3600 if before else None
        gap_after=(after[0]-here[0]).total_seconds()/3600 if after else None
        gaps[team]={"rest_before_hours":round(gap_before,1) if gap_before is not None else None,
                    "rest_after_hours":round(gap_after,1) if gap_after is not None else None,
                    "short_rest_before":bool(gap_before is not None and gap_before<96),
                    "short_rest_after":bool(gap_after is not None and gap_after<96)}
    return gaps

def histories(history,player_id,target):
    rows=[r for r in history.get("players",{}).get(str(player_id),[])
          if isinstance(r.get("gw"),int) and r["gw"]<target]
    rows.sort(key=lambda r:(int(r["gw"]),r.get("kickoff_time") or ""))
    # Multiple fixtures in same GW are separate match appearances.
    played=[r for r in rows if r.get("minutes",0)>0]
    recent=played[-3:]
    prior3=recent if len(recent)==3 else []
    return {"last_archived_gw":max((r["gw"] for r in rows),default=None),
            "last_played_gws":[r["gw"] for r in recent],
            "last_three_appearance_minutes":[int(r.get("minutes") or 0) for r in recent],
            "last_three_goals":[int(r.get("goals_scored") or 0) for r in recent],
            "last_three_xg":round(sum(float(r.get("expected_goals") or 0) for r in recent),2) if prior3 else None,
            "last_three_xa":round(sum(float(r.get("expected_assists") or 0) for r in recent),2) if prior3 else None,
            "three_goal_blanks":bool(prior3 and all(not r.get("goals_scored") for r in prior3)),
            "long_blanks_with_good_xg":bool(prior3 and all(not r.get("goals_scored") for r in prior3)
                                           and sum(float(r.get("expected_goals") or 0) for r in prior3)>=1.2),
            "last_archive_stale":bool(not rows or max(r["gw"] for r in rows)<target-1)}

def recent_match_minutes(recent, player_id, target):
    gws=[int(g) for g in recent.get("completed_gws",[]) if int(g)<target]
    rows=[r for r in recent.get("players",{}).get(str(player_id),[]) if r.get("gw") in gws]
    rows.sort(key=lambda r:r["gw"])
    return {"latest_minutes_gw":max((r["gw"] for r in rows),default=None),
            "minutes_last_five":[int(r.get("minutes",0)) for r in rows[-5:]],
            "zero_minute_matches_last_five":sum(r.get("minutes",0)==0 for r in rows[-5:]),
            "cameos_under_60_last_five":sum(0<r.get("minutes",0)<60 for r in rows[-5:]),
            "minutes_archive_stale":bool(not rows or max(r["gw"] for r in rows)<target-1)}

def team_scoring(fixtures,target,as_of=None):
    """Include only completed or safely lagged scored games before target."""
    as_of=as_of or datetime.now(timezone.utc)
    group=defaultdict(list)
    for f in fixtures:
        g=f.get("event")
        when=dt(f.get("kickoff_time"))
        if not isinstance(g,int) or g>=target or when is None:continue
        if f.get("team_h_score") is None or f.get("team_a_score") is None:continue
        if not f.get("finished") and (as_of-when).total_seconds()<3*3600:continue
        h,a=int(f["team_h"]),int(f["team_a"])
        hs,as_=int(f["team_h_score"]),int(f["team_a_score"])
        group[h].append((when,hs,as_))
        group[a].append((when,as_,hs))
    out={}
    for tid,rows in group.items():
        recent=sorted(rows,key=lambda r:r[0])[-5:]
        out[tid]={"games":len(recent),"gf_last_five":sum(r[1] for r in recent),
                  "ga_last_five":sum(r[2] for r in recent)}
    return out

def build(boot,fixtures,archive,recent,forecast,as_of=None):
    target=int(forecast["gw"])
    teams={int(x["id"]):x["short_name"] for x in boot["teams"]}
    player_map={int(x["id"]):x for x in boot["elements"]}
    expected={int(x["id"]):x for x in forecast.get("ranking",[])}
    suite=set(WATCH_IDS)
    suite.update(int(p["id"]) for p in forecast.get("published_prior_gw_squad_candidates") or [])
    rest=schedule_gaps(fixtures,target)
    forms=team_scoring(fixtures,target,as_of)
    output=[]
    for pid in sorted(suite):
        p=player_map.get(pid)
        if not p:continue
        team=int(p["team"])
        x=expected.get(pid,{})
        output.append({"id":pid,"name":p["web_name"],"club":teams.get(team),
                      "position":int(p["element_type"]),
                      "opponents":x.get("opponents",[]),
                      "model_points_proxy":x.get("expected_points_proxy"),
                      "rest":rest.get(team,{}),"team_goals":forms.get(team,{}),
                      "archived_streak":histories(archive,pid,target),
                      "recent_minutes":recent_match_minutes(recent,pid,target),
                      "fpl_status":p.get("status"),"news":p.get("news") or ""})
    return {"gw":target,"status":"descriptive_diagnostic_not_calibrated",
            "sources":{"historical_file":"data/historical_players_gw1_10.json",
                       "recent_minutes_file":"data/recent_live_minutes.json",
                       "fixtures_file":"data/fixtures.json"},
            "players":output,
            "warnings":["Streak archive may lag the current GW; see last_archive_stale and last_archived_gw.",
                        "Goal drought does not imply a goal is due. xG only contextualizes sample.",
                        "Rest covers PL match-to-match kickoffs only, not Europe/cups/international duty.",
                        "No rotation effect is automatically subtracted from the xPts model.",
                        "Do not assume starts from 60+ minutes. Predicted lineups need current independent verification."]}

def main():
    f=lambda p:json.loads((DATA/p).read_text(encoding="utf-8"))
    result=build(f("bootstrap.json"),f("fixtures.json"),
                 f("historical_players_gw1_10.json"),f("recent_live_minutes.json"),
                 f("forward_risk_forecast.json"))
    out=DATA/"streak_rotation_diagnostic.json"
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"gw":result["gw"],"players":len(result["players"]),
                      "short_rest":[{"name":x["name"],"rest":x["rest"].get("rest_before_hours")}
                           for x in result["players"] if x["rest"].get("short_rest_before")]},ensure_ascii=False))

if __name__=="__main__": main()
