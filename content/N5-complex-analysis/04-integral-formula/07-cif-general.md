---
title: The general formula
---

Chapter 3 stated Cauchy's theorem for cycles (@thm:cint-general) and left the proof for this chapter. The proof below is due to Dixon [@dixon1971]. It uses only the formula on a disc, Morera's theorem and Liouville's theorem, and it proves the integral formula for cycles at the same time.

## The statement

Recall from @eq:cint-cycle that a cycle $\Gamma$ is a formal sum of closed piecewise smooth curves, with the integral and the index added over its curves. The condition of the theorem is that $\Gamma$ winds around no point outside $U$. @fig:cif-cycle shows a cycle in a region with two holes.

::: figure fig:cif-cycle {fig=n5-cif-cycle width=0.55}
The region $U$ is the disc $|z| < 2.5$ (dashed) without two closed discs of radius $0.3$, drawn in grey. The cycle $\Gamma = C(0, 2) - C(-1, 0.6) - C(1, 0.6)$ runs counterclockwise along the large circle and clockwise along the two small ones. Its index is $1$ on the shaded set and $0$ inside the small circles and outside the large one, so it is $0$ at each point off $U$.
:::

::: theorem thm:cif-general-formula (Cauchy's theorem and formula for cycles) {lean="none: Mathlib has no cycles and no winding numbers in the plane, and no homology form of the formula of Cauchy"}
Let $U$ be open, and let $\Gamma$ be a cycle in $U$ with $n(\Gamma, a) = 0$ for each $a \notin U$. Then for each $f$ holomorphic on $U$,
$$ n(\Gamma, z) f(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta \quad (z \in U \setminus \Gamma^*), \qquad \oint_\Gamma f(\zeta) \, d\zeta = 0 . $$ {#eq:cif-general}
:::

Take the cycle of @fig:cif-cycle and a point $z$ in the shaded set. The formula says that $f(z)$ is the integral over the large circle minus the integrals over the two small circles, each with the weight $1/(\zeta - z)$. For the circle $C(a, r)$ in a disc it is @thm:cif-integral-formula again.

## Dixon's proof

The proof needs a function of two variables. Let $f$ be holomorphic on $U$, and define $g$ on $U \times U$ by
$$ g(\zeta, z) = \frac{f(\zeta) - f(z)}{\zeta - z} \quad (\zeta \neq z), \qquad g(z, z) = f'(z) . $$

::: lemma lem:cif-difference-quotient (The difference quotient is continuous) {lean="none: this library has only that the quotient is holomorphic in one variable, not that it is continuous in both"}
The function $g$ is continuous on $U \times U$. For each fixed $\zeta \in U$, the function $z \mapsto g(\zeta, z)$ is holomorphic on $U$.
:::

::: proof
Off the diagonal $\zeta = z$, the function $g$ is a quotient of continuous functions. Let $z_0 \in U$ and $D(z_0, \delta) \subseteq U$. For $\zeta, z$ in this disc, the segment $[z, \zeta]$ lies in the disc, and $f$ is a primitive of $f'$ there. So for $\zeta \neq z$,
$$ g(\zeta, z) = \frac{1}{\zeta - z} \int_{[z, \zeta]} f'(w) \, dw = \int_0^1 f'\big(z + t(\zeta - z)\big) \, dt , $$
and the right side equals $f'(z)$ when $\zeta = z$ too. The function $f'$ is continuous by @cor:cif-smooth, and it is uniformly continuous on a smaller closed disc about $z_0$. So the integral tends to $f'(z_0)$ as $(\zeta, z) \to (z_0, z_0)$. For fixed $\zeta$, the function $z \mapsto g(\zeta, z)$ is holomorphic on $U \setminus \{\zeta\}$ and continuous at $\zeta$, so it is holomorphic on $U$ by Goursat's theorem with one exceptional point (@thm:cint-goursat) and @thm:cif-morera.
:::

::: proof
(Proof of @thm:cif-general-formula.) Define, for $z \in U$,
$$ h(z) = \frac{1}{2\pi i} \oint_\Gamma g(\zeta, z) \, d\zeta . $$
For $z \in U \setminus \Gamma^*$ the definition of the index gives
$$ h(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta - n(\Gamma, z) f(z) , $$ {#eq:cif-dixon-h}
so the formula @eq:cif-general says that $h = 0$ on $U \setminus \Gamma^*$. We show that $h$ is the restriction of a bounded entire function that tends to $0$ at infinity.

Step 1: $h$ is holomorphic on $U$. Split each curve of $\Gamma$ into smooth pieces $\gamma \colon [\alpha, \beta] \to U$. On each piece the integrand $g(\gamma(t), z) \gamma'(t)$ is continuous in $(t, z)$ and holomorphic in $z$, by @lem:cif-difference-quotient. So @prop:cif-integral-holomorphic applies to each piece, and $h$ is holomorphic on $U$.

Step 2: an extension. Let $V = \{ z \in \mathbb{C} \setminus \Gamma^* : n(\Gamma, z) = 0 \}$. It is open, since the index is constant on the components of the open set $\mathbb{C} \setminus \Gamma^*$ (@thm:cint-index-integer). By hypothesis $V$ contains every point outside $U$, so $U \cup V = \mathbb{C}$. On $V$ define
$$ h_1(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$
It is holomorphic on $V$ by @prop:cif-integral-holomorphic again. On $U \cap V$ the index is $0$, so $h = h_1$ there by @eq:cif-dixon-h. So the function $\varphi$ equal to $h$ on $U$ and to $h_1$ on $V$ is well defined and entire.

Step 3: $\varphi$ is $0$. The set $V$ contains the unbounded component of $\mathbb{C} \setminus \Gamma^*$, so it contains all $z$ with $|z| > \rho$, for some $\rho$. For such $z$, the length estimate gives
$$ |\varphi(z)| = |h_1(z)| \le \frac{L(\Gamma) \max_{\Gamma^*} |f|}{2\pi \, \operatorname{dist}(z, \Gamma^*)} \to 0 \quad (|z| \to \infty) , $$
where $L(\Gamma)$ is the sum of the lengths of the curves of $\Gamma$. So $\varphi$ is bounded outside a large disc, and bounded on that closed disc by continuity. By @thm:cif-liouville, $\varphi$ is constant, and its limit at infinity is $0$. So $h = 0$ on $U$, and the formula holds.

For the theorem, fix $z \in U \setminus \Gamma^*$; such a point exists, since $U$ is open and the trace $\Gamma^*$ contains no disc. Apply the formula to $F(\zeta) = (\zeta - z) f(\zeta)$, which vanishes at $z$:
$$ 0 = n(\Gamma, z) F(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{F(\zeta)}{\zeta - z} \, d\zeta = \frac{1}{2\pi i} \oint_\Gamma f(\zeta) \, d\zeta . $$
:::

The proof uses the index only through two facts: it is an integer that is constant on components, and it is $0$ on the unbounded component. It needs no homotopy and no topology of the region beyond the condition on the index.

## Two special cases

If every closed curve $\gamma$ in $U$ is null-homotopic, then $n(\gamma, a) = 0$ for $a \notin U$ by @thm:cint-homotopy, and the formula holds for every closed curve in $U$. For an annulus $A = \{ r < |z - c| < R \}$ and $r < \rho_1 < \rho_2 < R$, the cycle $C(c, \rho_2) - C(c, \rho_1)$ satisfies the condition, as @sec:cint-general showed. So for $\rho_1 < |z - c| < \rho_2$,
$$ f(z) = \frac{1}{2\pi i} \oint_{C(c, \rho_2)} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \frac{1}{2\pi i} \oint_{C(c, \rho_1)} \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$ {#eq:cif-annulus}
Chapter 5 expands the two integrals in powers of $z - c$ and of $1/(z - c)$, as in @thm:cif-analytic, and finds the Laurent series of $f$.

::: check chk:cif-general
1. In the region of @fig:cif-cycle, let $\Gamma' = C(0, 2) - C(-1, 0.6)$. Is $n(\Gamma', a) = 0$ for each $a \notin U$? What goes wrong in @eq:cif-general for $f(z) = 1/(z - 1)$?
2. Let $f$ be holomorphic on $\mathbb{C} \setminus \{0\}$. Show that $\oint_{C(0, 1)} f = \oint_{C(0, 5)} f$ from @thm:cif-general-formula.
3. Where does the proof of @thm:cif-general-formula use the condition $n(\Gamma, a) = 0$ for $a \notin U$?
:::
