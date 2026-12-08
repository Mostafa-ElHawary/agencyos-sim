# Run annotations

Runs whose numbers are not comparable with the rest, and why. A run listed here
is not evidence of a regression on its own; the next clean run under normal host
conditions is the comparison.

## 2026-12-08

- **48162491706** (21:12Z dispatch, 168 requests, 89/89 expectations, findings
  none, p50 556 ms, p95 1171 ms, wall 642 s): measured while a full publish was
  being uploaded over FTP to the same shared host (1139 files, from about 23:15
  EET). The upload takes I/O and bandwidth on the host the soak measures, so the
  latency in this run is not the app's. Content was clean: determinism 0 filtered
  iterations, workspace stamp still 200 on `ae5a696b`, no failing expectation.
  Comparison point: p95 720 ms on run 48153991002 before the upload. If the first
  runs after the upload finish come back under 720 ms the upload explains the
  spike; if p95 stays above a second across two runs at the same request count,
  that is worth investigating.
