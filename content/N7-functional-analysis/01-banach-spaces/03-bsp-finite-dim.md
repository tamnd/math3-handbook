---
title: Finite dimension
---

In finite dimension the choice of norm does not matter much. N3 proved this, and this section collects the results, because the rest of the book uses them often.

All norms on a space of finite dimension are [[equivalent-norms|equivalent]] (@prop:nsp-norms-equivalent): for two norms there are constants $a, b > 0$ with $a \lVert x \rVert \le \lVert x \rVert' \le b \lVert x \rVert$. N2 proved this on $\mathbb{R}^n$. So a normed space of finite dimension is complete, a subspace of finite dimension of any normed space is closed, and each linear map from a space of finite dimension is bounded (@cor:nsp-finite-dim). On $\mathbb{R}^n$ the inequalities $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty$ give the constants directly.

In infinite dimension each of these statements fails. On $c_{00}$ with the sup norm, the linear functional $f(x) = \sum_k k x_k$ has $f(e_k) = k$ and $\lVert e_k \rVert_\infty = 1$, so it is not bounded. The norms $\lVert \cdot \rVert_1$ and $\lVert \cdot \rVert_\infty$ on $c_{00}$ are not equivalent, since $x = e_1 + \dots + e_n$ has $\lVert x \rVert_1 = n$ and $\lVert x \rVert_\infty = 1$. And $c_{00}$ is a subspace of $c_0$ that is not closed.

## Riesz's lemma

Let $M$ be a closed subspace of $X$ with $M \ne X$, and let $0 < \theta < 1$. Riesz's lemma gives a unit vector $x$ at distance at least $\theta$ from $M$ (@thm:nsp-riesz-lemma). @fig:bsp-riesz-lemma shows the lemma in the plane with the norm $\lVert (a, b) \rVert_1 = |a| + |b|$ and the line $M$ through $(2, 1)$. The distance from $(a, b)$ to $M$ is the least value of $|a - 2t| + |b - t|$. This convex function of $t$ has its corners at $t = a/2$ and $t = b$, so the distance is $|a - 2b|/2$.

::: figure fig:bsp-riesz-lemma {fig=n7-bsp-riesz-lemma width=0.5}
The unit sphere of $\lVert (a, b) \rVert_1 = |a| + |b|$ and the line $M$ through $(2, 1)$. The shaded strip holds the points at distance less than $\theta = 0.9$ from $M$. The thick arcs of the sphere lie outside the strip. The unit vectors $x = (0, 1)$ and $-x$ have the distance $1$ from $M$.
:::

The thick arcs of the figure are the unit vectors that the lemma allows for $\theta = 0.9$. In finite dimension the unit sphere is compact, so a unit vector at distance exactly $1$ exists, as $x = (0, 1)$ shows. In infinite dimension the lemma gives the compact ball theorem: the closed unit ball is compact exactly when the dimension is finite (@cor:nsp-compact-ball). In $\ell^p$ with $p < \infty$ this is direct: $\lVert e_n - e_m \rVert_p = 2^{1/p}$ for $n \ne m$, so the unit vectors have no convergent subsequence.

## No countable Hamel basis

A [[hamel-basis|Hamel basis]] writes each vector as a finite linear combination in exactly one way. In a Banach space of infinite dimension, a Hamel basis is never countable (@exr:baire-hamel). The proof uses the Baire category theorem: if $e_1, e_2, \ldots$ were a Hamel basis, the space would be the countable union of the closed spans of $e_1, \dots, e_n$, and each span has an empty interior. So $c_{00}$, with its Hamel basis $(e_n)$, has no complete norm, and the useful bases of a Banach space are of another kind (@sec:bsp-bases).

::: check chk:bsp-finite-dim
1. Find the best constants $a$, $b$ with $a \lVert x \rVert_2 \le \lVert x \rVert_1 \le b \lVert x \rVert_2$ on $\mathbb{R}^n$.
2. In the plane with $\lVert \cdot \rVert_1$, find the distance from $(1, 1)$ to the line $M$ through $(2, 1)$.
3. Why does the proof that $c_{00}$ has no complete norm fail for $\ell^2$?
:::
