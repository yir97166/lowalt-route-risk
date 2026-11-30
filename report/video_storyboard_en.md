# Three-minute video storyboard (English)

Target: 3:00, ~400 words of narration. One static slide per scene; no animation needed.
Voice: calm, conversational; explain to a non-specialist.

## Scene 1 — The question (0:00–0:30)

**Visual:** A map of Shenzhen with two routes of equal length, one over a dense district, one over water.
**Narration (~75 words):**
"Cargo drones are usually planned by shortest distance. But two routes of the same length can fly over very different numbers of people. In a dense city, that difference matters. That is the gap this project addresses. So the question I asked is narrow: under fixed no-fly constraints, how much extra distance buys how much less population exposure? And is that reduction one effect, or several?"

## Scene 2 — The setup (0:30–1:05)

**Visual:** The 200 m grid, the official airport corridor, the two illustrative polygons, the core OD.
**Narration (~85 words):**
"I built a 2D grid over central-western Shenzhen: 128 by 98 cells, 200 metres each. Population comes from WorldPop 2020, aggregated to the grid and normalised to a relative exposure index between zero and one. The official Bao'an clearance corridor is treated as a hard constraint: any cell that touches it is blocked. Two hand-drawn polygons add illustrative no-fly areas. The core route is Luohu to Futian, about seven kilometres."

## Scene 3 — Three solutions (1:05–1:50)

**Visual:** Figure 2 (three routes) then Figure 3 (length–exposure plane).
**Narration (~120 words):**
"I swept a weight λ from zero to two. Three solutions appeared. The shortest route is 7.014 km. Around λ equals 0.5, the route changes but the length stays exactly the same; exposure drops 17.4 percent. That is equal-length re-selection: a different path with the same distance. From λ equals 0.825, the route really detours: 7.511 km, seven percent longer, and exposure falls another 19 percent. Total reduction is 33 percent, but the two stages are different mechanisms and should not be added as if they were one physical trade-off."

## Scene 4 — Checks (1:50–2:30)

**Visual:** Small table: resolution, shelter, p95, independent objective, iGRC, Guangzhou.
**Narration (~95 words):**
"I checked whether the result survives obvious changes. It does across grid resolution, origin shift and shelter assumptions. It also survives two independent checks: minimising absolute population exposure, without any normalisation, gives the same direction; and an iGRC band based on SORA Table 2 puts every candidate route in the same class, so iGRC can screen but cannot rank routes. A second city, Guangzhou, reproduces the two-stage pattern, but the switching λ moves from 0.825 to 1.10. The threshold is local, not universal. The code, logs and tables are public, so every number here can be checked."

## Scene 5 — Boundaries and close (2:30–3:00)

**Visual:** Three lines: "relative index, not risk"; "one core OD"; "method demo, not airworthiness".
**Narration (~70 words):**
"Three boundaries. Exposure is a relative index, not a probability of harm. The argument rests on one core origin–destination pair, not a city-wide ranking. And this is a method demonstration, not an airworthiness assessment. What it offers is a reproducible way to separate two mechanisms that are usually reported as one number, and a clear statement of where that number stops being useful. Thank you."

Narration length: ~405 words (within the 380–420 target).
