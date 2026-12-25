---
title: First uses
---

Before we return to number fields, we test the theorem on three problems over $\mathbb{Z}$. In each of them we choose a lattice and a convex set, and compare two volumes.

## Sums of squares

T1 proves the following theorems by other methods (T1, @thm:sqs-two-squares-prime and @thm:sqs-four-squares). Here the same step proves both.

::: proposition prop:geon-squares (Two squares and four squares)
1. Every prime $p \equiv 1 \pmod 4$ is a sum of two squares.
2. Every nonnegative integer is a sum of four squares.
:::

::: proof
1. There is an integer $u$ with $u^2 \equiv -1 \pmod p$. Let $\Lambda$ be the lattice of the $(x, y) \in \mathbb{Z}^2$ with $y \equiv ux \pmod p$. Its covolume is $p$ (@ex:geon-congruence). The open disc $x^2 + y^2 < 2p$ is convex and symmetric with the area $2\pi p > 4p$. So it contains a point $(x, y) \neq 0$ of $\Lambda$. We have $x^2 + y^2 \equiv x^2(1 + u^2) \equiv 0 \pmod p$ and $0 < x^2 + y^2 < 2p$. So $x^2 + y^2 = p$.
2. By Euler's identity (T1, @prop:sqs-euler-identity) a product of sums of four squares is such a sum, and $0$ and $1$ are. So it is enough to treat a prime $p$. There are integers $r$ and $s$ with
$$ r^2 + s^2 + 1 \equiv 0 \pmod p . $$
For $p = 2$ take $r = 1$ and $s = 0$. For odd $p$ the $\frac{p+1}{2}$ squares modulo $p$ and the $\frac{p+1}{2}$ classes of the numbers $-1 - s^2$ are together $p + 1$ classes, so one class is in both sets. Let
$$ \Lambda = \{ (x, y, z, w) \in \mathbb{Z}^4 : z \equiv rx + sy, \; w \equiv sx - ry \pmod p \} . $$
It is the kernel of a surjective homomorphism $\mathbb{Z}^4 \to (\mathbb{Z}/p\mathbb{Z})^2$. So by @prop:geon-index it is a lattice of covolume $p^2$. For its points
$$ z^2 + w^2 \equiv (rx + sy)^2 + (sx - ry)^2 = (r^2 + s^2)(x^2 + y^2) \equiv -(x^2 + y^2) \pmod p , $$
so $p$ divides $x^2 + y^2 + z^2 + w^2$. The ball of radius $R$ in $\mathbb{R}^4$ has the volume $\frac{\pi^2}{2}R^4$ (N2, @thm:volume-ball). For the open ball with $R^2 = 2p$ this is $2\pi^2p^2 = 19.7\ldots p^2$, and it is more than $2^4\operatorname{covol}(\Lambda) = 16p^2$. So the ball contains a point of $\Lambda$ other than $0$. The sum of its four squares is a multiple of $p$ between $0$ and $2p$, so it is $p$.
:::

::: lean prop:geon-squares
:::

::: example ex:geon-seven (The four-square lattice for $p = 7$)
Take $r = 2$ and $s = 3$, since $4 + 9 + 1 = 14$. The lattice is given by $z \equiv 2x + 3y$ and $w \equiv 3x - 2y \pmod 7$, and its covolume is $49$. The ball with $R^2 = 14$ has the volume $98\pi^2 = 967.2\ldots$, and $16 \cdot 49 = 784$. For $x = y = 1$ we get $z \equiv 5 \equiv -2$ and $w \equiv 1$. The point $(1, 1, -2, 1)$ gives $7 = 1 + 1 + 4 + 1$.
:::

In two dimensions the ratio of the volumes is $\frac{\pi}{2} = 1.57\ldots$, and in four it is $\frac{\pi^2}{8} = 1.23\ldots$. So both proofs work, but the second has little room.

## Linear forms

::: proposition prop:geon-linear-forms (Minkowski's theorem on linear forms) {lean="none: the theorem of Minkowski on linear forms needs the volume of a box under a linear map and a compactness argument, which Mathlib does not package"}
Let $L_i(x) = \sum_j a_{ij}x_j$ for $i = 1, \dots, n$ be linear forms with real coefficients and $D = \det(a_{ij}) \neq 0$. Let $c_1, \dots, c_n$ be positive numbers with $c_1c_2 \cdots c_n \geq \lvert D \rvert$. Then there is $x \in \mathbb{Z}^n$, $x \neq 0$, with
$$ \lvert L_1(x) \rvert \leq c_1, \qquad \lvert L_i(x) \rvert < c_i \quad (i = 2, \dots, n) . $$
:::

This is **Minkowski's theorem on linear forms**. The set of all $x \in \mathbb{R}^n$ with $\lvert L_i(x) \rvert \leq c_i$ for all $i$ is a parallelepiped of volume $2^nc_1 \cdots c_n/\lvert D \rvert \geq 2^n$. So @cor:geon-compact gives the statement with $\leq$ in all places. To get strict inequalities in all places but one needs one more step, and this is @exr:geon-linear-forms. All places cannot be strict, as the forms $L_i(x) = x_i$ with $c_i = 1$ show.

Dirichlet's theorem on approximation (T1, @prop:cfr-dirichlet) follows at once. T1 proves it with the pigeonhole principle or continued fractions, for one number. The method of this section treats several numbers together.

::: corollary cor:geon-dirichlet (Dirichlet's theorem for several numbers) {lean="none: the proof uses the theorem of Minkowski on linear forms, which Mathlib does not have"}
Let $x_1, \dots, x_m$ be real numbers and $N \geq 1$ an integer. There are integers $q, p_1, \dots, p_m$ with $1 \leq q \leq N^m$ and $\lvert qx_i - p_i \rvert < \frac1N$ for all $i$.
:::

::: proof
Take the $m + 1$ forms $L_1 = q$ and $L_{i+1} = qx_i - p_i$ in the variables $q, p_1, \dots, p_m$. Their matrix is triangular with the diagonal $1, -1, \dots, -1$, so $\lvert D \rvert = 1$. Let $c_1 = N^m$ and $c_2 = \dots = c_{m+1} = \frac1N$. The product is $1$, and @prop:geon-linear-forms gives integers, not all $0$, with $\lvert q \rvert \leq N^m$ and $\lvert qx_i - p_i \rvert < \frac1N$. If $q = 0$, then $\lvert p_i \rvert < \frac1N \leq 1$, so all $p_i = 0$, a contradiction. If $q < 0$, change all signs.
:::

For $x_1 = \sqrt2$, $x_2 = \sqrt3$ and $N = 10$ the corollary gives some $q \leq 100$ with both errors less than $0.1$. The smallest such $q$ is $41$. Here $41\sqrt2 = 57.98\ldots$ and $41\sqrt3 = 71.01\ldots$, so the fractions $\frac{58}{41}$ and $\frac{71}{41}$ are near $\sqrt2$ and $\sqrt3$ with one common denominator.

::: check chk:geon-first-uses
1. Write $13$ as a sum of two squares with the lattice $y \equiv 5x \pmod{13}$.
2. Why does the proof of part 1 of @prop:geon-squares fail for $p \equiv 3 \pmod 4$?
3. Let $m = 1$, $x_1 = \sqrt2$ and $N = 5$ in @cor:geon-dirichlet. Find $q$ and $p_1$.
:::
