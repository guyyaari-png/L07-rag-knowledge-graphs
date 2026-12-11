"""Build countries.xlsx from English Wikipedia (L07 exercise, step 2).

Sheets (each a named Excel Table):
  Population (Country, Population, Date)  -> tblPopulation
  Area (Country, Area_km2)                -> tblArea
  Info (Country, Continent, Capital)      -> tblInfo
  Sources (Sheet, URL, Retrieved)         -> tblSources

Numbers come only from Wikipedia; anything that can't be parsed is left empty.
"""
import io
import re
from datetime import date

import pandas as pd
import requests
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

UA = {"User-Agent": "Mozilla/5.0 (Macintosh) L07-course-exercise (educational)"}
BASE = "https://en.wikipedia.org/wiki/"
PAGES = {
    "Population": "List_of_countries_and_dependencies_by_population",
    "Area": "List_of_countries_and_dependencies_by_area",
    "Info": "List_of_national_capitals",
}
TODAY = date.today().isoformat()


def tables(page):
    r = requests.get(BASE + page, headers=UA, timeout=30)
    r.raise_for_status()
    return pd.read_html(io.StringIO(r.text))


def clean_name(s):
    """Strip footnotes like [a] and a trailing sovereign tag like '(UK)'."""
    if not isinstance(s, str):
        return None
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = re.sub(r"\s*\((?:[A-Z][A-Za-z .]*)\)\s*$", "", s)  # "Pitcairn Islands (UK)" -> "Pitcairn Islands"
    s = s.replace("​", "").strip()
    return s or None


def first_number(s):
    if pd.isna(s):
        return None
    s = re.sub(r"\[[^\]]*\]", "", str(s))
    m = re.search(r"\d[\d,]*(?:\.\d+)?", s)
    if not m:
        return None
    v = float(m.group(0).replace(",", ""))
    return int(v) if v.is_integer() else v


# --- Population -------------------------------------------------------------
pop = next(t for t in tables(PAGES["Population"]) if "Location" in t.columns and "Population" in t.columns)
pop = pd.DataFrame({
    "Country": pop["Location"].map(clean_name),
    "Population": pop["Population"].map(first_number),
    "Date": pop["Date"].astype(str).str.replace(r"\[[^\]]*\]", "", regex=True).str.strip(),
})
pop = pop[pop.Country.notna() & (pop.Country != "World")].drop_duplicates("Country")

# --- Area -------------------------------------------------------------------
area_t = next(t for t in tables(PAGES["Area"]) if "Country / dependency" in t.columns)
total_col = next(c for c in area_t.columns if str(c).startswith("Total"))
area = pd.DataFrame({
    "Country": area_t["Country / dependency"].map(clean_name),
    "Area_km2": area_t[total_col].map(first_number),
})
area = area[area.Country.notna() & ~area.Country.isin(["Earth"])].drop_duplicates("Country")

# --- Info (continent + capital) ----------------------------------------------
cap = next(t for t in tables(PAGES["Info"]) if "City/Town" in t.columns)
cap = pd.DataFrame({
    "Country": cap["Country/Territory"].map(clean_name),
    "Continent": cap["Continent"].astype(str).str.replace(r"\[[^\]]*\]", "", regex=True).str.strip(),
    "Capital": cap["City/Town"].map(clean_name),
})
cap = cap[cap.Country.notna()]
info = (cap.groupby("Country", sort=True)
           .agg(Continent=("Continent", "first"), Capital=("Capital", lambda x: "; ".join(dict.fromkeys(x.dropna()))))
           .reset_index())

# --- Harmonise names: use the Population sheet's spelling as the canonical one --
ALIASES = {  # spelling in area/capitals page -> spelling in population page
    "Côte d'Ivoire": "Ivory Coast",
    "Czechia": "Czech Republic",
    "Republic of the Congo": "Congo",
    "Congo, Republic of the": "Congo",
    "Democratic Republic of the Congo": "DR Congo",
    "The Gambia": "Gambia",
    "The Bahamas": "Bahamas",
    "Timor-Leste": "East Timor",
    "Federated States of Micronesia": "Micronesia",
    "Vatican City State": "Vatican City",
    "State of Palestine": "Palestine",
    "Eswatini (Swaziland)": "Eswatini",
    "Bahamas, The": "Bahamas",
    "Gambia, The": "Gambia",
    "Ivory Coast (Côte d'Ivoire)": "Ivory Coast",
    "East Timor": "Timor-Leste",
    "United States Virgin Islands": "U.S. Virgin Islands",
    "Western Sahara": "Western Sahara (disputed)",
}
# The capitals page lists the Republic of the Congo simply as "Congo" (capital Brazzaville).
ALIASES["Congo"] = "Republic of the Congo"
canon = set(pop.Country)
for df in (area, info):
    df["Country"] = df["Country"].map(lambda c: ALIASES.get(c, c) if ALIASES.get(c, c) in canon else c)
area = area.drop_duplicates("Country")
info = info.drop_duplicates("Country")

sources = pd.DataFrame({
    "Sheet": list(PAGES),
    "URL": [BASE + p for p in PAGES.values()],
    "Retrieved": [TODAY] * len(PAGES),
})


# --- Write workbook with named tables -----------------------------------------
def add_sheet(wb, name, df, table_name):
    ws = wb.create_sheet(name)
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) else v for v in row])
    ref = f"A1:{get_column_letter(len(df.columns))}{len(df) + 1}"
    tbl = Table(displayName=table_name, ref=ref)
    tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tbl)
    for i, col in enumerate(df.columns, 1):
        width = max(len(str(col)), *(len(str(v)) for v in df[col].head(300))) + 2
        ws.column_dimensions[get_column_letter(i)].width = min(width, 60)
    ws.freeze_panes = "A2"


wb = Workbook()
wb.remove(wb.active)
add_sheet(wb, "Population", pop, "tblPopulation")
add_sheet(wb, "Area", area, "tblArea")
add_sheet(wb, "Info", info, "tblInfo")
add_sheet(wb, "Sources", sources, "tblSources")
wb.save("countries.xlsx")

for name, df in [("Population", pop), ("Area", area), ("Info", info), ("Sources", sources)]:
    print(f"{name}: {len(df)} rows")
print("Unmatched Info countries (not in Population):", sorted(set(info.Country) - canon)[:40])
print("Saved countries.xlsx")
