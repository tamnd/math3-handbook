---
title: The extension problem
---

Let $X$ be a normed space, let $M$ be a subspace of $X$, and let $f$ be a bounded linear functional on $M$. An **extension** of $f$ is a functional $F$ on $X$ with $F(m) = f(m)$ for all $m \in M$. We want an extension $F \in X^*$ with $\lVert F \rVert = \lVert f \rVert$.

Linear algebra gives an extension at once. Take a basis of $M$, extend it to a basis of $X$ by Zorn's lemma, and let $F$ be $0$ on the new basis vectors. But this $F$ need not be bounded, and its norm can be larger than the norm of $f$. Each extension has $\lVert F \rVert \ge \lVert f \rVert$, since the supremum that gives $\lVert F \rVert$ runs over a larger set. So the question is whether the norm can stay the same.

## Three norms on the plane

The opening example of the chapter is small enough to solve by hand.

::: example ex:hahn-plane (The extensions on the plane)
Let $M$ be the first axis of $\mathbb{R}^2$ and $f(t, 0) = t$, so $\lVert f \rVert = 1$ for each of the three norms. Each extension is $F(x, y) = x + c y$ for a real number $c$. By the duality of A1 and of Chapter 3, the norm of $F$ for $\lVert \cdot \rVert_1$ is $\max(1, |c|)$, for $\lVert \cdot \rVert_2$ it is $\sqrt{1 + c^2}$, and for $\lVert \cdot \rVert_\infty$ it is $1 + |c|$. So the extensions with the norm $1$ are the $F$ with $|c| \le 1$ for $\lVert \cdot \rVert_1$, and only $F(x, y) = x$ for the other two norms.
:::

The three answers in @ex:hahn-plane show the two things that can happen. Either the extension is unique, or there is a whole interval of them. Section 4.2 shows that each step of the general proof meets such an interval, and that the interval is never empty.

The answer for $\lVert \cdot \rVert_\infty$ looks like the answer for $\lVert \cdot \rVert_2$, but the reason is different. The ball of $\lVert \cdot \rVert_\infty$ has the flat edge $x = 1$ through $(1, 0)$, and the line $F = 1$ must contain this edge. The ball of $\lVert \cdot \rVert_2$ is round at $(1, 0)$, and the line $F = 1$ must be its tangent.

## Dense subspaces and Hilbert spaces

Two cases are already settled. If $M$ is dense in $X$, then $f$ is uniformly continuous on $M$, and $\mathbb{R}$ is complete. So $f$ has exactly one continuous extension $F$ to $X$, by the extension theorem of N3 (@thm:cmpl-extension). This $F$ is linear, by limits of the linear relations on $M$. It has $|F(x)| \le \lVert f \rVert \lVert x \rVert$, by limits of the same bound on $M$. So $\lVert F \rVert = \lVert f \rVert$, and no other bounded extension exists. Chapter 3 used this for $c_{00}$ in $c_0$, $\ell^1$ and $\ell^p$.

If $X$ is a Hilbert space and $M$ is closed, then Chapter 2 gives the answer (@prop:hilb-extension). The functional $F = f \circ P_M$ is the only extension with the same norm, where $P_M$ is the orthogonal projection onto $M$. This is the answer for $\lVert \cdot \rVert_2$ in @ex:hahn-plane: $P_M(x, y) = (x, 0)$ and $F(x, y) = x$.

A general normed space has no orthogonal projection, and a subspace $M$ need not be dense. In the next example neither tool works.

::: example ex:hahn-limit (The limit on $c$)
Let $X = \ell^\infty$ and $M = c$, the space of the convergent sequences. The functional $f(x) = \lim_k x_k$ has $|f(x)| \le \lVert x \rVert_\infty$ and $f(\mathbf{1}) = 1$, so $\lVert f \rVert = 1$. The subspace $c$ is closed in $\ell^\infty$, and it is not dense, since each $x \in c$ has $\lVert x - y \rVert_\infty \ge 1$ for $y = (1, -1, 1, -1, \ldots)$.
:::

Does the limit of @ex:hahn-limit have an extension to $\ell^\infty$ with the norm $1$? No formula is in sight. A sum $F(x) = \sum_k b_k x_k$ with $b \in \ell^1$ does not work. If it extends $f$, then $b_k = F(e_k) = f(e_k) = 0$ for each $k$, so $F = 0$, while $f(\mathbf{1}) = 1$. Section 4.7 finds an extension, and it shows that each such extension is a new element of the dual of $\ell^\infty$.

::: check chk:hahn-examples
1. In $\mathbb{R}^2$ with $\lVert \cdot \rVert_\infty$, let $M$ be the line through $(1, 1)$ and $f(t, t) = t$. Find $\lVert f \rVert$ and all the extensions of $f$ with the same norm.
2. In $\mathbb{R}^2$ with $\lVert \cdot \rVert_1$, let $M$ be the line through $(1, 1)$ and $f(t, t) = t$. Find $\lVert f \rVert$ and all the extensions of $f$ with the same norm.
3. In @ex:hahn-limit, show that $\lVert x - y \rVert_\infty \ge 1$ for each $x \in c$.
:::
