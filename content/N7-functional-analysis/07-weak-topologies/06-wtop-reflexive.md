---
title: Reflexivity and weak compactness
---

The Banach-Alaoglu theorem gives compactness in a dual space. For the closed unit ball of $X$ itself, the canonical embedding $J \colon X \to X^{**}$ moves the question into the bidual, which is the dual of $X^*$. This section shows that $\overline{B}_X$ is weakly compact exactly when $X$ is reflexive (@def:refl-reflexive).

## Goldstine's theorem

The weak-star topology of $X^{**}$ is the initial topology of the maps $\xi \mapsto \xi(f)$, for $f \in X^*$. On $J(X)$ these maps are $J x \mapsto f(x)$. So $J$ is a homeomorphism of $X$, with the weak topology, onto $J(X)$, with the weak-star topology of $X^{**}$. In this sense the weak topology of $X$ is the weak-star topology of $X^{**}$, restricted to $X$. **Goldstine's theorem** says that $X$ is dense in $X^{**}$ in this topology, even with the balls.

::: theorem thm:wtop-goldstine (Goldstine's theorem)
Let $X$ be a normed space. The set $J(\overline{B}_X)$ is dense in $\overline{B}_{X^{**}}$ for the weak-star topology of $X^{**}$.
:::

::: proof
Let $D$ be the weak-star closure of $J(\overline{B}_X)$ in $X^{**}$. It is convex, since $J(\overline{B}_X)$ is convex and addition and multiplication by scalars are weak-star continuous. Since $\overline{B}_{X^{**}}$ is weak-star closed, $D \subseteq \overline{B}_{X^{**}}$. Suppose that some $\xi \in \overline{B}_{X^{**}}$ is not in $D$. Apply @eq:wtop-separation to the dual space $X^{**}$ of the normed space $X^*$, the set $D$ and the point $\xi$. It gives an $f \in X^*$ with
$$ \xi(f) > \sup_{\eta \in D} \eta(f) \ge \sup_{x \in \overline{B}_X} f(x) = \lVert f \rVert . $$
But $\xi(f) \le \lVert \xi \rVert \lVert f \rVert \le \lVert f \rVert$. So $D = \overline{B}_{X^{**}}$.
:::

::: lean thm:wtop-goldstine
:::

Helly's lemma of Chapter 6 (@lem:refl-helly) is a finite form of the theorem. It approximates $\xi$ by a point of $X$ on finitely many functionals at a time, with a small loss in the norm, and these finite sets of functionals give the basic neighbourhoods @eq:wtop-basic-star of $X^{**}$.

The sums $s_n$ of @eq:wtop-sums-c0 illustrate the theorem. The bidual of $c_0$ is $\ell^\infty$ (@prop:refl-c0-bidual), and the pairing of $b \in \ell^\infty$ with $a \in \ell^1 = c_0^*$ is $\sum_k a_k b_k$. So @eq:wtop-sums-c0 says that $J s_n \to \mathbf{1} = (1, 1, \ldots)$ weak-star in $\ell^\infty$. The point $\mathbf{1}$ lies in $\overline{B}_{\ell^\infty}$ and not in $c_0$. @fig:wtop-goldstine shows the approximation.

::: figure fig:wtop-goldstine {fig=n7-wtop-goldstine width=0.95}
Left: the points $s_1$, $s_4$ and $s_{12}$ of the unit ball of $c_0$, as bars of height $1$ on the first $n$ places, and the constant sequence $\mathbf{1}$ of $\ell^\infty$ as a dashed line. Right: the pairings of $s_n$ with $a_k = 2^{-k}$, which tend to $\sum_k a_k = 1$, the pairing of $\mathbf{1}$ with $a$.
:::

## Weak compactness of the ball

::: theorem thm:wtop-reflexive-ball (Reflexivity and the ball)
Let $X$ be a Banach space.

1. $X$ is reflexive exactly when $\overline{B}_X$ is weakly compact.
2. If $X$ is reflexive, then each bounded sequence in $X$ has a weakly convergent subsequence.
:::

::: proof
Let $X$ be reflexive, so $J(X) = X^{**}$. Then $J$ is a homeomorphism of $X$, with the weak topology, onto $X^{**}$, with the weak-star topology. It maps $\overline{B}_X$ onto $\overline{B}_{X^{**}}$, by @prop:hahn-bidual-isometry. The set $\overline{B}_{X^{**}}$ is weak-star compact by @thm:wtop-alaoglu applied to $X^*$. So $\overline{B}_X$ is weakly compact.

Conversely, let $\overline{B}_X$ be weakly compact. Then $J(\overline{B}_X)$ is weak-star compact, so it is weak-star closed, since the weak-star topology is Hausdorff. By @thm:wtop-goldstine it is also weak-star dense in $\overline{B}_{X^{**}}$. So $J(\overline{B}_X) = \overline{B}_{X^{**}}$, and $J$ is onto, since a multiple of each $\xi \in X^{**}$ lies in $\overline{B}_{X^{**}}$.

For part 2, let $(x_n)$ be bounded, and let $Y$ be the closure of the span of the $x_n$. The rational combinations of the $x_n$ are dense in $Y$, so $Y$ is separable. It is reflexive by @thm:refl-subspace. So $Y^{**} = J_Y(Y)$ is separable, and $Y^*$ is separable by @prop:hahn-dual-separable. By @prop:wtop-sequential, applied to the separable space $Y^*$, the bounded sequence $(J_Y x_n)$ in $Y^{**} = (Y^*)^*$ has a subsequence that tends weak-star to some $J_Y y$ with $y \in Y$. So $g(x_{n_k}) \to g(y)$ for each $g \in Y^*$. Each $f \in X^*$ restricts to some $g \in Y^*$, so $x_{n_k} \rightharpoonup y$ in $X$.
:::

::: lean thm:wtop-reflexive-ball
:::

So in $\ell^p$ and $L^p[0, 1]$ with $1 < p < \infty$, and in each Hilbert space, a bounded sequence has a weakly convergent subsequence. In $c_0$, $\ell^1$ and $C[0, 1]$ the ball is not weakly compact, since these spaces are not reflexive (@thm:refl-not-reflexive). In $c_0$ the sequence $(s_n)$ has no weakly convergent subsequence: a weak limit $s$ would satisfy $s_k = \lim_n e_k(s_n) = 1$ for each $k$.

The converse of part 2 also holds. The **Eberlein-Šmulian theorem** says that a subset $A$ of a Banach space is weakly compact exactly when each sequence in $A$ has a subsequence that converges weakly to a point of $A$ [@brezis2011, Chapter 3]. Its proof is harder, since the weak topology on a bounded set need not be metrizable.

## The direct method

A continuous function on a closed bounded set of $\mathbb{R}^m$ has a minimum. In a reflexive space, weak compactness and @cor:wtop-lower-semicontinuous give the same for convex functions. This is the direct method of the calculus of variations.

::: proposition prop:wtop-direct-method (The direct method)
Let $X$ be a reflexive Banach space, let $A \subseteq X$ be nonempty, closed and convex, and let $\varphi \colon A \to \mathbb{R}$ be convex and continuous. If $A$ is not bounded, let $\varphi(x) \to \infty$ as $\lVert x \rVert \to \infty$ in $A$. Then $\varphi$ has a minimum on $A$.
:::

::: proof
Let $m = \inf_A \varphi$, with $m = -\infty$ allowed, and take $x_n \in A$ with $\varphi(x_n) \to m$. The sequence $(x_n)$ is bounded: if $A$ is not bounded, a subsequence with $\lVert x_n \rVert \to \infty$ would have $\varphi(x_n) \to \infty$. By @thm:wtop-reflexive-ball a subsequence tends weakly to some $x$. By @cor:wtop-lower-semicontinuous, $x \in A$ and $\varphi(x) \le \liminf_k \varphi(x_{n_k}) = m$. So $m$ is finite, and $\varphi(x) = m$.
:::

::: lean prop:wtop-direct-method
:::

The growth condition is the [[coercive-function|coercive]] condition of N2. For $a \in X$ the function $\varphi(x) = \lVert x - a \rVert$ is convex and continuous, and it grows at infinity. So in a reflexive space each nonempty closed convex set $A$ has a nearest point to $a$. In $C[0, 1]$, which is not reflexive, @prop:refl-no-nearest gives a closed subspace with no nearest point to some function.

::: check chk:wtop-reflexive
1. In @thm:wtop-goldstine, let $X$ be finite-dimensional. What does the theorem say?
2. Does the sequence $(e_n)$ of $\ell^1$ have a weakly convergent subsequence? Is $\overline{B}_{\ell^1}$ weakly compact?
3. Let $\varphi(x) = \lVert x \rVert^2 - 2 x_1$ on $\ell^2$. Find its minimum and the point where it is attained.
:::
