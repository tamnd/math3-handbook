---
title: The closed graph theorem
---

To prove that a linear map $T$ is bounded, we must show that $x_n \to x$ gives $T x_n \to T x$. The closed graph theorem lets us assume that $T x_n$ converges, and then we only have to identify the limit. Many operators of analysis are not defined on the whole space, so we allow a domain.

## Closed operators

Let $X$ and $Y$ be normed spaces. The product $X \times Y$ has the norm $\lVert (x, y) \rVert = \lVert x \rVert + \lVert y \rVert$. A sequence converges in $X \times Y$ if and only if both coordinates converge, and if $X$ and $Y$ are Banach spaces, so is $X \times Y$.

::: definition def:omap-closed-operator (Closed operator)
Let $X$ and $Y$ be normed spaces, let $\operatorname{dom} T$ be a subspace of $X$, and let $T \colon \operatorname{dom} T \to Y$ be linear. The graph of $T$ is $\Gamma_T = \{ (x, T x) : x \in \operatorname{dom} T \} \subseteq X \times Y$. The operator $T$ is a **closed operator** if $\Gamma_T$ is closed in $X \times Y$.
:::

So $T$ is closed when it has this property: if $x_n \in \operatorname{dom} T$, $x_n \to x$ and $T x_n \to y$, then $x \in \operatorname{dom} T$ and $T x = y$. A bounded operator defined on all of $X$ is closed. Continuity asks that $T x_n$ converges and has the right limit. Closedness asks only that the limit is right if it exists.

The graph norm of $T$ is $\lVert x \rVert_T = \lVert x \rVert + \lVert T x \rVert$ on $\operatorname{dom} T$. The map $x \mapsto (x, T x)$ is an isometry of $\operatorname{dom} T$ with the graph norm onto $\Gamma_T$. So if $X$ and $Y$ are Banach spaces, then $T$ is closed if and only if $\operatorname{dom} T$ is complete for the graph norm. For this norm $T$ is bounded, since $\lVert T x \rVert \le \lVert x \rVert_T$. So a closed operator becomes a bounded operator when we give its domain the stronger norm.

::: theorem thm:omap-closed-graph (Closed graph theorem)
Let $X$ and $Y$ be Banach spaces, and let $T \colon X \to Y$ be a linear map defined on all of $X$. If $T$ is closed, then $T$ is bounded.
:::

::: proof
The graph $\Gamma_T$ is a closed subspace of the Banach space $X \times Y$, so it is a Banach space. The map $\Pi (x, T x) = x$ is linear from $\Gamma_T$ onto $X$, one to one, and bounded, since $\lVert x \rVert \le \lVert x \rVert + \lVert T x \rVert$. By @thm:omap-bounded-inverse its inverse $x \mapsto (x, T x)$ is bounded. So $\lVert x \rVert + \lVert T x \rVert \le C \lVert x \rVert$, and $\lVert T x \rVert \le C \lVert x \rVert$.
:::

This is the **closed graph theorem**. @fig:omap-closed-graph shows the proof in the plane.

::: figure fig:omap-closed-graph {fig=n7-omap-closed-graph width=0.5}
The proof of the closed graph theorem. The graph $\Gamma_T$ is closed in $X \times Y$, so the limit $(x, T x)$ of points of the graph is on it, and $\Gamma_T$ is a Banach space. The projection $\Pi$ maps $\Gamma_T$ one to one onto $X$, and its inverse $x \mapsto (x, T x)$ is bounded.
:::

## The derivative

The derivative is the first example of a closed operator that is not bounded.

::: proposition prop:omap-derivative-closed (The derivative is closed)
Let $D f = f'$ with $\operatorname{dom} D = C^1[0, 1]$, as an operator from $C[0, 1]$ to $C[0, 1]$, both with the max norm.

1. $D$ is closed.
2. $D$ is not bounded.
3. The restriction of $D$ to the polynomials is not closed.
:::

::: proof
1. Let $f_n \in C^1[0, 1]$, $f_n \to f$ and $f_n' \to g$ uniformly. Then $f_n(x) = f_n(0) + \int_0^x f_n'$, and in the limit $f(x) = f(0) + \int_0^x g$. Since $g$ is continuous, $f \in C^1[0, 1]$ and $f' = g$.
2. Let $f_n(x) = \sin(n x)/n$. Then $\lVert f_n \rVert_\infty \le 1/n$, and $\lVert D f_n \rVert_\infty = \lVert \cos(n x) \rVert_\infty = 1$.
3. Let $p_n(x) = \sum_{k=0}^n x^k / k!$. Then $p_n \to e^x$ and $p_n' = p_{n-1} \to e^x$ uniformly on $[0, 1]$, but $e^x$ is not a polynomial.
:::

By part 1, $C^1[0, 1]$ is complete for the graph norm $\lVert f \rVert_\infty + \lVert f' \rVert_\infty$ of $D$, as Section 5.3 used. @fig:omap-graph shows the functions of part 2. Small functions can have large derivatives, so $D$ is not bounded. But a uniform limit of derivatives is the derivative of the limit, so $D$ is closed. The closed graph theorem now shows that the domain matters. No closed operator defined on all of $C[0, 1]$ extends $D$, since it would be bounded, and so would $D$. Part 3 shows that a smaller domain can lose the closedness. The closure of the graph of $D$ on the polynomials is the graph of $D$ on $C^1[0, 1]$. Indeed, for $f \in C^1[0, 1]$, @thm:sw-weierstrass gives polynomials $q_n \to f'$ uniformly, and $p_n(x) = f(0) + \int_0^x q_n$ has $p_n \to f$ and $p_n' = q_n \to f'$. An operator is closable if the closure of its graph is the graph of an operator, its closure.

::: figure fig:omap-graph {fig=n7-omap-graph width=0.95}
The functions $f_n(x) = \sin(n x)/n$ on $[0, \pi]$ for $n = 1, 4, 16$ (left) tend to $0$ uniformly. Their derivatives $\cos(n x)$ (right) keep the norm $1$.
:::

## Matrices on $\ell^2$

The closed graph theorem often shows that an operator given by a formula is bounded. Let $(a_{ij})$ be an infinite real matrix whose rows $r_i = (a_{i1}, a_{i2}, \ldots)$ lie in $\ell^2$, and let
$$ (A x)_i = \sum_{j=1}^\infty a_{ij} x_j = \langle r_i, x \rangle , \qquad x \in \ell^2 . $$
Assume that $A x \in \ell^2$ for each $x \in \ell^2$. Then $A$ is a bounded operator on $\ell^2$.

To show that $A$ is closed, let $x_n \to x$ and $A x_n \to y$ in $\ell^2$. For each $i$, the coordinate $(A x_n)_i = \langle r_i, x_n \rangle$ tends to $\langle r_i, x \rangle = (A x)_i$. It also tends to $y_i$, since $|z_i| \le \lVert z \rVert$ for each $z \in \ell^2$. So $y = A x$, and @thm:omap-closed-graph shows that $A$ is bounded. A direct proof must estimate $\sum_i \langle r_i, x \rangle^2$ for all $x$ at the same time. The closed graph theorem looks at one coordinate at a time, and it gives no bound for $\lVert A \rVert$. The same proof works for a linear map $T \colon X \to Y$ between Banach spaces when $f \circ T$ is bounded for each $f$ in a family of bounded functionals on $Y$ that separates the points of $Y$.

## Symmetric operators

Let $H$ be a real Hilbert space. A linear map $T \colon H \to H$ is symmetric if $\langle T x, y \rangle = \langle x, T y \rangle$ for all $x, y \in H$.

::: theorem thm:omap-hellinger-toeplitz (Hellinger-Toeplitz theorem)
A symmetric linear map $T$ defined on all of a Hilbert space $H$ is bounded.
:::

::: proof
We show that $T$ is closed. Let $x_n \to x$ and $T x_n \to z$. For each $y \in H$,
$$ \langle z, y \rangle = \lim_n \langle T x_n, y \rangle = \lim_n \langle x_n, T y \rangle = \langle x, T y \rangle = \langle T x, y \rangle . $$
So $z = T x$, and @thm:omap-closed-graph shows that $T$ is bounded.
:::

This is the **Hellinger-Toeplitz theorem**. A bounded symmetric operator is [[self-adjoint-operator|self-adjoint]]. The theorem has a consequence for physics. In quantum mechanics the position operator $(M f)(x) = x f(x)$ on $L^2(\mathbb{R})$ is symmetric on the functions with $x f \in L^2(\mathbb{R})$, and it is not bounded. By the theorem, no symmetric operator defined on all of $L^2(\mathbb{R})$ extends it. So the operators of quantum mechanics are defined only on dense subspaces. N12 studies such operators: closed operators with a dense domain, their adjoints, and their spectral theory.

::: check chk:omap-closed-graph
1. Show that the kernel of a closed operator is closed. Is a linear map $T \colon \ell^2 \to \ell^2$ with the kernel $\{0\}$ always closed?
2. On $\ell^2$ let $M x = (k x_k)$, with the domain of the $x$ with $(k x_k) \in \ell^2$. Show that $M$ is closed and not bounded.
3. Where does the proof of @thm:omap-hellinger-toeplitz use that $T$ is defined on all of $H$?
:::
