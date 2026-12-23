---
title: The coarea formula again
---

A function has many superlevel sets $\{u > t\} = \{ x \in U : u(x) > t \}$. For a Lipschitz function, @prop:arco-level-sets says that the integral of the areas of the level sets is $\int |\nabla u|$. For a BV function the level sets can be bad, but the perimeters of the superlevel sets still have the right integral.

Take the cone $u(x) = \max(1 - |x|, 0)$ on $\mathbb{R}^2$. Its gradient has the length $1$ on the unit disc, so $|Du|(\mathbb{R}^2) = \pi$. The set $\{u > t\}$ is a disc of radius $1 - t$ for $0 \le t < 1$, and it is empty for $t \ge 1$ and the plane for $t < 0$. So $\int_{-\infty}^\infty P(\{u > t\}) \, dt = \int_0^1 2\pi (1 - t) \, dt = \pi$. @fig:fper-coarea shows another function with four of its superlevel sets.

::: figure fig:fper-coarea {fig=n20-fper-coarea width=0.95}
A function on the line and one on the plane. (a) $u$ with four levels. For each level the perimeter of $\{u > t\}$ is the number of the end points. (b) Four superlevel sets of $e^{-|x - p|^2} + e^{-|x + p|^2}$ with $p = (1.2, 0)$ and their perimeters.
:::

::: theorem thm:fper-coarea (Coarea formula for BV functions)
Let $u \in L^1_{\mathrm{loc}}(U)$. The function $t \mapsto P(\{u > t\}; U)$ is measurable with values in $[0, \infty]$, and
$$ |Du|(U) = \int_{-\infty}^\infty P(\{u > t\}; U) \, dt . $$ {#eq:fper-coarea}
Both sides may be $\infty$. If $|Du|(U) < \infty$, then almost every set $\{u > t\}$ has finite perimeter in $U$, and for every Borel set $B \subset U$
$$ |Du|(B) = \int_{-\infty}^\infty P(\{u > t\}; B) \, dt . $$ {#eq:fper-coarea-borel}
:::

The inequality $\le$ comes from the layer cake formula. For the other one we know the result for smooth functions and pass to the limit with the strict approximation.

::: proof
Let $E_t = \{u > t\}$.

*Step 1: measurability.* We show that countably many fields give the supremum in the definition of $P(E_t; U)$ for all $t$. Let $K_1 \subset K_2 \subset \dots$ be compact sets such that each compact subset of $U$ lies in one of them. The fields in $C_c^\infty(U; \mathbb{R}^n)$ with $|X| \le 1$ and support in $K_i$ form a separable metric space for the norm $\sup |X| + \sup |\nabla X|$, as a subset of a separable space. Let $\mathcal{D}$ be the union of countable dense subsets for all $i$. If $X_k \to X$ in this norm with supports in $K_i$, then $\int_{E_t} \operatorname{div} X_k \to \int_{E_t} \operatorname{div} X$. So $P(E_t; U) = \sup_{X \in \mathcal{D}} \int_{E_t} \operatorname{div} X$. For each $X$ the integral is a measurable function of $t$ by Tonelli's theorem (@thm:fub-tonelli), since $\{ (x, t) : u(x) > t \}$ is measurable.

*Step 2: $\le$.* We have $u(x) = \int_0^\infty 1_{E_t}(x) \, dt - \int_{-\infty}^0 (1 - 1_{E_t}(x)) \, dt$. Let $X \in C_c^\infty(U; \mathbb{R}^n)$ with $|X| \le 1$. Then $\int_U \operatorname{div} X = 0$, and Fubini's theorem gives
$$ \int_U u \operatorname{div} X \, dx = \int_{-\infty}^\infty \int_{E_t} \operatorname{div} X \, dx \, dt \le \int_{-\infty}^\infty P(E_t; U) \, dt . $$
It applies because $\int |u| |\operatorname{div} X| < \infty$. Take the supremum over $X$. If $|Du|(U) = \infty$, then the right side is $\infty$ too, and @eq:fper-coarea holds.

*Step 3: smooth functions.* Let $u \in C^\infty(U)$. By the theorem of Sard (@thm:pou-sard) for almost every $t$ there is no point with $u(x) = t$ and $\nabla u(x) = 0$. For such a $t$ the implicit function theorem (@thm:bder-implicit-function) shows that near each point of $\{u = t\}$ the open set $E_t$ is one side of a smooth graph. Also $U \cap \partial E_t = \{u = t\}$. So $P(E_t; U) = \mathcal{H}^{n-1}(\{u = t\})$ by @prop:fper-lipschitz. For a compact set $K \subset U$ let $\chi \in C_c^\infty(U)$ be $1$ on $K$, and apply @prop:arco-level-sets to $\chi u$ on $K$. Let $K$ increase to $U$. We get
$$ \int_U |\nabla u| \, dx = \int_{-\infty}^\infty \mathcal{H}^{n-1}(\{u = t\}) \, dt = \int_{-\infty}^\infty P(E_t; U) \, dt . $$

*Step 4: $\ge$.* Let $|Du|(U) < \infty$, and let $u_h$ be as in @thm:fper-approximation. For fixed $x$ the numbers $t$ for which exactly one of $u_h(x) > t$ and $u(x) > t$ holds form an interval of length $|u_h(x) - u(x)|$. So
$$ \int_{-\infty}^\infty \big| \{u_h > t\} \Delta E_t \big| \, dt = \int_U |u_h - u| \, dx \to 0 . $$ {#eq:fper-layer-difference}
For a subsequence $|\{u_h > t\} \Delta E_t| \to 0$ for almost every $t$. By @prop:fper-semicontinuous and Fatou's lemma (@thm:mct-fatou)
$$ \int_{-\infty}^\infty P(E_t; U) \, dt \le \liminf_{h \to \infty} \int_{-\infty}^\infty P(\{u_h > t\}; U) \, dt = \lim_{h \to \infty} \int_U |\nabla u_h| \, dx = |Du|(U) . $$

*Step 5: Borel sets.* Let $|Du|(U) < \infty$. Then @eq:fper-coarea holds for each open subset of $U$, so @eq:fper-coarea-borel holds for open sets. The class of the Borel sets $B$ for which the right side is measurable in $t$ and the formula holds contains the open sets. It is closed under differences $B' \setminus B$ with $B \subset B'$ and under increasing unions, because all numbers are finite. So it contains all Borel sets.
:::

The formula gives smooth sets near a given one: we mollify $1_E$ and choose a good level.

::: corollary cor:fper-smooth-sets (Smooth sets near a set)
Let $E \subset \mathbb{R}^n$ with $|E| < \infty$ and $P(E) < \infty$. There are bounded open sets $E_h$ with boundary of class $C^\infty$, or empty, such that $|E_h \Delta E| \to 0$ and $P(E_h) \to P(E)$.
:::

::: proof
Let $\chi_R(x) = \chi(\frac xR)$, where $\chi \in C_c^\infty(\mathbb{R}^n)$ has $0 \le \chi \le 1$, and $\chi = 1$ on $B(0, 1)$. For $u_\varepsilon = 1_E * \rho_\varepsilon$ we have $\int |\nabla u_\varepsilon| \le P(E)$ by @eq:fper-mollified. So $w = \chi_R u_\varepsilon$ satisfies
$$ \int |\nabla w| \, dx \le P(E) + \frac{\sup |\nabla \chi|}{R} |E| . $$
With $R = \frac{1}{\varepsilon}$ and $\varepsilon \to 0$ we find $w_h \in C_c^\infty(\mathbb{R}^n)$ with values in $[0, 1]$, $\int |w_h - 1_E| \to 0$ and $\limsup_h \int |\nabla w_h| \le P(E)$. Let $\delta_h \in (0, \frac12)$ tend to $0$ so slowly that $\frac{1}{\delta_h} \int |w_h - 1_E| \to 0$. By @thm:fper-coarea
$$ \int_{\delta_h}^{1 - \delta_h} P(\{w_h > t\}) \, dt \le \int |\nabla w_h| \, dx . $$
So we can choose $t_h \in (\delta_h, 1 - \delta_h)$ with $(1 - 2\delta_h) P(\{w_h > t_h\}) \le \int |\nabla w_h|$ that is not a critical value of $w_h$. The set $E_h = \{w_h > t_h\}$ is bounded and open. Its boundary is empty or of class $C^\infty$, as in Step 3 above. At each point of $E_h \Delta E$ we have $|w_h - 1_E| \ge \delta_h$, so $|E_h \Delta E| \le \frac{1}{\delta_h} \int |w_h - 1_E| \to 0$. Hence $\limsup_h P(E_h) \le P(E)$, and @prop:fper-semicontinuous gives the lower bound.
:::

This gives an inequality for all sets. Its constant is not the best one. Chapter 7 finds the best constant.

::: corollary cor:fper-isoperimetric (Volume and perimeter)
Let $n \ge 2$ and $E \subset \mathbb{R}^n$ with $|E| < \infty$. Then
$$ |E|^{(n-1)/n} \le \frac{1}{2 \sqrt n} \, P(E) . $$ {#eq:fper-isoperimetric}
:::

::: proof
For $P(E) = \infty$ there is nothing to show. Let $P(E) < \infty$, and let $E_h$ be the sets of @cor:fper-smooth-sets. A nonempty $E_h$ is a Lipschitz domain, so @prop:esm-isoperimetric and @prop:fper-lipschitz give the inequality for $E_h$. For $E_h = \emptyset$ it is $0 \le 0$. Now let $h \to \infty$.
:::

::: check chk:fper-coarea
1. Check @eq:fper-coarea for $u = 1_E$ and for $u = 3 \cdot 1_E$.
2. Why must the level $t_h$ in the proof of @cor:fper-smooth-sets stay away from $0$ and $1$?
3. What does @eq:fper-isoperimetric say for $n = 1$ and $0 < |E| < \infty$, and is it true?
:::
