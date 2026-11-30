# Chubais / ASG: GW13 differential decision (30 Nov 2026)

## Objective
Move above nearest ASG competitor while maintaining good expected points; do not blindly copy popular managers. GW12 live mini-league snapshot: Chubais 590, NotLastTeam 627 (37 behind). May still be provisional.

## Data limitations
- League owners in `data/league_rivals.json` were still from GW11 at research time (30 Nov): Barnes 2/12, Rudoni 1/12, Manzambi 2/12, Wirtz 0/12, Van Hecke 8/12. Owner counts can have changed; user reports that some supposedly rare names are now owned in the league.
- Nearest rival and leader **did not** hold Barnes or Rudoni in GW11. No inference that they still lack them today.
- Van Hecke purchase was *planned* by user, not verified executed.
- True GW13 free transfers and sell prices are private and not available via the public picks API.
- Three independent projection systems disagree; not a calibrated win-probability model.

## Primary watchlist
| Target | Position | Price 30 Nov | Opponents GW13-15 | Metis xPts GW13/14/15 | Metis 3GW sum | GW13 Metis start % | 5GW GameweekBrain xPts | GW11 ASG owners |
|---|---|---:|---|---|---:|---:|---:|---:|
| Harvey Barnes (NEW) | MID | 6.0 | MUN(H), SUN(H), IPS(A) | 4.9/5.3/4.4 | 14.6 | 93% | 20.3 | 2/12 |
| Jack Rudoni (COV) | MID | 5.0 | IPS(H), MUN(A), AVL(H) | 5.5/4.4/5.0 | 14.9 | 93% | 18.1 | 1/12 |
| Bryan Mbeumo (MUN) | MID | 7.7 | NEW(A), COV(H), CRY(A) | 3.9/5.8/4.3 | 14.0 | 70% | 21.4 | 2/12 |

Metis price and projections refreshed 30 Nov 2026: https://metisfootball.com/fantasy/player/453 https://metisfootball.com/fantasy/player/183 https://metisfootball.com/fantasy/player/427
Five GW forecasts: https://gameweekbrain.com/fpl-players/harvey-barnes-453 https://gameweekbrain.com/fpl-players/jack-rudoni-183 https://gameweekbrain.com/fpl-players/bryan-mbeumo-427
Official FPL scouting: https://www.premierleague.com/en/news/4777295

## News and scenario logic
Barnes produced 16 FPL points across GW11-12 with two consecutive goals and scored Newcastle's GW12 penalty; continued penalty duty is not confirmed. Newcastle GW13-15 offers MUN, SUN, IPS. Official FPL Scout highlights 6% ownership and these fixtures.
Rudoni is first-choice on several set pieces and has two goals/two assists across his last four home games, Ipswich has not kept a 2026/27 clean sheet.
Mbeumo GW11 was 21 minutes (confirmed public minutes archive), GW12 started on bench; 70% GW13 start probability per Metis versus 93% for Barnes and Rudoni. Another provider estimates higher start chance: this is a disagreement, not a fact.
Expected points vs opponent ownership should be separated: a low-ownership pick increases the potential for rank divergence, but does not increase projected points.

## Decision checkpoint before 1 December 2026, 18:30 GMT
1. Confirm whether the user's Van Hecke transfer is already done, current FT remaining, and exact Mbeumo selling price (not public).
2. Refresh ASG rival picks for GW12; do not assert GW11 ownership as current.
3. If another FREE transfer remains, Barnes is the preferred short-term Mbeumo replacement after verifying expected starts. Rudoni is a cheaper alternative if actual current rivals own Barnes.
4. If Mbeumo -> Barnes requires a -4, do not make the move solely for differential value: Metis estimates only +0.6 xPts over three GWs and GameweekBrain actually prefers Mbeumo over five. Revisit only with a verified minutes/fitness blocker or multi-GW advantage.
5. Do not automatically captain a low-owned player; compare captain outcomes and opponent captain likelihood separately. No chip recommendation solely for chasing.

*Research memo only: user actions in the actual FPL account were not performed.*
