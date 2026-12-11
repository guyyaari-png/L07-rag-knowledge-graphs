# Graph Report - kg-b  (2026-12-09)

## Corpus Check
- Corpus is ~5,867 words - fits in a single context window. You may not need a graph.

## Summary
- 42 nodes · 60 edges · 7 communities (4 shown, 3 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 9 edges (avg confidence: 0.85)
- Token cost: 66,199 input · 0 output

## Community Hubs (Navigation)
- Workbook Sheets & Sources
- Laureates by Country
- Prize Categories
- Country Name Matching
- Wikipedia HTTP Fetch
- Footnote Stripping

## God Nodes (most connected - your core abstractions)
1. `Sheet: ByCountry` - 13 edges
2. `Sheet: Laureates` - 10 edges
3. `Nobel Prize Categories` - 8 edges
4. `add_sheet()` - 6 edges
5. `Sheet: ByCategory` - 6 edges
6. `nobel.xlsx Workbook` - 5 edges
7. `Sheet: Sources` - 4 edges
8. `strip_notes()` - 3 edges
9. `match()` - 3 edges
10. `Wikipedia: List of Nobel laureates by country` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Sheet: ByCountry` --references--> `add_sheet()`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → build_nobel.py
- `countries.xlsx` --references--> `match()`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → build_nobel.py
- `Sheet: ByCategory` --references--> `add_sheet()`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → build_nobel.py
- `Sheet: Laureates` --references--> `add_sheet()`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → build_nobel.py
- `Sheet: Sources` --references--> `add_sheet()`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → build_nobel.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Six Nobel Prize Categories** — graphify_out_converted_nobel_622da880_physics, graphify_out_converted_nobel_622da880_chemistry, graphify_out_converted_nobel_622da880_medicine, graphify_out_converted_nobel_622da880_literature, graphify_out_converted_nobel_622da880_peace, graphify_out_converted_nobel_622da880_economics [EXTRACTED 1.00]
- **Data Provenance and Counting Caveats** — graphify_out_converted_nobel_622da880_sheet_sources, graphify_out_converted_nobel_622da880_multi_country_counting, graphify_out_converted_nobel_622da880_historical_state_labels, graphify_out_converted_nobel_622da880_repeat_winner_counting [EXTRACTED 1.00]

## Communities (7 total, 3 thin omitted)

### Community 0 - "Workbook Sheets & Sources"
Cohesion: 0.36
Nodes (7): add_sheet(), nobel.xlsx Workbook, Sheet: ByCategory, Sheet: Laureates, Sheet: Sources, Wikipedia: List of Nobel laureates, Wikipedia: List of Nobel laureates by country

### Community 1 - "Laureates by Country"
Cohesion: 0.22
Nodes (8): Canada (30), France (78), Germany (116), Japan (34), Sheet: ByCountry, Sweden (34), United Kingdom (143), United States (426)

### Community 3 - "Prize Categories"
Cohesion: 0.25
Nodes (8): Chemistry (202), Economics (101), Literature (123), Medicine (235), Nobel Prize Categories, Organisation Laureates, Peace (144), Physics (231)

### Community 4 - "Country Name Matching"
Cohesion: 0.50
Nodes (3): match(), countries.xlsx, Russia/USSR (30)

## Knowledge Gaps
- **12 isolated node(s):** `Physics (231)`, `Chemistry (202)`, `Medicine (235)`, `Literature (123)`, `Economics (101)` (+7 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 20 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Sheet: ByCountry` connect `Laureates by Country` to `Workbook Sheets & Sources`, `Country Name Matching`?**
  _High betweenness centrality (0.362) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Sheet: ByCountry` (e.g. with `add_sheet()` and `Sheet: Laureates`) actually correct?**
  _`Sheet: ByCountry` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Physics (231)`, `Chemistry (202)`, `Medicine (235)` to the rest of the system?**
  _12 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Sheet: Laureates` connect `Workbook Sheets & Sources` to `Laureates by Country`, `Prize Categories`, `Country Name Matching`?**
  _High betweenness centrality (0.320) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Sheet: Laureates` (e.g. with `Sheet: ByCountry` and `add_sheet()`) actually correct?**
  _`Sheet: Laureates` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Nobel Prize Categories` connect `Prize Categories` to `Workbook Sheets & Sources`?**
  _High betweenness centrality (0.257) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `add_sheet()` (e.g. with `Sheet: ByCategory` and `Sheet: ByCountry`) actually correct?**
  _`add_sheet()` has 4 INFERRED edges - model-reasoned connections that need verification._