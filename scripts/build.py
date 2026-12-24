"""US price of computers since 1959: writes data/computer-prices.csv from archive/nipa-annual-extract.txt.
The extract is the four series' rows, unchanged, from BEA's annual flat file (see archive/PROVENANCE.md)."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
S={"B935RG":"computer_price_index","DCPPRG":"home_computer_price_index","A191RG":"gdp_price_index","B935RC":"business_spending_musd"}
d={}
for code,year,v in csv.reader(open(ROOT/"archive/nipa-annual-extract.txt")): d.setdefault(int(year),{})[S[code]]=v.replace(",","")
rows=[{"year":y,**{c:d[y].get(c,"") for c in S.values()}} for y in sorted(d) if y>=1959]
assert rows[0]["year"]==1959 and [r["year"] for r in rows]==list(range(1959,rows[-1]["year"]+1)) and len(rows)>=67
assert all(r["computer_price_index"] and r["gdp_price_index"] for r in rows)
b=next(r for r in rows if r["year"]==2017); assert float(b["computer_price_index"])==float(b["gdp_price_index"])==100
with open(ROOT/"data/computer-prices.csv","w",newline="") as f: w=csv.DictWriter(f,list(rows[0]),lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows),"rows")
