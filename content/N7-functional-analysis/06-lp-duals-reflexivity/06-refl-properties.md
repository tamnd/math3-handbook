---
title: Subspaces, quotients and duals
---

New reflexive spaces come from old ones. This section shows that reflexivity passes to closed subspaces, to isomorphic spaces, to duals and to quotients. In the other direction, a space that contains a copy of $c_0$ or of $\ell^1$ is not reflexive.

::: theorem thm:refl-subspace (Closed subspaces)
Let $X$ be a reflexive space, and let $M$ be a closed subspace of $X$. Then $M$ is reflexive.
:::

::: lean thm:refl-subspace
:::

@exr:refl-subspace proves the theorem with @thm:hahn-norming.

## Isomorphic spaces

::: proposition prop:refl-isomorphic (Isomorphic spaces)
Let $X$ be a reflexive space, and let $T \colon X \to Y$ be an isomorphism of normed spaces (@def:bsp-isomorphism). Then $Y$ is reflexive.
:::

::: proof
Let $J_X$ and $J_Y$ be the canonical embeddings, and let $\Psi \in Y^{**}$. For $f \in X^*$ the functional $f \circ T^{-1}$ is bounded on $Y$. So $\Phi(f) = \Psi(f \circ T^{-1})$ defines a $\Phi \in X^{**}$, and $\Phi = J_X x$ for some $x \in X$. For $g \in Y^*$ we get
$$ \Psi(g) = \Psi \big( (g \circ T) \circ T^{-1} \big) = \Phi(g \circ T) = g(T x) . $$
So $\Psi = J_Y (T x)$.
:::

::: lean prop:refl-isomorphic
:::

So reflexivity does not depend on the choice of an equivalent norm. The spaces $c_0$ and $\ell^1$ are not isomorphic to any reflexive space, and no equivalent norm makes them reflexive. @exr:refl-strict-not-enough gives $c_0$ an equivalent norm that is strictly convex. The space stays non-reflexive, so the Milman-Pettis theorem needs uniform convexity.

With @thm:refl-subspace, a Banach space with a closed subspace isomorphic to $c_0$ or to $\ell^1$ is not reflexive. For example, let $v_k$ be the continuous function on $[0, 1]$ that is $1$ at the midpoint of $[\frac1{k+1}, \frac1k]$, $0$ outside this interval, and linear on its two halves. The map $x \mapsto \sum_k x_k v_k$ keeps the norm from $c_0$ to $C[0, 1]$, since the supports of the $v_k$ meet only at endpoints, where each $v_k$ is $0$. So $C[0, 1]$ contains an isometric copy of $c_0$, and this proves again that $C[0, 1]$ is not reflexive.

## Functions with a derivative in $L^p$

The two results give reflexive spaces that are not $L^p$ spaces. In the next example, @eq:refl-sobolev-iso controls the norm of a function and of its derivative together.

::: example ex:refl-sobolev (Functions with a derivative in $L^p$)
Let $1 \le p < \infty$, and let $W^{1,p}$ be the space of the absolutely continuous functions $f$ on $[0, 1]$ with $f' \in L^p[0, 1]$, with the norm $\lVert f \rVert_p + \lVert f' \rVert_p$. We show that $W^{1,p}$ is reflexive for $1 < p < \infty$, and not for $p = 1$.

Let $T f$ be the function on $[0, 2]$ that is $f$ on $[0, 1]$ and $f'(t - 1)$ on $(1, 2]$. Then $\lVert T f \rVert_p^p = \lVert f \rVert_p^p + \lVert f' \rVert_p^p$. Since $a + b \le 2^{1 - 1/p} (a^p + b^p)^{1/p}$ for $a, b \ge 0$,
$$ 2^{1/p - 1} \big( \lVert f \rVert_p + \lVert f' \rVert_p \big) \le \lVert T f \rVert_p \le \lVert f \rVert_p + \lVert f' \rVert_p . $$ {#eq:refl-sobolev-iso}
So $T$ is an isomorphism of $W^{1,p}$ onto its image in $L^p[0, 2]$.

The image is closed. Let $T f_n \to h$ in $L^p[0, 2]$, and let $g(t) = h(t + 1)$ for $t \in [0, 1]$. Then $f_n \to h$ and $f_n' \to g$ in $L^p[0, 1]$, and so in $L^1[0, 1]$, by Hölder's inequality. By @thm:ldiff-ftc, $f_n(x) = f_n(0) + \int_0^x f_n'$. We integrate over $x \in [0, 1]$ and find that the numbers $f_n(0)$ converge to some $c$. So $f_n$ converges uniformly to $f(x) = c + \int_0^x g$, which is absolutely continuous with $f' = g$. Hence $h = T f$ almost everywhere.

For $1 < p < \infty$ the space $L^p[0, 2]$ is reflexive (@prop:refl-ellp). By @thm:refl-subspace the image of $T$ is reflexive, and by @prop:refl-isomorphic so is $W^{1,p}$.

For $p = 1$ let $(V g)(x) = \int_0^x g$. Then $V$ maps $L^1[0, 1]$ into $W^{1,1}$, with $(V g)' = g$ and $\lVert V g \rVert_1 \le \lVert g \rVert_1$. So $\lVert g \rVert_1 \le \lVert V g \rVert \le 2 \lVert g \rVert_1$, and the image of $V$ is complete, so closed. If $W^{1,1}$ were reflexive, this image would be reflexive, and so would $L^1[0, 1]$, against @thm:refl-not-reflexive.
:::

## Duals

::: theorem thm:refl-dual-reflexive (A space and its dual)
Let $X$ be a Banach space. Then $X$ is reflexive exactly when $X^*$ is reflexive.
:::

::: proof
Let $X$ be reflexive, and let $\xi \in X^{***}$. Then $f = \xi \circ J$ is a bounded functional on $X$. Each $\Phi \in X^{**}$ is $J x$ for some $x$, so
$$ \xi(\Phi) = \xi(J x) = f(x) = (J x)(f) = \Phi(f) . $$
Hence $\xi$ is the image of $f$ under the canonical embedding of $X^*$, and $X^*$ is reflexive.

Conversely, let $X^*$ be reflexive, and suppose $J(X) \ne X^{**}$. The subspace $J(X)$ is closed, since $X$ is complete. By @prop:hahn-distance there is a $\xi \in X^{***}$ with $\xi = 0$ on $J(X)$ and $\xi \ne 0$. Since $X^*$ is reflexive, $\xi(\Phi) = \Phi(f)$ for some $f \in X^*$ and all $\Phi \in X^{**}$. For each $x \in X$, $0 = \xi(J x) = f(x)$. So $f = 0$ and $\xi = 0$, a contradiction.
:::

::: lean thm:refl-dual-reflexive
:::

The dual of $\ell^1$ is $\ell^\infty$, and $\ell^1$ is not reflexive. By the theorem and @prop:refl-isomorphic, $\ell^\infty$ is not reflexive. In the same way $L^\infty[0, 1]$, which is isometric to $L^1[0, 1]^*$ by @thm:refl-l1-dual, is not reflexive. This completes the list of the spaces in the introduction. For $\ell^\infty$ there is a second proof: it contains $c_0$ as a closed subspace.

## Quotients

::: corollary cor:refl-quotient (Quotients)
Let $X$ be a reflexive space, and let $M$ be a closed subspace. Then $X/M$ is reflexive.
:::

::: proof
Let $\pi \colon X \to X/M$ be the quotient map. For $g \in (X/M)^*$ the functional $g \circ \pi$ lies in the annihilator $M^0$, and $\lVert g \circ \pi \rVert \le \lVert g \rVert$, since $\lVert \pi x \rVert \le \lVert x \rVert$. If $\lVert \pi x \rVert < 1$, then $\lVert x - m \rVert < 1$ for some $m \in M$, and $|g(\pi x)| = |(g \circ \pi)(x - m)| \le \lVert g \circ \pi \rVert$. So $\lVert g \rVert = \lVert g \circ \pi \rVert$. Each $f \in M^0$ is $g \circ \pi$ for $g(\pi x) = f(x)$, and $g$ is bounded by the same estimate. So $g \mapsto g \circ \pi$ is an isometric isomorphism of $(X/M)^*$ onto $M^0$.

The annihilator $M^0$ is a closed subspace of $X^*$. The dual $X^*$ is reflexive by @thm:refl-dual-reflexive, so $M^0$ is reflexive by @thm:refl-subspace. By @prop:refl-isomorphic, $(X/M)^*$ is reflexive. The space $X/M$ is complete (@thm:bsp-quotient-banach), so $X/M$ is reflexive by @thm:refl-dual-reflexive.
:::

::: lean cor:refl-quotient
:::

::: check chk:refl-properties
1. Is the space $c$ of convergent sequences reflexive? Use a closed subspace.
2. Let $X = \ell^2 \times \ell^1$ with the norm $\lVert x \rVert_2 + \lVert y \rVert_1$. Is $X$ reflexive?
3. Let $X$ be reflexive, and let $T \colon X \to Y$ be a bounded linear map onto a Banach space $Y$. Show that $Y$ is reflexive. Use the bounded inverse theorem (@thm:omap-bounded-inverse).
:::
