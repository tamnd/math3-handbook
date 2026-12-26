---
title: Integral points on curves
---

Which plane curves $f(x, y) = 0$ carry infinitely many points with integer coordinates? Siegel answered this in 1929.

::: theorem thm:dsun-siegel (Siegel, stated) {lean="none: Mathlib has neither the genus of a curve in this form nor the theorem"}
Let $C$ be the curve $f(x, y) = 0$, where $f \in \mathbb{Z}[x, y]$ is irreducible over $\mathbb{C}$. If $C$ has infinitely many points in $\mathbb{Z}^2$, then $C$ has a parametrization by rational functions, and at most two points at infinity on its smooth model.
:::

This is **Siegel's theorem on integral points** [@siegel1929]. In other words, a curve of genus at least $1$ has finitely many integral points, and so has a curve of genus $0$ with at least three points at infinity. A Thue equation with $n \geq 3$ has $n$ points at infinity, the asymptotic directions of @fig:dsun-cubic. The theorem is not effective.

For the curves $y^2 = f(x)$ the unit equation gives a direct proof. We take a cubic $f$ with rational zeros. T4 treats integral points on elliptic curves in general.

::: proposition prop:dsun-hyperelliptic (Three rational zeros) {lean="none: rests on the finiteness of the S-unit equation, which is not in Mathlib"}
Let $f \in \mathbb{Z}[x]$ be a cubic polynomial with three different rational zeros. Then $y^2 = f(x)$ has only finitely many solutions in integers $x, y$.
:::

::: proof
Let $f = a(x - r_1)(x - r_2)(x - r_3)$, and put $X = ax$, $Y = ay$ and $e_i = ar_i$. Then $Y^2 = a^2f(x) = (X - e_1)(X - e_2)(X - e_3)$. The $e_i$ are the zeros of a monic polynomial with integer coefficients, so they are integers. There are at most three $X$ with $Y = 0$. So let $Y \neq 0$.

*Squares.* Write $X - e_i = d_iz_i^2$ with an integer $d_i$ that has no square factor $> 1$ and carries the sign. If a prime $p$ divides $X - e_i$ and $X - e_j$ with $i \neq j$, then it divides $e_i - e_j$. If $p$ divides none of the differences, it divides at most one of the three factors, with an even exponent, as the product is $Y^2$. So $d_i$ is $\pm$ a product of different primes that divide $D = (e_1 - e_2)(e_1 - e_3)(e_2 - e_3)$. There are finitely many triples $(d_1, d_2, d_3)$. Fix one.

*Units.* Let $L = \mathbb{Q}(\sqrt{d_1}, \sqrt{d_2}, \sqrt{d_3})$, and let $S$ be the set of the primes of $\mathcal{O}_L$ that divide $D$. Put $w_i = \sqrt{d_i}\,z_i \in \mathcal{O}_L$, so that $w_i^2 = X - e_i$. For $i \neq j$ we have $(w_i - w_j)(w_i + w_j) = e_j - e_i$. Both factors are in $\mathcal{O}_L$ and divide $D$, so they are $S$-units. The identities $(w_1 - w_2) + (w_2 - w_3) = w_1 - w_3$ and $(w_1 + w_2) - (w_2 + w_3) = w_1 - w_3$, divided by $w_1 - w_3$, are two equations $u + v = 1$ in $S$-units of $L$. By @thm:dsun-s-unit both $\frac{w_1 - w_2}{w_1 - w_3}$ and $\frac{w_1 + w_2}{w_1 - w_3}$ take finitely many values. So does their product $\frac{e_2 - e_1}{(w_1 - w_3)^2}$, and hence so do $w_1 - w_3$, then $w_1 + w_3 = \frac{e_3 - e_1}{w_1 - w_3}$, then $w_1$ and $X = w_1^2 + e_1$.
:::

With Győry's bound in place of @thm:dsun-s-unit the proof is effective. For zeros that are not rational the same proof works over the field that they generate, with the finiteness of the class group.

::: example ex:dsun-congruent (The curve y² = x³ - x)
Its integral points are $(0, 0)$, $(1, 0)$ and $(-1, 0)$. For $x \leq -2$ the value is negative. For $x \geq 1$ the numbers $x$ and $x^2 - 1$ are coprime with a square as product. So $x^2 - 1 = s^2$, which gives $(x - s)(x + s) = 1$, $x = 1$ and $s = 0$.
:::

## Integral points by the subspace theorem

In 2002 Corvaja and Zannier gave a new proof of Siegel's theorem that uses no Jacobian [@corvajazannier2002b]. Its main case is a curve with at least three points at infinity. Take the functions on $C$ whose poles are at infinity and of order at most $N$. A basis takes values with bounded denominators at the integral points. Near a point $P$ at infinity we choose another basis, with functions that vanish at $P$ to higher and higher orders. This gives linear forms in the first basis with a small product. The subspace theorem (@thm:dsub-p-adic) puts the integral points on finitely many hyperplane sections, each with finitely many points. A curve of genus at least $1$ with fewer points at infinity is first replaced by an unramified cover.

::: check chk:dsun-integral-points
1. In the proof of @prop:dsun-hyperelliptic for $y^2 = x^3 - x$, which $d_i$ are possible?
2. Which points at infinity does $x^3 - 2y^3 = 1$ have, and what does @thm:dsun-siegel say?
3. Why does the proof of @prop:dsun-hyperelliptic need three zeros, and not two?
:::
