---
title: Characters and the exceptional zero
---

## Where the proof stops

Let $\chi$ be a character modulo $q$ with $\chi \neq \chi_0$, and let $\sigma > 1$. If $\gcd(n, q) = 1$, then $\chi(n) n^{-it} = e^{i\theta}$ for some $\theta$. Add the inequalities @eq:anzr-angle with the weights $\Lambda(n) n^{-\sigma}$ over these $n$:
$$ -\operatorname{Re} \Big( 3 \, \frac{L'}{L}(\sigma, \chi_0) + 4 \, \frac{L'}{L}(\sigma + it, \chi) + \frac{L'}{L}(\sigma + 2it, \chi^2) \Big) \ge 0 . $$ {#eq:anzr-three-characters}
The third term belongs to the character $\chi^2$. If $\chi$ is real, then $\chi^2 = \chi_0$, and $L(s, \chi_0)$ has a pole at $1$. For $t = 0$ the third term is about $\frac1\delta$ at $\sigma = 1 + \delta$. A real zero $\beta$ then gives the inequality $\frac{4}{\delta + 1 - \beta} \le \frac3\delta + \frac1\delta + \dots$, and this is true for every $\beta < 1$. The proof says nothing. The inequality $1 + \chi(n) \ge 0$ does no better: it gives $\frac{1}{\delta + 1 - \beta} \le \frac1\delta + \dots$

So a real zero of a real character can stay near $1$ as far as this method knows. Two such zeros cannot, since $\frac2\delta$ is larger than $\frac1\delta$. The rest of the section makes this exact.

## The local formula for characters

We need @lem:anzr-local for all $L(s, \chi)$ with one constant.

::: lemma lem:anzr-near-zeros (The local formula for L-functions)
There is an absolute constant $C_1 \ge 12$ with the following property. Let $\chi$ be a character modulo $q \ge 1$, let $t$ be real, and put $s_0 = \frac{17}{16} + it$ and $\mathcal{L} = \log(q (|t| + 2))$. Let $E_0 = 1$ if $\chi = \chi_0$ and $E_0 = 0$ otherwise. Then for $|s - s_0| \le \frac18$, if $s \neq 1$ is not a zero of $L(s, \chi)$,
$$ \Big| \frac{L'}{L}(s, \chi) + \frac{E_0}{s - 1} - \sum_{|\rho - s_0| \le 1/4} \frac{1}{s - \rho} \Big| \le C_1 \mathcal{L} , $$ {#eq:anzr-near-zeros}
where $\rho$ runs over the zeros of $L(s, \chi)$.
:::

::: proof
First let $\chi \neq \chi_0$. In the disc $|s - s_0| \le \frac12$ we have $\sigma \ge \frac{9}{16}$ and $|s| \le |t| + 3$. By @eq:anch-l-tail, $|L(s, \chi)| \le \frac{q |s|}{\sigma} \le 2q (|t| + 3)$. Moreover $\frac{1}{|L(s_0, \chi)|} \le \sum_n n^{-17/16} \le 17$. So we can take $M = \log(34 q (|t| + 3))$ in @lem:anzr-local. This is at most a constant times $\mathcal{L}$, since $\mathcal{L} \ge \log 2$.

For $\chi = \chi_0$ use $f(s) = (s - 1) \zeta(s)$, which is entire. By @cor:anzf-polynomial-growth its absolute value in the disc is at most a constant times a power of $|t| + 2$, and $|f(s_0)| \ge \frac{1}{16} \cdot \frac{1}{17}$. So the formula holds for $\frac{f'}{f} = \frac{\zeta'}{\zeta} + \frac{1}{s - 1}$. In $\sigma > 0$ the zeros of $L(s, \chi_0)$ are those of $\zeta(s)$, and by @eq:anch-l-induced
$$ \frac{L'}{L}(s, \chi_0) = \frac{\zeta'}{\zeta}(s) + \sum_{p \mid q} \frac{\log p}{p^s - 1} . $$ {#eq:anzr-principal}
For $\sigma \ge \frac{15}{16}$ the last sum is at most $\sum_{p \mid q} \frac{\log p}{2^{15/16} - 1} \le 1.1 \log q$. Now take the larger constant.
:::

As in @eq:anzr-one-sided we may drop zeros. For $1 < \sigma \le \frac{19}{16}$ and any set $S$ of zeros with $|\rho - s_0| \le \frac14$,
$$ -\operatorname{Re} \frac{L'}{L}(\sigma + it, \chi) \le \operatorname{Re} \frac{E_0}{\sigma + it - 1} - \sum_{\rho \in S} \operatorname{Re} \frac{1}{\sigma + it - \rho} + C_1 \mathcal{L} . $$ {#eq:anzr-one-sided-l}
At $s = \sigma$ and $\chi = \chi_0$ there is a better bound with no $C_1$. By @eq:anzr-principal and @eq:anzr-pole, $-\frac{L'}{L}(\sigma, \chi_0) \le -\frac{\zeta'}{\zeta}(\sigma) < \frac{1}{\sigma - 1}$.

## Two real characters

::: lemma lem:anzr-two-characters (Two real characters)
Let $\chi_1$ modulo $q_1$ and $\chi_2$ modulo $q_2$ be real characters, and let $\chi_1 \chi_2$ be the character $n \mapsto \chi_1(n) \chi_2(n)$ modulo $q_1 q_2$. Then for $\sigma > 1$
$$ -\frac{\zeta'}{\zeta}(\sigma) - \frac{L'}{L}(\sigma, \chi_1) - \frac{L'}{L}(\sigma, \chi_2) - \frac{L'}{L}(\sigma, \chi_1 \chi_2) \ge 0 . $$ {#eq:anzr-two-characters}
If different primitive characters induce $\chi_1$ and $\chi_2$, then $\chi_1 \chi_2$ is not principal.
:::

::: proof
The left side is $\sum_n \Lambda(n) n^{-\sigma} (1 + \chi_1(n))(1 + \chi_2(n))$, and each factor $1 + \chi_i(n)$ is $0$, $1$ or $2$. If $\chi_1 \chi_2$ is principal, then $\chi_1(n) = \chi_2(n)$ for all $n$ prime to $q_1 q_2$. So $\chi_1$ and $\chi_2$ induce the same character modulo $q_1 q_2$, and by @thm:anch-primitive the same primitive character stands behind both.
:::

## The theorem

::: theorem thm:anzr-characters (Zero-free region for characters)
There is an absolute constant $c$ with $0 < c \le \frac{1}{4100}$ such that for every $q \ge 1$ the product $\prod_\chi L(s, \chi)$ over all characters modulo $q$ has at most one zero in the region
$$ \sigma \ge 1 - \frac{c}{\log(q (|t| + 2))} . $$ {#eq:anzr-characters}
If there is one, it is real and simple, and it is a zero of $L(s, \chi)$ for a real character $\chi \neq \chi_0$.
:::

::: proof
*The plan.* We choose $\delta = \frac{a}{\mathcal{L}}$ with a small $a$. Suppose that a zero $\beta + i\gamma$ has $1 - \beta \le \frac{\delta}{20}$. We show that this is impossible for a complex character, for a real character unless $\gamma = 0$, and for two real zeros at the same time. Let
$$ a = \frac{1}{24 C_1} , \qquad c = \frac{a}{20} = \frac{1}{480 C_1} . $$
Since $C_1 \ge 12$, $c < \frac{1}{4100}$. So by @thm:anzr-zeta the function $L(s, \chi_0)$ has no zero in the region. Let $\rho = \beta + i\gamma$ be a zero of $L(s, \chi)$ in the region with $\chi \neq \chi_0$, and put $\mathcal{L} = \log(q (|\gamma| + 2))$ and $\sigma = 1 + \delta$. Then $1 - \beta \le \frac{\delta}{20}$, and $\beta \le 1$ by the Euler product. So $\rho$ is near enough to be used in @eq:anzr-one-sided-l, and $\operatorname{Re} \frac{1}{\sigma + i\gamma - \rho} = \frac{1}{\sigma - \beta} \ge \frac{1}{1.05 \, \delta}$. We also note $C_1 \mathcal{L} = \frac{1}{24 \delta}$. At the height $2\gamma$ the logarithm is at most $2 \mathcal{L}$.

*Complex characters.* Let $\chi^2 \neq \chi_0$. Then @eq:anzr-three-characters at $t = \gamma$ gives
$$ \frac{4}{1.05 \, \delta} \le \frac{4}{\sigma - \beta} < \frac3\delta + 4 C_1 \mathcal{L} + 2 C_1 \mathcal{L} = \frac{3.25}{\delta} . $$
This is false, because $\frac{4}{1.05} > 3.8$.

*Real characters, large $|\gamma|$.* Let $\chi^2 = \chi_0$ and $|\gamma| \ge \frac\delta2$. The third term has the additional part $\operatorname{Re} \frac{1}{\delta + 2i\gamma} = \frac{\delta}{\delta^2 + 4\gamma^2} \le \frac{1}{2\delta}$. So the right side becomes $\frac{3.75}{\delta}$, and this is still less than $\frac{3.8}{\delta}$.

*Real characters, small $|\gamma|$.* Let $0 < |\gamma| < \frac\delta2$. Now $\bar\rho$ is a zero too. Use $1 + \chi(n) \ge 0$ at the real point $\sigma$, with the disc about $\frac{17}{16}$ and with both zeros. The two terms give $\frac{2x}{x^2 + \gamma^2}$ with $x = \sigma - \beta \in [\delta, 1.05 \, \delta]$. For $|\gamma| < x$ this expression falls as $x$ or $|\gamma|$ grows. So it is at least $\frac{2 \cdot 1.05}{1.05^2 + 0.25} \cdot \frac1\delta > \frac{1.55}{\delta}$. Hence
$$ 0 \le -\frac{L'}{L}(\sigma, \chi_0) - \frac{L'}{L}(\sigma, \chi) < \frac1\delta - \frac{1.55}{\delta} + \frac{1}{24 \delta} < 0 , $$
a contradiction. So all zeros in the region are real.

*Two real zeros of one character.* Let $\delta = \frac{a}{\log 2q}$. If $L(s, \chi)$ has two real zeros in the region, or a double one, the same inequality has $\frac{2}{1.05 \, \delta} > \frac{1.9}{\delta}$ in place of $\frac{1.55}{\delta}$. This is impossible.

*Two real characters.* Let $\chi_1 \neq \chi_2$ be real characters modulo $q$, not principal, with the zeros $\beta_1$ and $\beta_2$ in the region. Then $\chi_1 \chi_2$ is a character modulo $q$ and is not principal. Then @lem:anzr-two-characters, @eq:anzr-pole and @eq:anzr-one-sided-l at the real point $\sigma$ give
$$ 0 \le \frac1\delta - \frac{1}{\sigma - \beta_1} - \frac{1}{\sigma - \beta_2} + 3 C_1 \log 2q < \frac{1 - 1.9 + 0.125}{\delta} < 0 . $$ {#eq:anzr-two-zeros}
So at most one character has a zero in the region.
:::

The proof treats characters that are not primitive like all others. Their additional zeros, from the factors $1 - \chi^*(p) p^{-s}$, lie on $\sigma = 0$ and do not matter here.

::: definition def:anzr-exceptional (Exceptional zero)
From now on in this book, $c$ is the constant $\frac{1}{480 C_1}$ of the last proof. Let $\chi \neq \chi_0$ be a real character modulo $q$. A real zero $\beta_1$ of $L(s, \chi)$ with
$$ \beta_1 \ge 1 - \frac{c}{\log 2q} $$ {#eq:anzr-exceptional}
is an **exceptional zero**. Then $\chi$ is called an exceptional character and $q$ an exceptional modulus.
:::

::: figure fig:anzr-exceptional {fig=t3-anzr-exceptional width=0.7}
The region of @thm:anzr-characters for a fixed $q$ (shaded). It has no zeros, except perhaps one simple zero on the thick segment of the real axis. The scale is not the true one.
:::

For each $q$ there is at most one exceptional zero, and at most one exceptional character. The zero is less than $1$, because $L(1, \chi) \neq 0$ (@thm:anpr-nonvanishing). Exceptional zeros are also called *Siegel zeros*. The word depends on $c$: with a smaller $c$ a zero can stop being exceptional. Chapters 7 and 8 use the same $c$. No exceptional zero is known, and it is an open problem to prove that there is none.

::: example ex:anzr-minus-163 (A character that looks dangerous)
The function $L(\frac12 + it, \chi_{-163})$ has its first zero at $t = 0.2029$, much nearer to the real axis than the first zero $14.13$ of $\zeta$. On the real axis the values are small:

| $\sigma$ | $0.5$ | $0.55$ | $0.6$ | $0.7$ | $0.8$ | $0.9$ | $1$ |
|---|---|---|---|---|---|---|---|
| $L(\sigma, \chi_{-163})$ | $0.0685$ | $0.0677$ | $0.0739$ | $0.1020$ | $0.1439$ | $0.1933$ | $0.2461$ |

The least value is about $0.067$. Section 6.9 proves that the function has no zero on $[\frac12, 1]$.
:::

## Bounds for characters

::: proposition prop:anzr-bounds-l (Bounds for characters in the region)
Let $\chi \neq \chi_0$ be a character modulo $q$, and let $\sigma \ge 1 - \frac{c}{2 \mathcal{L}}$ with $\mathcal{L} = \log(q (|t| + 2))$.

1. If $L(s, \chi)$ has no exceptional zero, then $\frac{L'}{L}(s, \chi) = O(\mathcal{L})$ and $\frac{1}{L(s, \chi)} = O(\mathcal{L})$.
2. If $\beta_1$ is an exceptional zero of $L(s, \chi)$, then for $s \neq \beta_1$
$$ \frac{L'}{L}(s, \chi) - \frac{1}{s - \beta_1} = O(\mathcal{L}) , \qquad \frac{1}{L(s, \chi)} = O\Big( \mathcal{L} \Big( 1 + \frac{1}{|s - \beta_1| \mathcal{L}} \Big) \Big) . $$ {#eq:anzr-bounds-l}

The constants depend only on $c$.
:::

::: proof
Follow the proof of @prop:anzr-bounds with $\ell = \mathcal{L}$, $\eta = \frac{c}{\mathcal{L}}$, $s' = 1 + \eta + it$ and @lem:anzr-near-zeros. For $\sigma \ge 1 + \eta$ we have $\big| \frac{L'}{L} \big| \le \frac1\eta$, $\frac{1}{|L|} \le 1 + \frac1\eta$ and $\frac{1}{|s - \beta_1|} \le \frac1\eta$.

*The logarithmic derivative.* Let $1 - \frac\eta2 \le \sigma \le 1 + \eta$. For a near zero $\rho \neq \beta_1$ we have $|\gamma| \le |t| + \frac14$ and $\log(q (|t| + \frac94)) \le \mathcal{L} + 0.12 < \frac{\mathcal{L}}{0.9}$, since $q \ge 3$. So $\beta \le 1 - 0.9 \eta$, and @eq:anzr-compare holds. In the first case nothing else changes. In the second case leave out the term of $\beta_1$ in the comparison. At $s'$ all terms have positive real parts, so the sum over the other zeros is still $O(\mathcal{L})$, and $\frac{1}{|s' - \beta_1|} \le \frac1\eta$. If $\beta_1$ is not one of the near zeros, then $|s - \beta_1| \ge \frac18$ and $\frac{1}{s - \beta_1}$ is bounded. In both cases $\frac{L'}{L}(s, \chi) - \frac{1}{s - \beta_1} = O(\mathcal{L})$.

*The reciprocal.* Part 1 is as before. For part 2 let $G(s) = \frac{L(s, \chi)}{s - \beta_1}$. This function has no zero on the segment from $s$ to $s'$, also if $\beta_1$ is on it. There $\frac{G'}{G} = O(\mathcal{L})$, and the length is at most $1.5 \eta$. So $\big| \frac{G(s')}{G(s)} \big| = O(1)$, which means
$$ \frac{1}{|L(s, \chi)|} = O(1) \cdot \frac{1}{|L(s', \chi)|} \cdot \frac{|s' - \beta_1|}{|s - \beta_1|} = O\Big( \frac1\eta \Big( 1 + \frac{1.5 \eta}{|s - \beta_1|} \Big) \Big) , $$
because $|s' - \beta_1| \le |s - \beta_1| + 1.5 \eta$. This is the bound.
:::

The principal character is left out because of its pole. For $\chi_0$ the same proof gives $\frac{L'}{L}(s, \chi_0) + \frac{1}{s - 1} = O(\mathcal{L})$ and no exceptional zero.

## The hypothesis

::: definition def:anzr-grh (Generalized Riemann hypothesis)
The **generalized Riemann hypothesis** says: for every $q \ge 1$ and every character $\chi$ modulo $q$, each zero of $L(s, \chi)$ with $0 < \sigma < 1$ has $\sigma = \frac12$.
:::

The case $q = 1$ is the [[riemann-hypothesis|Riemann hypothesis]]. The condition $0 < \sigma < 1$ leaves out the trivial zeros and the zeros on $\sigma = 0$ of characters that are not primitive. In the open strip $L(s, \chi)$ and $L(s, \chi^*)$ have the same zeros. So it is enough to ask for primitive characters. The hypothesis says that there are no exceptional zeros. A theorem that uses it says so at its beginning.

::: check chk:anzr-characters
1. Which of the five steps in the proof of @thm:anzr-characters is not needed for $q = 5$?
2. Let $\beta_1$ be an exceptional zero for the modulus $q$. Is it a zero for a character modulo $3q$? Is it exceptional there?
3. Why does the generalized Riemann hypothesis need no statement about the point $s = \frac12$?
:::
