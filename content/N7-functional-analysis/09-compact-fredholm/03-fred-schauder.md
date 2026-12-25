---
title: Schauder's theorem
---

Section 9.1 found that the condition for solving $f - 3 A f = g$ involves the homogeneous equation for the transposed kernel. In a Banach space the transpose of $T$ is its Banach space adjoint $T' \colon Y^* \to X^*$, with $(T' g)(x) = g(T x)$ (@def:sptr-banach-adjoint). This section proves that $T'$ is compact when $T$ is compact. Section 9.5 then applies the theory of compact operators to $T'$ as well as to $T$.

::: example ex:fred-adjoint-a (The adjoint of $A$ on $C[0, 1]$)
Take real scalars. By @thm:rmk-dual, the dual of $C[0, 1]$ consists of the signed Radon measures $\nu$ on $[0, 1]$, with $\nu(f) = \int f \, d\nu$. For the operator $A$ of Section 9.1,
$$ (A' \nu)(f) = \nu(A f) = \int_0^1 x \, d\nu(x) \cdot \int_0^1 y \, f(y) \, dy . $$
So $A' \nu$ is the measure with the density $c \, y$, where $c = \int_0^1 x \, d\nu(x)$. The adjoint $A'$ has rank $1$, and it maps measures, such as the Dirac measure $\delta_{1/2}$, to measures with a continuous density.
:::

::: theorem thm:fred-schauder (Schauder's theorem on the adjoint)
Let $X$ and $Y$ be Banach spaces, and let $T \in B(X, Y)$. Then $T$ is compact if and only if $T'$ is compact.
:::

::: lean thm:fred-schauder
:::

This is **Schauder's theorem on the adjoint**. The proof of the forward direction turns the functionals in the unit ball of $Y^*$ into continuous functions on a compact metric space, and uses the Arzelà-Ascoli theorem.

::: proof
Let $T$ be compact, and let $L$ be the closure of $T(B_X)$, where $B_X$ is the closed unit ball of $X$. Then $L$ is a compact metric space, and $\lVert y \rVert \le \lVert T \rVert$ for $y \in L$. Let $(g_n)$ be a sequence in the closed unit ball of $Y^*$, and let $u_n$ be the restriction of $g_n$ to $L$. Then $|u_n(y)| \le \lVert T \rVert$ and $|u_n(y) - u_n(y')| \le \lVert y - y' \rVert$ for $y, y' \in L$. So $\{ u_n \}$ is bounded and equicontinuous in $C(L)$. By @thm:asc-arzela-ascoli, applied to the real and the imaginary parts for complex scalars, a subsequence $(u_{n_k})$ converges uniformly on $L$, so it is a Cauchy sequence for the sup norm on $L$. Now
$$ \lVert T' g_{n_k} - T' g_{n_j} \rVert = \sup_{\lVert x \rVert \le 1} | g_{n_k}(T x) - g_{n_j}(T x) | \le \sup_{y \in L} | u_{n_k}(y) - u_{n_j}(y) | . $$
So $(T' g_{n_k})$ is a Cauchy sequence in the Banach space $X^*$, and it converges. Thus $T'$ is compact.

Conversely, let $T'$ be compact. By the first part, $T'' \colon X^{**} \to Y^{**}$ is compact. Let $J_X$ and $J_Y$ be the canonical embeddings (@def:hahn-bidual). For $x \in X$ and $g \in Y^*$,
$$ (T'' J_X x)(g) = (J_X x)(T' g) = (T' g)(x) = g(T x) = (J_Y T x)(g) . $$
So $J_Y(T(B_X)) = T''(J_X(B_X))$ lies in the image of the unit ball of $X^{**}$ under $T''$, and it is totally bounded. Since $J_Y$ is an isometry (@prop:hahn-bidual-isometry), $T(B_X)$ is totally bounded in $Y$. As $Y$ is complete, its closure is compact (@cor:cpt-closed-totally-bounded).
:::

On a Hilbert space $H$, the Hilbert space adjoint $T^*$ of Chapter 8 (@def:sptr-hilbert-adjoint) is $T'$ read through the Riesz-Fréchet theorem: $T^* = R^{-1} T' R$, where $R y = \langle y, \cdot \rangle$ is the isometry of $H$ onto $H^*$ (@thm:hilb-riesz-frechet). $R$ is conjugate linear, but it maps bounded sequences to bounded sequences and convergent ones to convergent ones. So $T$ is compact exactly when $T^*$ is compact. For example $V^*$, with $(V^* f)(x) = \int_x^1 f(y) \, dy$, is compact on $L^2[0, 1]$.

::: check chk:fred-schauder
1. Let $D$ be the diagonal operator on $c_0$ with the entries $1/n$. Find $D'$ on $\ell^1 = c_0^*$. Is it compact?
2. Find $A' \delta_{1/2}$ for the operator $A$ of @ex:fred-adjoint-a.
3. The right shift $S$ on $\ell^2$ is not compact. What does @thm:fred-schauder say about $S^*$?
:::
