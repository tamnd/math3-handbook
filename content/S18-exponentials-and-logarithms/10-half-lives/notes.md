---
title: Notes
---

## History

Merchants knew doubling times long before logarithms. The Summa de arithmetica of Luca Pacioli, printed in Venice in 1494, tells the reader to divide 72 by the rate of interest to find the years in which a sum doubles [@vacca1915]. Pacioli gives no reason. The reason is $100 \ln 2 \approx 69.3$, a number that was found more than a century later. In 1798 Thomas Malthus wrote that a population that is free to grow doubles in about 25 years, while its food grows only by equal steps [@malthus1798].

Half-lives came with radioactivity. About 1900, Ernest Rutherford found that a radioactive gas from thorium lost half of its activity in about one minute, and that each further minute halved the rest. He and Frederick Soddy explained this decay as a change of one element into another. The words "half-life period" date from about 1907, and the short form "half-life" became common in the 1950s.

Willard Libby and his group showed in 1949 that carbon-14 can date wood of known age, such as wood from the tombs of Egyptian kings [@arnold1949]. Libby received the Nobel Prize in Chemistry in 1960. His value of the half-life was 5568 years. In 1962 a conference at Cambridge gave the better value 5730 years [@godwin1962]. Laboratories still report their ages with 5568 years and convert them later, so that all published ages stay comparable. @fig:hlf-timeline shows the main dates.

::: figure fig:hlf-timeline {fig=s18-hlf-timeline width=0.95}
From the rule of 72 to carbon dating: Pacioli's Summa (1494), Malthus on population (1798), Rutherford's half-life of thorium gas (1900), the first carbon dates (1949) and the half-life 5730 years of carbon-14 (1962).
:::

## Where it goes

Chapter 11 puts both axes on a logarithmic scale and measures sound, acidity and earthquakes. In N1 Calculus, the exponential model comes from the equation $Q' = kQ$: the rate of change is proportional to the amount. Its solutions are $Q(t) = Q(0)\,e^{kt}$, and the doubling time and half-life are $\frac{\ln 2}{|k|}$. Calculus also proves $e^x \ge 1 + x$, which we took on trust in @rem:hlf-tangent. In S20 Sequences and Series, the doses of @prop:hlf-doses and @exr:hlf-any-interval become geometric series, and their limit $\frac{D}{1 - q}$ is the sum of an infinite series. In probability, the waiting time until one atom breaks up has the exponential distribution, and the half-life is its median. Simmons [@simmons1981] and Axler [@axler2012] give more problems on growth and decay, and Maor [@maor1994] tells the story of $e$ and of compound interest.
