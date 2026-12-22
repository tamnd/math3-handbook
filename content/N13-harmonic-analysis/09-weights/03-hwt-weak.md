---
title: The weak bound
---

By @eq:hwt-necessary the condition $A_p$ is necessary for the bound @eq:hwt-question. In this section we prove that it is equivalent to a weaker inequality, the bound of weak type. We start with the form of the condition that all later proofs use.

::: proposition prop:hwt-means (Means and weighted means) {lean="none: it is Hölder's inequality for the pair of a weight and its dual"}
Let $1 \le p < \infty$ and $w \in A_p$. For each cube $Q$ and each measurable $f \ge 0$
$$ (f_Q)^p \le \frac{[w]_{A_p}}{w(Q)} \int_Q f^p \, w \, dx . $$ {#eq:hwt-mean}
In particular for each measurable set $E \subseteq Q$
$$ \Big( \frac{|E|}{|Q|} \Big)^p \le [w]_{A_p} \, \frac{w(E)}{w(Q)} . $$ {#eq:hwt-share}
:::

::: proof
Let $p > 1$. Hölder's inequality for $f = f w^{1/p} \cdot w^{-1/p}$ gives, with $w^{-p'/p} = v$,
$$ (f_Q)^p \le \frac{1}{|Q|^p} \int_Q f^p \, w \, dx \cdot \Big( \int_Q v \, dx \Big)^{p - 1} = \frac{(v_Q)^{p-1}}{|Q|} \int_Q f^p \, w \, dx . $$
As $(v_Q)^{p-1} \le \frac{[w]_{A_p}}{w_Q}$ and $w_Q |Q| = w(Q)$, this is @eq:hwt-mean. For $p = 1$ we have $1 \le \frac{[w]_{A_1}}{w_Q} w$ almost everywhere on $Q$ by @eq:hwt-a1. Multiply by $f$ and integrate. With $f = 1_E$ we get @eq:hwt-share.
:::

So a function in $L^p(w)$ is locally integrable if $w \in A_p$. In @eq:hwt-share the weight of a set cannot be small if its share of the cube is not small. The converse direction is the subject of Section 9.4.

::: theorem thm:hwt-weak (Weak bound with a weight) {lean="none: new; Mathlib has no weighted bound of a maximal function"}
Let $w$ be a weight and $1 \le p < \infty$. The following are equivalent.

1. $w \in A_p$.
2. There is a constant $C$ such that for all measurable $f$ and all $\alpha > 0$
$$ w(\{Mf > \alpha\}) \le \frac{C}{\alpha^p} \int |f|^p \, w \, dx . $$ {#eq:hwt-weak}

If 1 holds, we can take $C = N_n \, (2^n / \omega_n)^p \, [w]_{A_p}$ with the number $N_n$ of @thm:hmx-radon. If 2 holds, then $[w]_{A_p} \le (\omega_n n^{n/2})^p \, C$.
:::

For the direction from 1 to 2 we compare two maximal functions at one point: $M$ for the measure $dx$, and $M_\mu$ for the measure $d\mu = w \, dx$. The second one has a weak bound for each Radon measure, with a constant that does not depend on the measure.

::: proof
*From 1 to 2.* We may assume that the integral on the right is finite. Let $\mu = w \, dx$. Let $B$ be a ball with the center $x$, and let $Q$ be the cube with the center $x$ that has the diameter of $B$ as its side. Then $B \subset Q$ and $|Q| = \frac{2^n}{\omega_n} |B|$. We use @eq:hwt-mean for the function $|f| 1_B$, and $\mu(B) \le \mu(Q)$:
$$ \Big( \frac{1}{|B|} \int_B |f| \, dy \Big)^p = \Big( \frac{2^n}{\omega_n} \Big)^p \big( (|f| 1_B)_Q \big)^p \le \Big( \frac{2^n}{\omega_n} \Big)^p \frac{[w]_{A_p}}{\mu(B)} \int_B |f|^p \, d\mu . $$
The supremum over all balls $B$ with the center $x$ gives at every point
$$ (Mf)^p \le \Big( \frac{2^n}{\omega_n} \Big)^p [w]_{A_p} \, M_\mu(|f|^p) . $$ {#eq:hwt-pointwise}
Here $M_\mu$ is the centered maximal function of the Radon measure $\mu$, and $|f|^p \in L^1(\mu)$. So part 2 of @thm:hmx-radon bounds $\mu\{Mf > \alpha\}$ by $N_n (2^n/\omega_n)^p [w]_{A_p} \, \alpha^{-p} \int |f|^p \, d\mu$.

*From 2 to 1, $p > 1$.* Let $Q$ be a cube and $\varepsilon > 0$. Take $f = (w + \varepsilon)^{1 - p'} 1_Q$. This is the function of Section 9.1, but now it is bounded, so $0 < f_Q < \infty$. As $p(1 - p') = -p'$, we have $f^p w \le (w + \varepsilon)^{1 - p'} = f$ on $Q$. Let $c = (\omega_n n^{n/2})^{-1}$ and let $0 < \alpha < c f_Q$. By @eq:hwt-lower, $Mf > \alpha$ on $Q$. So @eq:hwt-weak gives $\alpha^p \, w(Q) \le C \, |Q| \, f_Q$. We let $\alpha \to c f_Q$ and divide by $|Q| f_Q$:
$$ w_Q \, (f_Q)^{p-1} \le c^{-p} \, C . $$
For $\varepsilon \to 0$ the functions $f$ increase to $v 1_Q$. By monotone convergence $w_Q (v_Q)^{p-1} \le c^{-p} C$.

*From 2 to 1, $p = 1$.* Let $m$ be the essential infimum of $w$ on $Q$, let $\varepsilon > 0$, and let $E = \{x \in Q : w(x) < m + \varepsilon\}$. Then $|E| > 0$. For $f = 1_E$ and $\alpha < c \frac{|E|}{|Q|}$ we get in the same way $c \, \frac{|E|}{|Q|} \, w(Q) \le C \, w(E) \le C (m + \varepsilon) |E|$. So $w_Q \le \frac Cc (m + \varepsilon)$, and $\varepsilon \to 0$ gives @eq:hwt-a1 with $\frac Cc$.
:::

The proof treats all $p$ in the same way. For $p = 1$ there is a second proof. By @thm:hmx-weighted, $w(\{Mf > \alpha\}) \le \frac C\alpha \int |f| \, Mw \, dx$ for each weight, and $Mw \le C w$ for $w \in A_1$.

Can we now interpolate? For $w \in A_p$ we have the weak bound for $p$ and the bound $\lVert Mf \rVert_\infty \le \lVert f \rVert_\infty$. By @thm:hip-marcinkiewicz $M$ is bounded on $L^q(w)$ for each $q > p$, but we do not get $q = p$. For this we need that $w$ is in $A_q$ for some $q < p$ too.

::: check chk:hwt-weak
1. Let $w \in A_2$ with $[w]_{A_2} = 4$, and let $E$ be one half of a cube $Q$. At least which share of $w(Q)$ does $E$ have?
2. Why does the proof use $M_\mu$ with centered balls, and not the uncentered maximal function of $\mu$?
3. Let $w = |x|$ on the line. For which $p$ does the weak bound @eq:hwt-weak hold?
:::
