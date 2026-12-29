# What changes when the bath has a geometry?

[Theorem](../science/README.md) · [Bibliography](references.bib) · [Educational bridge](../learning/BRIDGE.md)

## Finite thermal operations

[Scharlau and Müller, Lemma 8 and Theorem 9](https://arxiv.org/abs/1605.06092) use the available energy levels to constrain cooling an initially excited qubit. [Richens, Alhambra and Masanes](https://arxiv.org/abs/1702.03357) analyze finite-bath thermodynamic corrections, including the Gaussian energy approximation in their discussion of heat capacity. The [strip converse](../science/strip-converse.md) instead needs an exact overlap of discrete energy laws. Its variance bound follows from that overlap without a smooth-density or Gaussian approximation.

The [critical star channel and shell-rank test](https://github.com/GoGoKo699/Thermal-Bath-Branching-Cost/tree/93aad2d4d0cbc57189c5acfc42aafa163711769e/science) come from *Thermal Bath Branching Cost*. Its forest converse and prefix swaps give an unrestricted microscopic dimension cost exponential in inverse error at criticality. With bounded site dimension this already requires at least order 1/error sites. Its independent-bath comparison and the [spin-one analysis](https://github.com/GoGoKo699/Noncommuting-Charge-Cooling/blob/ad66bbe577f0d2072d6c02088af5936a4cb249a7/science/critical-spin-one.md) give a different benchmark on independent spin halves. They do not specify how to build the required spectrum with bounded local interactions on a strip.

Here every fixed-width bath, including those with noncommuting and inhomogeneous interactions, has a square-root obstruction. The new construction realizes the unrestricted order with a local equilibrium Hamiltonian. It uses repeated copies of each word, preserving each block's number of disagreeing edges. That additional restriction is what makes the conditional multiplicities, the whole Fourier circle and the parity correction important.

## Equilibrium fluctuations and usable energy levels

[Kimura and Kuwahara](https://doi.org/10.1007/s00220-025-05242-4) prove finite-temperature clustering in one-dimensional quantum spin systems. The [application here](../science/strip-converse.md#correlations-along-a-strip) uses the uniform interaction parameters and the finite-range estimate, with equation numbering from [the arXiv paper](https://arxiv.org/pdf/2403.11431). Growing column width becomes a growing effective inverse temperature. The summability estimate controls the variance of the original bath Hamiltonian, with no locality restriction on what the joint unitary may do.

[Abiuso et al.](https://doi.org/10.1088/2058-9565/ad37d3) investigate spin networks that enhance thermometric heat capacity. Their Sections 3.2–3.4 discuss the structure of a star chain and the strength of its couplings. Thermometry can benefit from two widely separated energies. The same two levels may have no transitions at the prescribed system gaps, giving unit cooling error. The [multiscale construction](../science/ising-construction.md) builds in the necessary exact matches.

For a different use of spectral smoothing, [Landauer Bath Threshold](https://github.com/GoGoKo699/Landauer-Bath-Threshold/blob/30deafc24a2b464af0991ed59ee86a12103243f1/science/bounded_gaps.md) studies mean-heat optimal erasure with a driven unitary and independent Gibbs qubits. Approaching a heat value allows approximate shifts. In the present problem every accepted permutation pair has exactly the same total energy. Locality in a [collision model](https://arxiv.org/abs/2505.10054) also means something different. Sequential small contacts constrain the control, whereas the present construction allows a global operation.

This comparison addresses the proof dependencies and nearby operational questions. It makes no claim about the minimum coupling strength or the optimal design under local dynamical control.
