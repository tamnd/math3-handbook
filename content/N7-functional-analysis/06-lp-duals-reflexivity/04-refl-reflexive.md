---
title: Reflexive spaces
---

Chapter 4 embedded each normed space $X$ in its bidual by $(J x)(f) = f(x)$, and it showed that $J$ keeps norms (@prop:hahn-bidual-isometry). For $\ell^p$ with $1 < p < \infty$ the map $J$ is onto, and for $c_0$ it is not. This section names the first case and sorts the classical spaces.

::: definition def:refl-reflexive (Reflexive space)
Let $X$ be a normed space, and let $J \colon X \to X^{**}$ be its canonical embedding. If $J$ is onto $X^{**}$, then $X$ is a **reflexive Banach space**. We also say that $X$ is reflexive.
:::

::: lean def:refl-reflexive
:::

A reflexive space is complete: $J$ is an isometric isomorphism of $X$ onto $X^{**}$, and $X^{**}$ is complete by @prop:bop-dual-complete. The definition asks that the canonical map $J$ is onto. Some other isometry of $X$ onto $X^{**}$ is not enough, as James's space at the end of this section shows.

## Reflexive spaces

Each normed space of finite dimension is reflexive (@exr:refl-finite-dim).

A Hilbert space $H$ is reflexive. By the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet), each $f \in H^*$ is $\langle y_f, \cdot \rangle$ for one $y_f \in H$, and $\lVert f \rVert = \lVert y_f \rVert$. With real scalars the map $f \mapsto y_f$ is linear, so $H^*$ is a Hilbert space with $\langle f, g \rangle = \langle y_f, y_g \rangle$. Let $\Phi \in H^{**}$. The theorem applied to $H^*$ gives $g \in H^*$ with $\Phi(f) = \langle y_f, y_g \rangle = f(y_g)$ for each $f$. So $\Phi = J y_g$.

::: proposition prop:refl-ellp (The spaces $L^p$ are reflexive)
Let $1 < p < \infty$, and let $\mu$ be a measure. Then $L^p(\mu)$ is reflexive. In particular $\ell^p$ is reflexive.
:::

::: proof
Let $\Phi \in L^p(\mu)^{**}$. The map $g \mapsto \Phi(\varphi_g)$ is a bounded functional on $L^q(\mu)$, since $\lVert \varphi_g \rVert = \lVert g \rVert_q$. By @thm:refl-lp-dual with $p$ and $q$ exchanged, there is an $f \in L^p$ with
$$ \Phi(\varphi_g) = \int g f \, d\mu = \varphi_g(f) = (J f)(\varphi_g) \qquad \text{for each } g \in L^q . $$
By @thm:refl-lp-dual each functional on $L^p$ is some $\varphi_g$. So $\Phi = J f$.
:::

::: lean prop:refl-ellp
:::

The proof uses the duality in both directions: $(L^p)^* = L^q$ and $(L^q)^* = L^p$. Chapter 4 did the same for $\ell^p$.

## Spaces that are not reflexive

::: proposition prop:refl-c0-bidual (The bidual of $c_0$)
The map that sends $b \in \ell^\infty$ to the functional $\varphi_a \mapsto \sum_k a_k b_k$ is an isometric isomorphism of $\ell^\infty$ onto $c_0^{**}$. It sends each $x \in c_0$ to $J x$. So $J(c_0)$ is the subspace $c_0$ of $\ell^\infty$, and $c_0$ is not reflexive.
:::

::: proof
The dual of $c_0$ is $\ell^1$ through $a \mapsto \varphi_a$, and the dual of $\ell^1$ is $\ell^\infty$ (@thm:bop-dual-ell1). @ex:hahn-bidual-c0 composes the two maps and shows that $J x$ is given by $b = x$.
:::

::: lean prop:refl-c0-bidual
:::

@fig:refl-bidual shows a vector of $c_0^{**}$ outside $J(c_0)$, the sequence $\mathbf{1} = (1, 1, \ldots)$, as a limit of the vectors $s_n = e_1 + \dots + e_n$ of $c_0$. Each $s_n$ has the norm $1$. For each $a \in \ell^1$ the numbers $\varphi_a(s_n) = \sum_{k \le n} a_k$ converge to $\sum_k a_k$, the value of $\mathbf{1}$ at $\varphi_a$. But $(s_n)$ has no limit in $c_0$.

::: figure fig:refl-bidual {fig=n7-refl-bidual width=0.95}
Left: the vectors $s_3$, $s_6$ and $s_{10}$ of $c_0$, and the sequence $\mathbf{1}$, dashed, which lies in $\ell^\infty = c_0^{**}$ but not in $c_0$. Right: for $a_k = 1/(k(k + 1))$, the values $\varphi_a(s_n) = 1 - 1/(n + 1)$, which tend to $\sum_k a_k = 1$.
:::

For the other spaces we use separability.

::: lemma lem:refl-separable (Separable reflexive spaces)
Let $X$ be a separable reflexive space. Then $X^*$ is separable.
:::

::: proof
The bidual $X^{**} = J(X)$ is isometric to $X$, so it is separable. By @prop:hahn-dual-separable, applied to the normed space $X^*$, the space $X^*$ is separable.
:::

::: lean lem:refl-separable
:::

::: theorem thm:refl-not-reflexive (Four spaces that are not reflexive)
The spaces $c_0$, $\ell^1$, $L^1[0, 1]$ and $C[0, 1]$, with their usual norms, are not reflexive.
:::

::: proof
For $c_0$ this is @prop:refl-c0-bidual. The other three spaces are separable. In $\ell^1$ the finite sequences with rational terms are dense. In $L^1[0, 1]$ the step functions with rational values and rational ends are dense, by @thm:lsp-dense. In $C[0, 1]$ the polynomials with rational coefficients are dense, by Weierstrass's theorem (@thm:sw-weierstrass). By @lem:refl-separable it is enough to show that their duals are not separable.

The dual of $\ell^1$ is $\ell^\infty$, and the dual of $L^1[0, 1]$ is $L^\infty[0, 1]$, by @thm:refl-l1-dual. Neither is separable, by @prop:bsp-ellinfty-nonseparable.

On $C[0, 1]$, let $\operatorname{ev}_t(u) = u(t)$. For $s \ne t$ there is a continuous $u$ with $\lVert u \rVert_\infty = 1$, $u(s) = 1$ and $u(t) = -1$, so $\lVert \operatorname{ev}_s - \operatorname{ev}_t \rVert = 2$. The open balls of the radius $1$ about the $\operatorname{ev}_t$ are disjoint, and there are uncountably many of them. A dense set meets each of them, so it is not countable.
:::

::: lean thm:refl-not-reflexive
:::

The space $\ell^\infty$ is not reflexive either. Section 6.6 proves this, with $L^\infty[0, 1]$, from the theorem that a space is reflexive exactly when its dual is.

## James's space

James built a Banach space that is isometric to its bidual and still not reflexive [@james1951]. In the form of [@albiackalton2016], it consists of the null sequences $x$ with the finite norm
$$ \lVert x \rVert = \sup \Big( \sum_{i=1}^{n-1} (x_{k_i} - x_{k_{i+1}})^2 \Big)^{1/2} , $$
where the supremum runs over all $n \ge 2$ and $k_1 < k_2 < \dots < k_n$. James closed the chain with one more square, $(x_{k_n} - x_{k_1})^2$, and this gives an equivalent norm. With each of the two norms, $J$ maps the space onto a subspace of the codimension $1$ in the bidual, so the space is not reflexive. For James's norm, another map, not $J$, is an isometry onto the bidual. @exr:refl-james1951 studies this space.

::: check chk:refl-reflexive
1. Let $c_{00}$ be the space of the finite sequences with the sup norm. Is its canonical embedding onto?
2. In @prop:refl-c0-bidual, which $b \in \ell^\infty$ gives the functional $\varphi_a \mapsto a_1 + a_2$? Is it $J x$ for some $x \in c_0$?
3. The space $c$ of convergent sequences is separable. Does @lem:refl-separable decide whether $c$ is reflexive?
:::
