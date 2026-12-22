---
title: Values in a Hilbert space
---

Chapter 5 cuts a function into infinitely many pieces and needs one bound for all of them together. For this we let the functions take values in a Hilbert space. All norms here are taken of the values first: for a finite-dimensional complex Hilbert space $\mathcal{H}$, $L^p(\mathbb{R}^n; \mathcal{H})$ is the space of the measurable $f : \mathbb{R}^n \to \mathcal{H}$ for which $|f(x)|$ is in $L^p$, with this norm. For a linear map $B$ between two such spaces $|B|$ is the operator norm. The values $K(x, y)$ of a kernel are now linear maps from $\mathcal{H}_1$ to $\mathcal{H}_2$, and @eq:hcz-off-diagonal and all conditions keep their form.

::: theorem thm:hcz-vector (Values in a Hilbert space) {lean="none: new; Mathlib has no singular integrals"}
Let $\mathcal{H}_1$ and $\mathcal{H}_2$ be complex Hilbert spaces of finite dimension. The constants $C_n$ below depend only on $n$, and not on the two dimensions.

1. Let $T$ be linear from $L^2(\mathbb{R}^n; \mathcal{H}_1)$ to $L^2(\mathbb{R}^n; \mathcal{H}_2)$ with $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$, and with a kernel $K$ off the diagonal such that $K(x, y)$ and $K(y, x)$ satisfy Hörmander's condition with the constant $A$. Then for $1 < p < \infty$ and $\alpha > 0$
$$ \lVert Tf \rVert_p \le C_n A \max(p, p') \lVert f \rVert_p \quad (f \in L^2 \cap L^p) , \qquad |\{|Tf| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1 \quad (f \in L^1 \cap L^2) . $$ {#eq:hcz-vector}
2. Let $K$ map $\mathbb{R}^n \setminus \{0\}$ to the linear maps from $\mathcal{H}_1$ to $\mathcal{H}_2$, and let it satisfy @eq:hcz-size, @eq:hcz-smooth and @eq:hcz-cancel. Then all truncations $T_{\varepsilon,R}$ satisfy @eq:hcz-vector.
:::

If we apply @thm:hcz-weak to each entry of the matrix $K$, the constants grow with the dimensions. So we go through the proof again and check that it uses only the norm of the values.

::: proof
*The weak bound.* We may take $A = 1$. In @thm:hcz-decomposition let $Q_k$ be the stopping cubes of $|f|$, and let $m_k$ be the mean of $f$ over $Q_k$. Since $|m_k|$ is at most the mean of $|f|$, all four parts hold with the same proof. In part 1 of @thm:hcz-weak we used the bound on $L^2$, the inequality $|K(x, y) v - K(x, z) v| \le |K(x, y) - K(x, z)| \, |v|$ and the triangle inequality. So @eq:hcz-weak holds with the same $C_n$. The proof of @lem:hcz-extension also holds, and $T$ is defined on $L^1 + L^2$.

*Interpolation.* Fix $f$ in $L^2 \cap L^p$, $1 < p \le \frac32$, and let $e(x) = f(x) / |f(x)|$, or $0$ where $f(x) = 0$. For scalar functions $\varphi \in L^1 + L^2$ let $S\varphi = |T(\varphi e)|$. Then $S$ is sublinear. Since $|\varphi e| \le |\varphi|$, it is of weak type $(1, 1)$ with the constant $C_n$ and of type $(2, 2)$ with the constant $1$. So @thm:hip-marcinkiewicz gives $\lVert S\varphi \rVert_p \le 6 C_n p' \lVert \varphi \rVert_p$ as in @eq:hcz-constant. For $\varphi = |f|$ we have $S\varphi = |Tf|$.

*Duality.* The adjoint $T^{\mathsf a}$ of $T$ on $L^2$ has the kernel $K(y, x)^{\mathsf a}$ off the diagonal, by the argument in part 3 of @thm:hcz-weak. The norm of a linear map is the norm of its adjoint, so the steps above hold for $T^{\mathsf a}$. Let $p \ge 3$, and let $\varphi \ge 0$ be a simple function that is $0$ outside a set of finite measure. With $e = Tf / |Tf|$, or $0$ where $Tf = 0$,
$$ \int |Tf| \, \varphi \, dx = \int \langle Tf, \varphi e \rangle \, dx = \int \langle f, T^{\mathsf a}(\varphi e) \rangle \, dx \le 6 C_n \, p \, \lVert f \rVert_p \lVert \varphi \rVert_{p'} . $$
For a complex simple $h$ use $\varphi = |h|$. So @lem:hip-converse gives the bound for $|Tf|$. For $\frac32 < p < 3$ we interpolate between $\frac43$ and $4$, again with $S$.

*Part 2.* The proof of @lem:hcz-truncated and the bound @eq:hcz-l2 use only the triangle inequality, so they hold for the operator norm. In orthonormal bases Plancherel's theorem holds for each component, and the sum over the components gives $\lVert T_{\varepsilon,R} f \rVert_2 \le C_n A \lVert f \rVert_2$. The truncated kernel and its reflection satisfy Hörmander's condition with the constant $C_n A$. Now use part 1.
:::

::: example ex:hcz-many-functions (Many functions at once)
Let $T$ be an operator as in @thm:hcz-weak, with both conditions of Hörmander. Let $\mathcal{H}_1 = \mathcal{H}_2 = \mathbb{C}^N$, and let $T$ act on each component of $(f_1, \dots, f_N)$. The kernel is $K(x, y)$ times the unit matrix, with the norm $|K(x, y)|$, and the norm on $L^2$ is the same as for one component. So
$$ \Big\lVert \Big( \sum_{j=1}^N |T f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_n A \max(p, p') \, \Big\lVert \Big( \sum_{j=1}^N |f_j|^2 \Big)^{1/2} \Big\rVert_p $$ {#eq:hcz-sequence}
for all $N$, with one constant. By monotone convergence the same holds for infinite sequences.
:::

## The end points

At $p = 1$ and $p = \infty$ the bounds on $L^p$ fail. The Hilbert transform of $1_{[0,1]}$ is $\frac1\pi \log \big| \frac{x}{x - 1} \big|$ (@exr:plch-hilbert-interval). It is not integrable at $\infty$, and not bounded near $0$ and $1$. The bounds also fail for our first question.

::: example ex:hcz-endpoints (No bound for $p = 1$ and $p = \infty$)
In the plane let $\chi$ be a smooth function with compact support and $\chi = 1$ on the unit disk. For $0 < \varepsilon < 1$ let
$$ u_\varepsilon(x) = \chi(x) \log (\varepsilon^2 + |x|^2) , \qquad v_\varepsilon(x) = x_1 x_2 \, u_\varepsilon(x) . $$
Outside the unit disk $u_\varepsilon$ and its derivatives have bounds that do not depend on $\varepsilon$. On the disk $\Delta u_\varepsilon = \frac{4 \varepsilon^2}{(|x|^2 + \varepsilon^2)^2}$, with integral at most $4\pi$, and $\partial_1 \partial_2 u_\varepsilon = -\frac{4 x_1 x_2}{(|x|^2 + \varepsilon^2)^2}$. The integral of its absolute value is $8 \int_0^1 \frac{r^3}{(r^2 + \varepsilon^2)^2} dr \ge 8 \log \frac1\varepsilon - C$. So @eq:hcz-question fails for $p = 1$. Also
$$ \Delta v_\varepsilon = \frac{8 x_1 x_2}{|x|^2 + \varepsilon^2} + \frac{4 \varepsilon^2 x_1 x_2}{(|x|^2 + \varepsilon^2)^2} , \qquad \partial_1 \partial_2 v_\varepsilon(0) = 2 \log \varepsilon . $$ {#eq:hcz-endpoint}
On the disk $|\Delta v_\varepsilon| \le \frac92$, because $2 |x_1 x_2| \le |x|^2$. So @eq:hcz-question fails for $p = \infty$ too.
:::

@fig:hcz-type collects what holds. At $p = 1$ the weak bound remains. For a strong bound we must make the space at the end smaller or larger. Chapter 7 shows that $T$ maps $L^\infty$ to the space $\mathrm{BMO}$ of functions of bounded mean oscillation. Chapter 8 shows that it maps the Hardy space $H^1$, a subspace of $L^1$, to $L^1$.

::: figure fig:hcz-type {fig=n13-hcz-type width=0.72}
The type diagram of a Calderón-Zygmund operator on the diagonal $q = p$. At $\frac1p = \frac12$ (black point) the bound is a hypothesis, and for $0 < \frac1p < 1$ (thick line) it is a theorem. At the open points it fails for the Hilbert transform, and the labels show what holds there.
:::

For a convolution, @eq:hcz-cancel gives the bound on $L^2$. For other kernels there is a criterion.

::: remark rem:hcz-t1 (The T1 theorem)
Let $T$ be a continuous linear map from $\mathcal{S}(\mathbb{R}^n)$ to $\mathcal{S}'(\mathbb{R}^n)$. Let $K$ be a Calderón-Zygmund kernel with $\langle T\varphi, \psi \rangle = \iint K(x, y) \varphi(y) \psi(x) \, dy \, dx$ for all $\varphi$, $\psi \in C_c^\infty(\mathbb{R}^n)$ with disjoint supports. The **T1 theorem** says that $T$ extends to a bounded operator on $L^2(\mathbb{R}^n)$ if and only if three things hold [@davidjourne1984]. The functions $T1$ and $T'1$, which one must define with care, are in $\mathrm{BMO}$. Also $|\langle T\varphi, \psi \rangle| \le C r^n$ for all $\varphi$ and $\psi$ that are smooth bumps of height $1$ on the same ball of radius $r$, with one $C$ for all balls. So it is enough to test $T$ on the function $1$ and on bumps. We do not use this theorem.
:::

::: check chk:hcz-vector
1. Let $\mathcal{H}_1 = \mathbb{C}$ and $\mathcal{H}_2 = \mathbb{C}^n$, and let $T f = (R_1 f, \dots, R_n f)$. What is the norm of $T$ on $L^2$? Which bound does @thm:hcz-vector give?
2. Which constant would the triangle inequality give in @eq:hcz-sequence for $N$ functions?
3. Check $\partial_1 \partial_2 v_\varepsilon(0) = 2 \log \varepsilon$.
:::
