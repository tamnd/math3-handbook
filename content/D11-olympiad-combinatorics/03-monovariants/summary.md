---
title: Summary
---

- A [[monovariant|monovariant]] is a quantity that every move changes in one direction (@def:mono-monovariant). An invariant tells where a process cannot go. A monovariant tells that it cannot go on for ever, and how it ends.
- Monovariants often work with an invariant. In the sign process, the total rises at each move and the sum of the absolute values stops it (@prop:mono-signs).
- A strict monovariant with values in the natural numbers stops every process, after at most its starting value of moves (@thm:mono-stops). The proof is the well-ordering principle.
- In the pentagon of IMO 1986, take the difference of the two neighbours of each vertex, and let $f$ be the sum of the squares of these five differences. A step at a number $y < 0$ lowers $f$ by exactly $2 \lvert y \rvert S$, where $S > 0$ is the sum of the five numbers. So the process stops (@prop:mono-pentagon).
- A weight on the squares of a board can rule out a target. With the weight $x^d$ and $x^2 + x = 1$, no jump raises the weight of Conway's soldiers. The half plane weighs exactly 1, so no finite army reaches row 5 (@prop:mono-conway).
- Lists of natural numbers of a fixed length have no infinite falling chain in the lexicographic order (@thm:mono-lex-wellfounded), so a list can be a monovariant. It proves that a process stops, but gives no bound on its length.
- The range of a monovariant bounds the number of steps. In the coins of IMO 2019, the last coin gives $L(C'\mathrm{T}) = L(C')$ and $L(C'\mathrm{H}) = L(\overline{C'}) + n$, and the average number of steps is $n(n + 1)/4$ (@prop:mono-bath).
- A natural monovariant that never rises is constant from some move on, and the moves that keep it fixed show how the process ends. In the coins of IMO 2022, the number of blocks gives the answer $n \le k \le \lceil 3n/2 \rceil$ (@prop:mono-oslo).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{C}$ | the row of coins $C$ read from right to left, with every coin turned over | @sec:mono-how-long |
