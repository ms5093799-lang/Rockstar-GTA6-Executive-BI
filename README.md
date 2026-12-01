# Rockstar Games / GTA VI Executive BI Dashboard

**Student:** Marwan Ahmed Abdelhamid  
**Course:** Business Intelligence & Data Management (BIDM)  
**Assignment 3:** Build & Deploy Your Executive BI Dashboard

## Project objective
An interactive BI case study examining publicly announced Grand Theft Auto VI launch performance, supported by consolidated Take-Two Interactive financial context. The project intentionally separates game-specific launch facts from parent-company financial metrics.

## Important company structure and data scope
Rockstar Games is a publishing label of Take-Two Interactive Software, Inc. Take-Two is the publicly listed parent company. Rockstar does not publish a full standalone public financial statement or a complete daily GTA VI unit-sales dataset.

Therefore:
- GTA VI launch metrics are labeled as Rockstar / Take-Two company announcements.
- Take-Two quarterly financial and business-mix figures are consolidated company-wide, not GTA VI-specific.
- The Take-Two FY2027 Q2 period ended September 30, 2026, before GTA VI's November 19, 2026 launch.
- GTA VI's $3.79B day-one retail sales is a company estimate of retail sales, not a standalone GAAP revenue figure.
- No invented daily or monthly sales history is used.

## Dashboard features
- Three launch filters: game/franchise, launch metric, launch period.
- Parent-company comparison period filter.
- Four KPI cards.
- Interactive Plotly launch metrics, parent-company net bookings, and platform/geographic/digital mix views.
- Automated insight callout.
- Filtered CSV downloads.
- `@st.cache_data`, relative file paths, empty-state handling, custom Streamlit theme.

## Verified public data
### GTA / franchise launch metrics
- GTA VI: 32.5 million units announced as sold pre-release.
- GTA VI: $3.79 billion estimated day-one retail sales (November 19, 2026).
- Grand Theft Auto franchise: nearly 480 million units sold-in worldwide as announced November 19, 2026.
- GTA V: nearly 235 million units sold-in worldwide as announced November 19, 2026.
- Historical GTA V launch comparisons are clearly marked as media-reported estimates, not directly comparable audited metrics.

### Take-Two company-wide context
For Q2 FY2027 (three months ended September 30, 2026), compared with Q2 FY2026:
- Net revenue: $1,497.0M vs $1,773.8M.
- Net bookings: $1,601.3M vs $1,960.5M.
- Digital online net bookings: $1,562.9M (98%) vs $1,871.2M (95%).
- Net bookings by platform in Q2 FY2027: Mobile $707.6M (45%), Console $742.6M (46%), PC and other $151.1M (9%).
- Net bookings by geography in Q2 FY2027: United States $968.2M (60%), International $633.1M (40%).

These are Take-Two consolidated figures, not Rockstar or GTA VI-only results.

## Data files
- `data/gta_launch_metrics.csv`
- `data/take_two_quarterly_metrics.csv`
- `data/take_two_mix.csv`

## Sources
1. Rockstar / Take-Two GTA VI available announcement (19 Nov 2026): https://www.take2games.com/ir/news/grand-theft-auto-vi-now-available
2. Rockstar / Take-Two GTA VI launch-day retail sales announcement (20 Nov 2026): https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records?pubDate=20261120
3. Take-Two FY2027 Q2 earnings release filed with SEC (9 Nov 2026): https://www.sec.gov/Archives/edgar/data/946581/000162828026072175/ttwo2q27earningsrelease.htm
4. Take-Two FY2027 Q2 Form 10-Q: https://www.sec.gov/Archives/edgar/data/946581/000162828026072254/ttwo-20260930.htm
5. Reuters launch comparison (20 Nov 2026): https://www.investing.com/news/stock-market-news/taketwo-shatters-sales-record-as-gta-vi-launches-to-massive-fanfare-5042505

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## GitHub and deployment
```bash
git init
git branch -M main
git add .
git commit -m "feat: build GTA VI launch intelligence dashboard"
git remote add origin https://github.com/<your-username>/rockstar-gta6-bi-dashboard.git
git push -u origin main
```
Deploy `app.py` from GitHub using Streamlit Community Cloud, then add the public URL and screenshots here.

**Live dashboard URL:** Add after deployment.  
**Screenshots:** Add after running/deployment.

## Actionable business recommendations
1. **Convert launch demand into recurring engagement:** Monitor post-launch engagement and recurring consumer spending in subsequent reporting periods; do not assume day-one retail sales will continue at the same rate.
2. **Evaluate channel strategy:** Take-Two's consolidated Q2 FY2027 net bookings were 98% digital online. Continue evaluating digital distribution and customer experience, while recognizing this is a parent-company-wide figure.
3. **Plan long-tail monetization responsibly:** Track the future contribution of updates, online services, and add-on content in official reporting. Compare future periods only when Rockstar/Take-Two publish comparable data.

## Academic integrity statement
The project uses publicly reported company announcements, SEC filings, and attributed media comparisons. It distinguishes retail sales estimates, units sold-in, net revenue, and net bookings, and does not misattribute parent-company data to Rockstar or GTA VI.
