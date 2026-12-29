# Reproduce the finite checks

Run this command in the repository root. It uses Python 3.10 or newer and only the standard library.

```sh
python3 -B -m unittest discover -s verification -v
```

The [suite](test_cooling.py) should report six tests and **OK**. Arithmetic uses integers and exact fractions.

| Test | Quantity checked |
| --- | --- |
| Partition and number of labels | The two energy tables have equal size and equal Gibbs mass for unequal two- and three-letter weights. |
| Word multiplicity | Direct enumeration of both neighboring cells gives the same copy count for every word at each length, including all four orientation patterns. |
| Chain profile | For 1 through 120 independent length bits, the one-step distance equals the central binomial mass. |
| Reference case | The two conditional count vectors in the [example](../learning/BRIDGE.md) give distances 13/36 and 12/36. |
| Full permutation | The swap is an involution and preserves each joint Boltzmann factor. Summing all 1,296 basis states gives error 16/45. The 432-state case without the independent site leaves all populations unchanged. Counts exclude the separate phase cell. |
| Common bias | Direct complex multiplication at a rational point on the unit circle checks the unequal-spin factor, including its sign, for six alphabet sizes. |

The [channel argument](../science/word-swaps.md) supplies the off-diagonal and reference guarantees. The finite checks do not prove the contour estimate, the full Fourier bound or the growing-width clustering inequality.
