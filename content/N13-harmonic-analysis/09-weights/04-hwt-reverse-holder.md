---
title: Reverse Hölder
---

By Hölder's inequality the mean of $w$ over $Q$ is at most $\big( \frac{1}{|Q|} \int_Q w^{1+\varepsilon} \, dx \big)^{1/(1+\varepsilon)}$. For an $A_p$ weight the reverse inequality holds with a constant, for all cubes and one $\varepsilon > 0$. This is the **reverse Hölder property** of $w$. So an $A_p$ weight is a little better than locally integrable. This small gain is what we need for the strong bound.

::: theorem thm:hwt-reverse-holder (Reverse Hölder inequality) {lean="none: new; the stopping argument is not in Mathlib"}
Let $1 \le p < \infty$ and $w \in A_p$. Put $\eta = 1 - \frac{2^{-p}}{[w]_{A_p}}$ and define $\varepsilon > 0$ by $2^{(n+1) \varepsilon} = \eta^{-1/2}$. Then for each cube $Q$
$$ \Big( \frac{1}{|Q|} \int_Q w^{1 + \varepsilon} \, dx \Big)^{1/(1 + \varepsilon)} \le D \, w_Q , \qquad D = 2^{p + 2} \, [w]_{A_p} . $$ {#eq:hwt-reverse-holder}
:::

The proof uses stopping cubes for $w$ at the heights $\alpha_k = 2^{(n+1)k} w_Q$. They fill sets $U_0 \supseteq U_1 \supseteq \dots$ in $Q$. In each cube of $U_k$ the set $U_{k+1}$ takes at most half of the measure $dx$. By @eq:hwt-share it takes at most the share $\eta < 1$ of the measure $w \, dx$. So $w(U_k)$ decays like $\eta^k$. This beats the growth of $w^\varepsilon \approx \alpha_k^\varepsilon$, if $\varepsilon$ is small (@fig:hwt-stopping).

::: figure fig:hwt-stopping {fig=n13-hwt-stopping width=0.95}
The stopping cubes in the unit square for a weight that is a product of powers of the distances to two points. For a better view the heights are $\alpha_0 = w_Q$ and $\alpha_1 = 3 w_Q$. Left: the cubes of $U_0$. Right: the cubes of $U_1$ in the cubes of $U_0$. Each cube of $U_0$ keeps a large part that does not belong to $U_1$.
:::

::: proof
Let $\mathcal{D}(Q)$ be the family of $Q$, its $2^n$ children, their children, and so on. For $k \ge 0$ let $U_k$ be the union of the maximal cubes $Q_1, Q_2, \dots$ in $\mathcal{D}(Q)$ over which the mean of $w$ is above $\alpha_k$. The mean over $Q$ is $\alpha_0$, so $Q$ is not one of them, and each $Q_j$ has a parent in $\mathcal{D}(Q)$ with a mean at most $\alpha_k$. Hence
$$ \alpha_k < w_{Q_j} \le 2^n \alpha_k . $$ {#eq:hwt-stopping}
As in @eq:hmx-stopping-outside, $w \le \alpha_k$ almost everywhere on $Q \setminus U_k$.

*One step.* A stopping cube $R$ for $\alpha_{k+1}$ has $w_R > \alpha_k$. So it lies in one of the cubes $Q_j$ of $U_k$. For a fixed $j$ the sum over the cubes $R \subseteq Q_j$ gives
$$ |Q_j \cap U_{k+1}| = \sum_R |R| \le \frac{1}{\alpha_{k+1}} \int_{Q_j} w \, dx \le \frac{2^n \alpha_k}{\alpha_{k+1}} \, |Q_j| = \frac12 |Q_j| . $$
Let $E = Q_j \setminus U_{k+1}$. Then $|E| \ge \frac12 |Q_j|$, and @eq:hwt-share gives $w(E) \ge \frac{2^{-p}}{[w]_{A_p}} \, w(Q_j)$. So $w(Q_j \cap U_{k+1}) \le \eta \, w(Q_j)$. We sum over $j$. By induction
$$ |U_k| \le 2^{-k} |Q| , \qquad w(U_k) \le \eta^k \, w(Q) \qquad (k \ge 0) . $$ {#eq:hwt-decay}

*The sum.* The set $\bigcap_k U_k$ is a null set. On $Q \setminus U_0$ we have $w \le w_Q$, and on $U_k \setminus U_{k+1}$ we have $w \le \alpha_{k+1}$, almost everywhere. Hence
$$ \int_Q w^{1 + \varepsilon} \, dx \le w_Q^\varepsilon \, w(Q) + \sum_{k=0}^\infty \alpha_{k+1}^\varepsilon \, w(U_k) \le w_Q^\varepsilon \, w(Q) \Big( 1 + \sum_{k=0}^\infty 2^{(n+1)(k+1) \varepsilon} \eta^k \Big) . $$
By the choice of $\varepsilon$ the last sum is $\eta^{-1/2} \sum_k \eta^{k/2} = \frac{\eta^{-1/2}}{1 - \eta^{1/2}} \le \frac{2 \eta^{-1/2}}{1 - \eta}$. Here $\frac{1}{1 - \eta} = 2^p [w]_{A_p}$. As $p \ge 1$ and $[w]_{A_p} \ge 1$, we have $\eta \ge \frac12$. So the bracket is at most $1 + 2 \sqrt2 \cdot 2^p [w]_{A_p} \le 4 \cdot 2^p [w]_{A_p} = D$. We divide by $|Q|$ and find that the mean of $w^{1 + \varepsilon}$ is at most $D \, w_Q^{1 + \varepsilon}$. As $D \ge 1$, the root of order $1 + \varepsilon$ gives @eq:hwt-reverse-holder.
:::

The bound comes as an explicit series. So we never subtract an integral that could be infinite. The proof uses only @eq:hwt-share for sets with $|E| \ge \frac12 |Q|$. If we replace $[w]_{A_p}$ by a larger number $A$ in $\eta$, $\varepsilon$ and $D$, the proof still holds. So $\varepsilon$ and $D$ depend only on $n$, $p$ and an upper bound of $[w]_{A_p}$. All later constants have the same property.

## Muckenhoupt's theorem

::: theorem thm:hwt-muckenhoupt (Muckenhoupt's theorem) {lean="none: new; Mathlib has no weighted bound of a maximal function"}
Let $1 < p < \infty$ and let $w$ be a weight.

1. If $w \in A_p$, there is $q$ with $1 < q < p$ and $w \in A_q$.
2. There is a constant $C$ with $\lVert Mf \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)}$ for all $f \in L^p(w)$ if and only if $w \in A_p$.

For $w \in A_p$ we can choose $q$, a bound of $[w]_{A_q}$ and $C$ such that they depend only on $n$, $p$ and an upper bound of $[w]_{A_p}$.
:::

::: proof
*Part 1.* The dual weight $v = w^{1 - p'}$ is in $A_{p'}$ by @eq:hwt-dual. Let $\varepsilon$ and $D$ be the numbers of @thm:hwt-reverse-holder for $v$ and $p'$. Define $q$ by
$$ q - 1 = \frac{p - 1}{1 + \varepsilon} . $$
Then $1 < q < p$, and $w^{-1/(q-1)} = w^{-(1 + \varepsilon)/(p - 1)} = v^{1 + \varepsilon}$. So for each cube
$$ w_Q \Big( \frac{1}{|Q|} \int_Q w^{-1/(q-1)} \, dx \Big)^{q-1} = w_Q \Big( \frac{1}{|Q|} \int_Q v^{1 + \varepsilon} \, dx \Big)^{(p-1)/(1 + \varepsilon)} \le D^{p-1} \, w_Q \, (v_Q)^{p-1} . $$
Hence $[w]_{A_q} \le D^{p-1} [w]_{A_p}$.

*Part 2.* If $M$ is bounded on $L^p(w)$, Markov's inequality gives @eq:hwt-weak, and $w \in A_p$ by @thm:hwt-weak. Now let $w \in A_p$, and let $q$ be as in part 1. By @thm:hwt-weak, $M$ is of weak type $(q, q)$ for the measure $w \, dx$. Also $\lVert Mf \rVert_\infty \le \lVert f \rVert_\infty$, and $L^\infty(w) = L^\infty$. The operator $M$ is sublinear on $L^q(w) + L^\infty(w)$, where it has finite values almost everywhere. So @thm:hip-marcinkiewicz gives the bound on $L^p(w)$.
:::

The theorem is the complete answer to the question of Section 9.1. The two parts belong together: $M$ is bounded on $L^p(w)$ because $w$ has some room below $p$. The set of all $p$ with $w \in A_p$ is thus an open interval $(p_0, \infty)$ or, if it contains $1$, the interval $[1, \infty)$.

## The class $A_\infty$ and doubling

::: definition def:hwt-a-infinity ($A_\infty$ weight) {lean="none: new; Mathlib has no classes of weights"}
A weight is an **$A_\infty$ weight** if it is in $A_p$ for some $p$ with $1 \le p < \infty$.
:::

::: figure fig:hwt-classes {fig=n13-hwt-classes width=0.8}
The classes $A_1 \subset A_2 \subset A_\infty$ of weights on the line, with one weight in each part. The weight $e^x$ is in none of them.
:::

By @eq:hwt-share a set $E$ of small weight in $Q$ has a small share of $Q$. The reverse Hölder inequality gives the other direction. For $E \subseteq Q$ and $\theta = \frac{\varepsilon}{1 + \varepsilon}$, Hölder's inequality with the exponents $\frac1\theta$ and $1 + \varepsilon$ gives $w(E) \le |E|^\theta \big( \int_Q w^{1 + \varepsilon} \, dx \big)^{1/(1+\varepsilon)}$. So with $D$ of @eq:hwt-reverse-holder
$$ \frac{w(E)}{w(Q)} \le D \Big( \frac{|E|}{|Q|} \Big)^\theta \qquad (E \subseteq Q \text{ measurable}) . $$ {#eq:hwt-a-infinity}
Each $A_\infty$ weight satisfies this with some $D \ge 1$ and $\theta > 0$. Conversely, a weight that satisfies @eq:hwt-a-infinity for all cubes with fixed $D$ and $\theta > 0$ is an $A_\infty$ weight. We do not use this, and [@stein1993, Chapter V] has the proof.

::: definition def:hwt-doubling (Doubling measure) {lean="none: Mathlib has IsUnifLocDoublingMeasure, which asks for the bound at small radii only"}
A Radon measure $\mu \ne 0$ on $\mathbb{R}^n$ is a **doubling measure** if there is a constant $C$ with $\mu(2Q) \le C \mu(Q)$ for all cubes $Q$.
:::

Let $w \in A_p$. Then @eq:hwt-share for $Q \subset 2Q$ gives $w(2Q) \le 2^{np} [w]_{A_p} w(Q)$. So $w \, dx$ is doubling for each $A_\infty$ weight.

::: example ex:hwt-exponential (The weight $e^x$)
Let $Q = [c - r, c + r]$ and $w = e^x$. Then $w(Q) = e^c (e^r - e^{-r})$, and $\frac{w(2Q)}{w(Q)} = \frac{e^{2r} - e^{-2r}}{e^r - e^{-r}} = e^r + e^{-r}$. This has no bound for $r \to \infty$. So $e^x$ is not a doubling weight, and it is in no class $A_p$, though it is smooth and positive.
:::

A doubling measure need not come from an $A_\infty$ weight. There are doubling measures that have no density. There are also weights with a doubling measure that are in no $A_p$. Fefferman and Muckenhoupt gave an example [@feffermanmuckenhoupt1974].

The reverse Hölder property has a close relative for solutions of elliptic equations. There a gradient satisfies a reverse Hölder inequality with larger cubes on the right, and Gehring's lemma gives a higher exponent (N11, Chapter 7).

::: check chk:hwt-reverse-holder
1. The function $w = |x|^{-1/2}$ on the line is in $A_1$. For which $\varepsilon$ can the reverse Hölder inequality hold?
2. In the proof of @thm:hwt-reverse-holder, why do we take $2^{(n+1)k}$ and not $2^{nk}$ in $\alpha_k$?
3. Let $w \in A_3$ on the line. Is $M$ bounded on $L^4(w)$? Is it bounded on $L^{2.9}(w)$?
:::
