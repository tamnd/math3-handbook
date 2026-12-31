---
title: The Kerala series
---

In 1834 Charles Whish described Sanskrit verses on the circle from Malabar, on the southwest coast of India [@whish1834]. He takes one verse from the *Tantra Sangraha* (p. 512). It multiplies the diameter by 4, and then subtracts and adds four times the diameter divided by 3, 5, 7, 9, 11 and so on. For the diameter 1 this is the series $\pi = 4(1 - 1/3 + 1/5 - \cdots)$ of @ex:ps-log2-leibniz. It converges slowly, so the verse adds a last term: "take half the even number next less than the last odd divisor for a multiplier, and its square plus one for a divisor" (p. 512).

## The remainder

::: theorem thm:cnin-madhava-bounds (The remainder of the series) {lean="none: an integral identity and two inequalities, proved in full here"}
For $n \ge 1$ let $S_n = \sum_{j=1}^{n} (-1)^{j-1}/(2j - 1)$ and $I_n = \int_0^1 x^{2n}/(1 + x^2)\, dx$. Then
$$ \frac{\pi}{4} = S_n + (-1)^n I_n, \qquad \frac{1}{4n + 2} < I_n < \frac{1}{4n - 2}. $$ {#eq:cnin-madhava}
:::

::: proof
For every $x$, the sum of a geometric series gives
$$ \frac{1}{1 + x^2} = \sum_{j=0}^{n-1} (-1)^j x^{2j} + (-1)^n \frac{x^{2n}}{1 + x^2}. $$
Integrate from 0 to 1. The left side gives $\arctan 1 = \pi/4$, and the sum gives $S_n$. Next, $I_n + I_{n+1} = \int_0^1 x^{2n}\, dx = 1/(2n + 1)$. On $(0, 1)$ we have $x^{2n+2} < x^{2n}$, so $I_{n+1} < I_n$ for all $n \ge 0$. Hence $2I_{n+1} < 1/(2n + 1) < 2I_n$, which gives the lower bound. The same reasoning one step earlier gives $2I_n < I_{n-1} + I_n = 1/(2n - 1)$, the upper bound.
:::

So $4S_n$ misses $\pi$ by about $1/n$, and a thousand terms leave an error of about 0.001.

## Madhava's end correction

We read the "even number" as $p = 2n$, where $1/(2n - 1)$ is the last term taken. Then the rule of p. 512 adds $(-1)^n c_n$ to $S_n$, with $c_n = n/(4n^2 + 1)$. Whish prints this term on p. 513. A second verse there gives a better term, $(n^2 + 1)/(n(4n^2 + 5))$ in our reading. Dani calls such a term *antya samskara*, "the end correction", and credits it to Madhava [@dani2017, p. 16]. We call it **Madhava's end correction**. Both terms lie between the bounds of @thm:cnin-madhava-bounds. For instance, $n(4n + 2) > 4n^2 + 1 > n(4n - 2)$ puts $c_n$ there.

The table gives $4(S_n + (-1)^n c_n) - \pi$ for the three choices, and @fig:cnin-madhava shows them up to $n = 50$.

| $n$ | no correction | first correction | second correction |
| --- | --- | --- | --- |
| 5 | $1.98 \cdot 10^{-1}$ | $7.01 \cdot 10^{-5}$ | $-5.35 \cdot 10^{-6}$ |
| 10 | $-9.98 \cdot 10^{-2}$ | $-2.41 \cdot 10^{-6}$ | $5.18 \cdot 10^{-8}$ |
| 20 | $-5.00 \cdot 10^{-2}$ | $-7.74 \cdot 10^{-8}$ | $4.30 \cdot 10^{-10}$ |

::: figure fig:cnin-madhava {fig=f12-cnin-madhava width=0.8}
The base-10 logarithm of the error of $4(S_n + (-1)^n c_n)$ against $n$. The three curves use no correction and the two corrections of Whish, p. 513, read with $p = 2n$.
:::

With the second correction, 50 terms give $\pi$ to 11 decimals. Dani reports a value credited to Madhava by Sankara Variar in 1556: a circle of diameter 900,000,000,000 has circumference 2,827,433,388,233. This is "accurate to 11 decimals, when rounded" (p. 16). The rounded true value is 2827433388231, and Krishnachandran shows that, "except in an unlikely case", no series credited to Madhava gives the stated value [@krishnachandran2024, p. 1]. Both papers are preprints, not refereed. Dani puts Madhava in the second half of the fourteenth century (p. 16).

## The question of transmission

Whish states as "a fact" that "the invention of infinite series of these forms has originated in Malabar" (p. 521). The same page says that Europeans knew these forms through Newton's fluxions. Were the Kerala results carried to Europe? Almeida and Joseph argue that Jesuit missionaries in Malabar could have carried them. In a web copy of their paper, dated 2007, they write "All this is circumstantial" and propose stronger tests [@almeidajoseph2007]. Plofker's review of a later book by Joseph quotes him: the search of the archives "has yielded no direct evidence of the conjectured transmission" [@plofker2013, p. 59]. She also notes the "complete absence (so far) of detectable traces of Kerala material" in the European texts (p. 61). Section 8.8 returns to the European side.

*What the restatement loses.* The verses give a rule for a diameter, with no proof, and the integral is ours. Whish describes $p$ in two ways (p. 513). For the first term it is the last odd divisor "diminished by unity", and for the second it is that divisor "increased by unity". The reading $p = 2n$ in both is ours. It is the reading that makes both terms close to $I_n$. The question of transmission stays open here: we report the claims and the evidence, and we decide nothing.

::: check chk:cnin-kerala

1. Compute $I_1$ and check the bounds of @thm:cnin-madhava-bounds for $n = 1$.
2. Compute $4(S_2 + c_2)$ with the first correction and compare it with $\pi$.
3. Which of the claims of this section rest on a preprint?

:::
