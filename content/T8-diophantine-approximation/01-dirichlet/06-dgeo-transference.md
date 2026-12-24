---
title: Transference
---

For $\alpha \in \mathbb{R}^n$ we can ask for one good denominator, or for a small value of $a \cdot \alpha - r$. The lattices of the two problems are dual to each other. So a result on one problem gives a result on the other.

## Polar body and dual lattice

::: definition def:dgeo-polar (Polar body) {lean="none: Mathlib has polar sets, but not as convex bodies"}
The **polar body** of a convex body $K$ in $\mathbb{R}^n$ is $K^* = \{ y \in \mathbb{R}^n : x \cdot y \leq 1 \text{ for all } x \in K \}$.
:::

::: proposition prop:dgeo-polar (Rules for the polar body) {lean="none: Mathlib has polar sets, but not as convex bodies"}
Let $K$ be a convex body in $\mathbb{R}^n$.

1. $K^*$ is a convex body, and $|x \cdot y| \leq |x|_K|y|_{K^*}$ for all $x, y \in \mathbb{R}^n$.
2. If $K \subseteq K'$, then $K'^* \subseteq K^*$. For an invertible matrix $S$ we have $(SK)^* = (S^{\mathsf T})^{-1}K^*$.
3. The polar body of the unit ball is the unit ball.
4. Let $K$ be the box $|x_i| \leq c_i$, and let $K'$ be the box $|y_i| \leq \frac1{c_i}$, for $i = 1, \dots, n$. Then $\frac1nK' \subseteq K^* \subseteq K'$.
:::

::: proof
1. $K^*$ is closed and convex, and it is symmetric because $K$ is. If $K$ is between the balls of radius $r$ and $R$, then $K^*$ is between the balls of radius $\frac1R$ and $\frac1r$. The inequality holds because $\pm u \cdot v \leq 1$ for $u \in K$ and $v \in K^*$.
2. The first claim follows from the definition. Since $Sx \cdot y = x \cdot S^{\mathsf T}y$, a point $y$ is in $(SK)^*$ exactly when $S^{\mathsf T}y \in K^*$.
3. This is the inequality of Cauchy and Schwarz, with $x = y$ for the converse.
4. The largest value of $x \cdot y$ on the box is $\sum c_i|y_i|$. It is at most $1$ if all $c_i|y_i| \leq \frac1n$, and it is more than $1$ if some $c_i|y_i| > 1$.
:::

The *dual lattice* of $\Lambda$ is $\Lambda^* = \{ y \in \mathbb{R}^n : x \cdot y \in \mathbb{Z} \text{ for all } x \in \Lambda \}$. If $\Lambda = B\mathbb{Z}^n$, then $y \in \Lambda^*$ means $B^{\mathsf T}y \in \mathbb{Z}^n$. So
$$ \Lambda^* = (B^{\mathsf T})^{-1}\mathbb{Z}^n , \qquad \operatorname{covol}(\Lambda)\operatorname{covol}(\Lambda^*) = 1 . $$ {#eq:dgeo-dual-lattice}
@fig:dgeo-polar shows a body and a lattice with their duals.

::: figure fig:dgeo-polar {fig=t8-dgeo-polar width=0.98}
Left: an ellipse $K$ and a lattice $\Lambda$ with vectors $v_1, v_2$ that attain the minima. Right: the polar ellipse $K^*$ and the dual lattice $\Lambda^*$ with $w_1, w_2$. Here $v_1 \cdot w_1 = 0$, and $v_1 \cdot w_2$ and $v_2 \cdot w_1$ are $\pm1$.
:::

::: theorem thm:dgeo-dual-minima (Minima of the dual lattice) {lean="none: Mathlib has no successive minima of a lattice"}
Let $K$ be a convex body and $\Lambda$ a lattice in $\mathbb{R}^n$. Let $\lambda_i = \lambda_i(K, \Lambda)$ and $\lambda_i^* = \lambda_i(K^*, \Lambda^*)$. For $i = 1, \dots, n$
$$ 1 \leq \lambda_i\,\lambda_{n+1-i}^* \leq c(n) , \qquad c(n) = \frac{n4^n}{V_n^2} . $$
If $K$ is an ellipsoid, then $c(n)$ can be replaced by $4^n/V_n^2$.
:::

::: proof
*Lower bound.* Let $v_1, \dots, v_n$ and $w_1, \dots, w_n$ attain the minima of $K, \Lambda$ and of $K^*, \Lambda^*$. The spans of $v_1, \dots, v_i$ and of $w_1, \dots, w_{n+1-i}$ have the dimensions $i$ and $n + 1 - i$. Their sum is more than $n$, so the two spans are not orthogonal. There are $j \leq i$ and $k \leq n + 1 - i$ with $v_j \cdot w_k \neq 0$. This number is an integer, so $1 \leq |v_j \cdot w_k| \leq \lambda_j\,\lambda_k^* \leq \lambda_i\,\lambda_{n+1-i}^*$.

*Upper bound for an ellipsoid.* Let $K = SB$ with the unit ball $B$. Then $K^* = (S^{\mathsf T})^{-1}B$, so $\operatorname{vol} K\operatorname{vol} K^* = V_n^2$. Multiply part 2 of @thm:dgeo-second-theorem for both pairs and use @eq:dgeo-dual-lattice. The product of all $\lambda_i\,\lambda_{n+1-i}^*$ is at most $4^n/V_n^2$. All $n$ factors are at least $1$, so each one has the same bound.

*Upper bound for every body.* Take the ellipsoid $E \subseteq K \subseteq nE$ of @lem:dgeo-octahedron. Then $\lambda_i(K, \Lambda) \leq \lambda_i(E, \Lambda)$. Also $K^* \supseteq (nE)^* = \frac1nE^*$, so $\lambda_j(K^*, \Lambda^*) \leq n\lambda_j(E^*, \Lambda^*)$. The product is at most $n \cdot 4^n/V_n^2$.
:::

Here $c(1) = 1$, $c(2) = 3.24\ldots$ and $c(3) = 10.9\ldots$. So $\lambda_n$ is large exactly when $\lambda_1^*$ is small.

## Khinchin's inequalities

Let $N = n + 1$. The lattice for one denominator and its dual are
$$ \Lambda = \{ (q, q\alpha - p) : q \in \mathbb{Z}, p \in \mathbb{Z}^n \} , \qquad \Lambda^* = \{ (r - a \cdot \alpha, a) : r \in \mathbb{Z}, a \in \mathbb{Z}^n \} . $$ {#eq:dgeo-two-lattices}
Indeed $(q, q\alpha - p) \cdot (y_0, y) = q(y_0 + \alpha \cdot y) - p \cdot y$. This is an integer for all $q$ and $p$ exactly when $y = a \in \mathbb{Z}^n$ and $y_0 + \alpha \cdot a \in \mathbb{Z}$.

::: theorem thm:dgeo-khinchin-transference (Khinchin's transference principle) {lean="none: Mathlib has neither the exponents nor the successive minima"}
Let $\alpha \in \mathbb{R}^n$ have the exponents $\omega = \omega(\alpha)$ and $\lambda = \lambda(\alpha)$. Then
$$ \frac{\omega}{(n - 1)\omega + n} \leq \lambda \leq \frac{\omega - n + 1}{n} . $$ {#eq:dgeo-khinchin}
For $\omega = \infty$ the left side means $\frac1{n-1}$ if $n \geq 2$ and $\infty$ if $n = 1$, and the right side means $\infty$.
:::

This is **Khinchin's transference principle** [@khinchin1926b]. For $\omega = n$ both sides are $\frac1n$. If $1, \alpha_1, \dots, \alpha_n$ are linearly dependent, then $\omega = \infty$, and for $n \geq 2$ the content is $\lambda \geq \frac1{n-1}$.

Both halves have the same plan. One good approximation is a short vector in one lattice, so the last minimum of the other lattice is large. By the second theorem its first minimum is then small.

::: proof
Let $K$ be the box $|x_0| \leq X$, $|x_i| \leq Y$ for $i = 1, \dots, n$, with volume $2^NXY^n$. Here $C$ is a positive number that depends only on $n$, $w$ and $l$ and can change from line to line. Both lattices have the covolume $1$.

*The left inequality.* Let $0 < w < \omega$. There are infinitely many $a \neq 0$ in $\mathbb{Z}^n$ with $|r - a \cdot \alpha| \leq A^{-w}$ for an integer $r$, where $A = |a|_\infty$. For such an $a$ take $X = YA^{w+1}$. Since $K^*$ contains $\frac1N$ times the box $|y_0| \leq \frac1X$, $|y_i| \leq \frac1Y$, the vector $(r - a \cdot \alpha, a)$ of $\Lambda^*$ gives $\lambda_1^* \leq N\max(XA^{-w}, YA) = NYA$. So $\lambda_N \geq \frac1{NYA}$ by @thm:dgeo-dual-minima. With @cor:dgeo-second-general
$$ \lambda_1^n \leq \lambda_1 \cdots \lambda_{N-1} \leq \frac{C}{XY^n\lambda_N} \leq \frac{C\,YA}{XY^n} = C\,A^{-w}Y^{-n} . $$
Choose $Y = C^{1/n}A^{-w/n}$ with this last $C$. Then $\lambda_1 \leq 1$, and there are $(q, p) \neq (0, 0)$ with $|q| \leq X = C\,A^{w+1-w/n}$ and $|q\alpha - p|_\infty \leq Y = C\,A^{-w/n}$. For large $A$ we have $Y < 1$, so $q \neq 0$. We may take $q > 0$. The quotient of the exponents is $l(w) = \frac{w/n}{w + 1 - w/n} = \frac{w}{(n-1)w + n}$, so $\max_i\lVert q\alpha_i \rVert \leq Cq^{-l(w)}$. When $A$ runs to $\infty$, the errors tend to $0$. If infinitely many $q$ occur, then $\lambda \geq l(w)$. Otherwise some $q$ has the error $0$, so $\alpha \in \mathbb{Q}^n$ and $\lambda = \infty$. Let $w \to \omega$.

*The right inequality.* We may assume that $\omega$ is finite. Let $0 < l < \lambda$. There are infinitely many $q \geq 1$ with $|q\alpha - p|_\infty \leq q^{-l}$ for some $p$. For such a $q$ take $X = Yq^{1+l}$. The vector $(q, q\alpha - p)$ of $\Lambda$ gives $\lambda_1 \leq \max(q/X, q^{-l}/Y) = q^{-l}/Y$. So $\lambda_N^* \geq Yq^l$. Since $\operatorname{vol} K^* \geq C/(XY^n)$, the same steps for $K^*$ and $\Lambda^*$ give $(\lambda_1^*)^n \leq C\,XY^n/(Yq^l) = C\,q\,Y^n$. Choose $Y$ with $C\,q\,Y^n = 1$. Then $\lambda_1^* \leq 1$, and as $K^*$ lies in the box $|y_0| \leq \frac1X$, $|y_i| \leq \frac1Y$, there are $(r, a) \neq (0, 0)$ with $|a|_\infty \leq \frac1Y = C\,q^{1/n}$ and $|r - a \cdot \alpha| \leq \frac1X = C\,q^{1/n - 1 - l}$. For large $q$ the second bound is below $1$, so $a \neq 0$. It is $C(q^{1/n})^{-(nl + n - 1)}$, so $\lVert a \cdot \alpha \rVert \leq C|a|_\infty^{-(nl+n-1)}$. Since $\omega$ is finite, no $a \neq 0$ has $\lVert a \cdot \alpha \rVert = 0$. So infinitely many $a$ occur when $q$ runs to $\infty$, and $\omega \geq nl + n - 1$. Let $l \to \lambda$.
:::

For $n = 2$ the inequalities say $\frac{\omega}{\omega + 2} \leq \lambda \leq \frac{\omega - 1}2$. Both ends occur for every $\omega \geq 2$ [@jarnik1936]. @exr:dgeo-khinchin-ends proves a part of this.

## Transposed systems

::: corollary cor:dgeo-bad-transpose (The transposed matrix) {lean="none: Mathlib has no badly approximable matrices"}
A real matrix $A$ is badly approximable if and only if $A^{\mathsf T}$ is badly approximable.
:::

::: proof
It is enough to prove one direction. Let $A$ have $n$ rows and $m$ columns, let $N = m + n$, and let $\delta$ be as in @lem:dgeo-bad-box. For $T \geq 1$ let $K_T$ be the box $|x|_\infty \leq T^n$, $|y|_\infty \leq T^{-m}$ in $\mathbb{R}^m \times \mathbb{R}^n$. Its volume is $2^N$. The lemma says $\lambda_1(K_T, \Lambda_A) \geq \delta$ for the lattice of @eq:dgeo-lattice-of-system. By @cor:dgeo-second-general $\lambda_N(K_T, \Lambda_A) \leq M$ with $M = C_N2^{-N}\delta^{1-N}$. So the first minimum of $K_T^*$ on $\Lambda_A^*$ is at least $\frac1M$, by @thm:dgeo-dual-minima. As in @eq:dgeo-two-lattices, $\Lambda_A^* = \{ (r - A^{\mathsf T}s, s) : r \in \mathbb{Z}^m, s \in \mathbb{Z}^n \}$. By @prop:dgeo-polar the body $K_T^*$ contains $\frac1NK'$, where $K'$ is the box $|x|_\infty \leq T^{-n}$, $|y|_\infty \leq T^m$. So for $(r, s) \neq (0, 0)$ the maximum of $T^{-m}|s|_\infty$ and $T^n|A^{\mathsf T}s - r|_\infty$ is at least $\frac1{MN}$. This is the condition of @lem:dgeo-bad-box for $A^{\mathsf T}$, which has $m$ rows and $n$ columns.
:::

By @thm:dgeo-perron, if $1, \alpha_1, \dots, \alpha_n$ is a basis of a real number field, then $\alpha$ is a badly approximable vector. So for every $n$ the exponent $\frac1n$ is the best possible. For $\alpha = (\sqrt[3]2, \sqrt[3]4)$ the smallest value of $\sqrt q\max_i\lVert q\alpha_i \rVert$ for $q < 3 \cdot 10^5$ is $0.295\ldots$, at $q = 46$.

::: check chk:dgeo-transference
1. Find the polar body of the ellipse $\frac{x^2}4 + y^2 \leq 1$.
2. Let $\Lambda = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 1)$. Find a basis of $\Lambda^*$ and its covolume.
3. Which bounds for $\lambda(\alpha)$ follow for $n = 2$ from $\omega(\alpha) = 3$?
:::
