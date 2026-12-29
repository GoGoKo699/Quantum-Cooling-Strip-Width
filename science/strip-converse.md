# Why a narrow bath cannot cool at inverse volume

[Model and theorem](README.md) · [Matching channel](word-swaps.md) · [Sources](../references/RELATED_WORK.md)

A global control can reorganize a whole energy eigenspace. It cannot increase the dimension of that eigenspace. This fact turns a channel requirement into a statement about thermal fluctuations. We then use the geometry of the bath only once, to bound those fluctuations.

## Count the incoming directions

Write $`m(E)`$ for the multiplicity of bath energy $`E`$, zero away from its finite spectrum. Denote the bath energy law by $`P(E)=m(E)e^{-\beta E}/Z_B`$ and the law of an incoming excitation gap by

```math
\nu=\sum_{i=1}^k p_i\delta_{\Delta_i}.
```

Criticality makes this a probability measure. Test the device on the excited mixture with probabilities $`p_i`$. Every incoming basis vector in the shell of total energy $`E`$ has the **same** weight $`e^{-\beta E}/Z_B`$. The incoming rank in that shell is $`a(E)=\sum_i m(E-\Delta_i)`$. Only $`m(E)`$ mutually orthogonal directions in that shell have ground output.

These projections can overlap in trace by at most the smaller rank, even after any unitary within the shell. An excited outcome is a certain error on this input. The [energy-shell argument](https://github.com/GoGoKo699/Thermal-Bath-Branching-Cost/blob/93aad2d4d0cbc57189c5acfc42aafa163711769e/science/forest-converse.md) therefore gives

```math
\begin{aligned}
\varepsilon
&\ge \sum_E \frac{e^{-\beta E}}{Z_B}
       \bigl(a(E)-m(E)\bigr)_+\\
&=\mathrm{TV}(P*\nu,P).
\end{aligned}
```

Here $`x_+=\max(x,0)`$ and total variation is half the sum of absolute mass differences. The sum includes shifted energies missing from the original spectrum. The equality follows because both laws have total mass one. It requires no common lattice of energies.

## A fluctuation bound

Write $`a=\min_i\Delta_i`$ and let $`\sigma`$ be the standard deviation of bath energy. On a half-line ending at $`x`$, the two probabilities differ by at least $`P((x-a,x])`$, since every shift is at least $`a`$. Chebyshev's inequality puts at least three quarters of the mass within two standard deviations of the mean. At most $`2+4\sigma/a`$ half-open intervals of length $`a`$ cover this closed interval, including the point-mass case. Hence

```math
\varepsilon\ge\frac{3a}{8a+16\sigma}.
```

Bounded-degree local terms of norm at most $`J`$ give $`\|H_B\|\le 3JN`$ on the square grid. This already forces error at least of order $`1/N`$.

A large variance alone cannot certify a good bath. For example, put weight one half at zero and one half at an energy above all gaps. Neither of the shifted atoms can land on an original atom. The rank bound gives error one however far apart the two peaks are. Equal masses can be realized with one ground vector and $`D`$ upper vectors at energy $`\ln(D)/\beta`$. This example concerns the spectral test, without a strip restriction.

## Correlations along a strip

Here is the needed finite-chain consequence of [Kimura and Kuwahara, Theorem 1](https://arxiv.org/pdf/2403.11431#page=6). In a chain of arbitrary finite-dimensional sites, normalize the nearest-neighbor interaction so the sum of norms incident on a site, including its field, is bounded by a fixed constant. For Hermitian unit-norm observables on disjoint intervals at distance $`R`$ and inverse temperature $`b`$, we use

```math
|\mathrm{Cov}(A,B)|
 \le C\exp\!\left(-c\sqrt R\,e^{-Cb}\right).
```

Constants here and below may increase from line to line. There is no translation-invariance assumption. Only the ordinary covariance of observables on disjoint supports is needed.

**Uniformity when a column becomes one site.** The dimension of this site grows with width, so a bound with arbitrary chain-dependent constants would not suffice. In [the source's setup](https://arxiv.org/pdf/2403.11431#page=4), Eqs. (3)–(8), the interaction order is at most two. Take the decay envelope to be one at zero, a fixed positive value below one at unit distance, and zero beyond. Adjust the uniform incidence bound by a constant factor. Both tail sums in (5) for positive distances have fixed constants. The source uses a positive exponent in the Gibbs state. Replace each physical term by its negative plus its norm times the identity, doubling the norm bound at most and leaving the normalized state unchanged.

For clarity, one can read the required constants directly from [Eqs. (156)–(158)](https://arxiv.org/pdf/2403.11431#page=25). Their affine temperature factors have coefficients depending only on the interaction bound, order and decay-sum constant by (8). The truncation length can be fixed at two, with zero discarded interaction. Retaining the exponential alternative in (158), the two remaining contributions are bounded by

```math
\begin{aligned}
 & C\exp\!\left[C m(1+b)-c\ell/(1+b)\right],\\
 & 6\exp\!\left[-m e^{-C(1+b)}\right].
\end{aligned}
```

Here $`m`$ counts separated cuts, and their spacing $`\ell`$ is of order $`R/m`$. These are norm estimates, with no factor counting states of one site. For large $`\sqrt R/(1+b)`$, choose $`m`$ of order $`\eta\sqrt R/(1+b)`$ for a sufficiently small fixed $`\eta`$. Integer spacings can be rounded down inside the interval, keeping $`\ell`$ greater than the interaction cutoff. The first exponent is bounded above by a negative constant times $`\sqrt R`$ and the second by $`-c\sqrt R e^{-C'b}`$. For bounded $`\sqrt R/(1+b)`$, the elementary bound two suffices after increasing the prefactor. The sign of either observable can be reversed. This justifies the displayed absolute bound uniformly over column dimensions.

## Summing the thermal fluctuations

Group each column into one chain site. There are at most $`w`$ on-site terms, $`w-1`$ vertical bonds and $`2w`$ incident horizontal bonds per column. Divide the grouped Hamiltonian by $`4Jw`$ for positive $`J`$ and take $`b=4Jw\beta`$. This leaves the physical Gibbs state unchanged. Empty or short end columns cause no increase. The zero-Hamiltonian case already follows from the fluctuation bound.

Expand the variance of the original Hamiltonian into covariances of its individual terms. For any one term there are at most $`Cw`$ terms per column distance, including touching supports where we use $`2J^2`$. Summation of the correlation bound costs at most $`C e^{Cw}`$ over distances, by comparison with the integral after substituting $`u=\sqrt R`$. Thus

```math
\begin{aligned}
\sigma^2 &\le C N w e^{Cw},\\
\varepsilon &\ge
  \frac{c}{1+\sqrt{Nw}\,e^{Cw}}.
\end{aligned}
```

At fixed width this excludes error smaller in order than $`N^{-1/2}`$. For error at most $`C_0/N`$, the same inequality forces $`w e^{C'w}\ge c'N`$ for large $`N`$, hence $`w=\Omega(\log N)`$. This proof allows noncommuting interactions, arbitrary inhomogeneity and unrestricted energy-preserving control. It establishes a necessary width order. The [construction](ising-construction.md) must also provide exact resonances at that width.
