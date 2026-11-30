"""ASG-specific differential candidates with strict public-squad freshness checks.

Provides ownership and xPts SEPARATELY: ownership is not a multiplier on
expected points. Overlap matters for risk/leverage, not expected returns.
"""
from collections import Counter
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
ME = 5150250

def report(forecast, league, picks, bootstrap):
    sample_gw = int(league["gw"])
    squad_gw = int(picks["entry_history"]["event"])
    population = [x for x in league["rivals"] if x["entry"] != ME and len(x.get("all_ids",[])) == 15]
    counts = Counter(i for p in population for i in set(p["all_ids"]))
    xi_counts = Counter(i for p in population for i in set(p.get("starting_ids",[])))
    mine = set(i["element"] for i in picks["picks"])
    price_by_id = {p["id"]:p["now_cost"]/10 for p in bootstrap["elements"]}
    n = len(population)
    if n == 0: return {"status":"no_rival_picks","sample_gw":sample_gw}
    nearest = next((p for p in league["rivals"] if p.get("rank")==12),None)
    first = next((p for p in league["rivals"] if p.get("rank")==1),None)
    mbeumo = next((x for x in forecast["ranking"] if x["name"]=="Mbeumo"),None)
    candidates=[]
    for p in forecast["ranking"]:
        if p["position"]!=3 or p["id"] in mine or p.get("status")!="a":continue
        if p.get("expected_minutes",0)<60:continue
        entry={"id":p["id"],"name":p["name"],"club":p["club"],
             "next_opponent":p["opponents"],"model_proxy_xpts":p["expected_points_proxy"],
             "conservative_score":p["conservative_score"],
             "expected_minutes":p["expected_minutes"],
             "last_published_rival_ownership":counts[p["id"]],
             "last_published_rival_starters":xi_counts[p["id"]],
             "rival_sample_size":n,
             "owned_by_nearest_rival":bool(nearest and p["id"] in nearest["all_ids"]),
             "owned_by_leader":bool(first and p["id"] in first["all_ids"]),
             "current_market_price":price_by_id.get(p["id"]),
             "vs_mbeumo_next_gw_proxy":round(p["expected_points_proxy"]-mbeumo["expected_points_proxy"],2) if mbeumo else None}
        candidates.append(entry)
    candidates.sort(key=lambda p:(-p["model_proxy_xpts"],p["last_published_rival_ownership"]))
    return {
       "status":"current" if sample_gw==squad_gw and n>=10 else "stale_or_incomplete",
       "gw":forecast["gw"], "rival_sample_gw":sample_gw,
       "my_latest_public_picks_gw":squad_gw,
       "rival_sample_size":n,
       "captain_counts_last_published":dict(Counter(p.get("captain_id") for p in population)),
       "note":"League ownership is from the last publicly published picks, NOT private pre-deadline transfers. No ownership adjustment is made to expected points.",
       "candidates":candidates[:30],
       "warnings":["Current selling prices and number of FT are not available.","Optimizing probability of beating a rival requires full distributional modelling, not simple ownership multipliers.","Experimental xPts have not been prospectively validated."]}

def main():
    f=json.loads((DATA/"forward_risk_forecast.json").read_text(encoding="utf-8"))
    l=json.loads((DATA/"league_rivals.json").read_text(encoding="utf-8"))
    p=json.loads((DATA/"picks.json").read_text(encoding="utf-8"))
    b=json.loads((DATA/"bootstrap.json").read_text(encoding="utf-8"))
    r=report(f,l,p,b)
    (DATA/"rival_differential_decision.json").write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":r["status"],"sample_gw":r["rival_sample_gw"],
                      "target_gw":r["gw"],"top":r["candidates"][:10]},ensure_ascii=False))

if __name__ == "__main__":main()
