---
title: Exercises
---

::: exercise exr:dhol-two-points {level=1}
Let $K = \{a, b\}$ be a set of two points in an open set $\Omega \subseteq \mathbb{C}^n$. Find a product of two affine functions which shows that $\hat K_\Omega = K$. What is the hull of a finite set?
:::

::: exercise exr:dhol-shell {level=1}
Let $n \ge 2$, let $\Omega = \{ z \in \mathbb{C}^n : \frac12 < \lvert z \rvert < 1 \}$, and let $K$ be the sphere of radius $\frac34$. Find $\hat K_\Omega$. Is the shell $\Omega$ a domain of holomorphy?
:::

::: exercise exr:dhol-annulus {level=1}
Let $C$ be the unit circle in $\mathbb{C}$ and $A = \{ 1 \le \lvert z \rvert \le 2 \}$. Find the hulls of $C$ and $A$ in $\mathbb{C}$ and in $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:dhol-ball-log {level=1}
Describe $\log \lvert B_2 \rvert$ by an inequality $t < \psi(s)$ with $s < 0$. Show with $\psi''$ that this set is convex. Find the point of the curve $t = \psi(s)$ with $s = t$ and the slope there.
:::

::: exercise exr:dhol-hull-twice {level=2}
For an arbitrary set $A \subseteq \Omega$ let $\hat A$ be the set of all $z \in \Omega$ with $\lvert f(z) \rvert \le \sup_A \lvert f \rvert$ for all $f \in \mathcal{O}(\Omega)$. The value $\infty$ is allowed for the supremum.

1. Show that the hull of $\hat A$ is $\hat A$.
2. Show that $\hat K_\Omega \cup \hat L_\Omega$ lies in the hull of $K \cup L$. Let $S_1, S_2, S_3$ be the sides of a triangle in $\mathbb{C}$. Show that the hull of $S_1 \cup S_2 \cup S_3$ in $\mathbb{C}$ is larger than the union of the three hulls.
:::

::: exercise exr:dhol-two-domains {level=2}
Let $\Omega_1 \subseteq \Omega_2 \subseteq \mathbb{C}^n$ be open and $K \subset \Omega_1$ compact.

1. Show that $\hat K_{\Omega_1} \subseteq \hat K_{\Omega_2}$.
2. Suppose that each $f \in \mathcal{O}(\Omega_1)$ is a locally uniform limit on $\Omega_1$ of functions in $\mathcal{O}(\Omega_2)$. Show that $\hat K_{\Omega_1} = \hat K_{\Omega_2} \cap \Omega_1$.
3. Give an example where the equality in part 2 is false.
:::

::: exercise exr:dhol-hyperplane {level=2}
Let $\ell(z) = a_1 z_1 + \cdots + a_n z_n - b$ with $(a_1, \ldots, a_n) \ne 0$, and $\Omega = \{ z \in \mathbb{C}^n : \ell(z) \ne 0 \}$. Show directly from @def:dhol-hull that $\Omega$ is holomorphically convex. Show that $\Omega$ is the domain of existence of $\frac1\ell$.
:::

::: exercise exr:dhol-real-line {level=2}
Let $L = \{ (x, 0) : x \in \mathbb{R} \} \subset \mathbb{C}^2$. Show that each holomorphic function on $\mathbb{C}^2 \setminus L$ extends to $\mathbb{C}^2$. Compare with the complex line $w = 0$.
:::

::: exercise exr:dhol-increasing {level=2}
1. Let $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ be convex open sets in $\mathbb{C}^n$. Show that their union is a domain of holomorphy.
2. Find two convex domains in $\mathbb{C}^2$ whose union is connected and is not a domain of holomorphy.
:::

::: exercise exr:dhol-preimage {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be a domain of holomorphy and $f \in \mathcal{O}(\Omega)$.

1. Show that $\{ z \in \Omega : \operatorname{Re} f(z) > 0 \}$ and $\{ (z, w) \in \Omega \times \mathbb{C} : \lvert w \rvert \lvert f(z) \rvert < 1 \}$ are domains of holomorphy.
2. Show with an example that part 4 of @prop:dhol-operations is false without the hypothesis on $\Omega$.
:::

::: exercise exr:dhol-zero-set {level=2}
Let $\Omega$ be a domain of holomorphy, $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$ and $Z = \{ z \in \Omega : f_1(z) = \cdots = f_m(z) = 0 \}$. For a compact $K \subset Z$ let $\hat K_Z$ be the set of all $z \in Z$ with $\lvert g(z) \rvert \le \max_K \lvert g \rvert$ for all $g$ that are restrictions of functions in $\mathcal{O}(\Omega)$ to $Z$. Show that $\hat K_Z = \hat K_\Omega$, and that this set is compact. Find it for $\Omega = \mathbb{C}^2$, $Z = \{ zw = 1 \}$ and $K = \{ (z, w) \in Z : \lvert z \rvert = 1 \}$.
:::

::: exercise exr:dhol-times-c {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be open. Show that $\Omega \times \mathbb{C}$ is a domain of holomorphy if and only if $\Omega$ is one.
:::

::: exercise exr:dhol-compute {level=2 compute=true}
Let $E = \{ (z, w) : \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ and $M_{jk} = \sup_E \lvert z^j w^k \rvert$ for $j, k \ge 0$.

1. Show for $(j, k) \ne (0, 0)$ that $M_{jk} = \bigl( \frac{2j}{2j + k} \bigr)^{j/2} \bigl( \frac{k}{2j + k} \bigr)^{k/4}$, where a factor with exponent 0 is 1.
2. Show that $E$ is the domain of convergence of $\sum_{j,k} \frac{z^j w^k}{M_{jk}}$.
3. For $d = 10, 20, 40, 80$ compute the largest term $\frac{\lvert z^j w^k \rvert}{M_{jk}}$ with $j + k = d$ at $\lvert z \rvert = 0.6$, for $\lvert w \rvert = 0.88$ and for $\lvert w \rvert = 0.91$. Where is the boundary of $E$ for $\lvert z \rvert = 0.6$?
:::

::: exercise exr:dhol-triangle-smooth {level=3}
Let $T$ be the Hartogs triangle @eq:dhol-triangle, and let $f \in \mathcal{O}(T)$. Suppose that all partial derivatives $\partial^\nu f$ are bounded on $T$. Show that $f$ extends to $\Delta^2$. So no function with this property has $T$ as its domain of existence. Hint: use the Laurent coefficients of @exr:hart-triangle and look at $\partial_z^j f(0, w)$.
:::

::: exercise exr:dhol-powers {level=3}
Let $p, q \ge 1$ be integers without a common divisor larger than 1.

1. Show that $\{ (\zeta, \bar\zeta^2) : \lvert \zeta \rvert = 1 \}$ is polynomially convex.
2. Show that $\{ (\zeta^p, \bar\zeta^q) : \lvert \zeta \rvert = 1 \}$ is polynomially convex.
3. Find the polynomial hull of $\{ (\zeta^p, \zeta^q) : \lvert \zeta \rvert = 1 \}$.
:::

::: exercise exr:dhol-tube {level=3}
For an open set $\omega \subseteq \mathbb{R}^2$ let $T_\omega = \{ z \in \mathbb{C}^2 : \operatorname{Re} z \in \omega \}$, the *tube* over $\omega$. Let $\omega$ contain the segments from 0 to $e_1 = (1, 0)$ and from 0 to $e_2 = (0, 1)$, and let $L$ be their union. Let $T_\omega$ be a domain of holomorphy. We show that $\omega$ contains the closed triangle $\Theta$ with the corners $0, e_1, e_2$. Let $0 < \varepsilon \le 1$, and for $0 \le \lambda \le 1$ let $M_\lambda$ be the set of all $z$ with $\operatorname{Re} z \in \Theta$ and
$$ z_1 + z_2 - \frac\varepsilon2 (z_1^2 + z_2^2) = \lambda \Bigl( 1 - \frac\varepsilon2 \Bigr) . $$ {#eq:dhol-tube}

1. Let $z \in M_\lambda$. Show that $\lvert \operatorname{Im} z \rvert^2 \le \frac2\varepsilon$. Show that $\operatorname{Re} z$ lies in $L$ or in the interior of $\Theta$. Show that $M_0 = \{0\}$.
2. Let $K = \{ z : \operatorname{Re} z \in L, \lvert \operatorname{Im} z \rvert^2 \le \frac2\varepsilon \}$ and $M_\lambda \subset T_\omega$. Show with the maximum principle that $M_\lambda$ lies in the hull of $K$ in $T_\omega$.
3. Show with @cor:dhol-radius that $M_\lambda \subset T_\omega$ for all $\lambda \in [0, 1]$. Hint: the set of these $\lambda$ is open and closed in $[0, 1]$.
4. Show that $\Theta \subseteq \omega$. Hint: $\varepsilon$ is free, and $\delta_r(K)$ does not depend on it.
:::

::: exercise exr:dhol-sheets {level=4}
Write $z = \rho e^{i\theta}$ with $1 < \rho < 2$, and define three open sets in $\mathbb{C}^2$:

- $A_0$, where $-\pi < \theta < 0$ and $\lvert w \rvert < 3$;
- $A_1$, where $-\frac{7\pi}4 < \theta < 0$ and $\lvert w \rvert < 1$;
- $A_2$, where $-\pi < \theta < \frac{3\pi}4$ and $2 < \lvert w \rvert < 3$.

Let $\Omega = A_0 \cup A_1 \cup A_2$.

1. Show that $\Omega$ is connected, and that $f(z, w) = \rho^{1/2} e^{i\theta/2}$, with $\theta$ from the definition of the three sets, is a holomorphic function on $\Omega$.
2. Let $V$ be the set where $-\pi < \theta < \frac{3\pi}4$ and $\lvert w \rvert < 3$. Show that for each $h \in \mathcal{O}(\Omega)$ there is $\tilde h \in \mathcal{O}(V)$ with $\tilde h = h$ on $A_0 \cup A_2$.
3. Find an open set in $V \cap A_1$ on which $\tilde f = -f$.
4. Show that no domain of holomorphy $\Omega' \subseteq \mathbb{C}^2$ with $\Omega \subseteq \Omega'$ has the property that each function in $\mathcal{O}(\Omega)$ extends to $\Omega'$. Which object could take the place of $\Omega'$?
:::

::: exercise exr:dhol-lean {level=2 lean=true}
Prove in Lean part 2 of @prop:dhol-hull for $\Omega = \mathbb{C}^n$. The hypothesis: for each entire function $f$ there is a point $w \in K$ with $\lvert f(z) \rvert \le \lvert f(w) \rvert$. The claim: $z$ is in the closed convex hull of $K$. The space $E$ is any complex normed space, and $K$ is any set. The theorem `RCLike.geometric_hahn_banach_closed_point` of Mathlib gives a complex linear function whose real part separates.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

theorem mem_closure_convexHull_of_norm_le {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℂ E] {K : Set E} {z : E}
    (hz : ∀ f : E → ℂ, Differentiable ℂ f → ∃ w ∈ K, ‖f z‖ ≤ ‖f w‖) :
    z ∈ closure (convexHull ℝ K) := by
  sorry
```
:::

## Talk about it

- A friend says: "A domain of holomorphy is a domain on which some function has a singularity at each boundary point, so $V$ and $W$ are not needed." What does the slit disc say?
- The hull becomes smaller if there are more functions. Compare the real affine functions, the polynomials and $\mathcal{O}(\Omega)$. Which sets are convex in each sense?
- In @thm:dhol-cartan-thullen statement (3) speaks about compact sets inside $\Omega$, and (5) speaks about one function at the boundary. Which one would you use for a proof that a set is a domain of holomorphy, and which one for a proof that it is not?
