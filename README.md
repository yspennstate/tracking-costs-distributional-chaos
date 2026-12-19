# The cost of tracking in distributionally chaotic sets

How accurately can we copy a sequence if every pair of outputs must
sometimes agree almost everywhere and sometimes separate almost everywhere?

Start with two binary inputs, `000000…` and `111111…`. At any time
when the two copies agree, at least one of them is wrong. Now give
each input its own fair coin tosses. The set of outcomes on which a
copy is wrong can move from one time to the next. How small can its
probability be?

[Read the paper](editions/v2/tracking.pdf) · [LaTeX source](editions/v2/tracking.tex) · [Zenodo](https://doi.org/10.5281/zenodo.25423850)

## Pairs, triples and larger groups

Every input and coin sequence must give a distinct output. For every
group of two through $k$ outputs, the fraction of times with agreement
must approach one along some growing prefixes. Along other prefixes,
the fraction of times with separation must approach one. The prefixes
can depend on the group and window length. Agreement is
tested at every fixed window length. Separation uses a fixed length
at which the windows are pairwise distinct.

Write $e_t$ for the allowed probability of a wrong symbol at time $t$,
uniformly over inputs after a common starting time. In a mixing shift
of finite type with positive entropy, suppose $0 < e_t \le 1$ is
nonincreasing and tends to zero. When we observe at every time, the
requirement is possible exactly when

$$
\sum_{j=0}^\infty (e_{2^j-1})^k = \infty.
$$

For example, choose $e_t = (1 + \log(t+1))^{-2/5}$. At the sampled
times the summands decay like $j^{-4/5}$ for pairs and $j^{-6/5}$
for triples. The series diverges for pairs and converges for triples.
So this allowance works for every pair, while asking for every triple
is already impossible.

## Where to look

- Sections 2 and 3 set out the coupling lower bound and the embedding with bounded lookahead.
- Section 4 allows a budget for missed observations and a lower bound on how many observations must be kept. The existence criterion uses the pointwise minimum. An explicit example shows why the two separate criteria can give the wrong answer.
- Section 5 and Appendices E and F compute separation lengths by assignments and give exact formulas for circuits sharing a vertex. The formula for arbitrary circuit lengths in a short window includes examples where the upper bound from one vertex is strict.
- Section 6 addresses several translates of the same point. Its prescribed-distance estimate uses the [companion paper](https://github.com/yspennstate/distinct-windows-prescribed-distances/blob/main/editions/v2/windows.pdf) in the bibliography.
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

The [proof audit](AUDIT.md) explains the scope of the calculations. The finite examples test identities and constructions. The convergence arguments and claims about infinite sequences depend on the proofs in the paper.

## Building the PDF

Work in `editions/v2`. Run `pdflatex -no-shell-escape tracking.tex` three times with an up-to-date LaTeX distribution. The figures are drawn in TikZ. The document has no external image dependencies. The [manifest](SHA256SUMS) identifies the distributed files. A local PDF build can differ in font data, metadata and timestamps.
