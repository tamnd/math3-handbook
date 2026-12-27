---
title: Notes
---

## History

Logarithms were invented to save work. Astronomers and sailors of the 16th century multiplied long numbers by hand every day. The Scottish landowner John Napier spent about twenty years on a method [@hobson1914] that turns a product into a sum. In 1614 he published it in Latin, as *Mirifici logarithmorum canonis descriptio*, "a description of the wonderful rule of logarithms", with a table of his numbers [@napier1614]. He made the word from the Greek *logos*, ratio, and *arithmos*, number [@miller2026l]. Napier's logarithms were not ours: they had no base in our sense, and they were built for the sines of astronomy.

Henry Briggs, a professor of geometry at Gresham College in London, read the book and travelled to Edinburgh in 1615 to meet Napier. Briggs proposed logarithms to the base 10, and Napier proposed that the logarithm of 1 should be 0. This gave the common logarithm of @sec:logd-common-natural. In 1624 Briggs published the common logarithms of the whole numbers from 1 to 20 000 and from 90 000 to 100 000, to 14 decimals [@oconnor1999bg]. For more than three hundred years, tables of common logarithms and the slide rule, two rulers with the scale of @fig:logd-common (@fig:logd-slide-rule), were the tools of engineers [@smithsonian2026b].

::: figure fig:logd-slide-rule {fig=s18-logd-slide-rule width=1}
A slide rule multiplies by adding lengths. Each scale puts the number $y$ at the distance $\log y$ from its start. The upper scale is moved so that its 1 stands above the 2 of the lower scale. Then its 3 stands above 6, the product $2 \cdot 3$. The reason is the law $\log 2 + \log 3 = \log 6$ of Chapter 8.
:::

Napier and Briggs did not think of a logarithm as an exponent, because exponents with fractions and real numbers were not yet in use. Euler gave the modern definition in his Introductio of 1748 [@euler1748, Chapter 6; @euler1748bruce, section 102]: if $a^z = y$, then $z$ is the logarithm of $y$ to the base $a$. He showed that every positive number has one, as in @thm:logd-exists, and he used the base $e$ for the natural logarithm. The short names $\log$ and $\ln$ came later, and books still differ on them [@cajori1928].

## Where it goes

Chapter 8 proves the laws of logarithms, such as $\log_b (xy) = \log_b x + \log_b y$. This law is the reason Napier invented logarithms: it turns a product into a sum. Chapter 8 also proves the rule $\log_b y = \frac{\log y}{\log b}$, which finds any logarithm with the button for $\log$. Chapter 9 solves exponential equations with logarithms, Chapter 10 computes half-lives and doubling times, and Chapter 11 studies the scales of common logarithms for sound, earthquakes and acidity.

N1 Calculus defines the natural logarithm as the inverse of $e^x$. It shows that $\ln x$ is also the area under the curve $y = \frac{1}{t}$ from 1 to $x$, and it proves that the slope of $\ln x$ at $x$ is $\frac{1}{x}$. With this, the slope of $b^x$ at $(0, 1)$ is $\ln b$ for every chord, not only for the row of @prop:logd-slope. The fractions that catch $\log_2 3$ in @sec:logd-estimate come from the continued fraction of $\log_2 3$, a topic of number theory.

## Other books

Axler [@axler2012] defines logarithms as inverse functions and draws their graphs. Simmons [@simmons1981] gives the common and the natural logarithm for a precalculus course. Maor [@maor1994] tells the story of Napier, Briggs and the slide rule, and links it to the number $e$.
