"""Build nobel.xlsx from English Wikipedia (L07 exercise, step 3).

Sheets (each a named Excel Table):
  ByCountry (Country, Laureates)              -> tblByCountry
  Laureates (Name, Year, Category, Country)   -> tblLaureates   (2000 to today)
  ByCategory (Category, Count)                -> tblByCategory
  Sources (Sheet, URL, Retrieved)             -> tblSources

Country names are matched to ..\\kg-a\\countries.xlsx (Info sheet).
Numbers come only from Wikipedia; nothing is invented.
"""
import io
import re
from datetime import date

import pandas as pd
import requests
from lxml import html as lh
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

UA = {"User-Agent": "Mozilla/5.0 (Macintosh) L07-course-exercise (educational)"}
BASE = "https://en.wikipedia.org/wiki/"
BY_COUNTRY = "List_of_Nobel_laureates_by_country"
ALL = "List_of_Nobel_laureates"
TODAY = date.today()
CATEGORIES = ["Physics", "Chemistry", "Medicine", "Literature", "Peace", "Economics"]


def get(page):
    r = requests.get(BASE + page, headers=UA, timeout=30)
    r.raise_for_status()
    return r.text


def strip_notes(s):
    return re.sub(r"\[[^\]]*\]", "", str(s)).replace("*", "").strip()


# --- Country name matching against countries.xlsx ----------------------------
known = set(pd.read_excel("../kg-a/countries.xlsx", sheet_name="Info")["Country"]) | \
        set(pd.read_excel("../kg-a/countries.xlsx", sheet_name="Population")["Country"])
NAME_MAP = {  # Wikipedia Nobel page spelling -> countries.xlsx spelling
    "China, People's Republic of": "China",
    "China, Republic of": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "East Timor": "Timor-Leste",
    "Myanmar (Burma)": "Myanmar",
    "Czechia": "Czech Republic",
    "Turkey": "Turkey",
    # Same entity, two spellings on the Wikipedia page -> one label in every sheet
    "Russia/ USSR": "Russia/USSR",
    "Russia/USSR": "Russia/USSR",
    "Russia and Soviet Union": "Russia/USSR",
}


def match(name):
    name = strip_notes(name)
    m = NAME_MAP.get(name, name)
    if m not in known:
        alt = {"Czech Republic": "Czechia", "Turkey": "Türkiye", "Myanmar": "Myanmar"}.get(m)
        if alt in known:
            m = alt
    return m


page = get(BY_COUNTRY)

# --- ByCountry: the Summary table ---------------------------------------------
summary = next(t for t in pd.read_html(io.StringIO(page), flavor="lxml") if "Country" in t.columns)
count_col = [c for c in summary.columns if c != "Country"][0]
by_country = pd.DataFrame({
    "Country": summary["Country"].map(match),
    "Laureates": summary[count_col].map(lambda s: int(re.match(r"\s*(\d+)", strip_notes(s)).group(1))
                                        if re.match(r"\s*\d", strip_notes(s)) else None),
})
by_country = by_country[by_country.Country.notna() & (by_country.Country != "nan") & by_country.Laureates.notna()]
by_country["Laureates"] = by_country["Laureates"].astype(int)

# --- Laureates 2000..today: parse each country section's list -----------------
doc = lh.fromstring(page)
rows = []
for sec in doc.xpath('//section[./div[contains(@class,"mw-heading3")]/h3]'):
    section = sec.xpath('./div/h3')[0].text_content().strip()
    for li in sec.xpath('./ol/li|./ul/li'):
        text = strip_notes(li.text_content())
        ym = re.search(r"(\d{4})\s*$", text)
        if not ym:
            continue
        year = int(ym.group(1))
        if year < 2000:
            continue
        parts = [p.strip() for p in text.split(",")]
        PREFIX = {"Physics": "Physics", "Chemistry": "Chemistry", "Physiology": "Medicine", "Medicine": "Medicine",
                  "Literature": "Literature", "Peace": "Peace", "Econom": "Economics"}
        cat = next((v for p in parts[1:] for k, v in PREFIX.items() if p.startswith(k)), None)
        rows.append({"Name": parts[0], "Year": year, "Category": cat, "Country": match(section)})
laureates = (pd.DataFrame(rows)
               .drop_duplicates()
               .sort_values(["Year", "Category", "Name"], ascending=[False, True, True]))

# --- ByCategory: all-time laureates per category from List_of_Nobel_laureates --
grid = pd.read_html(io.StringIO(get(ALL)), flavor="lxml")[0]
cat_cols = {c: next((k for k in CATEGORIES if k.lower() in str(c).lower() or
                     (k == "Medicine" and "Medicine" in str(c)) or
                     (k == "Economics" and "Economic" in str(c))), None) for c in grid.columns}
counts = {}
for col, cat in cat_cols.items():
    if not cat:
        continue
    n = 0
    for cell in grid[col].dropna():
        cell = strip_notes(cell)
        if not cell or cell in ("—", "-", "None") or cell.lower().startswith(("none", "not awarded", "cancelled", "no prize")):
            continue
        n += len([x for x in cell.split(";") if x.strip()])
    counts[cat] = n
by_category = pd.DataFrame({"Category": list(counts), "Count": list(counts.values())})

sources = pd.DataFrame({
    "Sheet": ["ByCountry", "Laureates", "ByCategory"],
    "URL": [BASE + BY_COUNTRY, BASE + BY_COUNTRY, BASE + ALL],
    "Retrieved": [TODAY.isoformat()] * 3,
    "Notes": [
        "Summary table; Wikipedia counts a laureate under every country they are linked to, so the sum exceeds the number of laureates.",
        "Parsed from the per-country sections, years 2000+. A laureate linked to two countries has one row per country. "
        "Russia appears as 'Russia/USSR' in every sheet; historical states keep Wikipedia's label when they have no match in countries.xlsx.",
        "All-time count of laureates (people and organisations) per category from the year-by-category grid; repeat winners counted once per award.",
    ],
})


def add_sheet(wb, name, df, table_name):
    ws = wb.create_sheet(name)
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) else v for v in row])
    ref = f"A1:{get_column_letter(len(df.columns))}{len(df) + 1}"
    tbl = Table(displayName=table_name, ref=ref)
    tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium4", showRowStripes=True)
    ws.add_table(tbl)
    for i, col in enumerate(df.columns, 1):
        width = max(len(str(col)), *(len(str(v)) for v in df[col].head(300))) + 2
        ws.column_dimensions[get_column_letter(i)].width = min(width, 70)
    ws.freeze_panes = "A2"


wb = Workbook()
wb.remove(wb.active)
add_sheet(wb, "ByCountry", by_country, "tblByCountry")
add_sheet(wb, "Laureates", laureates, "tblLaureates")
add_sheet(wb, "ByCategory", by_category, "tblByCategory")
add_sheet(wb, "Sources", sources, "tblSources")
wb.save("nobel.xlsx")

for name, df in [("ByCountry", by_country), ("Laureates", laureates), ("ByCategory", by_category), ("Sources", sources)]:
    print(f"{name}: {len(df)} rows")
print("ByCountry names not in countries.xlsx:", sorted(set(by_country.Country) - known))
print("Laureates countries not in countries.xlsx:", sorted(set(laureates.Country) - known))
print("Laureates with no category parsed:", int(laureates.Category.isna().sum()))
print("Saved nobel.xlsx")
