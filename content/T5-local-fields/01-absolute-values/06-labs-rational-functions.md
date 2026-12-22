---
title: The places of k(t)
---

## Orders at a polynomial

Let $k$ be a field and $K = k(t)$. Over $\mathbb{C}$ the points $a$ gave the places, by the factors $t - a$. Over a field like $\mathbb{F}_2$ there are irreducible polynomials of higher degree, and they take part too.

Let $P \in k[t]$ be monic and irreducible. For $f \in K^\times$ let $\operatorname{ord}_P(f)$ be the exponent of $P$ in the factorization of $f$ into irreducible polynomials, with negative exponents for the denominator. Let $f = \frac gh$ with $g, h \in k[t]$. We set $\operatorname{ord}_\infty(f) = \deg h - \deg g$. This does not depend on the choice of $g$ and $h$. We fix $c > 1$ and define, for $f \neq 0$,
$$ \lvert f \rvert_P = c^{-\deg(P) \operatorname{ord}_P(f)} , \qquad \lvert f \rvert_\infty = c^{-\operatorname{ord}_\infty(f)} = c^{\deg g - \deg h} . $$ {#eq:labs-place-values}
If $k$ is finite with $q$ elements, the usual choice is $c = q$. Then $\lvert P \rvert_P = \frac{1}{q^{\deg P}}$, and $q^{\deg P}$ is the number of elements of $k[t]/(P)$. This is the exact analogue of $\lvert p \rvert_p = \frac1p$.

These are nonarchimedean absolute values. For $P$ the reason is the same as for a prime number. Two functions $f_1, f_2$ with $\operatorname{ord}_P \geq n$ are $P^n$ times fractions whose denominators are not divisible by $P$, and so is the sum. For infinity we put $t = \frac1u$. A polynomial $a_nt^n + \dots + a_0$ with $a_n \neq 0$ becomes $u^{-n}(a_n + \dots + a_0u^n)$, and the bracket is not divisible by $u$. So $\operatorname{ord}_\infty$ on $k(t)$ is the order at the polynomial $u$ on $k(u)$.

::: theorem thm:labs-rational-places (The places of $k(t)$ that are trivial on $k$)
Let $k$ be a field, and let $\lvert f \rvert$ be a nontrivial absolute value on $k(t)$ with $\lvert a \rvert = 1$ for all $a \in k^\times$. Then exactly one of the following holds:

1. $\lvert f \rvert$ is equivalent to $\lvert f \rvert_P$ for exactly one monic irreducible polynomial $P \in k[t]$;
2. $\lvert f \rvert$ is equivalent to $\lvert f \rvert_\infty$.

The residue field is $k[t]/(P)$ in the first case and $k$ in the second.
:::

The plan is that of Ostrowski's theorem. We look at the elements of $k[t]$ that are small. If $t$ is not large, they form a prime ideal, and this ideal gives $P$. If $t$ is large, the term of highest degree decides, and we are at infinity.

::: proof
The integers $n \cdot 1$ lie in $k$, so their sizes are at most $1$. By @prop:padl-nonarchimedean the absolute value is nonarchimedean.

*Case 1: $\lvert t \rvert \leq 1$.* Then $\lvert g \rvert \leq 1$ for all $g \in k[t]$ by the strong triangle inequality. Let $\mathfrak{a} = \{g \in k[t] : \lvert g \rvert < 1\}$. This is an ideal, and $1 \notin \mathfrak{a}$. If $g, h \notin \mathfrak{a}$, then $\lvert gh \rvert = 1$ and $gh \notin \mathfrak{a}$. So $\mathfrak{a}$ is a prime ideal. It is not $0$, because otherwise all nonzero polynomials and all their quotients would have the size $1$. Hence $\mathfrak{a} = (P)$ with one monic irreducible polynomial $P$. Each $f \in K^\times$ is $P^n\frac gh$ with $n = \operatorname{ord}_P(f)$ and polynomials $g, h$ that are not divisible by $P$. So $\lvert g \rvert = \lvert h \rvert = 1$ and $\lvert f \rvert = \lvert P \rvert^{\operatorname{ord}_P(f)}$. Since $0 < \lvert P \rvert < 1$, this is a power of $\lvert f \rvert_P$ with a positive exponent.

*Case 2: $\lvert t \rvert > 1$.* Let $g = a_nt^n + \dots + a_0$ with $a_n \neq 0$. The nonzero terms have the sizes $\lvert t \rvert^i$, and $\lvert t \rvert^n$ is larger than the others. So $\lvert g \rvert = \lvert t \rvert^{\deg g}$. For $f = \frac gh$ we get $\lvert f \rvert = \lvert t \rvert^{-\operatorname{ord}_\infty(f)}$, a power of $\lvert f \rvert_\infty$ with a positive exponent.

*No two are equivalent.* The polynomial $P$ has $\lvert P \rvert_P < 1$ and $\lvert P \rvert_\infty > 1$. For another monic irreducible polynomial $Q$ it has $\lvert P \rvert_Q = 1$. Equivalent absolute values agree on the question whether a size is less than $1$.

*Residue fields.* Let $\mathcal{O}$ be the valuation ring of $P$ with maximal ideal $\mathfrak{m}$. The map $k[t] \to \mathcal{O}/\mathfrak{m}$ has the kernel $(P)$. It is surjective: let $\frac gh \in \mathcal{O}$ with $P \nmid h$. Since $k[t]/(P)$ is a field, there is $h' \in k[t]$ with $hh' \equiv 1 \pmod P$, and $\frac gh - gh' = \frac{g(1 - hh')}{h} \in \mathfrak{m}$. So the residue field is $k[t]/(P)$. The place $\infty$ is the place $u$ of $k(u)$, with the residue field $k[u]/(u) = k$.
:::

If $k$ is finite, or algebraic over a finite field, then every absolute value is trivial on $k$ by @prop:labs-characteristic-p. So the theorem gives all places of $k(t)$. There is no archimedean one. For $k = \mathbb{Q}$ there are many more places, as @sec:labs-definition and @sec:labs-gauss-norm show.

## The places over the field with two elements

::: example ex:labs-places-f2 (The places of $\mathbb{F}_2(t)$ of small degree)
The degree of a place is the degree of its residue field over $k$. For $P$ this is $\deg P$, and for $\infty$ it is $1$. A polynomial of degree $2$ or $3$ over $\mathbb{F}_2$ is irreducible exactly when it has no zero. No zero at $0$ means that the constant term is $1$, and no zero at $1$ means that the number of terms is odd. This leaves the following list.

| degree | places | residue field |
| --- | --- | --- |
| $1$ | $t$, $t + 1$, $\infty$ | $\mathbb{F}_2$ |
| $2$ | $t^2 + t + 1$ | $\mathbb{F}_4$ |
| $3$ | $t^3 + t + 1$, $t^3 + t^2 + 1$ | $\mathbb{F}_8$ |

@fig:labs-places shows the list. In each degree the number is finite. The same is true for $\mathbb{Q}$: only finitely many places have a residue field with at most $N$ elements.
:::

::: figure fig:labs-places {fig=t5-labs-places width=0.95}
The six places of $\mathbb{F}_2(t)$ of degree at most $3$. The height is the degree. A place of degree $d$ stands for $d$ conjugate points over an algebraic closure of $\mathbb{F}_2$, drawn as small dots.
:::

Why do several points give one place? Let $\alpha$ and $\alpha + 1$ be the zeros of $t^2 + t + 1$ in $\mathbb{F}_4$. A function $f \in \mathbb{F}_2(t)$ with a zero at $\alpha$ also has a zero at $\alpha + 1$, because the automorphism of $\mathbb{F}_4$ exchanges them and does not change the coefficients of $f$. Functions over $\mathbb{F}_2$ cannot separate the two points. So they form one place, and it counts twice in the sum of the orders.

## The product formula

::: proposition prop:labs-product-formula (Product formula for $k(t)$)
Let $f \in k(t)^\times$. Then $\operatorname{ord}_P(f) = 0$ for all but finitely many $P$, and
$$ \operatorname{ord}_\infty(f) + \sum_P \deg(P)\operatorname{ord}_P(f) = 0 , \qquad \text{that is,} \qquad \lvert f \rvert_\infty \cdot \prod_P \lvert f \rvert_P = 1 . $$ {#eq:labs-product-formula}
Here $P$ runs through the monic irreducible polynomials in $k[t]$.
:::

::: proof
By unique factorization $f = a\prod_P P^{n_P}$ with $a \in k^\times$ and $n_P = \operatorname{ord}_P(f)$, almost all $0$. The degree of the numerator minus the degree of the denominator is $\sum_P n_P\deg P$, and this is $-\operatorname{ord}_\infty(f)$. The second form follows from @eq:labs-place-values.
:::

::: example ex:labs-product-f2 (A function over $\mathbb{F}_2$)
Let $f = \frac{t^4 + t}{t^3 + t + 1}$ over $\mathbb{F}_2$. The numerator is $t(t^3 + 1) = t(t + 1)(t^2 + t + 1)$. The orders are $1$ at $t$, at $t + 1$ and at $t^2 + t + 1$, they are $-1$ at $t^3 + t + 1$, and $\operatorname{ord}_\infty(f) = 3 - 4 = -1$. The sum with the degrees as weights is $1 + 1 + 2 - 3 - 1 = 0$. Without the weights it is $1$. With $c = 2$ the sizes are $\frac12, \frac12, \frac14, 8, 2$, and their product is $1$.
:::

The product formula has a first use at once. A function that is small at one place must be large at another one. So a function with no pole at any place has no zero either, and it is a constant (@exr:labs-no-pole). For $\mathbb{Q}$ the same argument gives a short list too: a rational number with $\lvert x \rvert_v \leq 1$ at all places is $0$, $1$ or $-1$.

Which of the two fields is easier? In $k(t)$ all places are of one kind, there are no carries, and derivatives exist. In $\mathbb{Q}$ one place is archimedean. A result for $k(t)$ is often a first test of a conjecture for $\mathbb{Q}$. The completion of $k(t)$ at the place $t$ is $k((t))$, and at the place $\infty$ it is $k((\frac 1t))$. Chapter 2 describes the completion at every place.

::: check chk:labs-rational-functions
1. Find all orders of $\frac{t^2 + 1}{t^3 + t^2 + 1}$ over $\mathbb{F}_2$, and check the product formula.
2. How many places of degree $1$ and of degree $2$ does $\mathbb{F}_3(t)$ have?
3. Over $\mathbb{R}$, what are the degrees of the places of $\mathbb{R}(t)$, and what are their residue fields?
:::
