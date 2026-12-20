---
title: The bidual
---

The dual $X^*$ is a Banach space (@prop:bop-dual-complete), so it has a dual of its own. Each vector of $X$ gives a functional on $X^*$ by evaluation. A2 did this for the dual space of all linear functionals, with the evaluation map into the double dual (@def:dual-evaluation-map). For a normed space we use the bounded functionals.

::: definition def:hahn-bidual (Bidual and canonical embedding)
Let $X$ be a normed space. The **bidual** of $X$ is the dual $X^{**} = (X^*)^*$ of its dual. The **canonical embedding** of $X$ into $X^{**}$ is the map $J \colon X \to X^{**}$ with
$$ (J x)(f) = f(x) \qquad \text{for } f \in X^* . $$
:::

## The embedding keeps norms

::: proposition prop:hahn-bidual-isometry (The canonical embedding is an isometry)
Let $X$ be a normed space. The map $J$ is linear, and $\lVert J x \rVert = \lVert x \rVert$ for each $x \in X$. So $J$ is one to one, and it is an isometric isomorphism of $X$ onto the subspace $J(X)$ of $X^{**}$. If $X$ is a Banach space, then $J(X)$ is closed in $X^{**}$.
:::

::: proof
For a fixed $x$, the map $f \mapsto f(x)$ is linear on $X^*$, and $|f(x)| \le \lVert f \rVert \lVert x \rVert$. So $J x \in X^{**}$ with $\lVert J x \rVert \le \lVert x \rVert$. The map $J$ is linear, since each $f$ is linear. By @cor:hahn-separates-points,
$$ \lVert x \rVert = \max \{ |f(x)| : \lVert f \rVert \le 1 \} = \lVert J x \rVert . $$
If $X$ is complete, then $J(X)$ is complete, since $J$ keeps distances. A complete subspace of a metric space is closed.
:::

The first half of the proof uses only the definitions. The equality $\lVert J x \rVert = \lVert x \rVert$ needs functionals that attain the norm, and so it needs the Hahn-Banach theorem.

## Is the embedding onto?

In linear algebra the evaluation map $V \to V^{**}$ is onto exactly when $V$ has finite dimension (@prop:dual-double-dual-infinite). The canonical embedding of a normed space behaves differently, because $X^*$ contains only the bounded functionals. It is onto for each space of finite dimension, and also for some spaces of infinite dimension.

Let $1 < p < \infty$, with $1/p + 1/q = 1$. By @thm:bop-dual-ellp, each functional on $\ell^p$ is $\varphi_b(x) = \sum_k b_k x_k$ for exactly one $b \in \ell^q$, and $\lVert \varphi_b \rVert = \lVert b \rVert_q$. Let $\Phi \in (\ell^p)^{**}$. Then $b \mapsto \Phi(\varphi_b)$ is a bounded functional on $\ell^q$. By the same theorem with $p$ and $q$ exchanged, there is an $a \in \ell^p$ with $\Phi(\varphi_b) = \sum_k a_k b_k$ for all $b \in \ell^q$. The right side is $\varphi_b(a) = (J a)(\varphi_b)$. So $\Phi = J a$, and $J$ is onto for $\ell^p$.

::: example ex:hahn-bidual-c0 (The bidual of $c_0$)
By Chapter 3, $c_0^* = \ell^1$ through $a \mapsto \varphi_a$, and $(\ell^1)^* = \ell^\infty$ (@thm:bop-dual-ell1). So each $\Phi \in c_0^{**}$ is given by one $b \in \ell^\infty$, with $\Phi(\varphi_a) = \sum_k a_k b_k$ and $b_k = \Phi(\varphi_{e_k})$. For $x \in c_0$, the functional $J x$ has $(J x)(\varphi_{e_k}) = x_k$, so it is given by $b = x$. Hence $J(c_0)$ is the subspace $c_0$ of $\ell^\infty = c_0^{**}$, a proper closed subspace. For example, $\Phi(\varphi_a) = \sum_k a_k$ is given by $b = \mathbf{1}$, and it is not $J x$ for any $x \in c_0$.
:::

A normed space for which $J$ is onto is called reflexive. Chapter 6 studies reflexive spaces. The spaces $\ell^p$ with $1 < p < \infty$ are reflexive, and @ex:hahn-bidual-c0 shows that $c_0$ is not reflexive.

## The completion

Chapter 1 stated that each normed space has a completion (@thm:bsp-completion), and it left the construction by Cauchy sequences to @exr:bsp-completion-proof. The bidual gives a shorter construction of the completion.

Let $X$ be a normed space. The bidual $X^{**}$ is the dual of $X^*$, so it is a Banach space by @prop:bop-dual-complete. Let $\widehat{X}$ be the closure of $J(X)$ in $X^{**}$. Then $\widehat{X}$ is a closed subspace of a Banach space, so it is a Banach space. The map $J \colon X \to \widehat{X}$ keeps norms by @prop:hahn-bidual-isometry, and $J(X)$ is dense in $\widehat{X}$ by its definition. So $(\widehat{X}, J)$ is a completion of $X$ in the sense of @thm:bsp-completion. The uniqueness part of that theorem shows that it is the same, up to an isometric isomorphism, as the completion by Cauchy sequences.

For example, let $X = c_{00}$ with the sup norm. Its dual is $\ell^1$, by Section 4.1 and Chapter 3, so $X^{**} = \ell^\infty$. As in @ex:hahn-bidual-c0, $J(c_{00})$ is $c_{00}$ inside $\ell^\infty$. Its closure in $\ell^\infty$ is $c_0$, the completion of $c_{00}$.

::: check chk:hahn-bidual
1. Let $X = \mathbb{R}^2$ with $\lVert \cdot \rVert_1$. Identify $X^*$ with $\mathbb{R}^2$ and $\lVert \cdot \rVert_\infty$, and $X^{**}$ with $\mathbb{R}^2$ and $\lVert \cdot \rVert_1$, by the pairing $\langle a, x \rangle$. What is $J$ in these coordinates?
2. In @ex:hahn-bidual-c0, which $\Phi \in c_0^{**}$ is given by $b_k = k/(k + 1)$? Show that it is not $J x$ for any $x \in c_0$.
3. Give a normed space $X$ for which $J(X)$ is not closed in $X^{**}$.
:::
