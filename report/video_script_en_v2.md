# Distance for Exposure — 3:00 two-column script (v2)

Format: two-column (visual | narration). Target 395 words at 135 WPM, ending at 2:58 with a short pause.
Rules applied: short sentences, active voice, no em dashes.

| Time | Visual | Narration |
|---|---|---|
| 0:00–0:12 | [SCREEN: Shenzhen map. Two lines of identical length appear, one over dense blocks, one over water. A counter reads "same 7.0 km".] | Two routes can be the same length and still pass over very different numbers of people. In a dense city, that difference is the whole problem. |
| 0:12–0:42 | [SCREEN: 200 m grid fades in over the map. The exposure formula appears: C = sum of length times mean exposure.] | I planned a two-dimensional grid over central-western Shenzhen. One hundred and twenty-eight by ninety-eight cells, two hundred metres each. Population comes from WorldPop 2020. I turn it into a relative exposure index between zero and one. The question is narrow. Under fixed no-fly constraints, how much extra distance buys how much less exposure? And is that one effect, or several? The unit is proxy metres, not casualties. |
| 0:42–1:18 | [SCREEN: Figure 1. Highlight the orange corridor, then the two grey polygons, then the core OD line from Luohu to Futian.] | I built the prototype in Python. The grid holds twelve thousand five hundred and forty-four cells. The official Bao'an clearance corridor is a hard constraint. Any cell that touches it is blocked. Two hand-drawn polygons add illustrative no-fly areas. The core route runs from Luohu to Futian. It is seven point zero one four kilometres. The area is about twenty-five by nineteen kilometres. No vertical dimension, no dynamic airspace. The pipeline runs end to end in about two minutes. |
| 1:18–2:05 | [SCREEN: Figure 2, three routes. Then cut to Figure 3, the length–exposure plane. A lambda counter moves from 0 to 2.] | I swept a weight, lambda, from zero to two. Three solutions appeared. The shortest route is seven point zero one four kilometres. Around lambda equals zero point five, the route changes, but the length stays the same. Exposure drops seventeen point four percent. That is equal-length re-selection. From lambda equals zero point eight two five, the route really detours. Seven point five one one kilometres, seven percent longer. Exposure falls another nineteen percent. Total reduction is thirty-three percent. The two stages are different mechanisms. They should not be added as one physical trade-off. The first change is a choice among ties. The second pays distance. |
| 2:05–2:42 | [SCREEN: five labels light up in turn: resolution, p95, independent P, iGRC, Guangzhou. A small map of Guangzhou appears at the end.] | I checked whether the result survives obvious changes. It does across grid resolution, origin shift, and shelter assumptions. Two independent checks point the same way. Minimising absolute exposure, with no normalisation, gives about a third less exposure at the same seven percent penalty. An iGRC band from SORA puts every candidate in one class. It can screen an operation, not rank routes. Guangzhou repeats the pattern, but its threshold is one point one zero. The threshold is local. The direction does not change. |
| 2:42–2:58 | [SCREEN: three lines appear one by one: "relative index, not risk"; "one core OD"; "method demo, not airworthiness". Then end screen with repo URL and report title.] | Three boundaries. Exposure is a relative index, not a probability of harm. The argument rests on one core OD pair. This is a method demonstration, not an airworthiness assessment. Repo and report are linked below. |

## Timing and word budget

| Section | Time | Words | WPM |
|---|---|---|---|
| Hook | 0:00–0:12 | 26 | 130 |
| Question | 0:12–0:42 | 67 | 134 |
| Built | 0:42–1:18 | 79 | 132 |
| Three solutions | 1:18–2:05 | 105 | 134 |
| Checks | 2:05–2:42 | 83 | 134 |
| Close | 2:42–2:58 | 35 | 140 |
| **Total** | **3:00** | **395** | **132** |

Note: the close is short by design, so the last line can land with a pause. If the read feels slow, cut "with no normalisation" in Checks.

## Pronunciation

- Bao'an: "bao-AN", two syllables.
- Luohu: "lwo-HOO". Futian: "foo-TYEN".
- Dijkstra is not spoken in this cut.
- iGRC: spell it "I-G-R-C".
- SORA: "SOR-uh".
- lambda: always the word, never the Greek letter.
- 7.014: "seven point zero one four". 7.511: "seven point five one one". 0.825: "zero point eight two five". 1.10: "one point one zero".
