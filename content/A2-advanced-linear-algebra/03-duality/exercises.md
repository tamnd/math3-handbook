---
title: Exercises
---

::: exercise exr:dual-basis-r2 {level=1}
Find the dual basis of the basis $b_1 = (1, 2)$, $b_2 = (3, 4)$ of $\mathbb{R}^2$. Check the four values $\varphi_i(b_j)$, and use the dual basis to find the coordinates of $(5, 6)$.
:::

::: exercise exr:dual-basis-r3 {level=1}
Find the dual basis of the basis $(1, 0, 0)$, $(1, 1, 0)$, $(1, 1, 1)$ of $\mathbb{R}^3$. Then write the functional $\varphi(x, y, z) = x + y + z$ in this dual basis.
:::

::: exercise exr:dual-annihilator-compute {level=1}
1. Find a basis of the annihilator of the line spanned by $(1, 2, 3)$ in $\mathbb{R}^3$.
2. Find a basis of the annihilator of the plane $x + y + z = 0$ in $\mathbb{R}^3$.
3. Check @eq:dual-annihilator-dimension in both cases.
:::

::: exercise exr:dual-functionals-polys {level=1}
Which of the following maps from $\mathcal{P}_2$ to $\mathbb{R}$ are linear functionals? For each one that is, write its row in the basis $1, x, x^2$.

1. $p \mapsto p(2)$.
2. $p \mapsto p(0)^2$.
3. $p \mapsto p'(1)$.
4. $p \mapsto \int_0^1 x \, p(x) \, dx$.
5. $p \mapsto \deg p$, for $p \neq 0$, and $0 \mapsto 0$.
:::

::: exercise exr:dual-derivative {level=2}
Let $D$ be the derivative on $\mathcal{P}_3$, and let $\varphi_0, \dots, \varphi_3$ be the dual basis of $1, x, x^2, x^3$, so that $\varphi_k$ reads off the coefficient of $x^k$.

1. Write $D'(\operatorname{ev}_1)$ in the basis $\varphi_0, \dots, \varphi_3$.
2. Find the matrix of $D'$ in the basis $\varphi_0, \dots, \varphi_3$, and check that it is the transpose of the matrix of $D$.
3. Find $\ker D'$ and the rank of $D'$, and check @eq:dual-kernel.
:::

::: exercise exr:dual-lagrange-nodes {level=2}
Take the nodes $-1, 0, 1$ in $\mathbb{R}$.

1. Write down the Lagrange basis $l_{-1}, l_0, l_1$ of $\mathcal{P}_2$ for these nodes.
2. Find the polynomial of degree at most 2 with the values 2, 1, 4 at the nodes.
3. Write the functional $p \mapsto p'(0)$ on $\mathcal{P}_2$ as a combination of $\operatorname{ev}_{-1}$, $\operatorname{ev}_0$ and $\operatorname{ev}_1$.
:::

::: exercise exr:dual-onto-injective {level=2}
Let $T \colon V \to W$ be linear, with $V$ and $W$ of finite dimension. Show that $T'$ is onto exactly when $T$ is one to one. Use @thm:dual-map-rank.
:::

::: exercise exr:dual-rules {level=2}
Let $V$ and $W$ be vector spaces.

1. Show that $(S + T)' = S' + T'$ and $(cT)' = c T'$ for linear maps $S, T \colon V \to W$ and scalars $c$.
2. Conclude that $T \mapsto T'$ is a linear map from $\operatorname{Hom}(V, W)$ to $\operatorname{Hom}(W^{*}, V^{*})$.
3. Show that this map is one to one, and that it is an isomorphism when $V$ and $W$ have finite dimension.
:::

::: exercise exr:dual-quadrature-compute {level=2 compute=true}
Use `examples/A2/dual` or your own program, in exact rational arithmetic, for the nodes $0, 1, 2, 3$ on the interval $[0, 3]$.

1. Find the weights of the rule $\int_0^3 p = \sum_i w_i p(i)$ that is exact on $\mathcal{P}_3$.
2. Check that the rule is exact on $x^3$, and compute the error on $x^4$.
:::

::: exercise exr:dual-lean {level=2 lean=true}
In Lean with Mathlib, `Module.Dual K V` is the dual space, and `b.dualBasis` is the dual basis of a basis `b`. The dual map of a linear map `f` is `f.dualMap`, and the annihilator of a subspace `U` is `U.dualAnnihilator`. State and prove the following, for a field `K` and spaces `V`, `W` over it.

1. For a basis `b` indexed by a finite type, `b.dualBasis i (b j)` is `1` when `j = i` and `0` otherwise.
2. `f.dualMap ψ v = ψ (f v)`.
3. If `V` is finite-dimensional, then `finrank K U + finrank K U.dualAnnihilator = finrank K V`.
:::

::: lean exr:dual-lean
:::

::: exercise exr:dual-annihilator-basis-proof {level=3}
Let $V$ have dimension $n$. Extend a basis $b_1, \dots, b_k$ of a subspace $W$ to a basis $b_1, \dots, b_n$ of $V$, with the dual basis $\varphi_1, \dots, \varphi_n$. Show that $\varphi_{k+1}, \dots, \varphi_n$ is a basis of $W^0$. This gives a second proof of @eq:dual-annihilator-dimension.
:::

::: exercise exr:dual-trace-form {level=3}
Show that each functional on the space $F^{n \times n}$ of $n \times n$ matrices has the form $X \mapsto \operatorname{tr}(AX)$ for exactly one matrix $A$. Use this to give a second proof of @prop:dual-trace-unique.
:::

::: exercise exr:dual-gauss-two-point {level=3}
Look for a rule $\int_{-1}^{1} p = w_0 \, p(-s) + w_1 \, p(s)$ with $0 < s \le 1$.

1. Show that for each $s$ the rule is exact on $\mathcal{P}_1$ exactly when $w_0 = w_1 = 1$.
2. Show that it is then exact on $\mathcal{P}_3$ exactly when $s = 1/\sqrt{3}$.
3. Show that no rule with two nodes is exact on $\mathcal{P}_4$. Use the polynomial $(x - t_0)^2 (x - t_1)^2$.
:::

::: exercise exr:dual-intersection-annihilator {level=3}
Let $W_1$ and $W_2$ be subspaces of a space $V$ of finite dimension. Prove the second formula of @prop:dual-annihilator-match, $(W_1 \cap W_2)^0 = W_1^0 + W_2^0$. Show the inclusion $\supseteq$ first, and then compare dimensions.
:::

::: exercise exr:dual-span-criterion {level=3}
Let $\varphi, \varphi_1, \dots, \varphi_m$ be functionals on a vector space $V$ of any dimension. Show that $\varphi$ is a combination of $\varphi_1, \dots, \varphi_m$ exactly when $\varphi$ is zero on $\ker \varphi_1 \cap \dots \cap \ker \varphi_m$. Use the map $\Phi \colon V \to F^m$, $\Phi(v) = (\varphi_1(v), \dots, \varphi_m(v))$.
:::

::: exercise exr:dual-erdos-kaplansky {level=4 source=roman2008}
Let $V$ be a vector space of infinite dimension with a basis $B$.

1. Show that restriction to $B$ is an isomorphism from $V^{*}$ to the space $F^B$ of all functions from $B$ to $F$.
2. Show that $|V| = \max(|F|, \dim V)$ for every vector space $V$ of infinite dimension.
3. Let $B$ be countable. For each $a$ in $F$ let $u_a$ be the sequence $(1, a, a^2, \dots)$ in $F^B$. Show that the $u_a$ are independent, and conclude that $\dim V^{*} = |F|^{\aleph_0}$. In particular $\dim V^{*} > \dim V$.
:::

::: exercise exr:dual-trace-form-field {level=4 source=lang2002}
Let $K = \mathbb{Q}(\sqrt 2)$, a vector space of dimension 2 over $\mathbb{Q}$ with the basis $1, \sqrt 2$. For $c$ in $K$ let $\operatorname{Tr}(c)$ be the trace of the $\mathbb{Q}$-linear map $x \mapsto cx$ on $K$.

1. Show that $\operatorname{Tr}(a + b\sqrt 2) = 2a$.
2. Show that each $\mathbb{Q}$-linear functional on $K$ has the form $x \mapsto \operatorname{Tr}(cx)$ for exactly one $c$ in $K$. Find $c$ for the functional $a + b\sqrt 2 \mapsto b$.
3. Let $F = \mathbb{F}_2(t)$ and $K = F(s)$ with $s^2 = t$. Show that here $\operatorname{Tr}$ is zero on all of $K$, so the statement of part 2 fails.
:::
