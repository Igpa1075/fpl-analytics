# Historical scoring streaks and rotation — GW13 decision memo (30 Nov 2026)

## Audit scope (no post-forecast outcome leakage)
I computed statistics for MID/FWD player-match records from three full completed seasons: 2023/24, 2024/25, 2025/26. Public source: `vaastav/Fantasy-Premier-League`, `data/{season}/gws/merged_gw.csv` for each season. A record is eligible if the player played 60+ minutes in the preceding three consecutive **club league fixtures** and in the next evaluated fixture. For 2026/27 first-ten-week comparison, the existing enriched `data/historical_players_gw1_10.json` is available. All findings below are descriptive; multiple overlapping observations of the same player are not independent. 'After three blank games' means no goals (assists still count toward FPL points).

### Three completed historical FPL seasons
- Total: 5,567 player-game examples, representing 529 distinct player-season pairs with a 60+ minute window.
- Goal next game: 1,027/5,567 = 18.4%. Mean next FPL points 4.05.
- Last one goalless: 756/4,482 = 16.9%; after two goalless: 562/3,639 = 15.4%; after three goalless: 429/3,009 = **14.3%**.
- Goal last game: 271/1,085 = **25.0%**; scored in both last two: 96/295 = **32.5%**.
- Three-match xG <0.35: 276/2,458 = **11.2%**; three-match xG >=1.20: 282/889 = **31.7%**.
- After THREE blanks but three-match xG >=1.20: 15/60 = **25.0%**. Three blanks + xG <0.35: 221/2,039 = **10.8%**.
- Controlling loosely for three-match xG bracket shows goal drought is not itself a sufficient indicator of rebound: for 0.35-0.80 prior xG, after three blanks 19.9% versus non-blank 20.7%; in high-xG bracket effect not stable.
- This does **not** establish a causal 'hot-hand' effect: elite finishers are overrepresented among recent scorers; probabilities are conditioned on playing >=60 next game and are not probabilities of returning FPL points when rotation occurs.

### Pre-deadline probabilities when the NEXT match may involve rotation
The primary table above conditions on the **future** player playing >=60 and thus cannot be used directly as predeadline goal probabilities. With the prior three fixtures >=60 but the next match **any minutes (including 0)**, the comparable archive yields:
- All eligible histories: 1,072 goals in 6,785 next fixtures, **15.8%**; 82.0% played 60+ next match.
- Three previous goalless: 456 goals in 3,807 next fixtures, **12.0%**; 79.0% played 60+ next match.
- Scored in prior two: 97 goals in 330 next fixtures, **29.4%**; 89.4% played 60+ next.
- Three previous goalless with prior three-match xG>=1.20: 17/83 **20.5%**; with xG<0.35: 235/2,578 **9.1%**.
This is a better *descriptive* predeadline denominator but still not causally calibrated for player identity, opposition strength, or team selection. The goalkeeper/defender risk model needs a separate sample.

### Same footballers, historical episodes
- Bryan Mbeumo 2023/24: 9 goals in 25 PL appearances; 2024/25 20 in 38; 2025/26 11 in 33. After 3 goalless full appearances, he scored in next full match 2/5, 3/5, 2/6 respectively (7/16 combined). This is a small, highly selected sample, **not** a predictive 44% individual goal chance today.
- Harvey Barnes 2023/24 5 goals in 21 PL appearances (6 matches with >=60 minutes); 2024/25 9 in 33 (18 with >=60); 2025/26 7 in 37 (18 with >=60). He was often a shorter-minute player then. Through GW12 2026/27, Opta reports **12 starts from 12**, 4 goals, 2 assists (FPL may count assists differently). Historical substitution prior likely no longer describes current role.
- Erling Haaland 2023/24 27 goals, 2024/25 22, 2025/26 27; after 3 goalless prior full starts 5 goals in 5 eligible next starts across 2024/25 and 2025/26. Tiny selected sample; must not turn this into 'guaranteed bounceback'.
- Florian Wirtz 2025/26 5 goals/4 assists across 33 PL appearances; 2026/27 FPL gameweek 1-9 zero league goals but 4 assists, first goal GW10. A goal drought is not necessarily a FPL blank streak.

### 2026/27 current preseason-end observations
- Mbeumo GW1-7: 4 goals, **3.96 xG** in 630 minutes (0.57 xG/90). GW8-12: 0 goals, about **0.83 xG** in 328 minutes (0.23 xG/90); FPL minutes GW11 21 and GW12 45. Declining chance creation AND reduced league minutes; compare to his Brentford historical years only cautiously.
- Barnes GW1-7: **1.24 xG** in 630 minutes (0.18 xG/90); GW8-12: about **2.03 xG** in 436 minutes (0.42 xG/90). However GW12 includes a penalty ≈0.79 xG, inflating the increase; removing it yields ≈0.26 non-penalty xG/90 in this span. Four 2026/27 league goals through GW12; three goals over GW8-12, with GW11-12 goals in consecutive games. 12/12 PL starts and ~89 minutes/game.
- Rudoni last recorded completed GW7-11: 86/90/90/85/90 minutes; historical PL sample only 2026/27, so no past-season EPL streak calibration.
- Wirtz last GW7-11: 90/64/80/90/90 minutes, Liverpool strong team attack.

### League form based on GW8-12 scored fixtures; these are goals, **not** xG
- Bournemouth 11 GF, 2 GA; Liverpool 10 GF, 3 GA; Newcastle 6 GF, 4 GA.
- Manchester United 4 GF, 17 GA (includes two successive 0-4 defeats); Manchester City 5 GF, 9 GA; Chelsea 5 GF, 10 GA.
- Aston Villa 9 GF, 8 GA; Coventry 7 GF, 10 GA.
- Barnes faces Manchester United (H) GW13, Sunderland (H) GW14, Ipswich (A) GW15.
- Mbeumo faces Newcastle (A), Coventry (H), Crystal Palace (A) in GW13-15.

### Historical fixture-gap comparison (3 full FPL seasons)
Condition: an attacker completed 60+ minutes in a prior Premier League match; measure whether 60+ minutes in the next Premier League match.
- Next league match <4 days later (kickoff-to-kickoff): **1,827** observations, **71.0%** next appearances of 60+ minutes, mean next minutes **66.1**.
- Next league match >=6 days later: **8,302** observations, **76.2%** with 60+ minutes, mean next minutes **69.0**.
- Between 4 and 5 days: 993 observations, **74.6%** with 60+ minutes. Between 5 and 6 days: 786, **76.0%**.
- The 5.2-point short-rest gap is *not an identified causal penalty* because of differences in teams, roles, Europe/cups, rest, injury and match selection. Do not multiply forecast xPts by a fabricated effect.

### Upcoming kickoff-to-kickoff gaps (GW12→13 / GW13→14)
- Newcastle 78.2h / 89.8h.
- Man Utd 101.3h / 66.8h, with UEFA midweek commitments elsewhere.
- Liverpool 79.5h / 65.0h.
- Chelsea 119.5h / 65.0h.
- Bournemouth 78.2h / 66.8h.
- Brighton 78.2h / 69.3h.
- Arsenal 75.8h / 92.3h (specific full-back rotation risk).
- City 75.0h / 72.5h.
- Coventry 77.0h / 91.0h.
These are kickoff-to-kickoff, not true medical recovery hours (subtract roughly match duration). UEFA/cup and travel are additional unmodelled variables.

## GW13 transfer interpretation
- **Barnes** is an attractive *short-horizon* differential versus Mbeumo not simply due to two-goal streak: regular 12/12 starts, increasing chance quality (partly due a penalty), Newcastle's favourable fixtures, vs struggling MU (4 scored/17 conceded last 5 league matches), and more breathing room than MU/LIV before GW14. GW11 ASG ownership 2/12 is stale; user warned competitors may now own names. Recheck published GW12 picks.
- **Mbeumo** has historical rebounds at high rates when playing regularly, but the current diminished 21/45 minutes and low xG per90 change the forecast. Do not label a goal as 'due'; don't mistake last 5 match goal absence for only finishing variance.
- **Wirtz** plays in a strong attack (10 scored last 5 league matches) but Liverpool has only 65h kickoff-to-kickoff before GW14. Rotation warning; do not say he definitely sits.
- **Rudoni** offers reliable league minutes and fixtures but recent Coventry conceded 10 in five and lost 0-3 in GW12; compare as lower-price alternative, not automatically superior.
- **Tavernier** is in form for Bournemouth but is on four yellow cards; a fifth in first 19 triggers a one-match suspension. He is also subject to short turnaround before GW14.
- **Arsenal's Konsa and Calafiori** explicitly rotation flagged by official FPL Scout; avoid blindly relying on both. Van Hecke purchase discussed, not confirmed.
- If Mbeumo replacement costs -4 or more, modest three-match projected differences shown in `research/asg_gw13_differential_decision.md` do not justify a hit on rarity alone.
- Never set captaincy based solely on streak or ASG uniqueness; captaincy xPts and risk must be separately compared.

Sources:
- Individual current season FPL data: repository `data/historical_players_gw1_10.json`, `data/bootstrap.json`, `data/recent_live_minutes.json`, `data/fixtures.json`.
- Prior-season match archives: https://github.com/vaastav/Fantasy-Premier-League
- Official 29 November rotation advice: https://www.premierleague.com/en/news/4770845
- Opta Harvey Barnes starts: https://theanalyst.com/players/4183/harvey-barnes
- StatMuse Bryan Mbeumo 2026 log: https://www.statmuse.com/fc/player/bryan-mbeumo-808/game-log

## Engineering follow-up
`fpl_recent_minutes.py` now accepts a scored, elapsed but not officially marked finished GW as provisional; `fpl_forward_risk.py` v0.5 flags fixture congestion without fabricating a negative xPts multiplier. Unit tests and daily job updated. New code is committed but successful pipeline execution is not yet verified.
