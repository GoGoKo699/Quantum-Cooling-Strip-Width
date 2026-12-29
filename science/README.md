# The minimum width of a cooling bath

[Overview](../README.md) · [Statistical mechanics](strip-converse.md) · [Channel](word-swaps.md) · [Construction](ising-construction.md)

## A reversible population exchange

Take a system with a unique ground state of energy zero and $`k\ge2`$ excited labels of positive gaps $`\Delta_i`$. Gaps can coincide or have irrational ratios. Fix the inverse temperature $`\beta`$ by

```math
p_i=e^{-\beta\Delta_i},\qquad
\sum_{i=1}^k p_i=1 .
```

There is a unique such positive inverse temperature by monotonicity. The system Gibbs state puts half its mass on the ground state and half on the excited subspace. We call this the critical point for the **star cooling channel**, following the [branching model](https://github.com/GoGoKo699/Thermal-Bath-Branching-Cost/blob/93aad2d4d0cbc57189c5acfc42aafa163711769e/science/model.md). This use of criticality refers to the balance of the two sector weights. The Ising blocks used later are in a low-temperature ordered regime.

Let $`\Pi`$ project onto the excited subspace. The target is

```math
\begin{aligned}
\Phi(X)
 &=\mathrm{Tr}(\Pi X)\,|0\rangle\langle0|\\
 &\quad+\langle0|X|0\rangle
  \sum_i p_i|i\rangle\langle i|.
\end{aligned}
```

Every excited input, including a superposition, must be cooled. A ground input must produce the indicated excited mixture. All coherences are discarded. The Gibbs state is fixed. In particular the task differs from unconditionally resetting a system to its ground state.

## Physical resources

Use at most $`N`$ bath sites on an open square-lattice strip of width at most $`w`$. Length is free subject to the site budget. Each site has dimension at most $`d`$. The bath Hamiltonian is a sum of one on-site term per site and one bond term per nearest-neighbor pair, each of operator norm at most $`J`$. Terms can be zero, inhomogeneous and noncommuting. Vacant sites can be treated as trivial sites. The bath starts independently in the normalized Gibbs state $`\gamma_B=e^{-\beta H_B}/Z_B`$.

Apply one global unitary commuting with $`H_S+H_B`$, with identities understood, then discard the bath. There is no extra work supply, pure ancilla, external randomness, fresh bath, postselection or feedback. The control and the bath design may depend on the known gaps and temperature. We count sites and width. Equilibration time, control locality, precision costs and implementation time are outside this model.

The error of the resulting channel $`\mathcal T`$ is $`\varepsilon=\|\mathcal T-\Phi\|_\diamond/2`$. Equivalently this is the largest trace distance of the two outputs on joint states with an untouched reference of system dimension. Let $`e(N,w)`$ denote the infimum under the given caps. All system parameters, $`d`$ and $`J`$ are fixed before taking $`N`$ large.

## Width theorem

For any fixed finite caps there are positive constants such that

```math
e(N,w)\ge\max\left\{\frac{c}{N},
 \frac{c}{1+\sqrt{Nw}\,e^{Cw}}\right\}.
```

For attainment it suffices to allow $`d=2k(k+1)`$ and a fixed $`J`$ large enough to cover twice the maximum gap and the fixed disagreement energy in the construction. Under these caps or larger ones,

- For each fixed positive width, $`e(N,w)=\Theta(N^{-1/2})`$.
- A width $`\lceil B\log N\rceil`$ suffices for $`e(N,w)=\Theta(1/N)`$ with some fixed $`B`$.
- Any width sequence with $`e(N,w)=O(1/N)`$ must have $`w=\Omega(\log N)`$.

Logarithms are natural unless a base is indicated. The result determines the **order** of the requisite width. The coefficient of the logarithm and the detailed optimum at intermediate widths remain open. The upper bound allows multiple disconnected rectangles on a strip and a design that changes with size.

## How the arguments meet

1. [The converse](strip-converse.md) tests the channel on an excited Gibbs mixture. To absorb its random gap reliably the bath needs energy fluctuations of order its volume. Grouping columns turns finite-temperature chain clustering into a quantitative width bound.
2. [The word construction](word-swaps.md) gives a sufficient condition stronger than large fluctuations. The energy of a stored ordered string must admit a one-letter insertion and the reverse move with nearly equal counts. The resulting error is an average one-step total variation distance.
3. [The Ising rectangles](ising-construction.md) supply those counts. Their spin marginal orders on the strip while local internal states store strings. The proof conditions on the edge energies actually kept fixed by the unitary.
4. [A finite example](../learning/BRIDGE.md) shows why the last step needs fine control even if a distribution is broad. [Tests](../verification/README.md) reconstruct the microscopic exchanges. [Related work](../references/RELATED_WORK.md) separates imported results from this width theorem.
