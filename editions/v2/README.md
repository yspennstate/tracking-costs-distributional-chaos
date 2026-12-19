# The cost of tracking in distributionally chaotic sets

Suppose a copying rule uses independent coin tosses and the probability
of a wrong letter at time $t$ must be at most
$e_t=(1+\log(t+1))^{-2/5}$. Can two distinct copies agree on nearly all
windows along some prefixes and separate on nearly all windows along
others? What if the rule must also work for triples?

[Read the paper](tracking.pdf) · [LaTeX source](tracking.tex) · [Notation map](tracking.notation.json) · [Zenodo](https://doi.org/10.5281/zenodo.25423850)

## A threshold between two and three

In a mixing shift of finite type with positive entropy, when every time
is observed, the criterion for all groups of sizes two through $k$ tests
the sum of $(e_{2^j-1})^k$ over $j\ge 0$. The sum must diverge.
For this example the terms are

$$
(1+j\log 2)^{-2k/5}.
$$

At $k=2$ the exponent is $-4/5$ and the sum diverges. At $k=3$ it is
$-6/5$ and the sum converges. A single rule can meet the requirement
for every pair, but no such rule can also meet it for every triple.

Sections 2 and 3 prove the two directions. Section 4 asks how the answer
changes when observations can be missed. Sections 5 and 6 study how long
a window must be to detect separation.

## Checking the examples

The [guide to the programs](../../README.md) matches each calculation to
its source and saved output. To build the paper, run
`pdflatex -no-shell-escape tracking.tex` three times in this directory.
