# Graph Report - kg-a  (2026-12-09)

## Corpus Check
- Corpus is ~6,541 words - fits in a single context window. You may not need a graph.

## Summary
- 315 nodes · 311 edges · 27 communities (13 shown, 14 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 23 edges (avg confidence: 0.85)
- Token cost: 60,135 input · 0 output

## Community Hubs (Navigation)
- African Countries
- Asian Countries
- European Countries
- North American Countries
- Oceania Countries
- South American Countries
- Workbook Builder Script
- Antarctic Territorial Claims
- Workbook Sheets & Sources
- United Kingdom Constituents
- Saint Helena Territories
- Kingdom of Denmark
- Svalbard and Jan Mayen
- France Metropolitan
- Norway Mainland
- Åland Name Variants
- Ashmore and Cartier
- Bouvet Island
- Clipperton Island
- Coral Sea Islands
- Easter Island
- French Southern Territories
- Heard and McDonald Islands
- Hong Kong
- Macau
- Spratly Islands
- US Minor Outlying Islands

## God Nodes (most connected - your core abstractions)
1. `Africa` - 61 edges
2. `Europe` - 59 edges
3. `Asia` - 56 edges
4. `North America` - 42 edges
5. `Oceania` - 25 edges
6. `South America` - 15 edges
7. `Antarctica` - 10 edges
8. `United Kingdom` - 5 edges
9. `tables()` - 4 edges
10. `Countries Dataset (countries.xlsx)` - 4 edges

## Surprising Connections (you probably didn't know these)
- `Abkhazia` --conceptually_related_to--> `Europe`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 1 → community 2_
- `Denmark` --conceptually_related_to--> `Europe`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 11_
- `France` --conceptually_related_to--> `Europe`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 13_
- `Norway` --conceptually_related_to--> `Europe`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 14_
- `Svalbard and Jan Mayen` --conceptually_related_to--> `Europe`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 12_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Countries workbook sheets sourced from Wikipedia** — graphify_out_converted_countries_22812207_sheet_population, graphify_out_converted_countries_22812207_sheet_area, graphify_out_converted_countries_22812207_sheet_info, graphify_out_converted_countries_22812207_sheet_sources [EXTRACTED 1.00]
- **Antarctic territorial claims** — graphify_out_converted_countries_22812207_australian_antarctic_territory, graphify_out_converted_countries_22812207_queen_maud_land, graphify_out_converted_countries_22812207_british_antarctic_territory, graphify_out_converted_countries_22812207_marie_byrd_land, graphify_out_converted_countries_22812207_argentine_antarctica, graphify_out_converted_countries_22812207_chilean_antarctic_territory, graphify_out_converted_countries_22812207_ross_dependency, graphify_out_converted_countries_22812207_adélie_land, graphify_out_converted_countries_22812207_peter_i_island [INFERRED 0.85]
- **Disputed or partially recognized states** — graphify_out_converted_countries_22812207_abkhazia, graphify_out_converted_countries_22812207_south_ossetia, graphify_out_converted_countries_22812207_transnistria, graphify_out_converted_countries_22812207_northern_cyprus, graphify_out_converted_countries_22812207_kosovo, graphify_out_converted_countries_22812207_somaliland, graphify_out_converted_countries_22812207_western_sahara_disputed, graphify_out_converted_countries_22812207_taiwan, graphify_out_converted_countries_22812207_palestine [INFERRED 0.75]

## Communities (27 total, 14 thin omitted)

### Community 0 - "African Countries"
Cohesion: 0.03
Nodes (59): Algeria, Angola, Benin, Botswana, Burkina Faso, Burundi, Cameroon, Cape Verde (+51 more)

### Community 1 - "Asian Countries"
Cohesion: 0.04
Nodes (54): Abkhazia, Afghanistan, Akrotiri and Dhekelia, Armenia, Bahrain, Bangladesh, Bhutan, British Indian Ocean Territory (+46 more)

### Community 2 - "European Countries"
Cohesion: 0.04
Nodes (51): Albania, Andorra, Austria, Azerbaijan, Belarus, Belgium, Bosnia and Herzegovina, Bulgaria (+43 more)

### Community 3 - "North American Countries"
Cohesion: 0.05
Nodes (42): Anguilla, Antigua and Barbuda, Bahamas, Barbados, Belize, Bermuda, Bonaire, British Virgin Islands (+34 more)

### Community 4 - "Oceania Countries"
Cohesion: 0.08
Nodes (26): American Samoa, Australia, Oceania, Cook Islands, Fiji, French Polynesia, Guam, Kiribati (+18 more)

### Community 5 - "South American Countries"
Cohesion: 0.12
Nodes (16): Argentina, Aruba, Bolivia, Brazil, Chile, Colombia, South America, Ecuador (+8 more)

### Community 6 - "Workbook Builder Script"
Cohesion: 0.20
Nodes (4): add_sheet(), clean_name(), first_number(), tables()

### Community 7 - "Antarctic Territorial Claims"
Cohesion: 0.18
Nodes (11): Adélie Land, Antarctica, Argentine Antarctica, Australian Antarctic Territory, British Antarctic Territory, Chilean Antarctic Territory, Marie Byrd Land, Peter I Island (+3 more)

### Community 8 - "Workbook Sheets & Sources"
Cohesion: 0.25
Nodes (8): Countries Dataset (countries.xlsx), Area Sheet, Info Sheet, Population Sheet, Sources Sheet, Wikipedia: List of countries and dependencies by area, Wikipedia: List of countries and dependencies by population, Wikipedia: List of national capitals

### Community 9 - "United Kingdom Constituents"
Cohesion: 0.40
Nodes (5): England, Northern Ireland, Scotland, United Kingdom, Wales

### Community 10 - "Saint Helena Territories"
Cohesion: 0.50
Nodes (4): Ascension Island, Saint Helena, Saint Helena, Ascension and Tristan da Cunha, Tristan da Cunha

### Community 11 - "Kingdom of Denmark"
Cohesion: 0.50
Nodes (4): Denmark, Faroe Islands, Greenland, Kingdom of Denmark

### Community 12 - "Svalbard and Jan Mayen"
Cohesion: 0.67
Nodes (3): Jan Mayen, Svalbard, Svalbard and Jan Mayen

## Knowledge Gaps
- **271 isolated node(s):** `Sources Sheet`, `Wikipedia: List of countries and dependencies by population`, `Wikipedia: List of countries and dependencies by area`, `Wikipedia: List of national capitals`, `Afghanistan` (+266 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 277 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Europe` connect `European Countries` to `Asian Countries`, `United Kingdom Constituents`, `Kingdom of Denmark`, `Svalbard and Jan Mayen`, `France Metropolitan`, `Norway Mainland`, `Åland Name Variants`?**
  _High betweenness centrality (0.218) - this node is a cross-community bridge._
- **What connects `Sources Sheet`, `Wikipedia: List of countries and dependencies by population`, `Wikipedia: List of countries and dependencies by area` to the rest of the system?**
  _271 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `African Countries` be split into smaller, more focused modules?**
  _Cohesion score 0.03389830508474576 - nodes in this community are weakly interconnected._
- **Why does `Asia` connect `Asian Countries` to `European Countries`?**
  _High betweenness centrality (0.143) - this node is a cross-community bridge._
- **Should `Asian Countries` be split into smaller, more focused modules?**
  _Cohesion score 0.037037037037037035 - nodes in this community are weakly interconnected._
- **Why does `North America` connect `North American Countries` to `Kingdom of Denmark`?**
  _High betweenness centrality (0.119) - this node is a cross-community bridge._
- **Should `European Countries` be split into smaller, more focused modules?**
  _Cohesion score 0.0392156862745098 - nodes in this community are weakly interconnected._