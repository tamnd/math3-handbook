---
title: Notes
---

## History

Zeno of Elea was born around 490 BC. His book is lost, and his paradoxes of motion come to us mainly through Aristotle and the writers who commented on him. The Dichotomy and the Achilles of @sec:inf-zeno are two of them. A modern answer, in the system of Augustin-Louis Cauchy, is that $\frac12 + \frac14 + \dots = 1$ in the sense of @def:inf-sum, while a series such as $1 - 1 + 1 - \dots$ has no sum. Philosophers still discuss whether this answers every part of Zeno's question [@huggett2024].

Nicole Oresme (1323 to 1382) studied in Paris, and in 1377 he became bishop of Lisieux [@oconnor2003o]. In his Questions on the Geometry of Euclid, from about 1350, he studied infinite series. He gave the sum of a geometric series with a ratio less than 1 without a proof, and he proved that the harmonic series has no sum. He started from a length of one foot and added half a foot, then a third of a foot, then a quarter, and so on without end. He grouped the parts as in @thm:inf-oresme. Each group is more than half a foot, so the whole is infinite [@mazet2003, pages 35 to 36 and 70 to 71].

Leonhard Euler (1707 to 1783) wrote about the harmonic series in a paper written in 1734 and printed in 1740. He showed that $H_n - \ln n$ settles near a constant, today written $\gamma \approx 0.5772$, and computed it to five decimals [@euler1740]. In 1735 he found that $1 + \frac14 + \frac19 + \dots = \frac{\pi^2}{6}$. This problem had defeated Jacob, Johann and Daniel Bernoulli, and Leibniz, Stirling and de Moivre had worked on it without success [@oconnor1998e]. @fig:inf-timeline places these three people in time.

::: figure fig:inf-timeline {fig=s20-inf-timeline width=0.9}
A time line of the people in this chapter. Zeno of Elea was born around 490 BC, Nicole Oresme wrote his Questions on Euclid in about 1350, and Leonhard Euler found the constant 0.5772 in 1734 and solved the Basel problem in 1735.
:::

## Further reading

Abbott starts his book on analysis with the questions of this chapter, and he defines the sum of a series by its partial sums as here [@abbott2015]. Knopp's classic book gives a full theory of infinite series, with many tests and examples [@knopp1990]. Havil tells the story of the harmonic series and of the constant $0.5772$ [@havil2003].

## Where it goes

Chapter 11 finds the sum of every geometric series $a + ar + ar^2 + \dots$ that has one, and uses it for repeating decimals and for payments that go on forever. N1 Calculus defines the limit of a sequence with the tolerance of @def:inf-sum, takes as an axiom the completeness of the real numbers that @thm:inf-bounded uses, and gives more tests for series. It also shows that the terms of some series can be put in a new order to give any sum, a strange fact that @pit:inf-brackets hints at.
