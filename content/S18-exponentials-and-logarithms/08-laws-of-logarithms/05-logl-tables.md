---
title: Tables and slide rules
---

For 350 years, the laws of logarithms were a tool for daily work. Sailors, astronomers, engineers and bankers multiplied large numbers with a book of tables or with a ruler. This section shows how they did it.

## Multiplying by adding

The law of the product changes a product into a sum: $\log(xy) = \log x + \log y$. A table of logarithms gives the logarithms of many numbers, and the table can also be read backwards. So a product needs three steps:

1. Find $\log x$ and $\log y$ in the table.
2. Add them.
3. Find the number with this sum as its logarithm.

Addition is much faster than long multiplication, and it makes fewer errors. Division uses a subtraction, and a root uses a division: $\log \sqrt[n]{x} = \frac{1}{n} \log x$.

## Why a short table is enough

A table of [[common-logarithm|common logarithms]] gives the logarithms only of the numbers from 1 to 10. Every other positive number is a number from 1 to 10 times a power of 10. By the law of the product, its logarithm is a whole number plus a logarithm from the table:
$$ \log 28.6 = \log(10 \cdot 2.86) = 1 + \log 2.86 \approx 1 + 0.4564 = 1.4564. $$
The whole number counts the digits, and the table gives the decimals. Old books call the whole number the characteristic and the decimals the mantissa. For a number less than 1, the characteristic is negative: $\log 0.0286 = -2 + 0.4564$. Briggs chose the base 10 for this reason. With another base, each number would need its own decimals. @fig:logl-table shows a part of such a table.

::: figure fig:logl-table {fig=s18-logl-table width=1}
A part of a table of common logarithms to four decimals. The row 2.4 and the column 7 give $\log 2.47 \approx 0.3927$. The row 2.8 and the column 6 give $\log 2.86 \approx 0.4564$.
:::

::: example ex:logl-table-product (A product with a table)
Compute $2.47 \cdot 28.6$ with the table of @fig:logl-table.

The table gives $\log 2.47 \approx 0.3927$ and $\log 28.6 \approx 1.4564$. The sum is $1.8491$. So the product is $10^{1.8491} = 10 \cdot 10^{0.8491}$. The table of the 7s gives $\log 7.06 \approx 0.8488$ and $\log 7.07 \approx 0.8494$, so $10^{0.8491} \approx 7.065$. The product is about $70.65$. The exact product is $70.642$.
:::

::: example ex:logl-table-root (A cube root with a table)
Compute $\sqrt[3]{5}$.

A table gives $\log 5 \approx 0.6990$. One third of it is $0.2330$, and the table gives $\log 1.71 \approx 0.2330$. So $\sqrt[3]{5} \approx 1.71$. Check: $1.71^3 \approx 5.000$.
:::

## Napier and Briggs

John Napier, a Scottish landowner, published the first table of logarithms in 1614, in a book with the Latin title Mirifici logarithmorum canonis descriptio [@oconnor1998na]. His logarithms were not to any base that we use today, and they became smaller as the numbers became larger. Henry Briggs, a professor in London, read the book and travelled to Edinburgh to meet Napier in 1615. Briggs proposed the base 10, and Napier proposed $\log 1 = 0$ [@oconnor1999bg]. Together these give $\log 10 = 1$: this is our common logarithm. Napier died in 1617. In the same year Briggs printed the logarithms of the numbers from 1 to 1000. In 1624 his Arithmetica logarithmica gave the logarithms of the numbers from 1 to 20 000 and from 90 000 to 100 000, to 14 decimals [@oconnor1999bg]. In 1628 the Dutch printer Adriaan Vlacq filled the gap from 20 000 to 90 000. Tables based on this work were in use for more than three centuries.

## The ruler of Gunter

A logarithmic scale puts each number $x$ at the distance $k \log x$ from the mark 1, as in @sec:logl-product. On this scale, the law of the product becomes a law about lengths: the length from 1 to $xy$ is the length from 1 to $x$ plus the length from 1 to $y$. Around 1620 the English astronomer Edmund Gunter made a ruler with such a scale, and he described it in 1623 [@oconnor2017gu]. With a pair of dividers, a user measured the length from 1 to $y$ and added it at the mark $x$ (@fig:logl-gunter).

::: figure fig:logl-gunter {fig=s18-logl-gunter width=1}
Gunter's method for $2 \cdot 3$. The dividers take the length from 1 to 3 and put it at the mark 2. The end of the length is at the mark 6, because $\log 2 + \log 3 = \log 6$.
:::

## The slide rule

William Oughtred, an English teacher of mathematics, put two logarithmic scales next to each other, so that one scale can slide along the other. No dividers are necessary. Richard Delamain described a circular slide rule in 1630, and Oughtred's book The Circles of Proportion of 1632 described a circular rule and a pair of straight rules [@oconnor2017o]. The two men argued for many years about who had the idea first.

On a modern slide rule, the fixed scale is the D scale and the scale that slides is the C scale. Both run from 1 to 10. To multiply $x$ by $y$, move the C scale so that its 1 is above the mark $x$ on the D scale. Then read the D scale below the mark $y$ of the C scale (@fig:logl-slide).

::: figure fig:logl-slide {fig=s18-logl-slide width=1}
A slide rule set for $2 \cdot 3.5 = 7$. The 1 of the C scale (above) is above the 2 of the D scale (below). Below the 3.5 of the C scale, the D scale shows 7. In the same position the rule shows $2 \cdot 2 = 4$, $2 \cdot 3 = 6$ and $2 \cdot 4.5 = 9$.
:::

::: proposition prop:logl-slide (The slide rule multiplies)
On two scales with the same unit $k$, put the mark 1 of the C scale at the mark $x$ of the D scale. Then the mark $y$ of the C scale is at the mark $xy$ of the D scale, for every $y$ with $xy \le 10$.
:::

::: proof
The mark $y$ of the C scale is at the distance $k \log x + k \log y$ from the mark 1 of the D scale. By the law of the product this distance is $k \log(xy)$, which is the position of the mark $xy$ on the D scale.
:::

A slide rule gives three digits, and the user puts the decimal point in the correct place. For $20 \cdot 350$, the rule shows 7, and a rough estimate gives 7000. The same setting divides: the D scale shows $7$ below $3.5$, so $\frac{7}{3.5} = 2$, which is the number below the 1 of the C scale. Engineers used slide rules until the 1970s, when electronic calculators replaced them. A calculator does not use tables, but it still uses the laws of logarithms in its programs.

::: check chk:logl-tables
1. Use @fig:logl-table to find $\log 2.93$ and $\log 0.0293$.
2. Use the table to compute $\log 2.2 + \log 2.5$. Compare the sum with $\log 5.5 \approx 0.7404$, and explain the result.
3. On a slide rule, the 1 of the C scale is above the 3 of the D scale. Which number of the D scale is below the 2.5 of the C scale?
4. Why is the scale of a slide rule not even, with the marks 1 to 2 wider than the marks 9 to 10?
:::
