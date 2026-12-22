---
title: L-functions of characters
---

Now put a character into the series of $\zeta$.

::: definition def:anch-l-function (L-function of a character)
Let $\chi$ be a character modulo $q$. For $\sigma > 1$ let
$$ L(s, \chi) = \sum_{n = 1}^{\infty} \frac{\chi(n)}{n^s} . $$ {#eq:anch-l-function}
:::

This is a Dirichlet series (@def:ands-dirichlet-series). For $q = 1$ it is $\zeta(s)$.

::: remark rem:anch-l-name (Where the name lives)
T2 has the Dirichlet L-function as a concept of its own, next to the zeta functions of number fields. This chapter repeats the definition and proves everything that the later chapters use.
:::

## First properties

::: proposition prop:anch-l-basic (Convergence and Euler product)
Let $\chi$ be a character modulo $q$.

1. For $\sigma > 1$ the series converges absolutely, and $L(s, \chi) = \prod_p \big( 1 - \chi(p) p^{-s} \big)^{-1} \neq 0$.
2. Let $\chi \neq \chi_0$. Then the series converges for $\sigma > 0$, and $L(s, \chi)$ is holomorphic there. For every real $x \ge 1$
$$ \Big| \sum_{n > x} \frac{\chi(n)}{n^s} \Big| \le \frac{q \, |s|}{\sigma} \, x^{-\sigma} \quad \text{and} \quad |L(s, \chi)| \le \frac{q \, |s|}{\sigma} . $$ {#eq:anch-l-tail}
3. Let the primitive character $\chi^*$ modulo $f$ induce $\chi$. Then for $\sigma > 1$
$$ L(s, \chi) = L(s, \chi^*) \prod_{p \mid q} \Big( 1 - \frac{\chi^*(p)}{p^s} \Big) . $$ {#eq:anch-l-induced}
For the principal character this is $L(s, \chi_0) = \zeta(s) \prod_{p \mid q} (1 - p^{-s})$.
:::

::: proof
Part 1 is @thm:ands-euler-product, since $|\chi(n)| \le 1$ and $\chi$ is completely multiplicative.

For part 2 let $A(t) = \sum_{x < n \le t} \chi(n)$. By @eq:anch-trivial-sum, $|A(t)| \le q$. Partial summation (@thm:ands-partial-summation) for $n > x$ gives
$$ \sum_{x < n \le y} \frac{\chi(n)}{n^s} = \frac{A(y)}{y^s} + s \int_x^y \frac{A(t)}{t^{s + 1}} \, dt . $$
As $y \to \infty$ the first term tends to $0$, and the integral converges absolutely and is at most $q \frac{x^{-\sigma}}{\sigma}$. So the series converges, and the first bound holds. The same with $A(t) = \sum_{n \le t} \chi(n)$ and $x = 1$ gives the second bound. By @thm:ands-convergence the sum is holomorphic for $\sigma > 0$.

For part 3 compare the Euler products. If $p \nmid q$, then $\chi(p) = \chi^*(p)$. If $p \mid q$, the product of $L(s, \chi)$ has no factor at $p$, and the finite product cancels the factor of $L(s, \chi^*)$.
:::

The factor for a prime that divides $f$ is $1$, so only primes with $p \mid q$ and $p \nmid f$ change the function. All facts about $L(s, \chi)$ follow from facts about primitive characters and a finite product. The finite product is not $0$ for $\sigma > 0$. On the line $\sigma = 0$ it has zeros, as we see in Section 4.8.

::: example ex:anch-l-one (Two values at 1)
By @thm:ands-convergence, $L(1, \chi)$ is the limit of $L(s, \chi)$ as $s$ decreases to $1$. For $\chi_{-4}$ it is Leibniz's series
$$ L(1, \chi_{-4}) = 1 - \tfrac13 + \tfrac15 - \tfrac17 + \cdots = \tfrac\pi4 = 0.785398\ldots $$
For $\chi_5$ use @eq:anch-chi-expansion with $g(\chi_5) = \sqrt5$. The series $\sum_{n \ge 1} \frac{e(n\theta)}{n}$ is $-\log(1 - e(\theta))$ if $\theta$ is not an integer, with the real part $-\log(2 \sin \pi\theta)$ for $0 < \theta < 1$. So
$$ L(1, \chi_5) = - \frac{1}{\sqrt5} \sum_{a = 1}^4 \chi_5(a) \log\Big( 2 \sin \frac{\pi a}{5} \Big) = \frac{2}{\sqrt5} \log \frac{\sin(2\pi/5)}{\sin(\pi/5)} = \frac{2}{\sqrt5} \log \frac{1 + \sqrt5}{2} = 0.430409\ldots $$
The last step is $\frac{\sin 2x}{\sin x} = 2 \cos x$ and $2 \cos \frac\pi5 = \frac{1 + \sqrt5}{2}$. T2 proves formulas of this kind for all $\chi$, and @exr:anch-l-one-odd has the case of odd characters.
:::

## Continuation by the Hurwitz zeta function

The character is constant on each class $a$ modulo $q$. So $L(s, \chi)$ is a finite combination of the sums $\sum (a + nq)^{-s}$ over progressions. Divide by $q^{-s}$, and one function of two variables is left.

::: definition def:anch-hurwitz (Hurwitz zeta function)
For $0 < a \le 1$ and $\sigma > 1$ the **Hurwitz zeta function** is
$$ \zeta(s, a) = \sum_{n = 0}^\infty \frac{1}{(n + a)^s} . $$ {#eq:anch-hurwitz}
:::

So $\zeta(s, 1) = \zeta(s)$ and $\zeta(s, \frac12) = \sum_{n \ge 0} \frac{2^s}{(2n + 1)^s} = (2^s - 1) \zeta(s)$. For every character $\chi$ modulo $q$ and $\sigma > 1$
$$ L(s, \chi) = q^{-s} \sum_{a = 1}^q \chi(a) \, \zeta\Big( s, \frac aq \Big) . $$ {#eq:anch-l-hurwitz}

The Euler-Maclaurin formula of Section 2.3 works for $\zeta(s, a)$ without a change. Write $T_k(s, x)$ for the term @eq:anzf-em-term with the real number $x > 0$ in place of $N$:
$$ T_k(s, x) = \frac{B_{2k}}{(2k)!} \, s (s + 1) \cdots (s + 2k - 2) \, x^{1 - s - 2k} . $$ {#eq:anch-em-term}

::: proposition prop:anch-continuation (Continuation)
Let $K \ge 0$ and $N \ge 0$ be integers, let $0 < a \le 1$ and $x = N + a$.

1. The function $\zeta(s, a)$ has a holomorphic continuation to $\mathbb{C} \setminus \{1\}$, with a simple pole at $1$ with the residue $1$. For $\sigma > -2K - 1$ and $s \neq 1$
$$ \zeta(s, a) = \sum_{n = 0}^{N - 1} \frac{1}{(n + a)^s} + \frac{x^{1 - s}}{s - 1} + \frac{x^{-s}}{2} + \sum_{k = 1}^K T_k(s, x) + R , \qquad |R| \le \frac{|s + 2K + 1|}{\sigma + 2K + 1} \, |T_{K + 1}(s, x)| . $$ {#eq:anch-hurwitz-em}
2. If $\chi \neq \chi_0$, then $L(s, \chi)$ extends to an entire function. If $\chi = \chi_0$, it extends to $\mathbb{C} \setminus \{1\}$, with a simple pole at $1$ with the residue $\frac{\varphi(q)}{q}$. The formulas @eq:anch-l-hurwitz and @eq:anch-l-induced hold for all $s \neq 1$.
3. $\zeta(0, a) = \frac12 - a$, and $L(0, \chi) = - \frac1q \sum_{a = 1}^q a \chi(a)$ for $\chi \neq \chi_0$.
:::

::: proof
The proof of @thm:anzf-zeta-em applies to $f(u) = (u + a)^{-s}$ on $[N, \infty)$ in place of $u^{-s}$. Steps 1 and 2 use only the derivatives of $f$, and give @eq:anch-hurwitz-em with
$$ R = \frac{s (s + 1) \cdots (s + 2K + 1)}{(2K + 2)!} \int_N^\infty \frac{B_{2K + 2} - \tilde B_{2K + 2}(u)}{(u + a)^{s + 2K + 2}} \, du , $$
which is holomorphic for $\sigma > -2K - 1$. Steps 3 and 4 use that $u \mapsto (u + a)^{-\sigma - 2K - 2}$ is positive, decreasing and convex, and that $N$ is an integer. They give the bound. The only pole is that of $\frac{x^{1 - s}}{s - 1}$, with the residue $1$. This is part 1.

Part 2 follows from @eq:anch-l-hurwitz. At $s = 1$ the residue of the right side is $\frac1q \sum_a \chi(a)$, which is $0$ for $\chi \neq \chi_0$ and $\frac{\varphi(q)}{q}$ for $\chi_0$. The formulas hold everywhere by @thm:cif-identity.

For part 3 put $s = 0$, $K = 0$ and $N = 0$ in @eq:anch-hurwitz-em. Then $R = 0$, because $T_1(0, x) = 0$. So $\zeta(0, a) = -a + \frac12$. Insert this in @eq:anch-l-hurwitz and use $\sum_a \chi(a) = 0$.
:::

@fig:anch-hurwitz has the values on the real axis for four numbers $a$.

::: figure fig:anch-hurwitz {fig=t3-anch-hurwitz width=0.85}
$\zeta(\sigma, a)$ for real $\sigma$ from $-3$ to $4$ and $a = 1$ (solid), $\frac34$ (dash-dotted), $\frac12$ (dashed) and $\frac14$ (dotted). All curves have the pole at $1$. On the right they grow like $a^{-\sigma}$, and at $\sigma = 0$ they pass through $\frac12 - a$ (dots).
:::

::: example ex:anch-l-zero (Values at 0)
$L(0, \chi_{-4}) = -\frac14(1 - 3) = \frac12$ and $L(0, \chi_{-3}) = -\frac13(1 - 2) = \frac13$. For an even character $\chi \neq \chi_0$ the classes $a$ and $q - a$ give $\chi(a)(a + q - a) = q \chi(a)$ together. So the sum is $\frac q2 \sum_a \chi(a) = 0$, and $L(0, \chi) = 0$.
:::

The formula @eq:anch-hurwitz-em with $N = 0$ also shows how $L(s, \chi)$ grows. Every term is bounded by a power of $|t|$ if $\sigma$ stays in a bounded interval. So for fixed $\chi \neq \chi_0$ and $a < b$ there are constants $C$ and $A$ that depend on $\chi$, $a$ and $b$ with
$$ |L(\sigma + it, \chi)| \le C (|t| + 2)^A \qquad (a \le \sigma \le b) . $$ {#eq:anch-l-polynomial}

## Near the line 1

In Chapters 6 and 8 the modulus varies, so we need a bound with an explicit dependence on $q$. The numbers $q$ and $|t| + 2$ always come in as one product. Put
$$ \mathcal{L} = \log\big( q (|t| + 2) \big) . $$ {#eq:anch-script-l}

::: proposition prop:anch-near-one (Bounds near the line 1)
Let $c > 0$. For every $q$, every character $\chi \neq \chi_0$ modulo $q$ and every $s = \sigma + it$ with $\sigma \ge 1 - \frac{c}{\mathcal{L}}$,
$$ L(s, \chi) = O_c(\mathcal{L}) , \qquad L'(s, \chi) = O_c(\mathcal{L}^2) . $$ {#eq:anch-near-one}
The constants depend only on $c$.
:::

::: proof
First let $\sigma \ge \frac12$. Cut the series at $x = q(|t| + 2) = e^{\mathcal{L}}$. For $n \le x$ we have $n^{-\sigma} \le \frac1n n^{c/\mathcal{L}} \le \frac{e^c}{n}$. So the terms with $n \le x$ add to at most $e^c (1 + \mathcal{L})$. For the rest use @eq:anch-l-tail. Since $\frac{|s|}{\sigma} \le 1 + 2|t| \le 2(|t| + 2)$, the rest is at most $2 q (|t| + 2) x^{-\sigma} = 2 x^{1 - \sigma} \le 2e^c$. Hence $|L(s, \chi)| \le e^c (\mathcal{L} + 3)$.

Now let $\sigma < \frac12$. Then $\mathcal{L} < 2c$, so $q$ and $|t|$ are bounded in terms of $c$. Also $\sigma \ge 1 - c$, because $q \ge 3$ and $\mathcal{L} > 1$. So $s$ lies in a compact set that depends only on $c$, and there are finitely many characters $\chi$. Each $L(s, \chi)$ is continuous, so $|L(s, \chi)|$ is bounded in terms of $c$.

For the derivative use Cauchy's estimate @eq:cif-estimates on the circle with the center $s$ and the radius $\frac{1}{\mathcal{L}} < 1$. For a point $s'$ on it let $\mathcal{L}'$ be the number @eq:anch-script-l at $s'$. Then $|t'| \le |t| + 1$ and $\mathcal{L}' \le \mathcal{L} + \log\frac32 \le 2\mathcal{L}$. So $\sigma' \ge 1 - \frac{c + 1}{\mathcal{L}} \ge 1 - \frac{2c + 2}{\mathcal{L}'}$. By the first part with $2c + 2$ in place of $c$, $|L(s', \chi)| = O_c(\mathcal{L})$. Hence $|L'(s, \chi)| \le \mathcal{L} \cdot O_c(\mathcal{L})$.
:::

::: check chk:anch-l-functions
1. Let $\chi$ be the character modulo $6$ that is induced from $\chi_{-3}$. Find $L(0, \chi)$ in two ways.
2. How many terms of $\sum \chi_{-4}(n) \frac1n$ does @eq:anch-l-tail ask for if the error must be below $10^{-6}$?
3. Why is $L(s, \chi)$ entire for $\chi \neq \chi_0$, although each $\zeta(s, \frac aq)$ has a pole?
:::
