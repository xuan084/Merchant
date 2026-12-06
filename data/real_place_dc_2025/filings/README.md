# Source filings for the DC 2025 real-place world

| file | what | status |
|---|---|---|
| mcd_fdd2024_item19.pdf | McDonald's 2024 Franchise Disclosure Document, Item 19 (calendar-2023 unit sales; the 2025 FDD with calendar-2024 figures was only available as a secondary copy) | downloaded 2026-11-19 (344 KB) |
| McDonald's FY2024 10-K | https://www.sec.gov/Archives/edgar/data/63908/000006390825000012/mcd-20241231.htm | not stored: sec.gov answers automated downloads without a contact e-mail in the User-Agent with 403 (SEC fair-access policy); figures were read from the page and recorded in ../fy2024_unit_economics.md |
| Chipotle FY2024 10-K | https://www.sec.gov/Archives/edgar/data/1058090/000105809025000014/cmg-20241231.htm | same |
| Shake Shack FY2024 10-K | https://www.sec.gov/Archives/edgar/data/1620533/000162053325000016/shak-20241225.htm | same |
| CAVA FY2024 10-K | https://www.sec.gov/Archives/edgar/data/1639438/000162828025007882/cava-20241229.htm | same |
| Domino's FY2024 10-K | https://www.sec.gov/Archives/edgar/data/1286681/000095017025025223/dpz-20241229.htm | same |
| FY2025 10-Ks (ground truth for the comparison) | mcd-20251231.htm, cmg-20251231.htm, shak-20251231.htm, cava-20251228.htm, dpz-20251228.htm (see docs/V0.7_FINANCIAL_KPI_REFERENCE.md for the links) | same |

To store the filings locally, download them in a browser (no restriction) into this folder, or run the download with a
User-Agent that carries a contact e-mail as the SEC asks (`curl -A "Name contact@example.org" URL -o file`).
The extracted figures and their exact sources are in ../fy2024_unit_economics.md (FY2024), ../macro_2025_monthly.md
(2025 monthly series), ../stores_and_zone_2025.md (store facts and the 2025 zone timeline).
