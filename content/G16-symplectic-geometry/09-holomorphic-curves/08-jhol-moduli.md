---
title: Families of spheres
---

In @sec:jhol-spheres the structure $J$ was special, and we could write down all spheres of the class $A$. Applications need a sphere through a given point for a $J$ that we do not choose freely. We cannot write it down. We can only follow the known spheres along a path of structures. This section explains how. Its main theorem is stated, and the steps below are a plan of the proof and not a proof.

## How many spheres to expect

Let $(M, \omega)$ have the dimension $2n$, let $J$ be compatible, and let $A$ be a class of spheres. The space of the $J$-holomorphic maps $u \colon S^2 \to M$ in the class $A$ has the *expected dimension*
$$ 2n + 2c_1(A) . $$ {#eq:jhol-dimension}
Here $c_1(A)$ is the number $c_1(u)$ of @def:jhol-chern-number. The formula is *stated*. It is the index of a linear operator, the derivative of the equation $u_t = J(u)u_s$ [@wendl2010, Definition 4.2]. For a generic $J$ the space of the maps that do not factor through a map of degree at least $2$ is a manifold of this dimension.

We can test the formula with lines in $\mathbb{C}P^n$. The maps $[\zeta a + b]$ with independent $a, b \in \mathbb{C}^{n + 1}$ depend on $2n + 2$ complex numbers, up to a common factor. This gives $2(2n + 2) - 2 = 4n + 2$ real parameters. And $2n + 2(n + 1)$ is the same number.

The group of Möbius maps has the real dimension $6$, and it acts on the parametrizations. So the expected dimension of the space of spheres without a parametrization is $2n + 2c_1(A) - 6$. If we mark one point on each sphere, we add $2$. We write $\mathcal{M}(A, J)$ for the space of pairs $(u, \zeta)$ with $\zeta \in S^2$, where $(u, \zeta)$ and $(u \circ \varphi, \varphi^{-1}(\zeta))$ count as the same. Its *evaluation map* is $\operatorname{ev}(u, \zeta) = u(\zeta) \in M$.

For $M = S^2 \times T$ and $A = [S^2 \times \{c\}]$ we have $c_1(A) = 2$. So the expected dimension of $\mathcal{M}(A, J)$ is $2n + 4 - 6 + 2 = 2n$, the dimension of $M$. We expect finitely many spheres through a point. For $J = j \oplus J_T$ the map $\operatorname{ev}$ is a bijection, by @prop:jhol-product-spheres.

## A sphere through each point

::: theorem thm:jhol-spheres-exist (Spheres in the product, stated) {lean="none: Mathlib has no holomorphic curves in almost complex manifolds"}
Let $n \ge 2$ and $L > 0$, and let $T = \mathbb{R}^{2n - 2}/L\mathbb{Z}^{2n - 2}$ with the form $\omega_T$ that $\omega_0$ induces. Let $\sigma$ be a positive area form on $S^2$ with the area $a$. Let $J$ be any almost complex structure on $M = S^2 \times T$ that is compatible with $\sigma \oplus \omega_T$. Then through each point of $M$ goes a $J$-holomorphic sphere in the class $A = [S^2 \times \{c\}]$. Its energy is $a$.
:::

The theorem goes back to Gromov [@gromov1985]. The lecture notes [@wendl2010, Section 5.1] carry out the proof for generic $J$ and for more manifolds than the torus. The plan has five steps.

1. *The start.* For $J_0 = j \oplus J_T$ the spheres are the fibers, and exactly one goes through each point. We proved this.
2. *Regular structures.* For most $J$ the space $\mathcal{M}(A, J)$ is a manifold of dimension $2n$. The structure $J_0$ is one of the regular ones. By @thm:jhol-compatible there is a path $J_t$ from $J_0$ to a regular $J_1$. For most paths, the union of the spaces $\mathcal{M}(A, J_t)$ over $t$ is a manifold of dimension $2n + 1$. Its boundary consists of $\mathcal{M}(A, J_0)$ and $\mathcal{M}(A, J_1)$. This step is stated.
3. *Compactness.* The class $A$ has the least positive symplectic area, as we show below. So @cor:jhol-no-bubble says that the union in step 2 is compact. This rests on Gromov's theorem.
4. *The count.* The evaluation map on the union is a homotopy between the two evaluation maps, in a wide sense: its domain may change its shape with $t$. The number of the preimages of a regular value, modulo $2$, is the same at both ends. For $J_0$ it is $1$. So for $J_1$ it is odd, and no point of $M$ is missed.
5. *All structures.* Let $J$ be arbitrary and $x \in M$. There are regular $J_k \to J$, and $J_k$-spheres $u_k$ in the class $A$ with $u_k(\zeta_k) = x$. By @cor:jhol-no-bubble we may assume that they converge on $S^2$ to a $J$-sphere $u$, and that $\zeta_k \to \zeta$. Then $u(\zeta) = x$.

@fig:jhol-moduli shows step 4. If a sphere could disappear without a partner, the count would change. By the compactness in step 3 this cannot happen.

::: figure fig:jhol-moduli {fig=g16-jhol-moduli width=0.75}
The spheres through one point $x$ for a path of structures $J_t$, as points over $t$. At the start there is one. New spheres appear in pairs, and they disappear in pairs, so the number over a generic $t$ is odd: here it is $1$, then $3$, then $1$.
:::

The least area is a fact that we can prove now.

::: lemma lem:jhol-least-area (The least area in the product) {lean="none: Mathlib has no integration of forms on surfaces"}
Let $v = (\varphi, w) \colon S^2 \to S^2 \times T$ be a smooth sphere. Then its *symplectic area*, the integral $\int v^*(\sigma \oplus \omega_T)$, is $a\deg\varphi$. So no smooth sphere in $S^2 \times T$ has a symplectic area strictly between $0$ and $a$.
:::

::: proof
The symplectic area is $\int\varphi^*\sigma + \int w^*\omega_T$, and the first term is $a\deg\varphi$. Since $S^2$ is simply connected, $w$ lifts to a smooth map $\tilde w \colon S^2 \to \mathbb{R}^{2n - 2}$ (@thm:covr-lifting-criterion). There $\omega_T$ becomes $\omega_0$, which is exact. So the second term is $0$ by the theorem of Stokes.
:::

This is the point where the torus is important. In $S^2 \times N$ with a closed manifold $N$ that contains spheres of small area, a sphere of the class $A$ may split into a bubble in $N$ and a rest. Then step 3 fails, and other tools are needed.

In Chapter 10 the theorem meets @thm:jhol-monotonicity. There a ball of the radius $r$ sits in $S^2 \times T$, and $J$ is the image of the standard complex structure of $\mathbb{C}^n$ on it. The theorem gives a sphere of the area $a$ through the center of the ball. By monotonicity the part in the ball has at least the area $\pi r^2$. So $\pi r^2 \le a$.

::: check chk:jhol-moduli
1. Find the expected dimension of the space of parametrized conics in $\mathbb{C}P^2$, and compare it with a direct count of coefficients.
2. What is the dimension of the space of lines through a fixed point of $\mathbb{C}P^n$?
3. Why is the count in step 4 a statement on the parity and not on the number itself?
:::
