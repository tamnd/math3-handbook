---
title: From the cube to sensitivity
---

Multiply a Boolean function $f$ by the parity, $g = f \chi_{[n]}$. Along an edge, $\chi_{[n]}$ changes sign, so $g$ keeps its value exactly when $f$ changes. Gotsman and Linial saw that this turns the sensitivity of $f$ into the degrees of two induced subgraphs, and the degree of $f$ into the sizes of two sets.

## The lemma of Gotsman and Linial

::: lemma lem:dsen-gotsman-linial (Gotsman and Linial) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $n \ge 1$ and let $K$ be a real number. The following two statements are equivalent.

1. Every Boolean function $f$ on $n$ bits with $\deg f = n$ has $s(f) \ge K$.
2. For every set $H$ of vertices of $Q_n$ with $|H| \ne 2^{n-1}$, some vertex in $H$ has at least $K$ neighbours in $H$, or some vertex outside $H$ has at least $K$ neighbours outside $H$.
:::

::: proof
Plan: pair each $f$ with the set $H = \{x : f(x) \chi_{[n]}(x) = 1\}$. This pairing is a bijection, the top coefficient of $f$ measures how far $|H|$ is from $2^{n-1}$, and sensitive coordinates are edges that stay on one side.

Let $f$ be Boolean, $g = f \chi_{[n]}$ and $H = \{x : g(x) = 1\}$. Conversely, each set $H$ gives the function $g$ that is $1$ on $H$ and $-1$ off $H$, and $f = g \chi_{[n]}$, since $\chi_{[n]}^2 = 1$. So the pairing is a bijection between Boolean functions and sets of vertices. We prove two facts about a pair $f$ and $H$.

First, by the formula for the coefficients (@thm:wcub-expansion),

$$ \hat{f}([n]) = 2^{-n} \sum_x f(x) \chi_{[n]}(x) = 2^{-n} \sum_x g(x) = 2^{-n} \big( 2|H| - 2^n \big) . $$

No set is larger than $[n]$, so $\deg f = n$ exactly when $\hat{f}([n]) \ne 0$, that is, when $|H| \ne 2^{n-1}$.

Second, let $y = x^{\oplus \{i\}}$. Since $\chi_{[n]}(y) = -\chi_{[n]}(x)$, we have $g(y) = g(x)$ exactly when $f(y) = -f(x)$. So $s(f, x)$ is the number of neighbours of $x$ on the same side of $H$ as $x$.

Now let statement 1 hold, and let $|H| \ne 2^{n-1}$. The paired $f$ has $\deg f = n$, so $s(f, x) \ge K$ at some $x$, and $x$ has at least $K$ neighbours on its own side. Conversely, let statement 2 hold, and let $\deg f = n$. The paired $H$ has $|H| \ne 2^{n-1}$, so some $x$ has at least $K$ neighbours on its own side, and then $s(f) \ge s(f, x) \ge K$.
:::

## Sensitivity and degree

::: theorem thm:dsen-sensitivity (The sensitivity theorem) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Every Boolean function $f$ satisfies $s(f) \ge \sqrt{\deg f}$ and $\mathrm{bs}(f) \le 2 s(f)^4$.
:::

::: proof
Plan: restrict $f$ to $d = \deg f$ bits, keeping a top coefficient. The restriction has full degree and no larger sensitivity. Huang's theorem gives the second statement of @lem:dsen-gotsman-linial with $K = \sqrt{d}$, and the first statement gives the bound. Then use @thm:dsen-degree-bs.

If $d = 0$, the bound $s(f) \ge 0$ holds. Let $d \ge 1$, and choose $S$ with $|S| = d$ and $\hat{f}(S) \ne 0$. Fix any $z \in \{-1, 1\}^{\bar{S}}$, and let $f_z$ be the restriction of $f$ to the coordinates in $S$, with $z$ on the others. By @prop:wcub-restriction,

$$ \hat{f}_z(S) = \sum_{T \subseteq \bar{S}} \hat{f}(S \cup T) \, \chi_T(z) = \hat{f}(S) \ne 0 , $$

because $|S \cup T| > d$ for $T \ne \emptyset$. So $f_z$ is a Boolean function on the $d$ bits of $S$ of degree $d$. A coordinate that is sensitive for $f_z$ at $y$ is sensitive for $f$ at the point with $y$ on $S$ and $z$ on $\bar{S}$. So $s(f_z) \le s(f)$.

Now check statement 2 of @lem:dsen-gotsman-linial for $Q_d$ and $K = \sqrt{d}$. Let $|H| \ne 2^{d-1}$. Then $H$ or its complement has more than $2^{d-1}$ vertices. By @thm:dsen-huang and the remark after its proof, that set has a vertex with at least $\sqrt{d}$ neighbours in it. So statement 1 holds, and $s(f) \ge s(f_z) \ge \sqrt{d}$.

For the second bound, @thm:dsen-degree-bs gives $\mathrm{bs}(f) \le 2d^2 \le 2 (s(f)^2)^2 = 2 s(f)^4$.
:::

With Tal's bound $\mathrm{bs}(f) \le (\deg f)^2$ [@tal2013], which this volume states and does not prove, the same steps give $\mathrm{bs}(f) \le s(f)^4$. This is Huang's form [@huang2019]. So all the measures of this chapter are now within powers of each other:

$$ s \le \mathrm{bs} \le C \le D \le C^0 C^1 , \qquad \mathrm{bs} \le 2 \deg^2 , \qquad \deg \le s^2 , \qquad D \le \mathrm{bs}^4 . $$ {#eq:dsen-all}

Here $\deg \le D$ by @prop:dsen-certificates, and $D \le \mathrm{bs}^4$ by @cor:dsen-depth-degree. The question of N. Nisan and M. Szegedy, open since the early 1990s, was whether $\mathrm{bs}$ is at most a power of $s$. The answer is now yes: $\mathrm{bs} \le 2 s^4$ by @thm:dsen-sensitivity, and $\mathrm{bs} \le s^4$ with the bound of Tal. @fig:dsen-map shows the bounds that this chapter proves.

::: figure fig:dsen-map {fig=d9-dsen-map width=0.8}
The five measures $s$, $\mathrm{bs}$, $C$, $D$ and $\deg$ as nodes. An arrow from $a$ to $b$ with the label $k$ means $a \le c \, b^k$ for a constant $c$, proved in this chapter. The arrows with the label 1 form the chain $s \le \mathrm{bs} \le C \le D$, and $\deg \le D$. The others are $\mathrm{bs} \le 2 \deg^2$, $\deg \le s^2$, $C \le s \cdot \mathrm{bs} \le \mathrm{bs}^2$ and $D \le C^2$.
:::

The bound $\deg \le s^2$ is sharp. The AND of $m$ ORs of $m$ bits each has $s = m$ by @ex:dsen-and-or, and degree $m^2$ by the proof of @prop:dsen-sharp, which shows $\hat{f}([n]) \ne 0$.

## How far apart can the measures be?

The bounds of @eq:dsen-all have exponents. The best possible exponents are a subject of research. This table lists examples with large gaps. Each row names the source that we opened for it.

| Measures | Example | Gap | Source |
| --- | --- | --- | --- |
| $s$ and $\mathrm{bs}$ | Rubinstein, 1995 | $\mathrm{bs} = s^2 / 2$ | [@rubinstein1995], @exr:dsen-rubinstein |
| $s$ and $\mathrm{bs}$ | Ambainis and Sun, 2011 | $\mathrm{bs} = \frac{2}{3} s^2 - \frac{1}{3} s$ | named in [@huang2019] |
| $s$ and $\deg$ | AND of ORs | $\deg = s^2$ | [@buhrmandewolf2002], [@huang2019] |
| $C$ and $D$ | AND of ORs | $D = C^2$ | [@buhrmandewolf2002] |
| $\deg$ and $s$ | $E_{12}$ in $k$ levels | $s = D = n = \deg^{\log_2 3}$ | [@nisanszegedy1994], [@buhrmandewolf2002] |

The last row needs a word. $E_{12}$ is the function on 3 bits that is $-1$ when the bits are not all equal; it is minus the function at the start of @sec:dsen-degree, so its degree is 2. Put copies of it into its own three inputs, and go on until there are $k$ levels. The result has $n = 3^k$ bits, degree $2^k$ and $s = n$ at the point $(1, \dots, 1)$. Buhrman and de Wolf name a later example of E. Kushilevitz with a slightly larger gap [@buhrmandewolf2002].

Two claims of 2026 concern measures that this chapter does not define. Neither paper is refereed, and we report only what the abstracts say. On 1 August 2026, A. Meiburg (arXiv 2608.00851) gave a function with $\mathrm{bs} \ge \lambda^{2.127}$, where $\lambda$ is the spectral sensitivity, the largest eigenvalue of the graph of sensitive edges. The abstract says that the main result is checked in Lean. On 31 August 2026, K. Balodis (arXiv 2608.30351) gave functions whose certificate complexity is about the fourth power of the approximate degree, up to factors of $\log n$.

One question is left for the next chapter: how does $f$ behave if each bit has a small error?

::: check chk:dsen-equivalence

1. For $f = \chi_{[n]}$, what is the set $H$ of the proof of @lem:dsen-gotsman-linial? Does it agree with $\deg f = n$?
2. A function has $s(f) = 3$. What does @thm:dsen-sensitivity give for $\deg f$ and for $\mathrm{bs}(f)$?
3. For $f = \mathrm{OR}_n$, find $|H|$ and check that the vertex $(1, \dots, 1)$ has $n$ neighbours on its own side.
:::
