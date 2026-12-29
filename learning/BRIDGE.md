# From thermal operations to a four-site bath

[Milestones](MILESTONES.md) · [Full channel](../science/word-swaps.md) · [Checks](../verification/README.md)

## Read the selected sections

Use Matteo Lostaglio, [*An introductory review of the resource theory approach to thermodynamics*, version 2, 7 October 2019](https://arxiv.org/abs/1807.11549v2).

| Reading | Translate into the strip problem |
| --- | --- |
| [I.B and I.C, pp. 5–8](https://arxiv.org/pdf/1807.11549v2#page=5) | Start with a Gibbs bath, use a unitary that commutes with total energy, and discard the bath. Here its sites and interactions have explicit caps. |
| [II.A, pp. 9–11](https://arxiv.org/pdf/1807.11549v2#page=9) | The system's thermal probability vector is one half on ground with the remaining half split according to the letter weights. The target exchanges the two sectors. |
| [III.A.2, p. 23](https://arxiv.org/pdf/1807.11549v2#page=23) | Energy-preserving control constrains coherence. We specifically require destruction of input coherences, including those inside a degenerate subspace. |

The review supplies the framework. The [multiplicity condition](../science/word-swaps.md#the-counting-condition), [strip bound](../science/strip-converse.md) and [Fourier design](../science/ising-construction.md) address the further question of what a particular geometry can realize.

## What does one excitation do?

Set the inverse temperature to one and the gaps to ln 3 and ln(3/2). A prescribed first letter then has weight 1/3 or 2/3. A string with the first label followed by the second weighs 2/9. Inserting the first letter again multiplies its weight by 1/3 exactly. This is the same factor carried by the first excitation on the system side of a swap.

Use two neighboring Ising cells with positive orientations. Give a disagreeing edge energy ln 4. Add one independent site containing the empty word and both letters, plus one zero-energy dephasing cell. These are the four sites. The interaction strength here is chosen for simple arithmetic.

## Count copies of a prescribed word

Record the number of copies of each prescribed word as coefficients in a polynomial, with the exponent equal to length. A positive spin has polynomial 2 + x² and a negative spin has 3x. The first table has two empty copies and one copy of each ordered pair. The second has three copies of each single letter. Both polynomials give three at x = 1.

There are two agreeing spin patterns and two disagreeing patterns. Add products for the corresponding choices and then multiply by 1 + x for the independent site.

| Edge | Before adding the independent site | Counts at lengths 0 through 5 | Shift distance |
| --- | --- | --- | --- |
| Agreement | (2 + x²)² + (3x)² | 4, 4, 13, 13, 1, 1 | 13/36 |
| Disagreement | 2(2 + x²)(3x) | 0, 12, 12, 6, 6, 0 | 12/36 |

For example, in the first row the number of slots left without a longer partner is 12 at length three and one at length five. The total count is 36. Every prescribed length contributes its listed count to the partition sum because the Gibbs weights of all words at that length sum to one.

Both rows sum to 36. The disagreement edge multiplies the second row's weight by 1/4, so the row probabilities are 4/5 and 1/5. The average error is **16/45**. A ground input stays in ground with this probability and moves into the two excited states with probabilities 29/135 and 58/135. Each excitation cools with probability 29/45. The phase cell removes coherences, so the [channel identity](../science/word-swaps.md#one-joint-unitary) gives the same error for the worst joint input with a reference.

## Remove the independent site

Each row now has support of only one parity. There is no adjacent length to pair with any nonzero entry. This particular permutation leaves all populations in place, with error one. Even arbitrarily broad peaks would not repair this parity problem. This is why the large construction reserves independent sites after assigning the ordered rectangles.
