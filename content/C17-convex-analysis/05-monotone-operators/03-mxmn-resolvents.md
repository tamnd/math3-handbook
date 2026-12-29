---
title: Resolvents and Yosida approximation
---

In @sec:mxmn-opening the implicit step for the rotation was the map $(I + \lambda A)^{-1}$, and it shrank distances. Is this true for every monotone $A$, and which maps arise this way? This section answers both questions. It then smooths a maximal operator into a Lipschitz map.

## The resolvent

::: definition def:mxmn-resolvent (Resolvent) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A \colon H \rightrightarrows H$ and $\lambda > 0$. The **resolvent** of $A$ is the operator $J_{\lambda A} = (I + \lambda A)^{-1}$, with graph
$$ \operatorname{gra} J_{\lambda A} = \{ (x + \lambda u, x) : (x, u) \in \operatorname{gra} A \} . $$
The *reflected resolvent* is $R_{\lambda A} = 2 J_{\lambda A} - I$. We write $J_A$ and $R_A$ for $\lambda = 1$.
:::

So $p \in J_{\lambda A} x$ means $x - p \in \lambda A p$. C4 defines firmly nonexpansive maps on $\mathbb{R}^n$ in @def:prox-firmly-nonexpansive. We use the same notion on $H$. A map $T \colon D \to H$ with $D \subseteq H$ is [[firmly-nonexpansive-map|firmly nonexpansive]] when $\lVert T x - T y \rVert^2 \le \langle T x - T y, x - y \rangle$ for all $x, y \in D$. Put $p = T x - T y$ and $q = (x - y) - p$. Then $\lVert x - y \rVert^2 = \lVert p \rVert^2 + 2 \langle p, q \rangle + \lVert q \rVert^2$ and $\langle p, x - y \rangle - \lVert p \rVert^2 = \langle p, q \rangle$. So the condition is equivalent to each of
$$ \lVert T x - T y \rVert^2 + \lVert (I - T) x - (I - T) y \rVert^2 \le \lVert x - y \rVert^2 , \qquad \lVert (2T - I) x - (2T - I) y \rVert \le \lVert x - y \rVert , $$ {#eq:mxmn-firm}
since $\lVert p - q \rVert^2 = \lVert x - y \rVert^2 - 4 \langle p, q \rangle$. A firmly nonexpansive map is $1$-Lipschitz.

::: theorem thm:mxmn-resolvent (Resolvents are firmly nonexpansive) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A \colon H \rightrightarrows H$ and $\lambda > 0$.

1. $A$ is monotone if and only if $J_{\lambda A}$ is single-valued on its domain and firmly nonexpansive there.
2. $A$ is maximally monotone if and only if, in addition, $\operatorname{dom} J_{\lambda A} = H$.
3. Each firmly nonexpansive $T \colon H \to H$ equals $J_A$ for exactly one maximally monotone $A$, namely $A = T^{-1} - I$, with $\operatorname{gra} A = \{ (T x, x - T x) : x \in H \}$.
:::

::: proof
(1) Let $(x, u), (y, v) \in \operatorname{gra} A$, and put $a = x + \lambda u$ and $b = y + \lambda v$. So $x \in J_{\lambda A} a$ and $y \in J_{\lambda A} b$, and every pair in $\operatorname{gra} J_{\lambda A}$ has this form. Then
$$ \langle x - y, (a - x) - (b - y) \rangle = \lambda \langle x - y, u - v \rangle . $$ {#eq:mxmn-resolvent-identity}
If $A$ is monotone, the left side is at least $0$, which is $\lVert x - y \rVert^2 \le \langle x - y, a - b \rangle$. For $a = b$ this gives $x = y$, so $J_{\lambda A}$ is single-valued, and it is firmly nonexpansive. Conversely, if $J_{\lambda A}$ is firmly nonexpansive, the left side of @eq:mxmn-resolvent-identity is at least $0$, so $A$ is monotone.

(2) $\operatorname{dom} J_{\lambda A} = \operatorname{ran}(I + \lambda A)$. The operator $\lambda A$ is maximally monotone exactly when $A$ is, so (2) is @thm:mxmn-minty applied to $\lambda A$.

(3) Let $T$ be firmly nonexpansive on $H$, and let $A$ have the graph $\{ (T x, x - T x) \}$. Then $(I + A)(T x) \ni x$, so $J_A x \ni T x$, and $\operatorname{gra} J_A = \{ (x, T x) \}$. By (1) applied to $J_A = T$, $A$ is monotone, and by (2) it is maximal. If $J_B = T$ for another $B$, then $\operatorname{gra} B = \{ (p, x - p) : p = J_B x \}$ is the same set.
:::

So the maximally monotone operators on $H$ and the firmly nonexpansive maps on $H$ are in one-to-one correspondence. The map $(x, u) \mapsto (x + u, x)$ sends one graph to the other. The map $(x, u) \mapsto (x + u, x - u)$ is $\sqrt 2$ times a linear isometry of $H \times H$. It sends $\operatorname{gra} A$ to the graph of $R_A$, which is nonexpansive by @eq:mxmn-firm. @fig:mxmn-graph shows the two graphs for one operator on $\mathbb{R}$.

::: figure fig:mxmn-graph {fig=c17-mxmn-graph width=0.9}
Left: the graph of the maximally monotone operator $A$ on $\mathbb{R}$ with $A x = \{ x - 1 \}$ for $x < 0$, $A 0 = [-1, 1]$ and $A x = \{ x + 1 \}$ for $x > 0$. Right: the graph of $J_A$, from the pairs $(x + u, x)$. The vertical segment becomes the flat piece of $J_A$ on $[-1, 1]$, and the slope $1$ becomes the slope $\frac12$.
:::

::: example ex:mxmn-rotation-resolvent (The rotation)
Let $A(x_1, x_2) = (-x_2, x_1)$ on $\mathbb{R}^2$. Then $I + \lambda A$ has the matrix with rows $(1, -\lambda)$ and $(\lambda, 1)$, and determinant $1 + \lambda^2$. So $J_{\lambda A} x = (x_1 + \lambda x_2, x_2 - \lambda x_1)/(1 + \lambda^2)$, as in @eq:mxmn-rotation-resolvent. It has $\lVert J_{\lambda A} x \rVert = \lVert x \rVert / \sqrt{1 + \lambda^2}$. Also $\langle J_{\lambda A} x, x \rangle = \lVert x \rVert^2 / (1 + \lambda^2) = \lVert J_{\lambda A} x \rVert^2$, and $J_{\lambda A}$ is linear, so the firm inequality is an equality for all $x, y$.
:::

::: example ex:mxmn-derivative (A derivative with a boundary condition)
Let $H = L^2(0, 1)$, $D = \{ u : u \text{ absolutely continuous on } [0, 1], \ u' \in L^2, \ u(0) = 0 \}$ and $A u = u'$ on $D$. For $u \in D$, the function $u^2$ is absolutely continuous with $(u^2)' = 2 u u'$, so @thm:ldiff-ftc gives $\langle A u, u \rangle = \int_0^1 u u' = \frac12 u(1)^2 \ge 0$. As $A$ is linear, $A$ is monotone. To solve $u + \lambda u' = f$ with $u(0) = 0$ for $f \in L^2$, put
$$ u(x) = \frac{1}{\lambda} \int_0^x e^{-(x - s)/\lambda} f(s) \, ds . $$
Then $u = e^{-x/\lambda} F(x)/\lambda$ with $F(x) = \int_0^x e^{s/\lambda} f(s) \, ds$. The function $F$ is absolutely continuous with $F' = e^{x/\lambda} f$ almost everywhere by @thm:ldiff-ftc, so $u$ is absolutely continuous with $u(0) = 0$ and $\lambda u' = -u + f$. Hence $u' \in L^2$, $u \in D$, and $\operatorname{ran}(I + \lambda A) = H$. By @thm:mxmn-minty, $A$ is maximally monotone, and $J_{\lambda A} f = u$. Without the condition $u(0) = 0$ the operator is not monotone: $u = 1 - x$ has $\langle u', u \rangle = -\frac12$.
:::

The sign function without its vertical segment shows that maximality is needed in part (2). Its $I + A$ misses $[-1, 1]$, so $J_A$ is defined only off $[-1, 1]$, where $J_A x = x - \operatorname{sign}(x)$.

## The Yosida approximation

For $x \in \operatorname{dom} A$ with $A$ maximal, the set $A x$ is nonempty, closed and convex by @prop:mxmn-closed-graph. By @thm:lsp-projection it has a unique element of least norm, and we call it $A^0 x$.

::: definition def:mxmn-yosida (Yosida approximation) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone and $\lambda > 0$. The **Yosida approximation** of $A$ is the map $A_\lambda = (I - J_{\lambda A})/\lambda$ from $H$ to $H$.
:::

::: proposition prop:mxmn-yosida (Properties of the Yosida approximation) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone, $\lambda > 0$ and $x, y \in H$.

1. $A_\lambda x \in A(J_{\lambda A} x)$.
2. $\langle A_\lambda x - A_\lambda y, x - y \rangle \ge \lambda \lVert A_\lambda x - A_\lambda y \rVert^2$. So $A_\lambda$ is monotone and $(1/\lambda)$-Lipschitz.
3. $\lVert A_\lambda x \rVert \le \lVert u \rVert$ for every $u \in A x$. So $\lVert A_\lambda x \rVert \le \lVert A^0 x \rVert$ for $x \in \operatorname{dom} A$.
:::

::: proof
Write $p = J_{\lambda A} x$ and $q = J_{\lambda A} y$. (1) By definition $x - p \in \lambda A p$, that is $A_\lambda x \in A p$.

(2) The map $I - J_{\lambda A}$ is firmly nonexpansive by @eq:mxmn-firm, because the first form of @eq:mxmn-firm is symmetric in $T$ and $I - T$. So $\lVert \lambda (A_\lambda x - A_\lambda y) \rVert^2 \le \langle \lambda (A_\lambda x - A_\lambda y), x - y \rangle$. Divide by $\lambda$. The Cauchy-Schwarz inequality then gives $\lambda \lVert A_\lambda x - A_\lambda y \rVert \le \lVert x - y \rVert$.

(3) Let $u \in A x$. Monotonicity on the pairs $(p, A_\lambda x)$ and $(x, u)$ gives $\langle p - x, A_\lambda x - u \rangle \ge 0$. As $p - x = -\lambda A_\lambda x$, this reads $\lambda \lVert A_\lambda x \rVert^2 \le \lambda \langle A_\lambda x, u \rangle \le \lambda \lVert A_\lambda x \rVert \lVert u \rVert$.
:::

For $x \notin \operatorname{dom} A$, part (3) gives nothing, and the next theorem shows that $\lVert A_\lambda x \rVert$ then grows without bound.

::: example ex:mxmn-yosida-sign (The sign function)
Let $A = \partial \lvert \cdot \rvert$ on $\mathbb{R}$. The equation $x \in p + \lambda A p$ has the solution $p = x - \lambda$ for $x > \lambda$, $p = 0$ for $\lvert x \rvert \le \lambda$, and $p = x + \lambda$ for $x < -\lambda$. So $J_{\lambda A}$ is the [[soft-thresholding|soft thresholding]] of @prop:prox-soft-thresholding, and $A_\lambda x = \max(-1, \min(1, x / \lambda))$. As $\lambda \downarrow 0$, $A_\lambda x \to \operatorname{sign}(x)$ for $x \ne 0$, and $A_\lambda 0 = 0 = A^0 0$. For the rotation, $A_\lambda x = (x - J_{\lambda A} x)/\lambda = (\lambda x + A x)/(1 + \lambda^2)$, which tends to $A x$. @fig:mxmn-yosida shows $A_\lambda$ for three values of $\lambda$.
:::

::: figure fig:mxmn-yosida {fig=c17-mxmn-yosida width=0.75}
The graph of $\partial \lvert \cdot \rvert$ (black, with its vertical segment at $0$) and of its Yosida approximations $A_\lambda x = \max(-1, \min(1, x/\lambda))$ for $\lambda = 1, 0.5, 0.25$. Each $A_\lambda$ is $(1/\lambda)$-Lipschitz, and the graphs approach the graph of $A$ as $\lambda$ decreases.
:::

::: theorem thm:mxmn-yosida-limit (Limits as the parameter tends to zero) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone, and let $C$ be the closed convex hull of $\operatorname{dom} A$.

1. For $x \in \operatorname{dom} A$, $A_\lambda x \to A^0 x$ in norm as $\lambda \downarrow 0$.
2. For $x \notin \operatorname{dom} A$, $\lVert A_\lambda x \rVert \to \infty$ as $\lambda \downarrow 0$.
3. For every $x \in H$, $J_{\lambda A} x \to P_C x$ as $\lambda \downarrow 0$. In particular, the closure of $\operatorname{dom} A$ equals $C$, so it is convex.
:::

::: proof
(1) Let $x \in \operatorname{dom} A$ and $\lambda_n \downarrow 0$. Put $v_n = A_{\lambda_n} x$. By @prop:mxmn-yosida, $\lVert v_n \rVert \le \lVert A^0 x \rVert$, so $\lVert J_{\lambda_n A} x - x \rVert = \lambda_n \lVert v_n \rVert \to 0$. Take a subsequence with $v_{n_k} \rightharpoonup v$, by @thm:wtop-reflexive-ball (a Hilbert space is reflexive, @sec:refl-reflexive). The pairs $(J_{\lambda_{n_k} A} x, v_{n_k})$ lie in $\operatorname{gra} A$, the first coordinates tend to $x$ in norm, and @prop:mxmn-closed-graph gives $v \in A x$. The norm is weakly lower semicontinuous (@prop:lcvf-weak-lsc), so $\lVert v \rVert \le \liminf \lVert v_{n_k} \rVert \le \lVert A^0 x \rVert$. Uniqueness of the least-norm element gives $v = A^0 x$. Every subsequence of $(v_n)$ has a further subsequence that converges weakly to $A^0 x$, so $v_n \rightharpoonup A^0 x$. Now
$$ \lVert v_n - A^0 x \rVert^2 = \lVert v_n \rVert^2 - 2 \langle v_n, A^0 x \rangle + \lVert A^0 x \rVert^2 \le 2 \lVert A^0 x \rVert^2 - 2 \langle v_n, A^0 x \rangle \to 0 . $$

(2) If $\lVert A_{\lambda_n} x \rVert \le M$ along some $\lambda_n \downarrow 0$, the argument of (1) gives a weak cluster point $v$ with $v \in A x$. So $x \in \operatorname{dom} A$.

(3) Fix $x$, write $p = J_{\lambda A} x$, and let $(a, b) \in \operatorname{gra} A$. Monotonicity on $(p, (x - p)/\lambda)$ and $(a, b)$ gives $\langle p - a, x - p - \lambda b \rangle \ge 0$. Rewrite this as
$$ \lVert p \rVert^2 \le \langle p - a, x \rangle + \langle a, p \rangle - \lambda \langle p - a, b \rangle . $$ {#eq:mxmn-yosida-three}
The same inequality gives $\lVert p - a \rVert^2 \le \langle p - a, x - a - \lambda b \rangle$, so $\lVert p - a \rVert \le \lVert x - a \rVert + \lambda \lVert b \rVert$. Hence $p$ stays bounded for $\lambda \le 1$. Let $\lambda_n \downarrow 0$, put $p_n = J_{\lambda_n A} x$, and define for $a \in H$
$$ \varphi_n(a) = \lVert p_n \rVert^2 - \langle p_n, x \rangle - \langle a, p_n \rangle + \langle a, x \rangle . $$ {#eq:mxmn-yosida-phi}
The last term of @eq:mxmn-yosida-three tends to $0$, so $\limsup_n \varphi_n(a) \le 0$ for $a \in \operatorname{dom} A$. Each $\varphi_n$ is affine, so the set of $a$ with $\limsup_n \varphi_n(a) \le 0$ is convex. With $K = \sup_n \lVert p_n \rVert + \lVert x \rVert$, each $\varphi_n$ is $K$-Lipschitz, so this set is closed. Hence $\limsup_n \varphi_n(a) \le 0$ for all $a \in C$.

Pass to a subsequence with $p_n \rightharpoonup q$, by @thm:wtop-reflexive-ball. Each $p_n$ lies in $\operatorname{dom} A \subseteq C$, and $C$ is weakly closed by @thm:wtop-mazur, so $q \in C$. Expand the square:
$$ \lVert p_n - q \rVert^2 = \varphi_n(q) + \langle p_n - q, x - q \rangle . $$
The last term tends to $0$, and $\limsup_n \varphi_n(q) \le 0$. So $p_n \to q$ in norm. Then $\varphi_n(a) \to \lVert q \rVert^2 - \langle q, x \rangle - \langle a, q \rangle + \langle a, x \rangle = \langle x - q, a - q \rangle$, so $\langle x - q, a - q \rangle \le 0$ for all $a \in C$. By @thm:lsp-projection, $q = P_C x$. Every sequence $\lambda_n \downarrow 0$ has a subsequence along which $J_{\lambda_n A} x \to P_C x$, so $J_{\lambda A} x \to P_C x$. For $x \in C$ this makes $x$ a norm limit of points of $\operatorname{dom} A$. So $C$ is contained in the closure of $\operatorname{dom} A$, which is contained in $C$.
:::

Without maximality, the closure of the domain can fail to be convex. On $\mathbb{R}$ the operator with $\operatorname{gra} A = \{ (0, 0), (1, 0) \}$ is monotone and not maximal, and $\operatorname{dom} A = \{ 0, 1 \}$. Every maximal extension has a domain whose closure is an interval that contains $[0, 1]$.

::: check chk:mxmn-resolvents
1. For $A = N_C$ with $C$ nonempty, closed and convex, what is $J_{\lambda A}$? What is $A_\lambda x$?
2. Let $A x = \{ 2 x \}$ on $\mathbb{R}$. Compute $J_{\lambda A}$ and $A_\lambda$, and check part (2) of @prop:mxmn-yosida.
3. In @ex:mxmn-derivative, compute $J_{\lambda A} f$ for $f \equiv 1$.
:::
