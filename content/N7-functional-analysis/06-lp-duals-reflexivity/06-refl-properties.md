---
title: Subspaces, quotients and duals
---

New reflexive spaces come from old ones. This section shows that reflexivity passes to closed subspaces, to isomorphic spaces, to duals and to quotients. In the other direction, a space that contains a copy of $c_0$ or of $\ell^1$ is not reflexive.

::: theorem thm:refl-subspace (Closed subspaces)
Let $X$ be a reflexive space, and let $M$ be a closed subspace of $X$. Then $M$ is reflexive.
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

So reflexivity does not depend on the choice of an equivalent norm. The spaces $c_0$ and $\ell^1$ are not isomorphic to any reflexive space, and no equivalent norm makes them reflexive. @exr:refl-strict-not-enough gives $c_0$ an equivalent norm that is strictly convex. The space stays non-reflexive, so the Milman-Pettis theorem needs uniform convexity.

With @thm:refl-subspace, a Banach space with a closed subspace isomorphic to $c_0$ or to $\ell^1$ is not reflexive. For example, let $v_k$ be the continuous function on $[0, 1]$ that is $1$ at the midpoint of $[\frac1{k+1}, \frac1k]$, $0$ outside this interval, and linear on its two halves. The map $x \mapsto \sum_k x_k v_k$ keeps the norm from $c_0$ to $C[0, 1]$, since the $v_k$ have disjoint supports. So $C[0, 1]$ contains an isometric copy of $c_0$, and this proves again that $C[0, 1]$ is not reflexive.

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

The dual of $\ell^1$ is $\ell^\infty$, and $\ell^1$ is not reflexive. By the theorem and @prop:refl-isomorphic, $\ell^\infty$ is not reflexive. In the same way $L^\infty[0, 1]$, which is isometric to $L^1[0, 1]^*$ by @thm:refl-l1-dual, is not reflexive. This completes the list of the spaces in the introduction. For $\ell^\infty$ there is a second proof: it contains $c_0$ as a closed subspace.

## Quotients

::: corollary cor:refl-quotient (Quotients)
Let $X$ be a reflexive space, and let $M$ be a closed subspace. Then $X/M$ is reflexive.
:::

::: proof
Let $\pi \colon X \to X/M$ be the quotient map. For $g \in (X/M)^*$ the functional $g \circ \pi$ lies in the annihilator $M^0$, and $\lVert g \circ \pi \rVert \le \lVert g \rVert$, since $\lVert \pi x \rVert \le \lVert x \rVert$. If $\lVert \pi x \rVert < 1$, then $\lVert x - m \rVert < 1$ for some $m \in M$, and $|g(\pi x)| = |(g \circ \pi)(x - m)| \le \lVert g \circ \pi \rVert$. So $\lVert g \rVert = \lVert g \circ \pi \rVert$. Each $f \in M^0$ is $g \circ \pi$ for $g(\pi x) = f(x)$, and $g$ is bounded by the same estimate. So $g \mapsto g \circ \pi$ is an isometric isomorphism of $(X/M)^*$ onto $M^0$.

The annihilator $M^0$ is a closed subspace of $X^*$. The dual $X^*$ is reflexive by @thm:refl-dual-reflexive, so $M^0$ is reflexive by @thm:refl-subspace. By @prop:refl-isomorphic, $(X/M)^*$ is reflexive. The space $X/M$ is complete (@thm:bsp-quotient-banach), so $X/M$ is reflexive by @thm:refl-dual-reflexive.
:::

::: check chk:refl-properties
1. Is the space $c$ of convergent sequences reflexive? Use a closed subspace.
2. Let $X = \ell^2 \times \ell^1$ with the norm $\lVert x \rVert_2 + \lVert y \rVert_1$. Is $X$ reflexive?
3. Let $X$ be reflexive, and let $T \colon X \to Y$ be a bounded linear map onto a Banach space $Y$. Show that $Y$ is reflexive. Use the bounded inverse theorem (@thm:omap-bounded-inverse).
:::
