---
title: Siegel's theorem
---

A zero of $L(s, \chi)$ close to $1$ goes together with a small value $L(1, \chi)$. So we look for a lower bound of this value. It must be better than each power of $q$, however small its exponent is.

## A product of four series

Two real characters gave the repulsion of zeros in Section 6.6. We take the same four functions again, but now the functions themselves and not their logarithmic derivatives. First an example. For $D = -3$ and $D = -4$ the product
$$ \zeta(s) \, L(s, \chi_{-3}) \, L(s, \chi_{-4}) \, L(s, \chi_{-3} \chi_{-4}) = 1 + \frac{1}{4^s} + \frac{1}{9^s} + \frac{4}{13^s} + \frac{1}{16^s} + \frac{2}{25^s} + \frac{1}{36^s} + \frac{4}{37^s} + \cdots $$
has no negative coefficient. A prime $p \equiv 1 \pmod{12}$ has the coefficient $4$, and every other prime has the coefficient $0$ (@fig:ansg-four-factors).

::: figure fig:ansg-four-factors {fig=t3-ansg-four-factors width=0.9}
The coefficients $b(n)$ for $D = -3$ and $D = -4$ and $n \le 200$. A circle marks each $n$ with $b(n) > 0$. No coefficient is negative, and the primes $13, 37, 61, 73, \dots$ have the value $4$.
:::

::: lemma lem:ansg-four-factors (Four factors)
Let $\chi_1$ modulo $q_1$ and $\chi_2$ modulo $q_2$ be real characters, and let $\chi_1 \chi_2$ be their product, a character modulo $q_1 q_2$. For $\sigma > 1$ let
$$ F(s) = \zeta(s) \, L(s, \chi_1) \, L(s, \chi_2) \, L(s, \chi_1 \chi_2) = \sum_{n = 1}^\infty \frac{b(n)}{n^s} . $$ {#eq:ansg-four-factors}

1. All $b(n)$ are real, $b(n) \ge 0$, and $b(1) = 1$.
2. If $\chi_1$, $\chi_2$ are not principal and different primitive characters induce them, then $F$ is holomorphic in $\sigma > 0$ except for a simple pole at $s = 1$. Its residue there is $\lambda = L(1, \chi_1) L(1, \chi_2) L(1, \chi_1 \chi_2) > 0$.
:::

::: proof
*Part 1.* We add the four series of @lem:anpr-log-l. For $\sigma > 1$ this gives a series for a logarithm of $F(s)$:
$$ \sum_p \sum_{k = 1}^\infty \frac{1 + \chi_1(p^k) + \chi_2(p^k) + \chi_1 \chi_2 (p^k)}{k \, p^{ks}} = \sum_p \sum_{k = 1}^\infty \frac{(1 + \chi_1(p^k))(1 + \chi_2(p^k))}{k \, p^{ks}} . $$ {#eq:ansg-log-four}
Each factor $1 + \chi_i(p^k)$ is $0$, $1$ or $2$. So this is a Dirichlet series $G(s) = \sum_{n \ge 2} \frac{g(n)}{n^s}$ with $g(n) \ge 0$. Then $F = e^G = \sum_m \frac{G^m}{m!}$. All series converge absolutely, so we may multiply them out and collect the terms with the same $n$. Sums and products of numbers $\ge 0$ are $\ge 0$. The number $1$ comes only from $m = 0$, and this gives $b(1) = 1$.

*Part 2.* By @lem:anzr-two-characters the character $\chi_1 \chi_2$ is not principal. So the last three factors are holomorphic in $\sigma > 0$, and $\zeta(s)$ has its simple pole with the residue $1$. The three values at $1$ are positive by @thm:anpr-lower-bound.
:::

Nothing here needs that $\chi_1 \chi_2$ is primitive. For example $\chi_{-3} \chi_{-15}$ is a character modulo $45$. It is $0$ at the multiples of $3$, and elsewhere it is $\chi_5$. So $L(s, \chi_{-3} \chi_{-15}) = (1 - \chi_5(3) 3^{-s}) L(s, \chi_5)$. The bounds that we use now hold for all characters $\chi \neq \chi_0$. The exercise @exr:ansg-local-factors finds the numbers $b(p^k)$ directly from the Euler product.

## Values just below 1

Such a product is large near $1$ unless $\lambda$ is small. The next lemma makes this precise. We expand around the point $2$, where the coefficients show their sign.

::: lemma lem:ansg-disc (A lower bound to the left of 1)
Let $b_n \ge 0$ with $b_1 \ge 1$, let $f(s) = \sum b_n n^{-s}$ converge for $\sigma > 1$, and let $\lambda \ge 0$. Suppose that $f(s) - \frac{\lambda}{s - 1}$ has a holomorphic continuation to a region that contains the disc $|s - 2| \le \frac43$. Let $B \ge 1$ be a bound for its absolute value on the circle $|s - 2| = \frac43$. Then for $\frac78 \le s < 1$
$$ f(s) \ge \frac12 - \frac{\lambda}{1 - s} \, (16 B)^{6(1 - s)} . $$ {#eq:ansg-disc}
:::

::: proof
For $|s - 2| < 1$ we write $f(s) = \sum_{m \ge 0} a_m (2 - s)^m$. The $m$-th derivative of $n^{-s}$ is $(-\log n)^m n^{-s}$. So
$$ a_m = \frac{(-1)^m}{m!} f^{(m)}(2) = \frac{1}{m!} \sum_{n = 1}^\infty \frac{b_n \log^m n}{n^2} \ge 0 , \qquad a_0 = f(2) \ge 1 . $$ {#eq:ansg-taylor}
Moreover $\frac{\lambda}{s - 1} = \frac{\lambda}{1 - (2 - s)} = \sum_m \lambda (2 - s)^m$. So the function $f(s) - \frac{\lambda}{s - 1}$ has the coefficients $a_m - \lambda$. Its series converges in the disc of radius $\frac43$, and by Cauchy's bound $|a_m - \lambda| \le B \big( \frac34 \big)^m$.

Let $\frac78 \le s < 1$, so $1 < 2 - s \le \frac98$. Since $\frac34 \cdot \frac98 = \frac{27}{32}$, the terms with $m \ge M$ add at most
$$ B \sum_{m \ge M} \Big( \frac{27}{32} \Big)^m = \frac{32}{5} B \Big( \frac{27}{32} \Big)^M . $$ {#eq:ansg-tail}
In the terms with $m < M$ we drop all $a_m$ except $a_0 \ge 1$:
$$ \sum_{m < M} (a_m - \lambda)(2 - s)^m \ge 1 - \lambda \sum_{m < M} (2 - s)^m = 1 - \lambda \, \frac{(2 - s)^M - 1}{1 - s} . $$
Now we add $\frac{\lambda}{s - 1} = -\frac{\lambda}{1 - s}$. The $-1$ in the numerator cancels, and
$$ f(s) \ge 1 - \frac{\lambda (2 - s)^M}{1 - s} - \frac{32}{5} B \Big( \frac{27}{32} \Big)^M . $$ {#eq:ansg-before-choice}
Let $M$ be the least integer for which the last term is at most $\frac12$. Since $\frac{1}{\log(32/27)} < 5.9$, we have $M \le 5.9 \log(12.8 B) + 1 < 6 \log(16 B)$. Finally $2 - s = 1 + (1 - s) \le e^{1 - s}$, so $(2 - s)^M \le (16 B)^{6(1 - s)}$.
:::

We need $B$ for two functions. On the circle $|s - 2| = \frac43$ we have $\sigma \ge \frac23$, $|s - 1| \ge \frac13$, and $\frac{|s|}{\sigma} \le \frac{3}{\sqrt 5} < 1.35$. (The largest quotient belongs to the tangent from the origin.) So @eq:anch-l-tail gives $|L(s, \chi)| \le 1.35 \, q$ for $\chi \neq \chi_0$. In the same way $|\zeta(s)| \le \frac{1}{|s - 1|} + 1 + \frac{|s|}{\sigma} \le 5.35$. The same bounds give $|L(1, \chi)| \le q$, so $\big| \frac{\lambda}{s - 1} \big| \le 3 N$, where $N$ is the product of the moduli.

- For $f(s) = \zeta(s) L(s, \chi)$ with a real $\chi \neq \chi_0$ modulo $q$ the coefficients are the numbers $r(n) \ge 0$ of @lem:anpr-positive, and $\lambda = L(1, \chi)$. Here $N = q$, and $B = 16 q$ is enough. So for $\frac78 \le s < 1$
$$ \zeta(s) L(s, \chi) \ge \frac12 - \frac{L(1, \chi)}{1 - s} \, (256 \, q)^{6(1 - s)} . $$ {#eq:ansg-two-below}
- For the four factors in part 2 of @lem:ansg-four-factors we have $N = (q_1 q_2)^2$, since the product has the modulus $q_1 q_2$. Since $5.35 \cdot 1.35^3 + 3 < 16.2$, we look once more: with $\frac{3}{\sqrt 5}$ in place of $1.35$ the number is less than $16$. So $B = 16 N$ is enough, and
$$ F(s) \ge \frac12 - \frac{\lambda}{1 - s} \, \big( 256 \, (q_1 q_2)^2 \big)^{6(1 - s)} . $$ {#eq:ansg-four-below}

Both inequalities are used in the same way. At a point where the left side is $\le 0$, the residue $\lambda$ cannot be small.

## The theorem

::: theorem thm:ansg-siegel (Siegel's theorem)
For every $\varepsilon > 0$ there is a number $C(\varepsilon) > 0$ such that for every $q > 1$ and every real primitive character $\chi$ modulo $q$
$$ L(1, \chi) \ge C(\varepsilon) \, q^{-\varepsilon} . $$ {#eq:ansg-siegel}
:::

::: proof
Let $\delta = \min\big( \frac{\varepsilon}{24}, \frac18 \big)$. We ask one question: is there a real primitive character with a modulus greater than $1$ whose L-function has a zero in the interval $[1 - \delta, 1)$?

*Case 1: there is none.* Let $\chi$ be a real primitive character modulo $q > 1$. The function $L(s, \chi)$ is real and continuous on $[1 - \delta, \infty)$, positive for $s > 1$, and it has no zero for $1 - \delta \le s \le 1$. So $L(1 - \delta, \chi) > 0$. By @eq:anzf-negative $\zeta(1 - \delta) < 0$. So the left side of @eq:ansg-two-below at $s = 1 - \delta$ is negative, and
$$ L(1, \chi) \ge \frac{\delta}{2} \, (256 \, q)^{-6 \delta} \ge \frac{\delta}{2} \cdot 256^{-6\delta} \, q^{-\varepsilon} . $$ {#eq:ansg-case-one}

*Case 2: there is one.* We choose one such character now, before $\chi$ is given. Among the least moduli with such a character take one character $\chi_1$, let $q_1$ be its modulus, and let $\beta_1 \in [1 - \delta, 1)$ be a zero of $L(s, \chi_1)$. These three things depend only on $\varepsilon$.

Let $\chi \neq \chi_1$ be a real primitive character modulo $q > 1$. We use @eq:ansg-four-below for $\chi_1$ and $\chi$ at the point $s = \beta_1$. There $F(\beta_1) = 0$, because $L(\beta_1, \chi_1) = 0$ and the other factors are finite. Since $1 - \beta_1 \le \delta$, we get
$$ L(1, \chi_1) \, L(1, \chi) \, L(1, \chi_1 \chi) = \lambda \ge \frac{1 - \beta_1}{2} \, \big( 256 \, (q_1 q)^2 \big)^{-6\delta} . $$ {#eq:ansg-lambda-below}
From above we use $|L(1, \psi)| \le \log Q + 2$ for each character $\psi \neq \chi_0$ modulo $Q$ (@exr:ansg-upper-l-one). So
$$ L(1, \chi) \ge \frac{1 - \beta_1}{2 \, (\log q_1 + 2)(\log(q_1 q) + 2)} \, (256 \, q_1^2)^{-6\delta} \, q^{-12\delta} . $$ {#eq:ansg-case-two}
Here $q^{-12\delta} \ge q^{-\varepsilon/2}$. The logarithm costs little: $\log(q_1 q) + 2 \le \big( \log q_1 + 2 + \frac2\varepsilon \big) q^{\varepsilon/2}$, because $\log y \le y$ for $y = q^{\varepsilon/2}$. So $L(1, \chi) \ge C q^{-\varepsilon}$ with a number $C > 0$ that depends on $\varepsilon$, $q_1$ and $\beta_1$, but not on $\chi$.

*The character $\chi_1$ itself.* The number $L(1, \chi_1)$ is positive. If we replace $C$ by the smaller one of $C$ and $L(1, \chi_1) \, q_1^\varepsilon$, then @eq:ansg-siegel also holds for $\chi = \chi_1$.
:::

This is [[siegel-theorem-l-functions|**Siegel's theorem on L-functions**]]. It has no exception for small $q$, because the two inequalities hold for all $q > 1$. It is stated for primitive characters. If a real $\chi \neq \chi_0$ modulo $q$ is induced by $\chi^*$, then $L(1, \chi) = L(1, \chi^*) \prod_{p \mid q} \big( 1 - \frac{\chi^*(p)}{p} \big) \ge L(1, \chi^*) \frac{\varphi(q)}{q}$. So a bound of the same kind holds for all real $\chi \neq \chi_0$.

::: example ex:ansg-quarter (The two cases for one quarter)
Let $\varepsilon = \frac14$. Then $\delta = \frac{1}{96}$ and $6\delta = \frac{1}{16}$. The question is whether some $L(s, \chi)$ has a zero with $1 - \frac{1}{96} \le s < 1$.

In case 1 the inequality @eq:ansg-case-one is
$$ L(1, \chi) \ge \frac{1}{192} \cdot \frac{1}{(256 q)^{1/16}} = \frac{1}{192 \sqrt 2 \; q^{1/16}} . $$
For $q = 163$ this is $0.00268$, and the true value is $0.2461$. In this case $C\big( \frac14 \big) = \frac{1}{272}$ would do.

In case 2 there are a modulus $q_1$ and a zero $\beta_1$ with $0 < 1 - \beta_1 \le \frac{1}{96}$, and @eq:ansg-case-two says
$$ L(1, \chi) \ge \frac{1 - \beta_1}{2 \sqrt 2 \, (\log q_1 + 2)(\log(q_1 q) + 2)} \cdot \frac{1}{(q_1 q)^{1/8}} . $$
This is a good bound for large $q$. But we can put no numbers for $q_1$ and $\beta_1$ into it, since no such zero is known.
:::

::: check chk:ansg-siegel
1. In case 2, why may we not take $\chi = \chi_1$ in the product of the four functions?
2. The proof chooses the least modulus $q_1$. Is this necessary?
3. Which step fails if $\zeta(s)$ is left out of the product $F(s)$?
:::
