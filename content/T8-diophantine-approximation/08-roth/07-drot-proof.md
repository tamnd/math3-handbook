---
title: The proof
---

The proof of @thm:drot-roth is now a matter of the order in which the numbers are chosen (@fig:drot-plan). Each choice may depend on the earlier ones, never on the later ones.

## The choices

By @lem:drot-integer we may assume that $\alpha$ is a real algebraic integer of degree $n \geq 2$. Let $f$ be its monic minimal polynomial, and let $c = 4(1 + H(f))$ and $C_1 = 16c\max(1, \lvert\alpha\rvert)$, as in @prop:drot-polynomial and @prop:drot-index-at-fractions. Suppose that for some $\varepsilon > 0$ the inequality @eq:drot-roth has infinitely many solutions. A smaller $\varepsilon$ keeps all of them, so we may assume $\varepsilon \leq 1$. By Section 8.1 infinitely many of them are in lowest terms, and their denominators are unbounded, since for each $q$ only finitely many $p$ satisfy @eq:drot-roth.

1. *The small numbers.* Let $\eta = \varepsilon/12$ and $\gamma = \frac12 - \eta - \frac{(1 + \eta)^2}{2 + \varepsilon}$. Then $\gamma + \eta = \frac{\varepsilon - 4\eta - 2\eta^2}{2(2+\varepsilon)} = \frac{\varepsilon(\frac23 - \frac\varepsilon{72})}{2(2 + \varepsilon)} \geq \frac{47\varepsilon}{432}$ for $\varepsilon \leq 1$, so $\gamma \geq \frac{47\varepsilon - 36\varepsilon}{432} = \frac{11\varepsilon}{432} > \frac\varepsilon{40}$.
2. *The number of variables.* Let $m$ be an integer with $m > \log(2n)/\eta^2 = 144\log(2n)/\varepsilon^2$.
3. *The decrease of the degrees.* Let $\omega = (\varepsilon/400)^{2^{m-1}}$. Then $\omega \leq 10^{-2^{m-1}}$, and $10\,\omega^{2^{1-m}} = \frac\varepsilon{40}$.
4. *The first fraction.* Choose a solution $p_1/q_1$ in lowest terms with $q_1^\eta \geq C_1$ and $q_1^\omega \geq c^2$. Since $c \geq 8$, also $q_1^\omega \geq 64$.
5. *The other fractions.* Choose solutions $p_2/q_2, \dots, p_m/q_m$ in lowest terms with $\log q_{h+1} \geq \frac2\omega\log q_h$ for $1 \leq h < m$. This is where we need infinitely many solutions.
6. *The degrees.* Choose an integer $d_1$ with $\eta d_1\log q_1 \geq \log q_m$ and $\omega d_1\log q_1 \geq 2\log q_m$, and let $d_h = \lceil d_1\log q_1/\log q_h\rceil$ for $h = 1, \dots, m$.

The degrees come last because they must balance the denominators, as in @eq:drot-balance and @fig:drot-degrees.

::: lemma lem:drot-degrees (The degrees are admissible) {lean="none: for this chapter only"}
With these choices, for $1 \leq h \leq m$,
$$ q_1^{d_1} \leq q_h^{d_h} \leq q_1^{(1+\eta)d_1}, \qquad d_{h+1} \leq \omega d_h \ (h < m), \qquad d_1 + \dots + d_m \leq 2d_1 . $$
:::

::: proof
From $d_h \geq d_1\log q_1/\log q_h$ we get $q_h^{d_h} \geq q_1^{d_1}$. From $d_h < d_1\log q_1/\log q_h + 1$ we get $d_h\log q_h < d_1\log q_1 + \log q_h \leq d_1\log q_1 + \log q_m \leq (1 + \eta)d_1\log q_1$, by the first condition on $d_1$. Next, $d_h \geq d_1\log q_1/\log q_h \geq d_1\log q_1/\log q_m \geq 2/\omega$ by the second condition, and by step 5
$$ d_{h+1} < \frac{d_1\log q_1}{\log q_{h+1}} + 1 \leq \frac\omega2\,\frac{d_1\log q_1}{\log q_h} + 1 \leq \frac\omega2d_h + \frac\omega2d_h = \omega d_h . $$
Then $d_1 + \dots + d_m \leq d_1(1 + \omega + \omega^2 + \dots) \leq 2d_1$.
:::

## The two bounds

::: proof (Proof of @thm:drot-roth)
*The polynomial.* Make the choices 1 to 6. Apply @prop:drot-polynomial with $\eta$ in place of $\varepsilon$: we have $0 < \eta < \frac12$ and $m > \log(2n)/\eta^2$. It gives $P \in \mathbb{Z}[x_1, \dots, x_m]$, $P \neq 0$, of degree at most $d_h$ in $x_h$, with $H(P) \leq c^{d_1+\dots+d_m}$ and an index of at least $(\frac12 - \eta)m$ at $(\alpha, \dots, \alpha)$.

*The index from below.* Apply @prop:drot-index-at-fractions with $t = (\frac12 - \eta)m$, with $\varepsilon$ and with $\eta$. Hypothesis 1 holds because the $p_h/q_h$ are solutions, hypothesis 2 by @lem:drot-degrees and step 5, and hypothesis 3 by step 4. So the index of $P$ at $r = (p_1/q_1, \dots, p_m/q_m)$ is at least
$$ \Bigl(\frac12 - \eta\Bigr)m - \frac{m(1 + \eta)^2}{2 + \varepsilon} = m\gamma > \frac{m\varepsilon}{40} \geq \frac\varepsilon{40} . $$

*The index from above.* Apply @thm:drot-roth-lemma. Hypothesis 1 holds by step 3, and hypotheses 2 and 3 by @lem:drot-degrees and step 4. For hypothesis 4, $H(P) \leq c^{d_1+\dots+d_m} \leq (c^2)^{d_1} \leq q_1^{\omega d_1}$ by @lem:drot-degrees and step 4. So the index of $P$ at $r$ is at most $10\,\omega^{2^{1-m}} = \frac\varepsilon{40}$.

The two bounds contradict each other. So @eq:drot-roth has only finitely many solutions.
:::

@fig:drot-two-bounds shows the numbers for $n = 3$ and $\varepsilon = 1$, where $m = 259$ is the least integer of step 2.

::: figure fig:drot-two-bounds {fig=t8-drot-two-bounds width=0.9}
The two bounds for the index of $P$ at $r = (p_1/q_1, \dots, p_m/q_m)$, for $n = 3$, $\varepsilon = 1$ and $m = 259$, on the scale from $0$ to $m$. The index at $(\alpha, \dots, \alpha)$ minus the loss of @prop:drot-index-at-fractions leaves at least $m\gamma = 6.59$. The bound $\frac\varepsilon{40}$ of Roth's lemma is at the left end, which the lower scale enlarges.
:::

::: pitfall pit:drot-order (The degrees after the fractions)
The degrees cannot come first: the solutions are not ours to choose, so only the degrees can be fitted to @eq:drot-balance. But $m$ and $\omega$ must come before the fractions, since step 5 uses $\omega$. The order $\varepsilon$, $m$, $\omega$, $q_1, \dots, q_m$, $d_1, \dots, d_m$, $P$ is forced.
:::

## What the proof does not give

If there is one solution with an enormous $q_1$, the proof needs $m - 1$ more solutions beyond it for a contradiction, and we cannot tell if they exist. So the proof gives no bound for the size of the solutions of @eq:drot-roth: it is not [[effective-bound|effective]], like the proof of Thue's theorem in Section 7.7.

::: remark rem:drot-ineffective (No computable bound)
On 2026-12-24, in the refereed literature that we know, no computable bound for the size of the solutions of @eq:drot-roth is known for any algebraic $\alpha$ of degree at least $3$ and small $\varepsilon$. A preprint of December 11, 2026 [@openai2026al], which is not refereed, claims an effective form of Vojta's truncated height conjecture over number fields, with a computable constant. On the line with the conjugates of $\alpha$ as marked points, such an inequality would give a computable constant in Roth's theorem. This consequence is our remark, not a statement of its abstract.
:::

The proof does bound the number of the solutions. A window $Q \leq q \leq Q^{2/\omega}$ has few of them, since they are far apart (@lem:dsie-gap), and $m - 1$ windows of this kind hold all solutions with large $q$ (@exr:drot-window). Davenport and Roth made this explicit.

::: theorem thm:drot-davenport-roth (Davenport and Roth) {lean="none: rests on Roth's theorem, which is not in Mathlib"}
Let $\alpha$ be a real algebraic number of degree $n \geq 2$, and let $0 < \varepsilon \leq 1$. The number of fractions $p/q$ in lowest terms with $q \geq 1$ that satisfy @eq:drot-roth is at most a number that can be computed from $\varepsilon$ and the minimal polynomial of $\alpha$.
:::

We do not prove this theorem [@davenportroth1955].

::: check chk:drot-proof
1. Find $m$ of step 2 for $\alpha = \sqrt2$ and $\varepsilon = 1$.
2. Why does step 5 need $q_{h+1}$ to be a solution, and not any large integer?
3. Which step of the proof would fail if @eq:drot-roth had only $m - 1$ solutions?
:::
