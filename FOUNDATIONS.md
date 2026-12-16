# Cloud Security Dashboard

Explore synthetic cloud findings by service, severity, owner and status in a self-contained browser dashboard.

**Which team owns the highest-priority work?** Start with the two open critical items. Filter by team to see what remains, then select a row for its evidence and recommended action.

Open [index.html](index.html) locally after downloading the repository. The dashboard runs offline with no installation, tracking, remote scripts or cloud access. All 12 records are fictional. The status filter initially shows open findings.

| Metric | Meaning |
|---|---|
| Findings | Records matching every active filter |
| Critical + high | Urgent items within that selection, including closed items if selected |
| Oldest open | Age of the oldest unresolved item in the selection |

The distribution bars use the selected count as their denominator. This is a work queue, not a percentage of compliant assets. Repeated findings on one asset are counted separately.

## Explore and test

- Choose **Identity** under Service. Open a finding to inspect its evidence.
- Select **Closed** under Status. The oldest open metric becomes a dash.
- Use **Reset** to restore the original view. Test filtering and counts with `node --test test.cjs` on Node 20+.

The sample data and pure functions live in [model.js](model.js). Keep live exports private. The visible table is the accessible alternative to the distribution chart.

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
