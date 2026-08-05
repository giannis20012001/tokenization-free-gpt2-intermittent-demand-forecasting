# Synthetic benchmark — 100 series with controlled intermittency

The paper's external-validation panel: 100 series of 1,941 days (the M5 calendar
length, carrying the identical train/validation/blind split), organized into ten
generator cells that cross five target ADI levels {2, 3, 4, 6, 8} with two target
CV² levels {0.1, 0.3}, ten series per cell. The design is specified in Section
III-F of the manuscript; results appear in Section IV-D.

## Generating process

Each series follows a Croston-style occurrence–size decomposition:

- **Occurrence**: demand occurs on each day with independent Bernoulli
  probability 1/ADI (memoryless by construction).
- **Size**: non-zero demand sizes are drawn i.i.d. from a shifted negative
  binomial distribution (1 + NB), following Snyder, Ord, and Beaumont
  (*International Journal of Forecasting*, 2012), with the dispersion parameter
  set in closed form to match the target CV².

A series is accepted only if its realized ADI and CV², computed on the
development segment alone (days 1–1913, so that acceptance never sees the blind
window), fall within fixed tolerance bands of the cell targets; otherwise it is
redrawn under a deterministic seed sequence keyed on the cell, replicate, and
attempt indices. Across the 100 accepted series, 27 redraws occurred, all
triggered by the CV² band.

## Files

- `synthetic_series.csv` — the 100 accepted series, 1,941 daily integer demand
  values each. Series identifiers encode the generator cell and replicate.
- `synthetic_intermittent_manifest.csv` — one row per series recording the cell
  targets (ADI, CV²), the realized statistics on the development segment, the
  random seeds used, and the redraw count, allowing exact regeneration and
  verification of every series.

## Usage in the paper

All thirteen methods of the study were re-tuned and re-evaluated from scratch on
these series under the identical protocol used for the M5 panel (100-trial
Hyperopt budgets and seeds, classical grid searches, top-3 retraining and
ensembling, RMSSE endpoint), against replication criteria fixed before any
synthetic result was computed.

## License

Released under CC BY 4.0 (see the repository root `LICENSE`). If you use this
benchmark, please cite the manuscript referenced in the root README.
