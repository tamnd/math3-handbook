---
title: Exercises
---

::: exercise exr:mfn-three-values {level=1}
Let $f = 2 \cdot \mathbf{1}_{[0, 1)} - \mathbf{1}_{[1, 2)}$ on $\mathbb{R}$, so $f$ takes the three values $2$, $-1$ and $0$.

1. Find $\{f > t\}$ for each real $t$.
2. Find all the sets $f^{-1}(B)$ for Borel sets $B$. How many are there?
:::

::: exercise exr:mfn-cantor-indicator {level=1}
Let $C$ be the Cantor set. Show that $\mathbf{1}_C$ is Borel measurable, and that it is $0$ almost everywhere. Find the set of points where $\mathbf{1}_C$ is continuous.
:::

::: exercise exr:mfn-standard-form {level=1}
Write $\varphi = \mathbf{1}_{[0, 3]} - \mathbf{1}_{[1, 2]} + 2 \cdot \mathbf{1}_{[2, 4]}$ on $\mathbb{R}$ in standard form.
:::

::: exercise exr:mfn-rational-test {level=2}
Let $f : X \to \overline{\mathbb{R}}$ on a measurable space $(X, \mathcal{A})$.

1. Show that $f$ is measurable if $\{f > q\} \in \mathcal{A}$ for each rational $q$.
2. Show that $f$ is measurable if $\{f \ge t\} \in \mathcal{A}$ for each real $t$.
:::

::: exercise exr:mfn-abs-not-enough {level=2}
Let $A \subseteq \mathbb{R}$ be a set that is not Lebesgue measurable, such as a Vitali set, and let $f = \mathbf{1}_A - \mathbf{1}_{\mathbb{R} \setminus A}$. Show that $|f|$ and $f^2$ are Borel measurable, but $f$ is not Lebesgue measurable.
:::

::: exercise exr:mfn-convergence-set {level=2}
Let $f_1, f_2, \dots : X \to \mathbb{R}$ be measurable.

1. Show that the set $\{x : \lim_n f_n(x) \text{ exists in } \mathbb{R}\}$ is measurable. Write it with $\limsup_n f_n$ and $\liminf_n f_n$.
2. Show the same set is $\bigcap_{k} \bigcup_{N} \bigcap_{m, n \ge N} \{|f_m - f_n| \le \frac1k\}$, with $k, N, m, n \ge 1$.
:::

::: exercise exr:mfn-exp-image {level=2}
Let $T(x) = e^x$ on $[0, 1]$ with Lebesgue measure $m$. Find $T_*m([1, t])$ for $1 \le t \le e$, and find a density $h$ with $T_*m([a, b]) = \int_a^b h(y) \, dy$ for $1 \le a < b \le e$.
:::

::: exercise exr:mfn-distribution-jumps {level=2}
Let $\mu$ be a finite measure and $f$ measurable. Show that $\lambda_f(t-) - \lambda_f(t) = \mu\{|f| = t\}$ for $t > 0$, where $\lambda_f(t-)$ is the limit from the left. Show that $\lambda_f$ has at most countably many jumps.
:::

::: exercise exr:mfn-egorov-sharp {level=2}
1. Let $f_n(x) = x^n$ on $[0, 1]$. Show that there is no null set $Z$ with $f_n \to \mathbf{1}_{\{1\}}$ uniformly on $[0, 1] \setminus Z$. So the small set in Egorov's theorem cannot have measure $0$.
2. Let $f_n = \mathbf{1}_{[n, \infty)}$ on $\mathbb{R}$. Show that $f_n \to 0$ at each point, and that $f_n \to 0$ uniformly on no set $E$ with $m(\mathbb{R} \setminus E) < \infty$.
:::

::: exercise exr:mfn-staircase-compute {level=2 compute=true}
Run the staircase program of @alg:mfn-staircase for $f(x) = 1/x$ on $(0, 1]$, on a grid of $10^5$ midpoints.

1. Check that $\varphi_n \le \varphi_{n+1} \le f$ at each grid point for $n \le 12$, and that $f - \varphi_n \le 2^{-n}$ where $f < n$.
2. Estimate $m\{f - \varphi_n > 2^{-n}\}$ for $n = 2, 4, 8$, and show that the exact value is $1/(n + 2^{-n})$.
:::

::: exercise exr:mfn-lean {level=2 lean=true}
In Lean with Mathlib, prove that the map `fun x : ℝ => x ^ 2 + Real.sin x` is `Measurable` in two ways: with `Measurable.add`, `measurable_id.pow_const` and `Real.measurable_sin`, and with the tactic `fun_prop`.
:::

::: exercise exr:mfn-composition-lebesgue {level=3}
Let $\varphi$, $W$ and $A = \varphi^{-1}(W)$ be as in @exr:omeas-non-borel, and let $\psi = \varphi^{-1} : [0, 2] \to [0, 1]$. Show that $\mathbf{1}_A$ is Lebesgue measurable, that $\psi$ is continuous, and that $\mathbf{1}_A \circ \psi = \mathbf{1}_W$ is not Lebesgue measurable.
:::

::: exercise exr:mfn-incomplete-limit {level=3}
Let $m$ be Lebesgue measure restricted to the Borel sets of $\mathbb{R}$. Find Borel measurable $f_n$ and a function $f$ that is not Borel measurable with $f_n \to f$ $m$-almost everywhere. So part 2 of @prop:mfn-ae-change needs a complete measure.
:::

::: exercise exr:mfn-lusin-converse {level=3}
Let $f : \mathbb{R} \to \mathbb{R}$. Suppose that for each $\varepsilon > 0$ there is a closed set $F$ with $m(\mathbb{R} \setminus F) < \varepsilon$ such that the restriction of $f$ to $F$ is continuous. Show that $f$ is Lebesgue measurable.
:::

::: exercise exr:mfn-egoroff-1911 {level=4 source=egoroff1911}
Egoroff proved his theorem in a note of three pages [@egoroff1911]. Prove this form of it for Lebesgue measure: if $f_n \to f$ almost everywhere on $[a, b]$ with $f_n$ Lebesgue measurable and $\varepsilon > 0$, there is a closed set $F \subseteq [a, b]$ with $m([a, b] \setminus F) < \varepsilon$ on which $f_n \to f$ uniformly. Compare your statement with the one in the note.
:::

::: exercise exr:mfn-lusin-1912 {level=4 source=lusin1912}
Lusin's note [@lusin1912] proves that a measurable function is continuous on a closed set of almost full measure. Give a second proof of @thm:mfn-lusin for $f$ on $[0, 1]$ that uses Egorov's theorem, in these steps.

1. For a Lebesgue measurable set $A \subseteq [0, 1]$, find continuous $g_n$ with $g_n \to \mathbf{1}_A$ almost everywhere. Use closed $F_n \subseteq A$ and open $U_n \supseteq A$ with $m(U_n \setminus F_n) < 2^{-n}$.
2. Deduce that every Lebesgue measurable $f$ on $[0, 1]$ is an almost everywhere limit of continuous functions.
3. Apply @exr:mfn-egoroff-1911 and finish the proof.
:::
