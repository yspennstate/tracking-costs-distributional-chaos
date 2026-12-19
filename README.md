# The cost of tracking in distributionally chaotic sets

**Yitzchak Shmalo · December 2026**

[Read the preprint](tracking.pdf) · [TeX source](tracking.tex) · [Proof audit](AUDIT.md) · [Checksums](SHA256SUMS)

[Second edition, 19 December 2026](editions/v2/tracking.pdf) · [its source](editions/v2/tracking.tex) · [about this edition](editions/v2/README.md)


## What can an orbit copy?

For each input sequence, take a family of output sequences indexed by fair coin tosses. Demand that every pair, triple or larger tuple of distinct outputs agree for almost all of arbitrarily long prefixes and separate for almost all of other prefixes. How fast can the probability of a copying error at time `t` tend to zero, uniformly over inputs?

For a mixing shift of finite type with positive entropy and a nonincreasing error allowance tending to zero, the exact ordinary-time test at order `k` is

```text
sum over j >= 0 of e(2^j - 1)^k = infinity.
```

For instance an allowance of `(1 + log(t+1))^(-gamma)` works up through order `k` precisely for positive `gamma <= 1/k`. The construction works for every randomizer, including individual outcomes of probability zero.

## Where to look

- Sections 2 and 3 set out the coupling lower bound and the embedding with bounded lookahead.
- Section 4 allows a budget for missed observations and a lower bound on how many observations must be kept. The existence criterion uses the pointwise minimum. An explicit example shows why the two separate criteria can give the wrong answer.
- Section 5 and Appendices E and F compute separation lengths by assignments and give exact formulas for circuits sharing a vertex. The formula for arbitrary circuit lengths in a short window includes examples where the upper bound from one vertex is strict.
- Section 6 addresses several translates of the same point. Its prescribed-distance estimate uses the linked companion preprint in the bibliography.
- Section 7 proves a uniform finite-pattern approximation result and computes the sampled Bowen and packing rates. Those rates can differ even in every relatively open piece of the constructed set.

## Reproduce the finite checks

Use Python 3.10 or newer with the standard library. Run from the root of this repository with assertions enabled.

```sh
python -I -B verify.py
```

The verifier checks the manifest, runs each program in a fresh process and compares its printed output to the corresponding [saved output](outputs). The programs require no network access. To inspect a single calculation, for example, run `python -B circuits.py`.

| Program | Calculation |
| --- | --- |
| [gauges.py](gauges.py) | Least feasible counting functions and prefix thresholds |
| [cover.py](cover.py) | Product covers, hitting times and alternating budgets |
| [capacity.py](capacity.py) | Weighted assignments, dual bounds and simultaneous trajectories |
| [reset.py](reset.py) | Balanced dictionaries and trailing-length upper bounds |
| [circuits.py](circuits.py) | Trace formulas, independent counts of closed walks and a strict upper bound |
| [short.py](short.py) | Cyclic lists of circuit visits and comparisons with optimal assignments |

The finite examples test identities and constructions. The convergence arguments and claims about infinite sequences depend on the proofs in the paper.

## Building the PDF

Run `pdflatex -no-shell-escape tracking.tex` three times with an up-to-date LaTeX distribution. The figures are drawn in TikZ. The document has no external image dependencies. The manifest identifies the distributed files. A local PDF build can differ in font data, metadata and timestamps.
