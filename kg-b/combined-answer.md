# combined-answer.md · זוכי נובל למיליון תושבים (שלב 15)

**Mission (step 15 slide):** which 10 countries have the most Nobel laureates per million inhabitants?

Note on wording: the slides ask for top 5 in the measurement (steps 9 to 11, tokens.md) and top 10 here in step 15, and the local query asks the graph for its top 25 candidates. We kept each step's wording as written in the slides.

**How the answer was built**

1. **Local (B, coordinator):** `graphify query "Top 25 countries by number of Nobel laureates" --budget 1500` on `kg-b/graphify-out/graph.json`. The graph holds only **8** country nodes, so only 8 came back (not 25).
2. **Remote (A, session `countries-A` in kg-a):** sent the 8 names via SendMessage (after a PING → PONG check). A answered from its own `graph.json` node attributes, not from countries.xlsx or memory.
3. **Combine:** laureates / (population / 1,000,000). The coordinator did not open any kg-a file.

| # | Country | Laureates (B · kg-b graph) | Population (A · kg-a graph) | Pop. date (A) | per 1M |
|---|---|---|---|---|---|
| 1 | Sweden | 34 | 10,623,148 | 31 Oct 2026 | **3.20** |
| 2 | United Kingdom | 143 | 69,487,000 | 30 Jun 2025 | **2.06** |
| 3 | Germany | 116 | 83,298,787 | 30 Jun 2026 | **1.39** |
| 4 | United States | 426 | 341,784,857 | 1 Jul 2025 | **1.25** |
| 5 | France | 78 | 69,081,996 | 1 Jan 2026 | **1.13** |
| 6 | Canada | 30 | 41,798,407 | 1 Jul 2026 | **0.72** |
| 7 | Japan | 34 | 122,430,000 | 1 Nov 2026 | **0.28** |

**Excluded from the ranking:** Russia/USSR (30 laureates, B). Its laureates include the Soviet Union, while A's population (146,028,325, 1 Jan 2025) is today's Russia only, so the ratio (0.21) would mix two different entities. Listed under missing data instead.

Hand check: Sweden 34 / 10.623148 = 3.20 ✔

## Second attempt: targeted queries for the missing countries
To try to reach 10 countries, the coordinator queried its own graph again, this time for specific countries that the direct read ranks high:

`graphify explain "<country>" --graph graphify-out/graph.json` for Iceland, Switzerland, Israel, Austria, Norway, Denmark, Saint Lucia, Faroe Islands → **"No node matching … found"** for all 8.

A targeted `graphify query "Iceland Switzerland Israel Nobel laureates"` also returned only workbook and sheet nodes, with no country counts.

**Conclusion:** the kg-b graph contains laureate counts for exactly 8 countries, so it is impossible to answer "top 10" from the graph. The 7 ranked rows above (8 minus Russia/USSR) are the maximum the graphs can give. The correct full ranking is in tokens.md, from the direct read.

## Missing data / caveats
- **Only 8 of the requested 10 (and of 25) countries.** The kg-b graph summarised the ByCountry sheet and kept only the top 8 countries as nodes (confirmed by the targeted queries above), so this ranking is **partial**. The direct read of nobel.xlsx (tokens.md, row 9) puts Faroe Islands (17.98), Saint Lucia (10.86) and Iceland (7.54) ahead of Sweden.
- **Territories:** Faroe Islands is a territory of Denmark, not a sovereign state; Wikipedia lists it separately. Counting sovereign states only, the top of the direct-read ranking is Saint Lucia, Iceland, Sweden, Switzerland, Luxembourg.
- **Russia/USSR (excluded):** the 30 laureates include the Soviet Union, but no population exists for the USSR; dividing by today's Russia would compare different entities, so the row is left out of the ranking.
- **Double counting:** Wikipedia counts a laureate under every linked country.
- **Population dates differ** (2025 to 2026); each number carries the date A reported.
- A noted it read `graph.json` with Python rather than the `graphify query` CLI; still graph-only, not the spreadsheet.
