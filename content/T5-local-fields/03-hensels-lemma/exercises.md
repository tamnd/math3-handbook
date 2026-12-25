---
title: Exercises
---

::: exercise exr:lhen-root-minus-one {level=1}
Find the first four digits of both square roots of $-1$ in $\mathbb{Q}_{13}$.
:::

::: exercise exr:lhen-cubes-seven {level=1}
Which of the numbers $2, 6, 7, 8$ are cubes in $\mathbb{Q}_7$?
:::

::: exercise exr:lhen-factor-three {level=1}
Factor $x^3 - x + 6$ modulo $3$, and find the factors of the lifted factorization in $\mathbb{Z}_3[x]$ modulo $27$.
:::

::: exercise exr:lhen-no-simple-root {level=1}
Find a monic irreducible $f(x) \in \mathbb{Q}[x]$ with coefficients in $\mathbb{Z}$ that has a root in $\mathbb{Z}_2$ but no simple root modulo $2$.
:::

::: exercise exr:lhen-artin-schreier {level=2}
Let $a \in \mathbb{Z}_2$. Show that $x^2 + x + a$ has a root in $\mathbb{Q}_2$ if and only if $a$ is even. What does the discriminant then say about the squares among the units of $\mathbb{Z}_2$?
:::

::: exercise exr:lhen-not-integral {level=2}
Let $f(x) = x^n + a_{n - 1}x^{n - 1} + \dots + a_0$ be irreducible over $\mathbb{Q}_p$ with $a_0 \notin \mathbb{Z}_p$. Show that $\lvert a_i \rvert < \lvert a_0 \rvert$ for $1 \leq i \leq n - 1$. This is stronger than @cor:lhen-ends. Give an example of degree $3$ with $a_1, a_2 \notin \mathbb{Z}_p$.
:::

::: exercise exr:lhen-quartic-every-prime {level=2}
Show that $x^4 + 1$ is irreducible over $\mathbb{Q}$, and that it is a product of two polynomials of degree $2$ modulo every prime. Use that one of $-1, 2, -2$ is a square modulo $p$.
:::

::: exercise exr:lhen-hyperbola {level=2}
Find the number of zeros of $xy - p$ modulo $p^n$ for all $n \geq 1$. For which zeros modulo $p$ does the count of @prop:lhen-smooth fail?
:::

::: exercise exr:lhen-roots-power-series {level=2}
Find all roots of unity in $\mathbb{F}_q((t))$, of every order.
:::

::: exercise exr:lhen-accuracy {level=2}
Let $K$ be complete with $2 \neq 0$ in $K$. Let $u, a \in \mathcal{O}$ and $f(x) = x^2 - u$ with $f(a) \neq 0$ and $t = \lvert f(a) \rvert/\lvert f'(a) \rvert^2 < 1$.

1. Show that the Newton sequence of @prop:lhen-newton satisfies $\lvert \xi - a_n \rvert = \lvert 2a \rvert\,t^{2^n}$ for all $n$. So the bound there cannot be improved.
2. How many steps from $a = 3$ give $\sqrt2 \in \mathbb{Q}_7$ with $100$ correct digits?
:::

::: exercise exr:lhen-selmer-small {level=2}
Show that the equation $3x^3 + 4y^3 + 5z^3 = 0$ of Selmer has a zero other than $(0, 0, 0)$ in $\mathbb{Q}_2$, $\mathbb{Q}_3$ and $\mathbb{Q}_5$. Look for zeros with one coordinate $0$.
:::

::: exercise exr:lhen-selmer-large {level=3}
Show that the equation of @exr:lhen-selmer-small has a zero other than $(0, 0, 0)$ in $\mathbb{Q}_p$ for each prime $p > 5$. Treat $p \equiv 2 \pmod 3$ first. For $p \equiv 1 \pmod 3$ let $C_0$ be the group of cubes in $\mathbb{F}_p^\times$, let $C_1, C_2$ be its other cosets, and count the $v \in C_i$ with $v + 1 \in C_j$.
:::

::: exercise exr:lhen-factor-digits {level=3}
Let $K$ be complete, and let $f = gh$ and $f^* = g^*h^*$ be products of monic polynomials in $\mathcal{O}[x]$. Suppose that $\bar g = \bar g^*$ and $\bar h = \bar h^*$ are coprime. Show that
$$ \max(\lVert g - g^* \rVert, \lVert h - h^* \rVert) = \lVert f - f^* \rVert . $$
So how many digits of the two factors are fixed by the digits of $f$ modulo $\pi^m$, if the value group is discrete?
:::

::: exercise exr:lhen-liouville {level=3}
Let $\xi = \sum_{n \geq 1} p^{n!} \in \mathbb{Z}_p$. Show that $\xi$ is not a root of any nonzero $f(x) \in \mathbb{Z}[x]$. Compare the real and the $p$-adic size of the integers $f(s_N)$, where $s_N$ is the partial sum up to $N$.
:::

::: exercise exr:lhen-algebraic-series {level=3}
Let $A$ be the ring of all series in $\mathbb{Q}[[t]]$ that are algebraic over $\mathbb{Q}(t)$.

1. Show that $A$ is a henselian discrete valuation ring with residue field $\mathbb{Q}$.
2. Show that $\sqrt{1 + t}$ lies in $A$, and that $e(t) = \sum_n t^n/n!$ does not.
3. Conclude that $A$ is not complete. Give a second proof of this by counting.
:::

::: exercise exr:lhen-near-polynomials {level=3}
Let $f(x) \in \mathbb{Q}_p[x]$ be monic of degree $n$ without a multiple root in an algebraic closure. Show that there is an $\varepsilon > 0$ such that each monic $g(x) \in \mathbb{Q}_p[x]$ of degree $n$ with $\lVert f - g \rVert < \varepsilon$ has as many roots in $\mathbb{Q}_p$ as $f(x)$. Use Newton's method near the roots and compactness away from them. Show that the condition on multiple roots is necessary.
:::

::: exercise exr:lhen-no-compactness {level=3}
Let $\mathcal{O} = \mathbb{Q}[[t]]$, and let $C_m$ be the set of all $a \in \mathcal{O}$ whose constant term is an integer $n \geq m$.

1. Show that $C_1 \supseteq C_2 \supseteq \cdots$ are nonempty closed sets with empty intersection. Which step in the proof of @prop:lhen-compactness fails for $\mathcal{O}$?
2. Let $f(x) \in \mathcal{O}[x]$ be a nonzero polynomial in one unknown without a multiple root in an algebraic closure. Suppose that it has a zero modulo $t^m$ for each $m$. Show that it still has a root in $\mathcal{O}$.
:::

::: exercise exr:lhen-two-absolute-values {level=4 source=schmidt1933}
Let $K$ be a field with two nontrivial nonarchimedean absolute values $\lvert x \rvert_1$ and $\lvert x \rvert_2$ that are henselian and not equivalent. Show that $K$ is separably closed. Take an irreducible separable $g(x)$ of degree $n \geq 2$ and a product $h(x)$ of $n$ different factors $x - c_i$. Find a polynomial that is near $g(x)$ for the first absolute value and near $h(x)$ for the second one. What follows for the absolute values for which $\mathbb{Q}_p$ is complete?
:::

::: exercise exr:lhen-compute-degree-twelve {level=2 compute=true}
Factor over $\mathbb{Z}$ the polynomial
$$ x^{12} + 2x^{10} + 3x^9 + x^8 + 15x^7 - x^6 + 9x^5 + 20x^4 + 16x^3 + 4x^2 + 5x + 30 . $$
Use a prime for which the reduction has no multiple factor. How many factors do you find modulo $p$, how many digits do you need by @lem:lhen-coefficient-bound, and how many products do you test?
:::

::: exercise exr:lhen-lean-simple-root {level=2 lean=true}
In Lean with Mathlib, let `f : Polynomial ℤ_[p]` and `a : ℤ_[p]` with `‖f.eval a‖ < 1` and `‖f.derivative.eval a‖ = 1`. Prove that there is a `z : ℤ_[p]` with `f.eval z = 0` and `‖z - a‖ < 1`. Use `hensels_lemma`.
:::

::: lean exr:lhen-lean-simple-root
:::

## Talk about it

- Explain with one example why a solution modulo $8$ can be worth nothing, and what you check before you trust it.
- Newton's method can run away over $\mathbb{R}$. Which property of the absolute value forbids this over $\mathbb{Z}_p$?
- A friend says that completeness and Hensel's lemma are the same thing. What do you answer?
- Project: write a program that finds the solutions of a polynomial modulo $2, 4, 8, \dots$ and draws the tree of the classes. Try $x^2 - 17$, $x^2 - 5$ and the cubic of @sec:lhen-opening. How can you see the roots in the tree?
