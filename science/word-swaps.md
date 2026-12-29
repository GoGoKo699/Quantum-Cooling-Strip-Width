# Cooling as a shift by one letter

[Theorem](README.md) · [Converse](strip-converse.md) · [Ising realization](ising-construction.md)

An excitation with energy $`\Delta_i`$ can be recorded in the bath by adding the letter $`i`$ to a string. A bath made only of one copy of each permitted string illustrates this rule in [Thermal Bath Branching Cost](https://github.com/GoGoKo699/Thermal-Bath-Branching-Cost/blob/93aad2d4d0cbc57189c5acfc42aafa163711769e/science/construction.md). To implement it on a strip we need many copies, with multiplicities determined by the local Hamiltonian.

## The counting condition

Suppose a bath basis is grouped by an index $`h`$ and an ordered word $`y`$ on the $`k`$ excitation labels. For every word of length $`l`$ the basis has exactly $`d_{h,l}`$ copies, indexed by $`r`$. Zero is allowed. Their common energy is

```math
E_0(h)+\sum_{j=1}^l \Delta_{y_j}.
```

The empty word costs only the first term. The index $`h`$ will specify counts of disagreeing edges. It is an internal label of bath basis states. No observation of it is needed.

A word contributes the Gibbs factor $`\prod_j p_{y_j}`$ after removing the common factor for $`h`$. Summing over all words at any length gives $`(\sum_i p_i)^l=1`$. Thus the conditional length distribution, for indices of positive mass, is

```math
P_h(l)=\frac{d_{h,l}}{\sum_s d_{h,s}}.
```

Treat this law as zero outside its support. Let $`\delta_h`$ be its total variation distance to the same law shifted up one step.

## One joint unitary

First include one zero-energy cell of dimension $`k+1`$ in the budget. Its Gibbs state is uniform on labels $`s=0,\ldots,k`$. Apply the controlled phase $`\exp(2\pi i sj/(k+1))`$ to system label $`j`$ under control of that cell. Its eventual discard implements complete dephasing in the specified basis, even in degenerate excited spaces.

Within each $`h`$, transpose the following pairs for every excitation $`i`$ and every word $`y`$ of length $`l`$.

```math
|i,y,r\rangle\ \longleftrightarrow\
|0,iy,r\rangle,\qquad
1\le r\le\min(d_{h,l},d_{h,l+1}).
```

Fix every unpaired vector. A nonempty word has a unique first letter, so the swaps are disjoint. Prepending the letter absorbs exactly the required energy. Accidental degeneracies or irrational gap ratios leave the pairing unchanged. The product of this permutation and the phase control is a single energy-conserving unitary.

For any excited input label, the probability of moving to ground conditioned on $`h`$ is

```math
\sum_l\min(P_h(l),P_h(l+1))=1-\delta_h.
```

For a ground input, the reverse move to label $`i`$ picks up its first-letter factor $`p_i`$. The untouched part stays in its input label. Writing $`\mathcal D`$ for complete dephasing, the implemented map is exactly

```math
(1-\delta)\Phi+\delta\mathcal D,
\qquad \delta=\mathbb E_h\delta_h .
```

The half-diamond error is **exactly** $`\delta`$. Convexity gives the upper bound even on joint inputs with a reference, and ground input separates the two component channels perfectly. Conditioning is only a way to sum probabilities. Every trial contributes.

## A chain already achieves the fixed-width optimum

Use independent sites, each containing one empty state and all single letters. The two alternatives have equal Gibbs mass. Their concatenation has the required multiplicities because a prescribed word of length $`l`$ can be placed at any $`l`$ of the sites. With $`N-1`$ such sites and one dephasing cell, length has the fair binomial law. For a unimodal integer law the positive differences telescope up to its largest mass, which is exactly the shift distance. Stirling's formula gives error asymptotic to $`\sqrt{2/(\pi(N-1))}`$. Together with the [strip bound](strip-converse.md) this settles every fixed width, even when optimizing over interacting baths.

The remaining challenge is to make a length distribution smooth over order $`N`$ sites while preserving this exact counting condition. The [multiscale design](ising-construction.md) produces the distribution with local interactions.
