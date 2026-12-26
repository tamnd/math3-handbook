---
title: $\pi$ is transcendental
---

For $\pi$ we do not have a sequence of powers. We have one equation, $e^{i\pi} = -1$. If $\pi$ is algebraic, then so is $i\pi$. Lindemann saw how to use this. Multiply the factors $1 + e^{\alpha}$ over all conjugates $\alpha$ of $i\pi$. The factor of $i\pi$ is $0$, so the product is $0$. Then expand the product. Hermite's integral then works for the new exponents, which are algebraic numbers in place of integers.

::: theorem thm:dliu-pi (Lindemann's theorem) {lean="none: not in the pinned Mathlib, which has irrational_pi; later versions have Real.transcendental_pi"}
The number $\pi$ is transcendental.
:::

The theorem that $\pi$ is transcendental is **Lindemann's theorem**. The plan of the proof:

1. An algebraic $i\pi$ gives a relation $A + e^{\beta_1} + \dots + e^{\beta_n} = 0$ with an integer $A \geq 1$ and nonzero $\beta_j$. The auxiliary function has zeros of order $p$ at all $\beta_j$ and of order $p - 1$ at $0$.
2. The sum of the integrals $I(\beta_j)$, divided by $(p-1)!$, is small.
3. The same number is an integer, because the sum runs over all $\beta_j$. The prime $p$ does not divide it.
4. A nonzero integer is at least $1$ in absolute value.

::: proof
Suppose that $\pi$ is algebraic. The algebraic numbers form a field that contains $i$, so $i\pi$ is algebraic. Let $\alpha_1 = i\pi, \alpha_2, \dots, \alpha_d$ be the roots of its minimal polynomial over $\mathbb{Q}$.

*The relation.* One factor of $\prod_k(1 + e^{\alpha_k})$ is $1 + e^{i\pi} = 0$. Expand the product. For each subset $S$ of $\{1, \dots, d\}$ we get one term $e^{\sigma_S}$ with $\sigma_S = \sum_{k \in S}\alpha_k$, and so
$$ \sum_Se^{\sigma_S} = 0 \qquad (2^d \text{ terms}) . $$
Some of the sums $\sigma_S$ are $0$. Let $A$ be their number. The empty set gives $\sigma_{\varnothing} = 0$, so $A \geq 1$. Let $\beta_1, \dots, \beta_n$ be the other sums, each as often as it occurs, with $n = 2^d - A$. Then
$$ A + e^{\beta_1} + \dots + e^{\beta_n} = 0 . $$ {#eq:dliu-pi-relation}
In particular $n \geq 1$, because $A \neq 0$.

*A polynomial with integer coefficients.* The coefficients of $\prod_S(x - \sigma_S)$ are polynomials in $\alpha_1, \dots, \alpha_d$ with integer coefficients. A permutation of the $\alpha_k$ permutes the subsets, so these polynomials are symmetric. By @cor:splf-symmetric-roots the coefficients are rational. The product is $x^A\prod_j(x - \beta_j)$, so $g(x) = \prod_j(x - \beta_j)$ also has rational coefficients. Choose an integer $l \geq 1$ for which $h = lg$ has integer coefficients. The leading coefficient of $h$ is $l$, and $h(0) = l(-1)^n\beta_1 \cdots \beta_n \neq 0$.

The numbers $\beta_j$ need not be algebraic integers, but the $l\beta_j$ are. They are the roots of
$$ \prod_{j=1}^{n}(x - l\beta_j) = l^{n-1}h(x/l) , $$
which is monic with integer coefficients. So by @thm:splf-symmetric-fundamental, for each $i \geq 0$ the sum $\sum_j(l\beta_j)^i$ is an integer.

*The auxiliary function.* For a prime $p$ let
$$ f(x) = l^{np-1}x^{p-1}h(x)^p . $$ {#eq:dliu-pi-function}
The degree is $np + p - 1$. Take $F$ and $I$ as in @lem:dliu-hermite-identity. By @eq:dliu-pi-relation,
$$ J = \sum_{j=1}^{n}I(\beta_j) = F(0)\sum_{j=1}^{n}e^{\beta_j} - \sum_{j=1}^{n}F(\beta_j) = -AF(0) - \sum_{j=1}^{n}F(\beta_j) . $$ {#eq:dliu-pi-sum}

*The sum over the $\beta_j$ is divisible by $p!$.* Since $f$ has a zero of order at least $p$ at $\beta_j$, only the derivatives $f^{(i)}$ with $i \geq p$ count in $F(\beta_j)$. Such a derivative has the form $i!\,l^{np-1}g_i(x)$ with $g_i \in \mathbb{Z}[x]$, because the coefficients of $f^{(i)}/i!$ are integers times binomial coefficients. The degree of $g_i$ is at most $np + p - 1 - i \leq np - 1$. So $l^{np-1}g_i(\beta_j)$ is a combination of the numbers $l^{np-1-r}(l\beta_j)^r$ with $r \leq np - 1$ and integer coefficients that do not depend on $j$. The sum over $j$ is an integer. Hence $\sum_jF(\beta_j)$ is an integer multiple of $p!$.

*The value at $0$ is not.* The least power of $x$ in $f$ is $x^{p-1}$, with the coefficient $l^{np-1}h(0)^p$. So $F(0)$ is an integer, and
$$ \frac{F(0)}{(p-1)!} \equiv l^{np-1}h(0)^p \pmod p . $$
Choose $p$ greater than $A$, $l$ and $\lvert h(0)\rvert$. Then $J/(p-1)!$ is an integer with
$$ \frac{J}{(p-1)!} \equiv -A\,l^{np-1}h(0)^p \not\equiv 0 \pmod p . $$
So $\lvert J\rvert \geq (p-1)!$.

*$J$ is small.* Let $B$ be the largest $\lvert\beta_j\rvert$, and let $M$ be the maximum of $\lvert h\rvert$ on the disc $\lvert x\rvert \leq B$. This disc contains the segments from $0$ to $\beta_j$. The bound in @lem:dliu-hermite-identity gives
$$ \lvert J\rvert \leq nBe^B \cdot l^{np-1}B^{p-1}M^p \leq C^p $$
for a constant $C$ that depends on $n$, $l$, $B$ and $M$, but not on $p$. For a large prime $p$ we have $C^p < (p-1)!$, a contradiction.
:::

The new point is that a single $F(\beta_j)$ need not be an integer. But the sum over all of them is an integer, because it is symmetric.

::: example ex:dliu-root-ten (Is $\pi$ equal to the square root of ten?)
The number $\sqrt{10} = 3.162\ldots$ is close to $\pi$. Let us follow the proof for the assumption $\pi = \sqrt{10}$. The conjugates of $i\sqrt{10}$ are $\pm i\sqrt{10}$, so $d = 2$. The four sums are $0$, $i\sqrt{10}$, $-i\sqrt{10}$ and $0$. Two of them are $0$, so $A = 2$ and $n = 2$, and
$$ h(x) = g(x) = x^2 + 10, \qquad l = 1, \qquad f(x) = x^{p-1}(x^2+10)^p . $$
The assumption would give $2 + 2\cos\sqrt{10} = 0$. For $p = 3$ the integer $-\bigl(2F(0) + F(i\sqrt{10}) + F(-i\sqrt{10})\bigr)/2!$ is $1360$. It is $1$ modulo $3$, as the congruence with $-2 \cdot 10^3$ says. The proof takes $p > 10$, and then a large $p$. The true value of $2 + 2\cos\sqrt{10}$ is $0.00042\ldots$
:::

## The circle and the square

::: corollary cor:dliu-circle (The circle cannot be squared) {lean="none: rests on Lindemann's theorem"}
Let a circle with radius $1$ be given. No construction with ruler and compass gives a square with the same area.
:::

::: proof
The area of the circle is $\pi$, so the side of the square is $\sqrt\pi$, as in @fig:dliu-circle. Suppose that this length could be constructed. Then $\sqrt\pi$ is a [[constructible-number]] (@def:rcc-constructible-number), and so is $\pi = \sqrt\pi \cdot \sqrt\pi$ (@prop:rcc-field). A constructible number is algebraic by @thm:rcc-wantzel. But $\pi$ is transcendental.
:::

::: figure fig:dliu-circle {fig=t8-dliu-circle width=0.55}
A circle with radius $1$ and a square with the same area. The side of the square is $\sqrt\pi = 1.772\ldots$, and no ruler and compass construction gives it.
:::

A5 proved the other impossible constructions with degrees of fields. For the circle it had to state the theorem on $\pi$ without proof, and the gap is now closed.

The two proofs have the same skeleton. Chapter 4 uses it for a relation $\sum\gamma_je^{\alpha_j} = 0$ with arbitrary algebraic numbers $\gamma_j$ and $\alpha_j$. The theorem of Lindemann and Weierstrass there contains both theorems of this chapter (@prop:aclo-hermite-lindemann states a part of it).

::: check chk:dliu-pi
1. Why is $A \geq 1$, and why does the proof need $A \neq 0$?
2. Which step fails if we use only $\beta_1 = i\pi$ in place of all $\beta_j$?
3. Is $\sqrt\pi$ transcendental? Is $\pi^2 + \pi$?
:::
