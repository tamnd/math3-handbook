---
title: The residue theorem
---

The general form of Cauchy's theorem (@thm:cint-general) says that the integral of a holomorphic function along a cycle is $0$ when the cycle does not wind around any point outside the region. If the function has isolated singularities in the region, each singularity adds its residue, counted with the index of the cycle about it.

## The theorem

::: theorem thm:res-residue-theorem (The residue theorem) {lean="none: Mathlib has no residue theorem for cycles"}
Let $U \subseteq \mathbb{C}$ be open, let $S = \{a_1, \dots, a_k\}$ be a finite subset of $U$, and let $f$ be holomorphic on $U \setminus S$. Let $\Gamma$ be a cycle in $U \setminus S$ with $n(\Gamma, w) = 0$ for each $w \notin U$. Then
$$ \oint_\Gamma f(z) \, dz = 2\pi i \sum_{j=1}^{k} n(\Gamma, a_j) \operatorname{Res}(f, a_j) . $$ {#eq:res-residue-theorem}
:::

::: proof
Let $P_j(z) = \sum_{n \ge 1} c^{(j)}_{-n} (z - a_j)^{-n}$ be the principal part of $f$ at $a_j$ (@def:laur-principal-part). It is a power series in $\frac{1}{z - a_j}$ that converges for all $z \ne a_j$. So $P_j$ is holomorphic on $\mathbb{C} \setminus \{a_j\}$, and the series converges uniformly on each set $|z - a_j| \ge \delta$ with $\delta > 0$.

Let $g = f - P_1 - \dots - P_k$ on $U \setminus S$. Near $a_j$, the difference $f - P_j$ is the power series part of the Laurent series of $f$, and the other $P_i$ are holomorphic at $a_j$. So $g$ is bounded near each $a_j$, and by Riemann's theorem on removable singularities (@thm:laur-riemann-removable) it extends to a holomorphic function on $U$. By @thm:cint-general, $\oint_\Gamma g \, dz = 0$.

It remains to integrate each $P_j$. The trace $\Gamma^*$ is compact and does not contain $a_j$, so it lies in a set $|z - a_j| \ge \delta$. We may integrate the series term by term (@prop:cint-uniform-limit). For $n \ge 2$ the function $(z - a_j)^{-n}$ has the primitive $\frac{(z - a_j)^{1-n}}{1 - n}$ on $\mathbb{C} \setminus \{a_j\}$, and its integral along each closed curve is $0$ (@thm:cint-primitive-integral). For $n = 1$ the integral is $2\pi i \, n(\Gamma, a_j)$ by @def:cint-index. So $\oint_\Gamma P_j \, dz = 2\pi i \, n(\Gamma, a_j) \, c^{(j)}_{-1}$, and the sum over $j$ is @eq:res-residue-theorem.
:::

We call @thm:res-residue-theorem the **residue theorem**. In most uses $\Gamma$ is a circle, the boundary of a rectangle or another closed curve that runs once counterclockwise around a bounded region $D$ with $\bar D \subseteq U$. Then $n(\Gamma, a) = 1$ for $a \in D$ and $0$ for $a \notin \bar D$, and @eq:res-residue-theorem reads
$$ \oint_\Gamma f(z) \, dz = 2\pi i \sum_{a_j \in D} \operatorname{Res}(f, a_j) . $$ {#eq:res-inside}

::: example ex:res-three-poles (Two poles inside and one outside)
Let $f(z) = \frac{1}{z(z - 1)(z - 3)}$ and $\Gamma = C(0, 2)$. The poles $0$ and $1$ lie inside and $3$ lies outside. By @eq:res-simple-pole, $\operatorname{Res}(f, 0) = \frac{1}{(-1)(-3)} = \frac13$ and $\operatorname{Res}(f, 1) = \frac{1}{1 \cdot (-2)} = -\frac12$. So $\oint_{C(0, 2)} f \, dz = 2\pi i \big( \frac13 - \frac12 \big) = -\frac{\pi i}{3}$.
:::

The integral formula of Chapter 4 is a special case. If $f$ is holomorphic on $U$ and $w \in U \setminus \Gamma^*$, then $\frac{f(z)}{z - w}$ has at most a simple pole at $w$ with the residue $f(w)$, and @eq:res-residue-theorem gives $n(\Gamma, w) f(w) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(z)}{z - w} \, dz$, which is @thm:cif-general-formula. The proof above used Chapter 3 and not this formula, so the two results do not depend on each other. @exr:res-prove-residue-theorem gives a second proof with small circles.

## Residues on the sphere

::: theorem thm:res-sphere-sum (The sum of all residues) {lean="none: rests on thm:res-residue-theorem"}
Let $f$ be holomorphic on $\mathbb{C}$ except at the points $a_1, \dots, a_k$. Then
$$ \sum_{j=1}^{k} \operatorname{Res}(f, a_j) + \operatorname{Res}(f, \infty) = 0 . $$ {#eq:res-sphere-sum}
:::

::: proof
Take $\rho > \max_j |a_j|$. The circle $C(0, \rho)$ has the index $1$ about each $a_j$, and $U = \mathbb{C}$ has no points outside. By @thm:res-residue-theorem, $\oint_{C(0, \rho)} f \, dz = 2\pi i \sum_j \operatorname{Res}(f, a_j)$. By @eq:res-residue-infinity the same integral is $-2\pi i \operatorname{Res}(f, \infty)$.
:::

On the extended plane of Chapter 1, the point $\infty$ is one more point, and the theorem says that all the residues add up to $0$. A rational function $P/Q$ with $\deg Q \ge \deg P + 2$ has the residue $0$ at $\infty$, so the residues at its finite poles add up to $0$. For $\frac{1}{1 + z^4}$ this is $-\frac14 (a_0 + a_1 + a_2 + a_3) = 0$, since the four roots of $z^4 + 1$ add up to $0$.

The theorem also replaces many residues by one. Consider
$$ \oint_{C(0, 2)} \frac{dz}{(z^5 - 1)(z - 3)} . $$
The five roots of unity lie inside the circle and $3$ lies outside. The degree of the denominator is $6$, so the residue at $\infty$ is $0$. By @eq:res-sphere-sum the five residues inside add up to $-\operatorname{Res}(f, 3) = -\frac{1}{3^5 - 1} = -\frac{1}{242}$, and the integral is $-\frac{2\pi i}{242} = -\frac{\pi i}{121}$.

Residues also give partial fractions. Let $R = \frac{P}{Q}$ with $\deg P < \deg Q$, and let the zeros $a_1, \dots, a_n$ of $Q$ be simple. Near $a_j$, the function $R(z) - \frac{\operatorname{Res}(R, a_j)}{z - a_j}$ is bounded, by @prop:res-simple-pole. So the rational function
$$ D(z) = R(z) - \sum_{j=1}^{n} \frac{\operatorname{Res}(R, a_j)}{z - a_j} $$
has no poles, and it is a polynomial. It tends to $0$ as $z \to \infty$, so $D = 0$. This proves the formula
$$ \frac{P(z)}{Q(z)} = \sum_{j=1}^{n} \frac{P(a_j)}{Q'(a_j)} \cdot \frac{1}{z - a_j} , $$ {#eq:res-partial-fractions}
which is the complex form of the partial fractions of N1 (@thm:partial-fractions). The coefficients come from one evaluation each, with no linear system to solve.

::: example ex:res-partial-fractions (Two decompositions)
For $\frac{1}{z^2 - 1}$, the values $\frac{1}{2a}$ at $a = \pm 1$ give
$$ \frac{1}{z^2 - 1} = \frac12 \cdot \frac{1}{z - 1} - \frac12 \cdot \frac{1}{z + 1} . $$
For $\frac{1}{1 + z^4}$, the residues of @ex:res-quartic give $\frac{1}{1 + z^4} = -\frac14 \sum_{k=0}^{3} \frac{a_k}{z - a_k}$, with $a_k = e^{i\pi(2k+1)/4}$. If we add the terms of $a_k$ and $\bar a_k$, we get the real decomposition into two quadratic factors of N1.
:::

::: check chk:res-theorem
1. Compute $\oint_{C(0, 2)} \frac{dz}{z^2 + 1}$.
2. Compute $\oint_{C(0, 1)} \frac{dz}{\sin z}$.
3. Find $\operatorname{Res}(\frac{z^2}{z^3 + 1}, \infty)$, and from it the sum of the residues of $\frac{z^2}{z^3 + 1}$ at its three poles.
:::
