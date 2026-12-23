---
title: Three forms of one bound
---

## The extension operator

A bound for an operator is equivalent to a bound for its adjoint. The adjoint of the restriction builds a function on $\mathbb{R}^n$ from a function on the surface.

::: definition def:hrs-extension (Restriction and extension operators) {lean="none: Mathlib has the Fourier integral of a function against a measure, but no extension operator of a surface"}
Let $\mu$ be a finite Borel measure on $\mathbb{R}^n$. For $f \in L^1(\mathbb{R}^n)$ let $Rf$ be the restriction of $\hat f$ to the support of $\mu$. For $g \in L^1(\mu)$ let
$$ Eg(x) = \int e^{2\pi i x \cdot \xi} \, g(\xi) \, d\mu(\xi) \qquad (x \in \mathbb{R}^n) . $$ {#eq:hrs-extension}
If $\mu = \psi\sigma$ with the surface measure $\sigma$ of a smooth hypersurface $S$, then $E$ is the **extension operator of a surface**.
:::

The function $Eg$ is bounded and continuous. For the unit sphere it is a sum of plane waves $e^{2\pi i x \cdot \xi}$ with $|\xi| = 1$. Each of them satisfies $\Delta u = -4\pi^2 u$, and so does $Eg$.

Let $f \in L^1(\mathbb{R}^n)$ and $g \in L^1(\mu)$. Fubini's theorem gives
$$ \int_{\mathbb{R}^n} f \, \overline{Eg} \, dx = \int \hat f \, \overline{g} \, d\mu , \qquad E(Rf) = f * \check\mu , \qquad \check\mu(x) = \int e^{2\pi i x \cdot \xi} \, d\mu(\xi) . $$ {#eq:hrs-duality}
The first formula says that $E$ is the adjoint of $R$. For the second one we write $E(Rf)(x) = \int \int e^{2\pi i (x - y) \cdot \xi} f(y) \, dy \, d\mu(\xi)$ and change the order.

Let $1 \le p, q \le \infty$ and $A \ge 0$. The two bounds
$$ \lVert \hat f \rVert_{L^q(\mu)} \le A \, \lVert f \rVert_p \quad (f \in \mathcal{S}(\mathbb{R}^n)) , \qquad \lVert Eg \rVert_{p'} \le A \, \lVert g \rVert_{L^{q'}(\mu)} \quad (g \in L^{q'}(\mu)) $$ {#eq:hrs-dual-bounds}
are equivalent. Suppose first that the bound for $E$ holds, at least for bounded Borel functions $g$. Then $\big| \int \hat f \, \overline g \, d\mu \big| = \big| \int f \, \overline{Eg} \, dx \big| \le A \lVert f \rVert_p \lVert g \rVert_{L^{q'}(\mu)}$ for all simple functions $g$. The converse of Hölder's inequality (@lem:hip-converse) gives the bound for $\hat f$.

Now suppose that the bound for $\hat f$ holds. Then the same inequality is true for $f \in \mathcal{S}(\mathbb{R}^n)$ and $g \in L^{q'}(\mu)$. Let $f$ be a simple function that is $0$ outside a set of finite measure. We cut $f$ off outside a large ball and take the convolution with a mollifier. This gives $f_k \in \mathcal{S}(\mathbb{R}^n)$ with $f_k \to f$ in $L^1$ and $\lVert f_k \rVert_p \le \lVert f \rVert_p$. The function $Eg$ is bounded, so the inequality holds for $f$ too, and @lem:hip-converse gives the bound for $Eg$.

## The method

For $q = 2$ there is a third form, and it contains only the kernel $\check\mu$.

::: lemma lem:hrs-tt-star (The $TT^*$ lemma) {lean="none: Mathlib has the identity of the norms of T and TT* for bounded operators, but not this form with p and p'"}
Let $\mu$ be a finite Borel measure on $\mathbb{R}^n$, $1 \le p < \infty$ and $A \ge 0$. The following are equivalent.

1. $\lVert \hat f \rVert_{L^2(\mu)} \le A \lVert f \rVert_p$ for all $f \in \mathcal{S}(\mathbb{R}^n)$.
2. $\lVert Eg \rVert_{p'} \le A \lVert g \rVert_{L^2(\mu)}$ for all $g \in L^2(\mu)$.
3. $\lVert f * \check\mu \rVert_{p'} \le A^2 \lVert f \rVert_p$ for all $f \in \mathcal{S}(\mathbb{R}^n)$.
:::

The proof is @exr:hrs-tt-star. The step from 3 to 1 is one line:
$$ \lVert \hat f \rVert_{L^2(\mu)}^2 = \int \hat f \, \overline{Rf} \, d\mu = \int f \, \overline{E(Rf)} \, dx \le \lVert f \rVert_p \, \lVert f * \check\mu \rVert_{p'} . $$ {#eq:hrs-tt-star}

This is the **$TT^*$ method**: to bound $T$ from a Hilbert space to $L^{p'}$, bound $TT^*$ from $L^p$ to $L^{p'}$. Here $T = E$ and $T^* = R$, and the star is the adjoint. The Hilbert space $L^2(\mu)$ is gone, and with it the function $g$ that can oscillate in any way. We only have a convolution with one known function. Two facts about it are at hand:

- $|\check\mu(x)|$ is small for large $|x|$ if the surface has curvature (@thm:hos-surface-decay);
- the transform of $\check\mu$ is the measure $\mu$, so the pieces of $\check\mu$ have transforms that are large only near $S$.

::: example ex:hrs-young (What the size of the kernel gives)
Let $\sigma$ be the surface measure of $S^{n-1}$. By @thm:hos-surface-decay $|\check\sigma(x)| \le C (1 + |x|)^{-(n-1)/2}$. So $\check\sigma \in L^r$ for $r > \frac{2n}{n-1}$. Young's inequality (@cor:hip-young) bounds the convolution with $\check\sigma$ from $L^p$ to $L^{p'}$ if $\frac{1}{p'} + 1 = \frac1p + \frac1r$, that is, $r = \frac{p'}{2}$. This gives @eq:hrs-restriction with $q = 2$ for $p' > \frac{4n}{n-1}$, so for $p < \frac{4n}{3n+1}$. For $n = 3$ this is $p < \frac65$.
:::

The example uses only the first fact. Section 11.4 uses both and gets $p \le \frac43$ for $n = 3$.

::: check chk:hrs-tt-star
1. Write $Eg$ for the measure $\mu$ with the masses $1$ at $\xi_1, \dots, \xi_m$. What is the relation to the three bumps in @fig:hrs-opening?
2. Why is $p = 1$ always allowed in @lem:hrs-tt-star, and what is the best $A$?
3. Where does @eq:hrs-tt-star use that the exponent on $\mu$ is $2$?
:::
