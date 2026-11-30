# Power BI report plan — DataGuard QA | Amazon India Sales

## What was inspected in the uploaded PBIX

The uploaded `DataGuard_Amazon_India_Sales_Dashboard.pbix` was inspected as a Power BI package.
Its report definition currently contains:
- 1 report page (`Page 1`)
- 1 visual (a Card visual)
- 1 measure (`Total Revenue`)
- The card references the model table `dataguard vw_amazon_sales_clean`
- The existing measure expression is `SUM('dataguard vw_amazon_sales_clean'[amount_inr])`

This is the exact PBIX supplied by the user. It is preserved in this project. The report is a valid starting point, but it is not yet the multi-visual finished dashboard described below. The PBIX was not modified internally because a reliable final refresh/render/save requires Power BI Desktop and the local MySQL data source.

## Data model fields observed in the report

The current report field list shows:
`amount_inr`, `category`, `city`, `country`, `currency`, `fulfilment`,
`order_date`, `order_id`, `order_status`, `quantity`, `sales_channel`, `state`.

The Power BI model table name includes the database prefix and spaces:
`dataguard vw_amazon_sales_clean`

Use that exact table name in DAX formulas in this PBIX.

## Recommended finished report design

### Page 1 — Sales Overview

Canvas: 16:9 landscape. Use a clean navy / teal / white theme, consistent titles, and restrained accent colours.

Top row — KPI cards:
1. Total Revenue (₹)
2. Total Orders
3. Units Sold
4. Average Order Value (₹)

Middle row:
- Line chart: Total Revenue by order_date (month)
- Clustered bar chart: Total Revenue by category (Top 10)

Bottom row:
- Bar chart: Total Revenue by state (Top 10)
- Donut chart: Sales Records by order_status

Slicers aligned along the top or left:
- order_date
- state
- category
- fulfilment
- sales_channel

### Page 2 — Operations & Data Quality

KPI cards:
- Sales Records
- Cancelled Records
- Cancellation Rate
- Shipped Rate

Visuals:
- Stacked column chart: Sales Records by order_status and fulfilment
- Bar chart: Sales Records by sales_channel
- Matrix: state by order_status, with Sales Records and Total Revenue
- Detail table: order_id, order_date, order_status, fulfilment, category,
  quantity, amount_inr, city, state

Slicers:
- order_date
- state
- order_status
- fulfilment

## DAX measures

Use `amazon_sales_dax_measures.dax`. These formulas are authored against the exact table name found in the uploaded PBIX. Add them one at a time via Modeling > New measure.

Formatting:
- Currency measures: Currency, `₹ English (India)`, 2 decimal places.
- Rate measures: Percentage, 1–2 decimal places.
- Counts: Whole number with thousands separator.
- On the Total Revenue card, choose Display units = Millions for a compact `₹78.59M` presentation, or None for the full number.

## Connecting to MySQL (do this after the warehouse is loaded)

1. In MySQL Workbench, run `sql/mysql/analytics/01_views.sql` after the warehouse build.
2. In Power BI Desktop choose Home > Get data > MySQL database.
3. Server: `127.0.0.1:3306`
4. Database: `dataguard`
5. Choose Database authentication and enter the local MySQL username/password.
6. Select `vw_amazon_sales_clean`. If desired, also import aggregate views:
   `vw_monthly_sales`, `vw_revenue_summary`, `vw_top_categories`, `vw_sales_by_state`.
7. If the MySQL connector prompt appears, install the MySQL Connector/NET provider compatible with your Power BI Desktop version.
8. Refresh, then compare the Power BI totals against MySQL and `python -m src.validate_kpis`.
9. Save the refreshed report as `DataGuard_Amazon_India_Sales_Dashboard.pbix`.

## Reconciliation rules

- Total Revenue in Power BI should equal `SUM(amount_inr)` from `vw_amazon_sales_clean`.
- Total Orders should equal `COUNT(DISTINCT order_id)` from the same view.
- Units Sold should equal `SUM(quantity)` from the same view.
- Cancellation Rate uses cancelled *records* divided by all sales records, not distinct orders.
- The revenue measure includes every row in the view, including rows whose order status contains "cancel". Do not compare it to a differently filtered revenue calculation.

## Current validation status

- Uploaded PBIX package structure inspected: one page, one Card visual, one Total Revenue measure.
- PBIX local MySQL refresh: not verified in this environment.
- Additional visuals and second page: design specified, not yet authored into the PBIX.
- Final save/publish: must be completed after local refresh and visual verification in Power BI Desktop.

Do not describe this PBIX as a completed two-page dashboard until those steps are done.
