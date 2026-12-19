# Proof audit

This self-audit accompanies the December 2026 preprint. It separates the arguments for infinite objects from finite numerical checks. No experimental result establishes a convergence criterion.

## Scope and quantifiers

1. The alphabet is finite and the source shift is one-sided, mixing and of positive entropy. The finite circuit problem is separately stated for strongly connected graphs, including periodic ones.
2. The initial exception in the tracking bound is uniform in the input. This permits a fixed prefix in any specified nonempty open set. The coin outcome is sampled once for an entire orbit.
3. Agreement and separation use their own sequences of successful endpoints. Fixed finite offsets are applied to the outputs. Invariance additionally permits several translates of the same output.
4. Budgets are integer-valued, nondecreasing, unbounded and at most the identity. The argument tolerates zero initial values and arbitrary jumps. All estimates involving division by a budget concern sufficiently large indices.

## Lower bound

5. On any increasing list of coordinates, every fixed sufficiently large stride gives a uniform upper bound below one on the conditional probability of a specified next letter. The proof uses the primitive Markov presentation and positivity of two first-symbol probabilities.
6. Counting small binary error masks and their possible replacements gives a uniform exponential upper bound on a sparse Hamming ball. Averaging the coupling errors on an ordinary block then excludes every atom of the output.
7. An input is compared to a different copy's output, which is independent of that input. Summability of the resulting small-ball probabilities suffices. There is no independence hypothesis between time blocks.
8. The last completed threshold before a successful endpoint controls the budget strictly from above by twice that threshold. The chosen half-block starts no earlier than the preceding threshold. Its length is at least half the current threshold, including at odd integers.
9. After applying the triangle inequality all error events refer only to their own copies. This is where the product of the probabilities and the exponent of the series enter.

## Construction

10. A path uses the original states at both endpoints and leaves room for a fixed bridge on each side. The initial bridge has the same lookahead. In the higher block presentation the original state itself needs the memory length minus one extra symbols.
11. The subsequence on any fixed stride still has divergent total cost by monotonicity. Checking the allowance at the right endpoint suffices throughout an interval.
12. Depths are rounded up. A cylinder has mass greater than half the desired per-label budget. Intervals with depth larger than the start time have summable product volume because the starts are strictly increasing.
13. The product boxes can cover the entire randomizer power. An uncovered set at a finite step contains a full box at the next depth. The boxes are disjoint until coverage, and the divergence precludes an infinite sequence of such choices. This includes every individual outcome.
14. For a fixed input, at most one cylinder per label can be selected on an interval. The probability bound is a union bound and needs no independence of these events.
15. A separate path per distinct label compensates its offset. Every fixed finite tuple has distinct prefix labels from some stage onward. Agreement, separation and dense-word visits can be handled by separate tasks.
16. At most the left threshold plus bounded bridge margins, the stage number and the window length can fail. The budget grows by a factor at least two per threshold step. The fixed tuple and fixed test are considered before the stage tends to infinity.

## Universal sampling

17. The backward maximum starts at zero, has increments zero or one and is dominated eventually by every feasible counting function. The doubling estimate uses the floor before taking the maximum.
18. The adverse subsequence contains the whole failure set and the half-target count. It can be chosen separately for each tuple. This proves the reduction without assuming a countable family of subsequences.
19. Necessity compares the square by composition of one hitting function with the hitting function of the minimum. Sufficiency uses a finite stride depending on the dyadic lower bound. Neither direction needs a regular-variation assumption.
20. The squares and cubes example separates a tuple-level assertion from the existence criterion. The complementary-count example has at most one joint threshold per epoch and at least a constant times the logarithmic epoch width in each active individual epoch.

## Separation

21. Repeating a finite configuration gives rational transition frequencies. Adding diagonal slack gives row and column sums one, including where legal loops have positive weight. Alternating-cycle rounding changes only fractional entries and never decreases the weight.
22. For observations shorter than the shift memory the test uses distinct initial words on a simultaneous graph of longer blocks. The assignment formula itself requires sufficient memory.
23. Ordinary time gives long consecutive successful runs by the sublinear failure count along selected prefixes. Centering these runs gives a two-sided witness. This lower bound is asserted only when the full calendar is present.
24. Commutation balances the selected dictionary. The trailing-length weights telescope on all balanced sets. An omitted word contributes zero under the stated return condition.
25. In formula (6) the interval of walk lengths has exactly m integers, all below n. Only the distinguished circuit can be repeated between visits to the common vertex. The proof also covers a trivial walk when m equals n, and a word avoiding the vertex can close by the rest of its circuit and extra distinguished turns.
26. In formula (9), a long traversal is identified at departure and can occur only once. A short traversal reveals the next first edge. The window cannot reveal another choice because its edge length is at most twice the minimum circuit length. The constructed walks distinguish internal starting positions as well as departures.
27. A repeated label receives a single path. Offsets on different labels are first made distinct by disjoint translates of a finite range. A fixed point supplies agreement. The prescribed-distance upper bound for unrestricted offsets is taken from the companion preprint identified in the bibliography.
28. On an infinite invariant scrambled set, two periodic points cannot coexist and two points eventually reaching one fixed point cannot separate indefinitely. Thus an infinite orbit supplies all required offset tests.

## Information and entropy

29. A cylinder of positive coin mass lies in the preimage of any nonempty relatively open piece. Conditioning on it costs its reciprocal probability. Changing a finite input prefix permits extension of every pattern with uniformly sublinear error.
30. A deterministic map of patterns is obtained by taking a representative within the expected distance for each pattern. Its fibers fit in uniform Hamming balls. This proves the partition-sum estimate for all weights with a common Hamming Lipschitz constant.
31. At a fixed observation scale the coordinate union has between N and rN sites. The Baire argument uses countable covers of an open subset of the compact image. A dense member in a relatively open piece meets all the cylinders used there.
32. The Bowen bound counts observation words rather than assuming that overlapping windows are independent. An anchor point suffices by pair agreement. Arbitrarily late covers have exponentially summable total cost for every positive exponent.

## Reproducible checks

The [verification program](verify.py) compares all six programs with the [recorded outputs](outputs). It checks the manifest first. The circuit tests include direct assignments, explicit cyclic walks and counts with a marked return. The series and density arguments rely on the written proofs. External mathematical review and formal verification remain open.
