# Thirty milestones from thermal weights to strip width

The first twelve steps join equilibrium, channels and spectral counting. The remaining eighteen follow two arguments that meet at the logarithmic width. Each entry gives a question, the connection to establish, prerequisites and a source. Section numbers refer to [Lostaglio's review and the bridge](BRIDGE.md).

## Background and preliminaries

### M01 What fixes the temperature?

Use the decreasing sum of excited Boltzmann factors to identify the unique balance point. It fixes the distribution of absorbed gaps.

**Prerequisites** None. [Model](../science/README.md#a-reversible-population-exchange) · [Review §I.B](BRIDGE.md#read-the-selected-sections)

### M02 What does the device do to ground input?

Compute the distribution of the reverse transition. This restores Gibbs invariance to the map that cools every excitation.

**Prerequisites** M01. [Model](../science/README.md#a-reversible-population-exchange) · [Review §II.A](BRIDGE.md#read-the-selected-sections)

### M03 Where can energy go?

Identify equal total-energy subspaces of the joint system. A conserving unitary can exchange states within each subspace.

**Prerequisites** M01. [Site budget](../science/README.md#physical-resources) · [Review §I.C](BRIDGE.md#read-the-selected-sections)

### M04 Why test entangled inputs?

Distinguish a correct transition table from a correct map on coherences. The target specifies both through a reference-safe channel.

**Prerequisites** M02, M03. [Model](../science/README.md#a-reversible-population-exchange) · [Review §III.A.2](BRIDGE.md#read-the-selected-sections)

### M05 What resources are local?

Separate the bounded interactions preparing the equilibrium distribution from the allowed global control. Only the former define the strip geometry.

**Prerequisites** M03. [Site budget](../science/README.md#physical-resources) · [Review §I.C](BRIDGE.md#read-the-selected-sections)

### M06 How does degeneracy enter?

Distinguish one microstate's weight from the mass of its entire energy. Projection ranks count microscopic directions.

**Prerequisites** M01, M03. [Shell ranks](../science/strip-converse.md#count-the-incoming-directions) · [Review §II.A](BRIDGE.md#read-the-selected-sections)

### M07 What is lost when two laws differ?

Express total variation as unmatched probability after maximal pairing. This connects energy distributions to a measurable failure event.

**Prerequisites** M06. [Shell ranks](../science/strip-converse.md#count-the-incoming-directions) · [Review §II.A](BRIDGE.md#read-the-selected-sections)

### M08 Why look at energy variance?

Cover a concentrated interval with gap-sized windows. At least one window must carry enough mass to obstruct the energy shift.

**Prerequisites** M07. [Fluctuations](../science/strip-converse.md#a-fluctuation-bound) · [Review §II.A](BRIDGE.md#read-the-selected-sections)

### M09 What does a word represent?

Convert an ordered list of labels into an additive energy. At balance, summing all letter weights removes the dependence on length.

**Prerequisites** M01, M06. [Word counts](../science/word-swaps.md#the-counting-condition) · [Review §I.B](BRIDGE.md#read-the-selected-sections)

### M10 How do independent sites combine?

Count placements of a fixed word among empty and occupied sites. The result is a binomial distribution over available lengths.

**Prerequisites** M09. [Product law](../science/word-swaps.md#a-chain-already-achieves-the-fixed-width-optimum) · [Review §II.A](BRIDGE.md#read-the-selected-sections)

### M11 What distinguishes broad from usable?

Compare a two-peak spectrum with neighboring lengths. Variance is necessary while exact resonance still matters.

**Prerequisites** M07, M08, M10. [Fluctuations](../science/strip-converse.md#a-fluctuation-bound) · [Review §II.A](BRIDGE.md#read-the-selected-sections)

### M12 How could the bath meet the whole channel promise?

Join equilibrium weights, allowable exchanges and coherence in one model. State what a construction and a converse must each show.

**Prerequisites** M04, M05, M11. [Width theorem](../science/README.md#width-theorem) · [Review §I.C, III.A.2](BRIDGE.md#read-the-selected-sections)

## Narrative and innovation

### M13 Which input makes rank counting sharp enough?

Use the conditional excited Gibbs mixture to equalize microscopic weights in a shell. This makes lost rank count as probability.

**Prerequisites** M06, M12. [Shell ranks](../science/strip-converse.md#count-the-incoming-directions)

### M14 How does rank become a width requirement?

Derive the shifted energy law and cover the central interval. Inverse-size error requires standard deviation proportional to site count.

**Prerequisites** M08, M13. [Fluctuations](../science/strip-converse.md#a-fluctuation-bound)

### M15 Why group sites into columns?

Turn the strip into a chain while tracking the growing local norm. Rescaling moves the width into the effective inverse temperature.

**Prerequisites** M05, M14. [Column estimate](../science/strip-converse.md#correlations-along-a-strip)

### M16 Which constants survive grouping?

Trace the interaction envelope and correlation bound through the normalization. A constant depending freely on column dimension would spoil the argument.

**Prerequisites** M15. [Column estimate](../science/strip-converse.md#correlations-along-a-strip)

### M17 Where does the logarithm enter?

Sum local covariances along the strip. Exponential dependence on width gives a logarithmic obstruction to extensive fluctuations.

**Prerequisites** M14, M16. [Summation](../science/strip-converse.md#summing-the-thermal-fluctuations)

### M18 How do words of adjacent length pair?

Use the first letter to invert every forward exchange. Repeated gaps do not create a collision between labeled basis vectors.

**Prerequisites** M03, M09. [Unitary](../science/word-swaps.md#one-joint-unitary)

### M19 How is the error exact?

Account for the thermal phase cell and unmatched part of the channel. A ground input witnesses the entire distance.

**Prerequisites** M04, M18. [Unitary](../science/word-swaps.md#one-joint-unitary)

### M20 What does a chain achieve?

Telescope first differences of the binomial law and compare its peak with the fixed-width obstruction.

**Prerequisites** M10, M17, M19. [Product law](../science/word-swaps.md#a-chain-already-achieves-the-fixed-width-optimum)

### M21 How can a spin change the stored length?

Check the numbers of internal labels and the two partition sums. Equal sums isolate the Ising spin marginal.

**Prerequisites** M09, M18. [Local energy tables](../science/ising-construction.md#the-local-cells)

### M22 Why preserve wall counts?

Concatenate local words at fixed edge energy. The same cut positions work for any letter choices of a given length.

**Prerequisites** M18, M21. [Local energy tables](../science/ising-construction.md#the-local-cells)

### M23 Which block sizes fit?

Sum the rectangle areas as a geometric series. The largest magnet can be extensive while a positive fraction of sites remains independent.

**Prerequisites** M17, M21. [Rectangle budget](../science/ising-construction.md#geometry-and-budget)

### M24 How does order persist on a thin strip?

Bound paths to the boundary separately from closed contours. Their different counting factors explain the logarithmic width in the construction.

**Prerequisites** M23. [Order](../science/ising-construction.md#order-inside-a-rectangle)

### M25 What if a wall count is atypical?

Use two configurations conditional on the same count. Spin reversal gives a large difference with constant probability after averaging.

**Prerequisites** M22, M24. [Order](../science/ising-construction.md#order-inside-a-rectangle)

### M26 Where does a Fourier phase come from?

Derive the conjugate factors for disagreeing spins. A shared orientation bias makes the remaining power depend on magnetization difference.

**Prerequisites** M21, M25. [Fourier estimate](../science/ising-construction.md#turning-order-into-a-bound-on-fourier-modes)

### M27 Why can equal spins be retained?

Bound the variation of their affine product and the paired factors. Integration by parts controls the phase cancellation uniformly.

**Prerequisites** M26. [Fourier estimate](../science/ising-construction.md#turning-order-into-a-bound-on-fourier-modes)

### M28 What fills the remaining frequencies?

Multiply independent estimates at qualifying sizes. Fair length bits suppress the high-frequency component that detects parity.

**Prerequisites** M23, M27. [Combining scales](../science/ising-construction.md#combining-the-scales)

### M29 How does the average yield one device?

Use Parseval and finite support to bound the shift distance. Select fixed signs before operating the energy-conserving channel.

**Prerequisites** M19, M28. [Combining scales](../science/ising-construction.md#combining-the-scales)

### M30 What is the cost of local equilibrium?

Combine both width bounds and the fixed-width optimum. Distinguish accuracy order from a sharp width coefficient and local implementation time.

**Prerequisites** M17, M20, M29. [Width theorem](../science/README.md#width-theorem)
