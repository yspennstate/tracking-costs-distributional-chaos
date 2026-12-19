# The cost of tracking in\\distributionally chaotic sets

**Yitzchak Shmalo · second edition, 19 December 2026**

[Read the paper](tracking.pdf) · [LaTeX source](tracking.tex) · [Notation map](tracking.notation.json) · [First edition](../../tracking.pdf)

## Abstract

How accurately can one copy an arbitrary symbolic sequence if every tuple of distinct outputs must alternate between agreement and separation on sets of upper density one? For a mixing shift of finite type and a nonincreasing error bound $e_t\to0$, the exact test at order $k$ in ordinary time is divergence of $\sum_j e_{2^j-1}^k$. Necessity needs only a coupling with the Parry measure and agreement at scale one. Sufficiency gives a Lipschitz embedding with bounded lookahead and a bound conditional on every input. We allow a budget for missed observations and arbitrary subsequences subject to a lower counting bound. The price of imposing both conditions is determined by their pointwise minimum. We compute optimal separation lengths using directed cycles and obtain explicit formulas for bouquets of circuits. The constructed sets have zero Bowen entropy along the prescribed times and full local complexity on arbitrary finite sets of coordinates.

## This edition

The mathematics is that of the first edition. The paper is set in the traditional style, ends with a table of
notation linked to the sections and definitions, prints the full affiliation on the first page, and cites the
Math Brain paper by its DOI (10.5281/zenodo.24156239).

## Reproduction

Run `pdflatex tracking.tex` three times. Only standard LaTeX packages are used. The programs and recorded outputs in
the repository root reproduce the finite checks; the main README gives the commands.
