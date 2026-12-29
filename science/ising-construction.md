# A logarithmic strip with smooth word counts

[Model](README.md) · [One-letter swaps](word-swaps.md) · [Finite example](../learning/BRIDGE.md)

The task is to realize a broad distribution of word lengths with small **one-step** differences. A large ordered magnet can put weight on two far-separated lengths and still leave every intermediate length empty. We combine magnets of several sizes and a set of independent sites. We will keep the number of disagreeing edges in each magnet fixed during every swap, so any energy stored in those edges cancels exactly.

## The local cells

Each site in a rectangle has a spin $`\sigma_v=\pm1`$ and $`k(k+1)`$ internal states. Fix signs $`\eta_v=\pm1`$ as part of the Hamiltonian. The product $`\eta_v\sigma_v`$ selects an on-site energy table. Each word costs the sum of the gaps of its letters.

| Table | States available | Length distribution at the critical temperature |
| --- | --- | --- |
| A, product positive | k copies of the empty word and one copy of each ordered pair | Zero with probability k/(k+1), two otherwise |
| B, product negative | k+1 copies of each single letter | Always one |

Each table has $`k(k+1)`$ states and partition sum $`k+1`$. Indeed, the total Gibbs factor of the ordered pairs is $`(\sum_i p_i)^2=1`$. Give every nearest-neighbor edge within the rectangle energy $`K\ln(2)/\beta`$ for disagreement and zero otherwise. Use free boundaries and a fixed sufficiently large integer $`K`$.

The spin marginal is the zero-field Ising distribution with weight proportional to $`2^{-Kh}`$ for $`h`$ disagreeing edges. The signs used in the tables do not change it. Conditional on the spins, all local words are independent.

Concatenate local words in a fixed site order. For fixed spins and local lengths compatible with a prescribed word, the cuts into substrings are unique, and each substring has as many copies as any other of that length. Summing over all cuts and spins at fixed wall count therefore gives a multiplicity independent of the letters. The same reasoning applies to several rectangles with the vector of their individual counts fixed, including additional empty-or-single-letter sites. This proves the [counting condition](word-swaps.md#the-counting-condition).

## Geometry and budget

Set $`w=\lceil B\log N\rceil`$. For each $`j=0,\ldots,J_*`$, use $`r`$ disjoint rectangles of width $`w`$ and length $`w2^j`$. The constants $`B,r`$ will be fixed independently of $`N`$. Place rectangles end to end, setting the couplings across their ends to zero. Choose the largest $`J_*`$ for which these rectangles occupy at most half the site budget. For sufficiently large $`N`$ the areas satisfy

```math
m_j=w^2 2^j,\qquad
m_0=w^2,\qquad m_{J_*}=\Theta(N).
```

Indeed the occupied area is between $`r m_{J_*}`$ and $`2r m_{J_*}`$, and one more scale would exceed half the budget. Fill the remaining full columns with independent empty-or-single-letter cells, reserving one site for the [dephasing control](word-swaps.md#one-joint-unitary). There are $`n_0=\Theta(N)`$ independent fair length bits. Any unused end sites may be inert. All auxiliary site dimensions divide $`2k(k+1)`$, so identical padding copies give a common site dimension if desired. Every term has norm at most the larger of twice the largest gap and the fixed edge energy.

## Order inside a rectangle

Let a rectangle have area $`m`$. Trim a border of thickness $`\lfloor w/4\rfloor`$ to leave a central rectangle $`I`$ of area at least $`m/4`$. Its magnetization $`M=\sum_{v\in I}\sigma_v`$ satisfies

```math
\mathbb E M^2\ge c m^2
```

uniformly over all the rectangles in the design. Here is a finite-volume contour argument.

Take any two sites in the interior rectangle and a simple lattice path between them inside it. If the two spins differ, the path crosses an odd number of domain walls. In the dual grid, give every boundary edge its own exterior leaf. Each internal plaquette has even disagreement degree. Splitting trails at repeated vertices decomposes the wall edges into simple cycles and simple boundary-to-boundary paths. Some component crosses the chosen primal path oddly.

A specified component with $`l`$ edges has probability at most $`2^{-Kl}`$. Its crossed primal edges are precisely a cut. Flipping the spins on one fixed side is injective, removes the energy of all those edges and leaves the other edge energies unchanged. A cycle with odd intersection surrounds one of the two sites. Its possible starting edges number at most $`C l^2`$, since it comes within distance at most $`l`$ of that site. After the first directed edge there are at most three choices per step. A boundary path that meets the interior must have length at least $`w/5`$ for large $`w`$, and there are at most $`Cm`$ starting edges. A union bound gives disagreement probability at most

```math
 C\sum_{l\ge1} l^2(3\,2^{-K})^l
 + Cm\sum_{l\ge w/5}(3\,2^{-K})^l .
```

Choose $`K`$ large, then $`B`$ large. Since $`m\le N`$, this expression is below one quarter. Summing the resulting correlations over ordered pairs proves the bound on $`M`$.

Now draw a wall count $`h`$ from its thermal law and two independent spin configurations conditional on that **same** count. Each conditional mean magnetization vanishes by spin reversal. Consequently

```math
\mathbb E(M-M')^2=2\mathbb E M^2.
```

The difference is bounded by $`2m`$. Splitting its second moment at a sufficiently small fixed fraction of $`m`$ gives constants $`c_0,c_1>0`$ such that

```math
\Pr\bigl(|M-M'|\ge c_0m\bigr)\ge c_1 .
```

Only the probability averaged over the common count is asserted. Some fixed counts need not support long-range order.

## Turning order into a bound on Fourier modes

For each rectangle independently, draw a bias $`u`$ uniformly on $`[-1,1]`$ for the purpose of selecting its Hamiltonian. In $`I`$ draw independent signs of mean $`u`$ conditional on this bias. Outside $`I`$, use fixed positive signs. The thermal spin law and its wall count are independent of these choices.

Write $`\phi_{h,\eta}(t)`$ for the conditional characteristic function of the block's word length. We show that for some fixed $`A>0`$ and $`\rho\lt1`$,

```math
\mathbb E_{h,\eta}|\phi_{h,\eta}(t)|^2\le\rho
\quad\text{if}\quad A/m\le |t|\le\pi/2 .
```

The characteristic factors of the two tables are

```math
a=\frac{k+e^{2it}}{k+1},\qquad b=e^{it}.
```

Expand the squared modulus with the two spin configurations above. Condition on both and average their shared signs at fixed $`u`$. For spins that differ, the two possible site factors are $`a\overline b`$ and its conjugate. Averaging the sign gives either

```math
z(u)=\cos t-i\lambda u\sin t,
\qquad \lambda=\frac{k-1}{k+1},
```

or its conjugate, according to which spin is positive. Pair off conjugate factors. The remaining power is $`z(u)^d`$ or its conjugate, with $`d=|M-M'|/2`$. The canceled pairs give $`|z(u)|^{2s}`$ for some integer $`s\ge0`$.

Equal spins also matter. Each such site gives a nonnegative affine interpolation between $`|a|^2`$ and one. Their product is log-concave in $`u`$ and bounded by one, hence unimodal with total variation at most two. The paired factor $`|z(u)|^{2s}`$ is monotone on each half-interval and has variation at most two. Their product $`F`$ is bounded by one with variation at most four by the product inequality. Factors outside the interior are independent of $`u`$ and bounded in modulus by one.

An antiderivative of the unpaired power is

```math
\frac{z(u)^{d+1}}{-i\lambda(d+1)\sin t}.
```

Integration by parts against $`F`$ bounds the modulus of the uniform average by $`3/(\lambda(d+1)|\sin t|)`$, including the endpoints. On the large-difference event this is at most one half for $`A`$ large enough, using $`|\sin t|\ge 2|t|/\pi`$ on the stated range. Elsewhere the modulus is at most one. Thus one can take $`\rho=1-c_1/2`$.

This estimate uses the common bias within a rectangle. Replacing that bias by fresh independent unbiased signs at each site would discard the oscillation in $`u`$ that turns magnetization differences into suppression at frequencies of order $`1/m`$.

## Combining the scales

Let $`P_{h,\eta}`$ now denote the total length law conditioned on the vector of wall counts, with characteristic function $`\phi`$. Counts and designs of distinct rectangles are independent. Their squared factors therefore multiply in expectation. Choose $`r`$ so that $`\alpha=-r\log_2\rho>3`$. For $`|t|\le A/w^2`$,

```math
\mathbb E_{h,\eta}|\phi(t)|^2
 \le C(1+N|t|)^{-\alpha}.
```

Indeed every scale with $`m_j\ge A/|t|`$ contributes at most $`\rho^r`$. When any scale qualifies, their count is at least $`\log_2(m_{J_*}|t|/A)`$. When none qualifies, the right side can be made at least one by a fixed choice of $`C`$.

On the rest of the Fourier circle, $`A/w^2\le |t|\le\pi`$, the independent length bits alone bound the squared modulus by $`\cos^{2n_0}(t/2)\le e^{-cNt^2}`$. This covers possible parity peaks near $`\pi`$. Their contribution to the integral below is smaller than any inverse power of $`N`$ because $`w=O(\log N)`$.

Write $`D_l=P_{h,\eta}(l)-P_{h,\eta}(l-1)`$. Parseval's identity for this finite sequence gives

```math
\begin{aligned}
\mathbb E\sum_l D_l^2
 &=\frac1{2\pi}\int_{-\pi}^{\pi}
     |1-e^{it}|^2\,\mathbb E|\phi(t)|^2\,dt\\
 &\le C N^{-3}\int_0^\infty
        \frac{x^2}{(1+x)^\alpha}\,dx + o(N^{-3})\\
 &=O(N^{-3}).
\end{aligned}
```

Length lies between zero and $`2N`$. Applying Cauchy–Schwarz to at most $`2N+2`$ differences and then Jensen's inequality gives

```math
\mathbb E_{\eta,h}\frac12\sum_l|D_l|=O(1/N).
```

This is precisely the average [channel error](word-swaps.md). A single fixed sign assignment attains at most the average. To select one deterministically one can enumerate sign assignments and minimize the conditional shift distance averaged over wall counts. These are finite counts with rational thermal weights because every letter sum is one and each wall contributes $`2^{-K}`$. No signs are drawn during operation.

## What the construction achieves

The bath is a collection of disconnected, commuting, nearest-neighbor rectangles and independent sites on one strip. The global unitary may reorganize many spins in each move. The proof supplies an equilibrium resource bound, with no efficiency bound for selecting the signs, preparing the Gibbs state or implementing the permutation. The lower bound permits a larger class of Hamiltonians and still requires logarithmic width. Together the results give the [threshold in order](README.md).
