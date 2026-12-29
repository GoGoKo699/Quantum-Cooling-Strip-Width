# Quantum cooling on a narrow strip

**How wide must a local thermal bath be to cool every state in an excited subspace with error proportional to the inverse bath size?** For a bath of N spins, logarithmic width is necessary and sufficient. At fixed width the best error is of order $`1/\sqrt N`$.

The system has one ground state and at least two excited levels. At the chosen temperature the ground and the excited sector have equal Gibbs probability. The ideal operation cools any excited input to ground and sends a ground input to the conditional thermal mixture of excited levels. A reference can remain entangled with the input. Error means half the diamond distance of the whole channel.

| Geometry of the equilibrium bath | Optimal error or requirement |
| --- | --- |
| Any fixed strip width, including a chain | $`\Theta(N^{-1/2})`$ |
| A sufficiently large constant times log N in width | $`\Theta(1/N)`$ |
| Any strip attaining error at most a constant times 1/N | Width at least a positive constant times log N |

The bath has bounded local dimension and bounded nearest-neighbor interactions. The construction uses fixed bounds large enough for the chosen system. A **global energy-conserving unitary** acts once and the bath is discarded. The width restriction concerns the equilibrium Hamiltonian. The theorem puts no time or locality limit on the joint operation.

## What makes the improvement possible?

Every incoming excitation needs a bath state at exactly the right energy. A narrow strip has too little thermal energy variance. Increasing the variance alone can still leave a bath with two widely separated peaks and no matching energy levels.

The construction assigns the excitation labels to letters. Absorbing an excitation adds one letter to a stored word. Ising rectangles of several lengths broaden the distribution of the number of letters. Independent sites fill in the gaps between neighboring lengths. A single permutation then pairs almost all states with the required partners, even when the system gaps are incommensurate.

## Read and reproduce

- [Model and width theorem](science/README.md) gives the exact task and the assumptions on the local terms.
- [Lower bound](science/strip-converse.md) connects energy-shell rank to finite-temperature correlations.
- [One-letter swaps](science/word-swaps.md) and [Ising design](science/ising-construction.md) give the channel and its realization.
- [Worked example and source bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md) offer a study route.
- [Related work](references/RELATED_WORK.md) and the [bibliography](references/references.bib) identify the earlier dimension law and the clustering theorem.

Run the [exact finite checks](verification/README.md) from the repository root with Python 3.10 or newer.

```sh
python3 -B -m unittest discover -s verification -v
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
