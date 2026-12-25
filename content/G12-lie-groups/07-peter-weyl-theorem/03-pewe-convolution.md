---
title: Convolution operators
---

The group $G$ acts on the functions on $G$ from two sides. For $a \in G$ let
$$ (L_ah)(g) = h(a^{-1}g) , \qquad (R_ah)(g) = h(ga) . $$ {#eq:pewe-translations}
Then $L_aL_b = L_{ab}$ and $R_aR_b = R_{ab}$, and each $L_a$ commutes with each $R_b$. In $L^2(G)$ these maps are unitary, because $\mu_G$ is invariant from both sides.

::: definition def:pewe-regular (Regular representation) {lean="none: this library has the action only on functions, not on the square integrable classes"}
The **regular representation on $L^2(G)$** is the action of $G$ by the maps $R_a$. The left regular representation is the action by the maps $L_a$.
:::

These actions are continuous: for each $h \in L^2(G)$ the map $a \mapsto R_ah$ from $G$ to $L^2(G)$ is continuous. For continuous $h$ this follows from the uniform continuity of $h$ on the compact space $G$, even in the maximum norm. For any $h$ and $\varepsilon > 0$ take a continuous $h_1$ with $\lVert h - h_1 \rVert < \varepsilon$ (@thm:rmk-cc-dense). Then $\lVert R_ah - R_bh \rVert \le 2\varepsilon + \lVert R_ah_1 - R_bh_1 \rVert$, and the last term is less than $\varepsilon$ if $b$ is near $a$.

## Convolution

::: definition def:pewe-convolution (Convolution)
For $f, h \in L^2(G)$ the **convolution on a compact group** is
$$ (f * h)(g) = \int_G f(x)\,h(x^{-1}g) \, dx = \int_G f(gy^{-1})\,h(y) \, dy . $$ {#eq:pewe-convolution}
:::

::: lean def:pewe-convolution
:::

The second form comes from $x = gy^{-1}$, and this substitution keeps $\mu_G$. If $f, h \ge 0$ are the densities of two independent random elements $g_2$ and $g_1$ of $G$, then $f * h$ is the density of $g_2g_1$.

::: proposition prop:pewe-convolution (Rules for the convolution) {lean="none: this library has the convolution, but not these rules"}
Let $f, h, k \in L^2(G)$.

1. The integral exists for each $g$, the function $f * h$ is continuous, and $\lVert f * h \rVert_\infty \le \lVert f \rVert\,\lVert h \rVert$.
2. $(f * h) * k = f * (h * k)$.
3. $L_a(f * h) = (L_af) * h$ and $R_a(f * h) = f * (R_ah)$ for $a \in G$.
4. With $f^*(g) = \overline{f(g^{-1})}$ we have $\langle f * h, k \rangle = \langle h, f^* * k \rangle$.
5. Let $V$ and $V'$ be irreducible. For $v, w \in V$ and $v', w' \in V'$ the convolution $\varphi_{v,w} * \varphi_{v',w'}$ is $0$ if $V \not\cong V'$. If $V = V'$, it is
$$ \varphi_{v,w} * \varphi_{v',w'} = \frac{\langle v', w \rangle}{d_V}\,\varphi_{v,w'} . $$ {#eq:pewe-coefficient-convolution}
:::

::: proof
1\. The function $x \mapsto h(x^{-1}g)$ has the same norm as $h$. So the Cauchy-Schwarz inequality gives the integral and the bound. If $f$ is continuous, then the second form in @eq:pewe-convolution and the uniform continuity of $f$ show that $f * h$ is continuous. For any $f$ choose continuous $f_n \to f$ in $L^2(G)$. Then $f_n * h \to f * h$ uniformly by the bound, so the limit is continuous.

2\. For continuous functions both sides at $g$ are the double integral of $f(x)\,h(x^{-1}y)\,k(y^{-1}g)$, by @thm:fub-fubini and the substitution $y \to xy$. By part 1 both sides depend continuously on $f, h, k \in L^2(G)$, and the continuous functions are dense.

3\. $(f * h)(a^{-1}g) = \int f(x)\,h(x^{-1}a^{-1}g) \, dx = \int f(a^{-1}y)\,h(y^{-1}g) \, dy$ with $y = ax$. The second rule is the definition with $ga$ in place of $g$.

4\. We may take continuous functions. With $g = xy$ the left side is the double integral of $\overline{h(y)}\;\overline{f(x)}\,k(xy)$. Replace $x$ by $x^{-1}$. The integral over $x$ is then $\int f^*(x)\,k(x^{-1}y) \, dx = (f^* * k)(y)$.

5\. Since $\langle v', x^{-1}gw' \rangle = \langle xv', gw' \rangle = \overline{\langle gw', xv' \rangle}$, the value at $g$ is $\int \overline{\langle gw', xv' \rangle}\,\langle v, xw \rangle \, dx$. Now apply @thm:pewe-orthogonality.
:::

Part 5 is the multiplication of matrices, up to the factor $1/d_V$. With $\chi_V = \sum_i \varphi_{e_i,e_i}$ it gives
$$ \chi_V * \varphi = \varphi * \chi_V = \frac{1}{d_V}\,\varphi \quad (\varphi \in \mathcal{M}(V)) , \qquad \chi_V * \varphi = \varphi * \chi_V = 0 \quad (\varphi \in \mathcal{M}(V'), \; V' \not\cong V) . $$ {#eq:pewe-character-convolution}
So $h \mapsto d_V \, h * \chi_V$ keeps $\mathcal{M}(V)$ and removes each $\mathcal{M}(V')$ with $V' \not\cong V$.

## A narrow function is nearly the identity

If $k \ge 0$ has the integral $1$, then $(k * h)(g)$ is a mean of values of $h$. If $k$ vanishes outside a small neighborhood of $e$, then only values near $g$ count (@fig:pewe-kernel).

::: figure fig:pewe-kernel {fig=g12-pewe-kernel width=1.0}
Convolution on the circle. Left: a function $k \ge 0$ of integral $1$ that vanishes outside an arc of $30^\circ$ on each side of $e$. Right: a step $h$ (dashed) and the continuous function $k * h$. The two differ only near the jumps of the step.
:::

::: lemma lem:pewe-narrow (Narrow functions) {lean="none: the proof is long and is left to a later pass"}
For $h \in C(G)$ and $\varepsilon > 0$ there is a continuous $k \ge 0$ with $\int_G k \, dg = 1$ and $k(g^{-1}) = k(g)$ such that $\lVert k * h - h \rVert_\infty \le \varepsilon$.
:::

::: proof
The map $x \mapsto L_xh$ is continuous for the maximum norm. So there is $r > 0$ such that $\lVert L_xh - h \rVert_\infty \le \varepsilon$ if $d(x, e) < r$ or $d(x^{-1}, e) < r$, where $d$ is the metric of $G$. Let $k_0(x) = \max(0, r - d(x, e))$, and let $k$ be $k_0(x) + k_0(x^{-1})$ divided by its integral. Then $k(x) = 0$ unless $\lVert L_xh - h \rVert_\infty \le \varepsilon$. So $|(k * h)(g) - h(g)| \le \int k(x)\,|h(x^{-1}g) - h(g)| \, dx \le \varepsilon$.
:::

## The operator of a continuous function

For $k \in C(G)$ let $T_k \colon L^2(G) \to L^2(G)$ be the operator $T_kh = k * h$. A [[compact-operator|compact operator]] maps each bounded sequence to a sequence with a convergent subsequence.

::: lemma lem:pewe-compact (Convolution operators are compact) {lean="none: Mathlib has compact operators, but not the compactness of convolution operators on a compact group"}
Let $k \in C(G)$. Then the values of $T_k$ are continuous functions, $T_kR_a = R_aT_k$ for all $a \in G$, and $T_k$ is a compact operator. If $k(g^{-1}) = \overline{k(g)}$, then $T_k$ is self-adjoint.
:::

::: proof
The first two claims and the last one are parts 1, 3 and 4 of @prop:pewe-convolution. For the compactness write $(T_kh)(g) = \int K(g, y)\,h(y) \, dy$ with $K(g, y) = k(gy^{-1})$. This kernel is continuous on the compact metric space $G \times G$. The finite sums $\sum_i u_i(g)\,v_i(y)$ with $u_i, v_i \in C(G)$ are an algebra. It contains the constants and the conjugate of each element. It separates points, because $C(G)$ separates the points of $G$. So by the theorem of Stone and Weierstrass (@thm:sw-complex) there are sums $K_n$ of this kind with $\lVert K_n - K \rVert_\infty \to 0$.

The operator with the kernel $K_n = \sum_i u_iv_i$ maps $h$ to $\sum_i \big( \int v_ih \, dy \big)u_i$. It has a finite-dimensional range, so it is compact. Its distance from $T_k$ in the operator norm is at most $\lVert K_n - K \rVert_\infty$. So $T_k$ is a limit of compact operators, and it is compact by @prop:fred-ideal.
:::

The spectral theorem for compact self-adjoint operators (@thm:cst-spectral) applies to $T_k$. So $L^2(G)$ is the orthogonal sum of the kernel of $T_k$ and of the eigenspaces for the eigenvalues $\lambda \ne 0$, which have finite dimension. Each eigenspace is invariant under all $R_a$, because $T_k$ commutes with them.

If $k$ is also a class function, we know the eigenvalues. For $\varphi = \varphi_{v,w} \in \mathcal{M}(V)$ we have $(k * \varphi)(g) = \int k(x)\,\langle xv, gw \rangle \, dx = \langle Bv, gw \rangle$, where $B = \int \overline{k(x)}\,x|_V \, dx$. This $B$ commutes with $G$. For an irreducible $V$ it is a scalar with the trace $\int \overline{k}\,\chi_V \, dg$. So
$$ k * \varphi = \lambda_V\,\varphi \quad (\varphi \in \mathcal{M}(V)) , \qquad \lambda_V = \frac{1}{d_V}\int_G k\,\overline{\chi_V} \, dg . $$ {#eq:pewe-eigenvalue}
The space $\mathcal{M}(V)$ of dimension $d_V^2$ belongs to the eigenvalue $\lambda_V$.

::: example ex:pewe-eigenvalues (Eigenvalues on $SO(3)$)
On $SO(3)$ take the class function $k = c\cos^{2m}\frac\theta2$, where $\theta$ is the angle of the turn and $c$ makes the integral $1$. On $SU(2)$ the function $(2\cos\frac\theta2)^{2m}$ is the character of the tensor product of $2m$ copies of $V_1 = \mathbb{C}^2$. The diagonal matrix with the entries $e^{\pm i\theta/2}$ has there the eigenvalue $e^{ij\theta}$ exactly $\binom{2m}{m-j}$ times. So for $l \le m$ the space $V_{2l}$ occurs $\binom{2m}{m-l} - \binom{2m}{m-l-1} = \frac{2l+1}{m+l+1}\binom{2m}{m-l}$ times. Divide by $2l + 1$, and then by the value for $l = 0$, which belongs to $\int k = 1$. So
$$ \lambda_{2l} = \frac{m!\,(m + 1)!}{(m - l)!\,(m + l + 1)!} \quad (l \le m) , \qquad \lambda_{2l} = 0 \quad (l > m) . $$ {#eq:pewe-lambda}
For $m = 4$ the eigenvalues are $1$, $\frac23$, $\frac27$, $\frac1{14}$ and $\frac1{126}$, with the multiplicities $1$, $9$, $25$, $49$ and $81$ (@fig:pewe-eigen). The range of $T_k$ has the dimension $165$. For a larger $m$ the function $k$ is narrower, and $\lambda_{2l} \to 1$ as $m \to \infty$ for fixed $l$.
:::

::: figure fig:pewe-eigen {fig=g12-pewe-eigen width=0.95}
The eigenvalues $\lambda_{2l}$ of the operator $T_k$ on $L^2(SO(3))$ for $k = c\cos^{2m}\frac\theta2$ with $m = 4$ (dots) and $m = 20$ (circles). The numbers are the dimensions $(2l + 1)^2$ of the spaces $\mathcal{M}(V_{2l})$.
:::

::: check chk:pewe-convolution
1. Let $1$ be the constant function. What is $1 * h$?
2. Let $G$ be finite with $N$ elements and $k = N$ at $e$ and $0$ at all other points. What is $T_k$? Why is this no contradiction to compactness?
3. Show that $\chi_V * h = h * \chi_V$ for all $h \in L^2(G)$.
:::
