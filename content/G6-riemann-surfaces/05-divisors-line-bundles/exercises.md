---
title: Exercises
---

::: exercise exr:divl-rational {level=1}
Let $f = (z^2 - 1)/z$ on $\mathbb{P}^1$.

1. Find $\operatorname{div} f$ and check that its degree is $0$.
2. Find $\operatorname{div}(df)$ and check that its degree is $-2$.
:::

::: exercise exr:divl-equivalence {level=1}
1. Show that $\sim$ is an equivalence relation on $\operatorname{Div}(X)$, and that $D \sim D'$ and $E \sim E'$ imply $D + E \sim D' + E'$.
2. Show that $D \geq 0$ and $\deg D = 0$ imply $D = 0$.
:::

::: exercise exr:divl-sphere-space {level=1}
On $\mathbb{P}^1$ find a basis of $L(D)$ and check $l(D) = \deg D + 1$ for:

1. $D = 2 \infty$;
2. $D = [0] + [1]$;
3. $D = 3 \infty - 2 [1]$.
:::

::: exercise exr:divl-base-points {level=1}
Let $X$ be the surface $y^2 = x^5 - 1$. Use @eq:divl-genus-two-dimensions to decide for each $n$ with $0 \leq n \leq 6$ whether $\infty$ is a base point of $|n \infty|$. Show that no other point is a base point of $|n \infty|$.
:::

::: exercise exr:divl-sphere-bundle {level=1}
Use the cover $U_0 = \mathbb{C}$, $U_1 = \mathbb{P}^1 \setminus \{ 0 \}$ of $\mathbb{P}^1$ and $w = 1/z$.

1. Show that $f_0 = z (z - 1)$ and $f_1 = 1 - w$ are local equations of $[0] + [1]$, and that they give the transition function of $O(2)$.
2. Find the divisors of the sections of $O(2)$ with $s_0 = z^2 + 1$, $s_0 = z$ and $s_0 = 1$.
:::

::: exercise exr:divl-torsion {level=2}
Let $X$ be the surface $y^2 = x^5 - 1$ and $P_+ = (0, i)$.

1. Show that $\operatorname{div}(y - i) = 5 P_+ - 5 \infty$.
2. Show that the class of $P_+ - \infty$ in $\operatorname{Cl}^0(X)$ has order $5$.
3. Find the divisors of $x - 1$ and of $dy$.
:::

::: exercise exr:divl-degree-zero {level=2}
Let $D$ be a divisor of degree $0$ on a compact Riemann surface $X$.

1. Show that $l(D) = 1$ if $D$ is principal, and $l(D) = 0$ otherwise.
2. Let $K$ be a canonical divisor on a surface $X$ of genus $1$. Deduce that $K$ is principal if and only if $X$ has a nonzero holomorphic differential, and that this differential then has no zeros.
:::

::: exercise exr:divl-tensor {level=2}
Let $D$ and $E$ be divisors on a compact Riemann surface.

1. Prove that $O(D) \otimes O(E) \cong O(D + E)$, with local equations on a common cover.
2. Which bilinear map $L(D) \times L(E) \to L(D + E)$ does the product of sections give? Show by an example on $\mathbb{P}^1$ that the products need not span $L(D + E)$ when $\deg D < 0$.
:::

::: exercise exr:divl-torus-functions {level=2}
Let $X = \mathbb{C}/\Lambda$.

1. Find $l(n [0])$ for $0 \leq n \leq 4$ from the possible orders of poles at $[0]$, without @prop:divl-torus-spaces.
2. Express $\wp^2$ in the basis $1, \wp, \wp', \wp''$ of $L(4 [0])$.
3. Let $a \neq b$ be points different from $0$ with $a + b \neq 0$. Write a function in $L(3 [0])$ with simple zeros or a double zero at $a$, $b$ and $-(a + b)$ as a determinant in $\wp$ and $\wp'$.
:::

::: exercise exr:divl-degree-two {level=2}
Let $X = \mathbb{C}/\Lambda$, and let $D$ be a divisor of degree $2$ on $X$.

1. Show that $|D|$ consists of the divisors $[p] + [q]$ with $p + q = S(D)$.
2. Show that $|D|$ is base point free, and that $\varphi_D \colon X \to \mathbb{P}^1$ has degree $2$.
3. Find the ramification points of $\varphi_D$.
:::

::: exercise exr:divl-dimension-equality {level=3}
Let $X$ be a compact Riemann surface, and let $D$ be a divisor of degree $d \geq 1$ with $l(D) = d + 1$. Prove that $X$ is biholomorphic to $\mathbb{P}^1$. Lower the degree to $1$ first.
:::

::: exercise exr:divl-trivial-bundle {level=3}
Let $L$ be a holomorphic line bundle on a compact Riemann surface $X$. Do not use @thm:divl-meromorphic-section.

1. Show that $L$ is trivial if and only if it has a holomorphic section without zeros.
2. Show that $L$ is trivial if and only if both $L$ and its dual $L^{-1}$ have nonzero holomorphic sections.
3. Show that each isomorphism from $L$ to itself is the multiplication by a constant.
:::

::: exercise exr:divl-canonical-metric {level=3}
On $\mathbb{P}^1$ define a metric on the canonical bundle by $|dz|^2 = (1 + |z|^2)^2$.

1. Show that this extends to a metric over $\infty$.
2. Compute the integral @eq:divl-degree-curvature for it directly, and compare it with $2g - 2$.
3. Compute $\frac{i}{2 \pi} \int_{|z| < R} \Theta$ for the metric $h_0$ on $O(1)$ with Stokes's theorem on the disc, without the integral @eq:divl-fs-disc.
:::

::: exercise exr:divl-quartic {level=3}
Let $X = \mathbb{C}/\Lambda$.

1. Show that $1, \wp, \wp', \wp^2$ is a basis of $L(4 [0])$.
2. Show that $\varphi = (1 : \wp : \wp' : \wp^2)$ is an embedding of $X$ into $\mathbb{P}^3$, and find $\varphi(0)$.
3. Show that the image is the intersection of the two quadrics $X_0 X_3 = X_1^2$ and $X_2^2 = 4 X_1 X_3 - g_2 X_0 X_1 - g_3 X_0^2$.
:::

::: exercise exr:divl-dedekind-weber {level=4 source=dedekindweber1882}
Dedekind and Weber recovered the points of a surface from its field of functions. Let $X$ be the surface $y^2 = h(x)$, where $h$ has degree $2g + 1$, $g \geq 1$, and distinct roots, and let $M$ be the field of the meromorphic functions on $X$. A discrete valuation of $M$ is a map $v$ from $M \setminus \{ 0 \}$ onto $\mathbb{Z}$ with $v(fg) = v(f) + v(g)$, $v(f + g) \geq \min(v(f), v(g))$ if $f + g \neq 0$, and $v(c) = 0$ for the constants $c \neq 0$. Each $\operatorname{ord}_p$ is one.

1. Let $v$ be a discrete valuation with $v(x) \geq 0$. Show that $v(y) \geq 0$, and that $I = \{ f \in \mathbb{C}[x, y] : f = 0 \text{ or } v(f) > 0 \}$ is the set of the functions in $\mathbb{C}[x, y]$ that vanish at one point $P \in X$, $P \neq \infty$.
2. Show that every $f \in M$ with $\operatorname{ord}_P f = 0$ is a quotient $q_1/q_2$ with $q_1, q_2 \in \mathbb{C}[x, y]$ and $q_1(P) \neq 0$, $q_2(P) \neq 0$. Deduce $v = \operatorname{ord}_P$.
3. Show that $v(x) < 0$ gives $v = \operatorname{ord}_\infty$. So the points of $X$ correspond to the discrete valuations of $M$.
:::

::: exercise exr:divl-brill-noether {level=4 source=brillnoether1874}
Brill and Noether studied groups of points that move in larger families than expected. Let $X$ be a compact Riemann surface, and let $D = p_1 + \dots + p_d$ with $d \geq 1$ different points. Let $\omega_1, \dots, \omega_m$ be a basis of $\Omega(X)$, and let $z_k$ be a chart centred at $p_k$. Write $\omega_i = w_i \, dz_k$ near $p_k$ and $B_{ik} = w_i(p_k)$.

1. Let $f \in L(D)$ have the coefficient $c_k$ at $1/z_k$ near $p_k$. Show that $\sum_k B_{ik} c_k = 0$ for each $i$.
2. Deduce that $l(D) \leq d + 1 - \operatorname{rank} B$.
3. Let $X$ be the surface $y^2 = x^5 - 1$ and $D = p + q$ with $p \neq q$, both different from $\infty$. Show that $l(D) = 2$ if $x(p) = x(q)$, and $l(D) = 1$ otherwise.
:::

::: exercise exr:divl-compute {level=2 compute=true}
Use the package `divisors`, or a program of your own, for $y^2 = x^5 - 1$.

1. Print a basis of $L(n \infty)$ for $0 \leq n \leq 10$, and compare $l(n \infty)$ with $n + 1 - g$, where $g = 2$. For which $n$ do the numbers differ?
2. Print the divisors of $x$, $y$ and $x - 1 + y$, and check that their degrees are $0$.
:::

::: exercise exr:divl-lean {level=2 lean=true}
In Mathlib the divisor of a function $f \colon \mathbb{C} \to \mathbb{C}$ on a set $U$ is `MeromorphicOn.divisor f U`. Prove in Lean that the divisor of a constant is $0$, and that a constant factor $c \neq 0$ does not change the divisor. The theorems `MeromorphicOn.divisor_const` and `MeromorphicOn.divisor_const_smul` help.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Meromorphic.Divisor

open MeromorphicOn

example (c : ℂ) (U : Set ℂ) : divisor (fun _ : ℂ => c) U = 0 := by
  sorry

example (c : ℂ) (hc : c ≠ 0) (f : ℂ → ℂ) (U : Set ℂ) :
    divisor (c • f) U = divisor f U := by
  sorry
```
:::
