---
title: Any bounded open set
---

For an L-shaped plate, or for a plate with a rough rim, no formula gives the eigenfunctions. We now prove that they exist for each bounded open set $U \subset \mathbb{R}^n$, $U \ne \varnothing$, with no condition on the boundary. Two questions come first. In which space do we look, and what does "$u = 0$ on $\partial U$" mean for a rough boundary?

## The energy space

::: definition def:psv-energy (Energy space)
The **energy space** $V(U)$ is the set of all $u \in L^2(U)$ for which there are functions $v_j \in C_c^\infty(U)$ such that $v_j \to u$ in $L^2(U)$ and each sequence $\partial_i v_j$, $1 \le i \le n$, converges in $L^2(U)$. The limits form the vector $\nabla u$. For $u, v \in V(U)$ let $D(u, v) = \int_U \nabla u \cdot \nabla v \, dx$.
:::

::: lean def:psv-energy
:::

The vector $\nabla u$ does not depend on the sequence. Let $F_i$ be the limit of $\partial_i v_j$, and let $\psi \in C_c^\infty(U)$. Integration by parts for $v_j$ and the limit $j \to \infty$, which is allowed by the Cauchy-Schwarz inequality, give
$$ \int_U F_i \, \psi \, dx = -\int_U u \, \partial_i \psi \, dx . $$ {#eq:psv-gradient}
The right side contains only $u$, and the test functions are dense in $L^2(U)$ (@thm:lcvx-mollifier-density). So $u$ determines $F_i$.

The functions of $V(U)$ are limits of functions that vanish near $\partial U$. This is our meaning of the value $0$ on the boundary. It needs no value at any single boundary point. N11 studies this space under the name $H_0^1(U)$.

::: proposition prop:psv-poincare (Poincaré's inequality for zero boundary values) {lean="none: Mathlib has no Poincare inequality for functions with zero boundary values"}
Let $U$ lie between two parallel planes at the distance $d$. Then
$$ \int_U u^2 \, dx \le \Big( \frac d\pi \Big)^2 D(u, u) \qquad \text{for all } u \in V(U) , $$ {#eq:psv-poincare}
and $V(U)$ with the inner product $D$ is a Hilbert space.
:::

This is **Poincaré's inequality for zero boundary values**, and @exr:psv-poincare asks for the proof. A function that is $0$ on the boundary cannot be large without a large gradient.

::: definition def:psv-eigenvalue (Dirichlet eigenvalue)
A number $\lambda$ is a **Dirichlet eigenvalue** of $U$ if there is a $u \in V(U)$, $u \ne 0$, with
$$ D(u, v) = \lambda \int_U u v \, dx \qquad \text{for all } v \in V(U) . $$ {#eq:psv-weak-eigen}
Such a $u$ is an eigenfunction for $\lambda$.
:::

::: lean def:psv-eigenvalue
:::

The choice $v = u$ gives $\lambda > 0$. If $u$ and $v$ are eigenfunctions for $\lambda \ne \mu$, then $\lambda \langle u, v \rangle = D(u, v) = \mu \langle u, v \rangle$, so they are orthogonal in $L^2(U)$.

::: proposition prop:psv-classical (Classical eigenfunctions) {lean="none: needs the Green identity on a bounded domain and elliptic regularity, which Mathlib does not have"}
Let $u$ be continuous on $\overline U$ and of class $C^2$ in $U$, with $u = 0$ on $\partial U$ and $\int_U |\nabla u|^2 \, dx < \infty$. Then $u \in V(U)$, with the usual gradient. If also $-\Delta u = \lambda u$ in $U$ and $u \ne 0$, then $u$ is an eigenfunction for the Dirichlet eigenvalue $\lambda$.
:::

::: proof
Take $\eta \in C^\infty(\mathbb{R})$ with $\eta(s) = 0$ for $|s| \le 1$ and $\eta(s) = s$ for $|s| \ge 2$, and let $u_\varepsilon = \varepsilon \eta(u/\varepsilon)$. This function is $0$ outside the compact set $\{ |u| \ge \varepsilon \} \subset U$, and $u_\varepsilon \to u$ uniformly. Its gradient $\eta'(u/\varepsilon) \nabla u$ is at most $C |\nabla u|$ and tends to $\nabla u$ where $u \ne 0$. Near a point with $u = 0$ and $\nabla u \ne 0$ the set $\{ u = 0 \}$ is a graph, which is a null set. So $\nabla u_\varepsilon \to \nabla u$ almost everywhere, and in $L^2(U)$ by dominated convergence. Mollified copies of $u_\varepsilon$ are test functions, and they converge to $u_\varepsilon$ uniformly together with their gradients. Hence $u \in V(U)$.

For $v \in C_c^\infty(U)$ integration by parts gives $D(u, v) = -\int_U \Delta u \, v \, dx = \lambda \langle u, v \rangle$. Both ends are continuous in $v$ for the norm of $V(U)$, so this holds for all $v \in V(U)$.
:::

So the products of @prop:psv-rectangle with sines and those of @thm:psv-disc are eigenfunctions in the new sense. Each of the two systems is complete, and an eigenfunction for another $\lambda$ would be orthogonal to all of it. So the lists for boxes and for the disc are the full lists.

## Existence

::: theorem thm:psv-eigenfunctions (Eigenfunctions of a bounded open set) {lean="none: Mathlib has no Sobolev space H^1_0 of a bounded open set and no Rellich compactness theorem"}
Let $U \subset \mathbb{R}^n$ be bounded, open and not empty.

1. The Dirichlet eigenvalues form a sequence $0 < \lambda_1 \le \lambda_2 \le \cdots$ with $\lambda_k \to \infty$, in which each one stands as many times as the finite dimension of its eigenspace. There are eigenfunctions $\varphi_k$ for $\lambda_k$ that form a complete orthonormal system of $L^2(U)$.
2. After a change on a null set each $\varphi_k$ is of class $C^\infty$ in $U$, and $-\Delta \varphi_k = \lambda_k \varphi_k$ there.
3. Let $u = \sum c_k \varphi_k \in L^2(U)$. Then $u \in V(U)$ if and only if $\sum \lambda_k c_k^2 < \infty$. In this case $D(u, u) = \sum \lambda_k c_k^2$, and the series converges to $u$ also in $V(U)$.
:::

The plan has four steps.

1. Solve $-\Delta u = f$ in $V(U)$ by the Riesz-Fréchet theorem. This gives an operator $G$ with $u = Gf$.
2. Bounded sets of $V(U)$ have compact closure in $L^2(U)$. So $G$ is compact, and the spectral theorem gives part 1.
3. The function $e^{\sqrt\lambda s} u(x)$ is harmonic in $U \times \mathbb{R}$ by Weyl's lemma. This gives part 2.
4. Compare the two inner products for part 3.

::: proof
*Step 1.* Let $f \in L^2(U)$. By @eq:psv-poincare the map $v \mapsto \langle f, v \rangle$ is a bounded functional on the Hilbert space $V(U)$. So by @thm:hilb-riesz-frechet there is exactly one $Gf \in V(U)$ with
$$ D(Gf, v) = \langle f, v \rangle \qquad \text{for all } v \in V(U) . $$ {#eq:psv-green-operator}
With $v = Gf$ we get $D(Gf, Gf) \le \lVert f \rVert \lVert Gf \rVert \le \frac d\pi \lVert f \rVert D(Gf, Gf)^{1/2}$. So $G$ is bounded from $L^2(U)$ to $V(U)$. Since $\langle f, Gh \rangle = D(Gf, Gh)$, $G$ is self-adjoint on $L^2(U)$. If $Gf = 0$, then $f$ is orthogonal to all test functions, so $f = 0$.

*Step 2.* We show that $\mathcal{F} = \{ v \in V(U) : D(v, v) \le 1 \}$ has a compact closure in $L^2(U)$. Extend its members by $0$ to $\mathbb{R}^n$. We check the three conditions of @thm:lsp-kolmogorov-riesz for $p = 2$.

- $\mathcal{F}$ is bounded in $L^2(\mathbb{R}^n)$, by @eq:psv-poincare.
- For a test function $v$ and $h \in \mathbb{R}^n$, $v(x + h) - v(x) = \int_0^1 h \cdot \nabla v(x + th) \, dt$. The Cauchy-Schwarz inequality and Fubini's theorem give $\int |v(x + h) - v(x)|^2 dx \le |h|^2 D(v, v)$. By limits this holds for all $v \in V(U)$. So the translates are uniformly close.
- The tails are $0$ outside a ball that contains $U$.

So $G$ is compact as an operator on $L^2(U)$. It is injective, and by @thm:cst-spectral it has a complete orthonormal system of eigenvectors $\varphi_k$ with $G\varphi_k = \mu_k \varphi_k$. The space $L^2(U)$ has infinite dimension, so the sequence is infinite, and $\mu_k \to 0$. By @eq:psv-green-operator, $Gu = \mu u$ with $\mu \ne 0$ means $D(u, v) = \frac1\mu \langle u, v \rangle$ for all $v$. So the Dirichlet eigenvalues are the numbers $\lambda_k = \frac{1}{\mu_k} > 0$, with the same eigenspaces.

*Step 3.* Let $u$ be an eigenfunction for $\lambda$, and let $W(x, s) = e^{\sqrt\lambda s} u(x)$ on $U \times \mathbb{R}$. We check the condition of Weyl's lemma (@thm:plp-weyl). Let $\psi \in C_c^\infty(U \times \mathbb{R})$. For each $s$ the function $\psi(\cdot, s)$ is a test function on $U$. By @eq:psv-gradient, with $\partial_i \psi$ in place of $\psi$, and by @eq:psv-weak-eigen,
$$ \int_U u \, \Delta_x \psi \, dx = -D(u, \psi(\cdot, s)) = -\lambda \int_U u \, \psi \, dx . $$
Two integrations by parts in $s$ give $\int_{\mathbb{R}} e^{\sqrt\lambda s} \psi_{ss} \, ds = \lambda \int_{\mathbb{R}} e^{\sqrt\lambda s} \psi \, ds$. Multiply the first identity by $e^{\sqrt\lambda s}$ and integrate over $s$. Multiply the second by $u(x)$ and integrate over $x$. By Fubini's theorem the sum is
$$ \int_{U \times \mathbb{R}} W \, ( \Delta_x \psi + \psi_{ss} ) \, dx \, ds = 0 . $$
So $W$ is equal almost everywhere to a harmonic function $w$ on $U \times \mathbb{R}$. By Fubini's theorem there is an $s_0$ with $w(x, s_0) = e^{\sqrt\lambda s_0} u(x)$ for almost all $x$. Hence $u$ is equal almost everywhere to $\varphi(x) = e^{-\sqrt\lambda s_0} w(x, s_0)$, which is of class $C^\infty$. For each test function $\psi$ on $U$ we get $\int_U (\Delta\varphi + \lambda\varphi) \psi \, dx = 0$, so $-\Delta\varphi = \lambda\varphi$.

*Step 4.* By @eq:psv-weak-eigen, $D(\varphi_j, \varphi_k) = \lambda_j \langle \varphi_j, \varphi_k \rangle$. So the functions $e_k = \lambda_k^{-1/2} \varphi_k$ are orthonormal in $V(U)$. If $D(u, \varphi_k) = 0$ for all $k$, then $\langle u, \varphi_k \rangle = 0$ for all $k$ and $u = 0$. So they are complete in $V(U)$. For $u \in V(U)$ we have $D(u, e_k) = \sqrt{\lambda_k} \, c_k$, and Parseval's identity (@thm:hilb-parseval) gives $D(u, u) = \sum \lambda_k c_k^2$ with convergence in $V(U)$. Conversely, let $\sum \lambda_k c_k^2 < \infty$. Then the partial sums of $\sum c_k \varphi_k$ form a Cauchy sequence in $V(U)$. The limit there is also the limit in $L^2(U)$, so it is $u$.
:::

From now on $\varphi_k$ is the smooth function of part 2. We do not claim that $\varphi_k$ is continuous up to $\partial U$. For a set with a corner that points inward, as in @fig:psv-general, one can show that it is, but the gradient of $\varphi_1$ is not bounded there. If a disc loses its center, the $\varphi_k$ do not change, and at this new boundary point $\varphi_1$ does not tend to $0$.

## The first eigenvalue

By part 3, $D(u, u) = \sum \lambda_k c_k^2 \ge \lambda_1 \sum c_k^2 = \lambda_1 \lVert u \rVert^2$ for $u \in V(U)$. Equality holds only for the eigenfunctions of $\lambda_1$ and for $u = 0$. So $\frac{1}{\lambda_1}$ is the best constant in Poincaré's inequality.

::: proposition prop:psv-first (The first eigenfunction) {lean="none: needs the Dirichlet eigenfunctions and the Harnack inequality, which Mathlib does not have"}
Let $U$ also be connected. Then the eigenvalue $\lambda_1$ is simple, that is, $\lambda_1 < \lambda_2$, and $\varphi_1$ has no zero in $U$. Each eigenfunction for another eigenvalue takes both signs.
:::

::: proof
*The absolute value.* Let $u \in V(U)$. We show that $|u| \in V(U)$ and $D(|u|, |u|) \le D(u, u)$. Take test functions $v_j \to u$ as in @def:psv-energy, and let $w_j = \sqrt{v_j^2 + j^{-2}} - \frac1j$. These are test functions, with $\big| w_j - |v_j| \big| \le \frac1j$ and $|\nabla w_j| \le |\nabla v_j|$. So $w_j \to |u|$ in $L^2(U)$. For each $K$, part 3 of @thm:psv-eigenfunctions gives
$$ \sum_{k \le K} \lambda_k \langle |u|, \varphi_k \rangle^2 = \lim_{j \to \infty} \sum_{k \le K} \lambda_k \langle w_j, \varphi_k \rangle^2 \le \lim_{j \to \infty} D(v_j, v_j) = D(u, u) . $$
Let $K \to \infty$ and use part 3 again.

*The sign.* Let $u$ be an eigenfunction for $\lambda_1$. Then $D(|u|, |u|) \le \lambda_1 \lVert u \rVert^2$, so equality holds and $|u|$ is an eigenfunction for $\lambda_1$ too. By Step 3 above $e^{\sqrt{\lambda_1} s} |u(x)|$ is harmonic in $U \times \mathbb{R}$. This set is connected, and the function is $\ge 0$. If it were $0$ at a point, it would have its minimum there and would be constant by @thm:plp-strong-maximum, so $u = 0$, a contradiction. So $u$ has no zero, and it has one sign because $U$ is connected.

*The rest.* Two functions of one sign are not orthogonal. So the eigenspace of $\lambda_1$ has the dimension $1$. An eigenfunction for $\lambda \ne \lambda_1$ is orthogonal to $\varphi_1$ and is not $0$, so it takes both signs.
:::

::: figure fig:psv-general {fig=n9-psv-general width=0.8}
The first eigenfunction of the L-shaped region, the square $(0, 2)^2$ without its upper right quarter, by the method of @sec:psv-computing with the step $\frac{1}{40}$. The lines show the levels $0.1, 0.2, \dots, 0.9$ of the maximum. The function has no zero inside, as @prop:psv-first says.
:::

::: check chk:psv-general
1. The constant $1$ is in $L^2(U)$. Is it in $V(U)$?
2. Which of the three conditions in Step 2 still holds for $\{ v \in C_c^\infty(\mathbb{R}^n) : D(v, v) \le 1 \}$?
3. Let $U$ be the union of two disjoint discs of radius $1$. What are $\lambda_1$ and $\lambda_2$?
4. Which property of $e^{\sqrt\lambda s} u$ makes $U \times \mathbb{R}$ more useful than $U$?
:::
