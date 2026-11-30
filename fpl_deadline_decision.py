"""GW decision comparison: legal lineups, bench, risk and transfer research.

Evaluates structural estimates only. It does NOT have the private FPL selling
prices or verified free-transfer balance, so no trade is marked executable.
"""
import itertools
import json
from collections import Counter
from pathlib import Path
from fpl_forward_risk import DATA

FORMATIONS={(d,m,f) for d in range(3,6) for m in range(2,6)
            for f in range(1,4) if d+m+f==10}
POS=(1,2,3,4)

def evaluate_xi(rows, metric="expected_points_proxy"):
    if len(rows)!=15 or len({int(x["id"]) for x in rows})!=15:
        raise ValueError("Exactly 15 unique squad players required")
    grouped={i:[p for p in rows if int(p["position"])==i] for i in POS}
    if [len(grouped[i]) for i in POS]!=[2,5,5,3]:
        raise ValueError("Squad must contain 2 GK, 5 DEF, 5 MID, 3 FWD")
    options=[]
    for d,m,f in FORMATIONS:
        chosen=[max(grouped[1],key=lambda x:x[metric])]
        chosen+=sorted(grouped[2],key=lambda x:-x[metric])[:d]
        chosen+=sorted(grouped[3],key=lambda x:-x[metric])[:m]
        chosen+=sorted(grouped[4],key=lambda x:-x[metric])[:f]
        ids={int(x["id"]) for x in chosen}
        sub=[x for x in rows if int(x["id"]) not in ids]
        sub_gk=next(x for x in sub if x["position"]==1)
        sub_field=sorted((x for x in sub if x["position"]!=1),key=lambda x:-x[metric])
        defense=Counter(x["club"] for x in chosen if x["position"] in (1,2))
        options.append({"formation":f"{d}-{m}-{f}",
                        "score":round(sum(x[metric] for x in chosen),2),
                        "starting_xi":[x["name"] for x in chosen],
                        "bench_gk":sub_gk["name"],
                        "bench_order":[x["name"] for x in sub_field],
                        "injury_flags":[x["name"] for x in chosen if x.get("status") not in ("a",None)],
                        "same_club_defense":{k:v for k,v in defense.items() if v>=2}})
    options.sort(key=lambda x:(-x["score"],x["formation"]))
    return options

def transfer_studies(ranking,ids, watchlist=None):
    """Compare hypothetical trades, enforcing position and 3-player club cap.

    Prices are not considered; actual selling prices are not in public FPL data.
    """
    players={int(p["id"]):p for p in ranking}
    available=[players[i] for i in ids]
    watchlist=watchlist or [112,366,183,579,358,379,79]
    baseline=evaluate_xi(available)[0]["score"]
    outcomes=[]
    for source in available:
        for replacement_id in watchlist:
            if replacement_id not in players or replacement_id in ids:continue
            target=players[replacement_id]
            if target["position"]!=source["position"] or target.get("status") not in ("a",None):continue
            new=[p for p in available if p["id"]!=source["id"]]+[target]
            counts=Counter(p["club"] for p in new)
            if max(counts.values())>3:continue
            xi=evaluate_xi(new)[0]
            outcomes.append({"out":source["name"],"in":target["name"],
                             "new_formation":xi["formation"],
                             "next_gw_xi_gain":round(xi["score"]-baseline,2),
                             "candidate_buy_price_check_required":True,
                             "sale_price_unknown":True})
    outcomes.sort(key=lambda x:-x["next_gw_xi_gain"])
    return outcomes

def build(forecast,picks):
    ids=[int(p["element"]) for p in picks["picks"]]
    lookup={int(p["id"]):p for p in forecast["ranking"]}
    if not all(pid in lookup for pid in ids):
        return {"status":"missing_squad_projections"}
    squad=[lookup[i] for i in ids]
    mean=evaluate_xi(squad)
    conservative=evaluate_xi(squad,"conservative_score")
    captain_candidates=sorted((p for p in squad if p["position"]!=1),
                              key=lambda x:-x["expected_points_proxy"])[:5]
    return {
        "status":"advisory_only_not_price_verified",
        "target_gw":forecast["gw"],
        "source_squad_gw":picks["entry_history"]["event"],
        "model_version":forecast["model_version"],
        "provisional_result_gameweeks":forecast.get("provisional_result_gameweeks",[]),
        "best_expected_lineups":mean,
        "best_conservative_lineups":conservative,
        "captain_candidates":[{"name":x["name"],
             "model_xpts":x["expected_points_proxy"],
             "conservative":x["conservative_score"]} for x in captain_candidates],
        "hypothetical_transfers":transfer_studies(forecast["ranking"],ids)[:15],
        "warnings":[
          "Lineup best XI ignores automatic subs and lineup news not yet ingested.",
          "Captain must be cross-checked with independent forecasts and latest team news.",
          "Estimated xPts remain uncalibrated and are not a guarantee.",
          "No confirmed live selling prices or current number of free transfers.",
          "Hypothetical transfer ranking is next-GW only and not yet multi-GW optimized.",
          "Never execute transfers from this report alone."]}

def main():
    forecast=json.loads((DATA/"forward_risk_forecast.json").read_text(encoding="utf-8"))
    picks=json.loads((DATA/"picks.json").read_text(encoding="utf-8"))
    report=build(forecast,picks)
    path=DATA/"deadline_decision.json"
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"target_gw":report.get("target_gw"),
                      "best_expected":report.get("best_expected_lineups",[None])[0],
                      "best_conservative":report.get("best_conservative_lineups",[None])[0],
                      "top_transfers":report.get("hypothetical_transfers",[])[:5]},ensure_ascii=False))
if __name__=="__main__":main()
