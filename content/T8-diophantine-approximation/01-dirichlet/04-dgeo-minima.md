---
title: Successive minima
---

Minkowski's theorem finds one short vector of a [[euclidean-lattice|lattice]]. Now we want $n$ independent ones. Blow up a convex body until it contains one lattice vector, then two independent ones, and so on. The sizes at which this happens are the successive minima.

## The norm of a convex body

Let $K$ be a convex body in $\mathbb{R}^n$. For $x \in \mathbb{R}^n$ let $|x|_K = \min\{ t \geq 0 : x \in tK \}$. For the cube $|x_i| \leq 1$ this is $|x|_\infty$, and for the unit ball it is $|x|_2$.

::: proposition prop:dgeo-gauge (The norm of a body) {lean="none: Mathlib has the gauge of a convex set, but not this statement"}
The minimum exists, and $x \in tK$ if and only if $|x|_K \leq t$, for $t \geq 0$. The function $x \mapsto |x|_K$ is a norm on $\mathbb{R}^n$, and there are $0 < r \leq R$ with $\frac1R|x|_2 \leq |x|_K \leq \frac1r|x|_2$ for all $x$.
:::

::: proof
Let $K$ contain the ball of radius $r > 0$ with the center $y$. By symmetry and convexity it contains the balls of radius $r$ with the centers $-y$ and $0$. As $K$ is bounded, it lies in a ball of some radius $R$ with the center $0$. This gives the two bounds. Since $0 \in K$ and $K$ is convex, $tK \subseteq t'K$ for $t \leq t'$. Let $x \neq 0$. The numbers $t$ with $x/t \in K$ are at least $|x|_2/R$, and they are a closed set. So the minimum exists, and all larger $t$ are in the set.

The symmetry gives $|sx|_K = |s|\,|x|_K$. If $x \in sK$ and $y \in tK$, then $x + y \in (s + t)K$ by convexity. This is the triangle inequality.
:::

## The minima

::: definition def:dgeo-successive-minima (Successive minima) {lean="none: Mathlib has no successive minima of a lattice"}
Let $K$ be a convex body and $\Lambda$ a lattice in $\mathbb{R}^n$. For $i = 1, \dots, n$ let $\lambda_i(K, \Lambda)$ be the smallest $t > 0$ such that $tK$ contains $i$ linearly independent vectors of $\Lambda$. The numbers $\lambda_1(K, \Lambda) \leq \dots \leq \lambda_n(K, \Lambda)$ are the **successive minima** of $K$ with respect to $\Lambda$.
:::

If the body and the lattice are fixed, we write $\lambda_i$. The exponent $\lambda(\alpha)$ has no index.

::: proposition prop:dgeo-minima-attained (Vectors that attain the minima) {lean="none: Mathlib has no successive minima of a lattice"}
The minima exist, and there are linearly independent $v_1, \dots, v_n \in \Lambda$ with $|v_i|_K = \lambda_i$ for all $i$. They can be chosen such that every $x \in \Lambda$ with $|x|_K < \lambda_i$ is a linear combination of $v_1, \dots, v_{i-1}$.
:::

::: proof
Each $tK$ is bounded, so it contains finitely many points of $\Lambda$. Choose $v_1, v_2, \dots$ in turn: $v_i$ is a vector of $\Lambda$ outside the span $U_{i-1}$ of $v_1, \dots, v_{i-1}$ with the smallest possible norm $|v_i|_K$. Such a vector exists for $i \leq n$, because $\Lambda$ spans $\mathbb{R}^n$. Since $v_{i+1}$ is also outside $U_{i-1}$, we have $|v_i|_K \leq |v_{i+1}|_K$. So the body $tK$ with $t = |v_i|_K$ contains $i$ independent vectors. For $t < |v_i|_K$ all vectors of $\Lambda$ in $tK$ are in $U_{i-1}$ by the choice of $v_i$, so no $i$ of them are independent. This proves $\lambda_i = |v_i|_K$ and the last claim.
:::

::: example ex:dgeo-minima-plane (Two minima in the plane)
Let $\Lambda = \mathbb{Z}(2, -1) + \mathbb{Z}(3, 1)$, with covolume $5$, and let $K$ be the ellipse $\frac{x^2}4 + y^2 \leq 1$. So $|(x, y)|_K^2 = \frac{x^2}4 + y^2$. The smallest values on nonzero points of $\Lambda$ are $2$ at $\pm(2, -1)$ and $3.25$ at $\pm(3, 1)$. So $\lambda_1 = \sqrt2 = 1.41\ldots$ and $\lambda_2 = \sqrt{3.25} = 1.80\ldots$.
:::

@fig:dgeo-minima shows the two ellipses. Here the two vectors are a basis of $\Lambda$, and this is true for each lattice and each ellipse in the plane (@exr:dgeo-plane-basis). It fails in dimension $4$ and higher (@exr:dgeo-four).

::: figure fig:dgeo-minima {fig=t8-dgeo-minima width=0.8}
The lattice and the ellipse $K$ of @ex:dgeo-minima-plane. The ellipse $\lambda_1K$ meets a pair of lattice points, and $\lambda_2K$ meets a second pair in a new direction.
:::

::: example ex:dgeo-not-a-basis (Minimal vectors that are no basis)
Let $\Lambda = \mathbb{Z}^5 + \mathbb{Z}h$ with $h = (\frac12, \dots, \frac12)$, and let $K$ be the unit ball. A vector in $\mathbb{Z}^5 + h$ has five coordinates of absolute value at least $\frac12$, so its length is at least $\frac{\sqrt5}2 > 1$. So all five minima are $1$, and only the vectors $\pm e_i$ attain them. They generate $\mathbb{Z}^5$, a subgroup of index $2$. No basis of $\Lambda$ attains the minima.
:::

## How the minima change

::: proposition prop:dgeo-minima-rules (Rules for the minima) {lean="none: Mathlib has no successive minima of a lattice"}
Let $K$ and $K'$ be convex bodies and $\Lambda$ a lattice in $\mathbb{R}^n$.

1. $\lambda_i(sK, \Lambda) = \lambda_i(K, \Lambda)/s$ for $s > 0$. If $K \subseteq K'$, then $\lambda_i(K', \Lambda) \leq \lambda_i(K, \Lambda)$.
2. $\lambda_i(SK, S\Lambda) = \lambda_i(K, \Lambda)$ for every invertible linear map $S$ of $\mathbb{R}^n$.
3. Suppose that $K$ contains with each $x$ also all $(t_1x_1, \dots, t_nx_n)$ with $0 \leq t_i \leq 1$, as a box or a ball does. Let $S$ multiply one coordinate by $s \geq 1$. Then $\frac1s\lambda_i(K, \Lambda) \leq \lambda_i(SK, \Lambda) \leq \lambda_i(K, \Lambda)$.
4. $\lambda_1(K, \Lambda)^n\operatorname{vol} K \leq 2^n\operatorname{covol}(\Lambda)$.
:::

::: proof
1. This follows from $t(sK) = (ts)K$ and $tK \subseteq tK'$.
2. The map $S$ carries independent vectors of $\Lambda$ in $tK$ to independent vectors of $S\Lambda$ in $tSK$, and back.
3. The maps $S^{-1}$ and $\frac1sS$ multiply each coordinate by $1$ or $\frac1s$, so they map $K$ into itself. This says $K \subseteq SK \subseteq sK$. Now use rule 1.
4. For $0 < t < \lambda_1$ the body $tK$ contains no point of $\Lambda$ except $0$. By Minkowski's theorem for compact bodies (T2, @cor:geon-compact) $t^n\operatorname{vol} K < 2^n\operatorname{covol}(\Lambda)$. Let $t \to \lambda_1$.
:::

The systems of @sec:dgeo-systems fit in here. For a real $n \times m$ matrix $A$ let
$$ \Lambda_A = \{ (q, Aq - p) : q \in \mathbb{Z}^m, \ p \in \mathbb{Z}^n \} \subset \mathbb{R}^{m+n} . $$ {#eq:dgeo-lattice-of-system}
This is a lattice of covolume $1$. The box $|x|_\infty \leq Q$, $|y|_\infty \leq Q^{-m/n}$ in $\mathbb{R}^m \times \mathbb{R}^n$ has the volume $2^{m+n}$. So rule 4 gives $\lambda_1 \leq 1$, which is @thm:dgeo-dirichlet with two weak inequalities.

::: check chk:dgeo-minima
1. Find $\lambda_1$ and $\lambda_2$ of the square $|x|_\infty \leq 1$ with respect to $\mathbb{Z}(3, 0) + \mathbb{Z}(1, 1)$.
2. Can $\lambda_1 = \lambda_2$ hold for a lattice in the plane and the unit disc? Give an example that is not a square lattice.
3. In @ex:dgeo-not-a-basis replace $5$ by $3$. Find the three minima.
:::
