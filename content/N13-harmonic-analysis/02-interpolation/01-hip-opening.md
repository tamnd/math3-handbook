---
title: Two bounds give all between
---

Let $(X, \mu)$ and $(Y, \nu)$ be measure spaces. An operator $T$ takes measurable functions on $X$ to measurable functions on $Y$. As in N6, two functions that are equal almost everywhere count as one.

::: definition def:hip-type (Type of an operator) {lean="none: Mathlib has no name for operators of type p, q on a class of functions"}
Let $D$ be a linear space of measurable functions on $X$, let $T$ map $D$ to the measurable functions on $Y$, and let $1 \le p, q \le \infty$.

1. $T$ is of type $(p, q)$ if there is a constant $M$ with $\lVert Tf \rVert_q \le M \lVert f \rVert_p$ for all $f \in D \cap L^p(\mu)$. The least such $M$ is the norm of $T$ from $L^p$ to $L^q$.
2. $T$ is of weak type $(p, q)$ with the constant $M$ if $\lVert Tf \rVert_{q,\infty} \le M \lVert f \rVert_p$ for all $f \in D \cap L^p(\mu)$. For $q = \infty$ this means type $(p, \infty)$, so we put $\lVert \cdot \rVert_{\infty,\infty} = \lVert \cdot \rVert_\infty$.
3. The type diagram of $T$ is the set of the points $(\frac1p, \frac1q)$ in the square $[0, 1]^2$ for which $T$ is of type $(p, q)$.
:::

Markov's inequality gives $\alpha \, \nu\{ |g| > \alpha \}^{1/q} \le \lVert g \rVert_q$, so an operator of type $(p, q)$ is of weak type $(p, q)$ with the same constant. A bound of weak type is a [[weak-type-inequality|weak type inequality]] as in N6. The coordinates are $\frac1p$ and $\frac1q$ and not $p$ and $q$, because the theorems of this chapter are about straight segments in the plane of these numbers. For $0 < \theta < 1$ the point that divides the segment from $(\frac{1}{p_0}, \frac{1}{q_0})$ to $(\frac{1}{p_1}, \frac{1}{q_1})$ in the ratio $\theta : (1 - \theta)$ is $(\frac{1}{p}, \frac{1}{q})$ with
$$ \frac1p = \frac{1 - \theta}{p_0} + \frac{\theta}{p_1} , \qquad \frac1q = \frac{1 - \theta}{q_0} + \frac{\theta}{q_1} . $$ {#eq:hip-theta}

The norms of one function already behave well on such a segment. If $f$ lies in $L^{p_0}(\mu)$ and in $L^{p_1}(\mu)$, then with $p$ as in @eq:hip-theta
$$ \lVert f \rVert_p \le \lVert f \rVert_{p_0}^{1 - \theta} \lVert f \rVert_{p_1}^{\theta} , $$ {#eq:hip-log-convex}
so $\log \lVert f \rVert_p$ is a convex function of $\frac1p$. This follows from Hölder's inequality, and @exr:hip-log-convex asks for two proofs. If $f$ is only in weak $L^{p_0}$ and weak $L^{p_1}$ with $p_0 < p < p_1 < \infty$, it still lies in $L^p$. The layer-cake formula shows it, because $d_f(\alpha)$ is at most a multiple of $\alpha^{-p_0}$, which is good for small $\alpha$, and of $\alpha^{-p_1}$, which is good for large $\alpha$.

## Two examples

::: example ex:hip-convolution-diagram (Convolution)
Let $g \in L^1(\mathbb{R}^n)$ and $Tf = f * g$. By @prop:lsp-young-convolution, $T$ is of type $(p, p)$ with norm at most $\lVert g \rVert_1$ for $1 \le p \le \infty$. So the type diagram contains the diagonal from $(0, 0)$ to $(1, 1)$. The two ends of the diagonal need one line each. If $f \in L^\infty$, then $|f * g| \le \lVert f \rVert_\infty \lVert g \rVert_1$, and if $f \in L^1$, then Tonelli's theorem gives $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. The points between them needed Hölder's inequality in N6. If $g$ is bounded too, then $\lVert f * g \rVert_\infty \le \lVert g \rVert_\infty \lVert f \rVert_1$ adds the corner $(1, 0)$, and @cor:hip-young adds the triangle between the three points.
:::

The second example is the Fourier transform. It is defined on $L^1(\mathbb{R}^n) + L^2(\mathbb{R}^n)$, the space of the sums $g + h$ with $g \in L^1$ and $h \in L^2$ (N8, Section 6.7). Its type diagram contains $(1, 0)$ and $(\frac12, \frac12)$ with the constant $1$. The segment between them lies on the line $\frac1p + \frac1q = 1$. By the scaling argument of N8 no point off this line belongs to the diagram, and by the chirps of @eq:plch-chirp no point of it with $p > 2$ does.

Let $f \in L^{4/3}(\mathbb{R}^n)$. We can cut $f$ at a height $A > 0$ into the part $g = f 1_{\{|f| > A\}}$ and the part $h = f - g$. On $\{ |f| > A \}$ we have $|f| \le A^{-1/3} |f|^{4/3}$, and on the rest $|f|^2 \le A^{2/3} |f|^{4/3}$. So
$$ \lVert \hat g \rVert_\infty \le \lVert g \rVert_1 \le A^{-1/3} \lVert f \rVert_{4/3}^{4/3} , \qquad \lVert \hat h \rVert_2^2 = \lVert h \rVert_2^2 \le A^{2/3} \lVert f \rVert_{4/3}^{4/3} . $$
Each $A$ writes $\hat f$ as a bounded function plus a function in $L^2$. No single $A$ shows that $\hat f$ lies in $L^4$. There are two ways to go on.

- Let $A$ depend on the height at which we look at $\hat f$. This is the method of Marcinkiewicz (@sec:hip-marcinkiewicz). It uses only the sizes of functions, so it works for operators that are not linear and for weak bounds. Its constant is larger than needed.
- Change the function itself: join $f$ to a function in $L^1$ and to a function in $L^2$ by a path $f_z$ that is analytic in $z$, and use the maximum principle. This is the method of Thorin (@sec:hip-riesz-thorin). It needs a linear operator and complex scalars, and it gives the constant $1$ here.

::: check chk:hip-opening
1. An operator is of type $(2, 6)$ and of type $(4, 4)$. Which point of the type diagram is the midpoint of the segment, and which $p$ and $q$ belong to it?
2. Which segment of the type diagram belongs to an operator with bounds $L^p \to L^p$ for $1 < p \le 2$?
3. The function $f$ has $\lVert f \rVert_1 = 4$ and $\lVert f \rVert_2 = 1$. What does @eq:hip-log-convex say about $\lVert f \rVert_{4/3}$?
:::
