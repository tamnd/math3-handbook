---
title: "The multiplier theorem of Marcinkiewicz"
---

A symbol with infinite variation can still be a multiplier if the variation is spread over the octaves. In each octave we use the argument of the last section, and the sharp pieces of Littlewood and Paley join the octaves. The pieces are almost independent of each other, so the constants of the octaves do not add up.

::: theorem thm:hml-marcinkiewicz (Marcinkiewicz) {lean="none: new; Mathlib has no Littlewood-Paley theory"}
Let $1 < p < \infty$. Let $m$ be a function on $\mathbb{R}$ and $A \ge 0$ such that $|m| \le A$, and such that the variation of $m$ over each of the intervals $[2^j, 2^{j+1}]$ and $[-2^{j+1}, -2^j]$, $j \in \mathbb{Z}$, is at most $A$. Then $m \in \mathcal{M}_p(\mathbb{R})$ and
$$ \lVert m \rVert_{\mathcal{M}_p} \le C_p A , $$ {#eq:hml-marcinkiewicz}
where $C_p$ depends only on $p$.
:::

This is the **Marcinkiewicz multiplier theorem**. @fig:hml-variation shows a symbol that satisfies it, although its variation over $[0, 1]$ is infinite. In the proof we write $m$ on one octave as a sum of cuts at points $t_i$, with the coefficients $\delta_i$. The sum of the $|\delta_i|$ is at most $A$, but their number is not bounded. We use the Cauchy-Schwarz inequality with the weights $|\delta_i|$, so that only the sum enters.

::: figure fig:hml-variation {fig=n13-hml-variation width=0.9}
The symbol $m(\xi) = 2 - 2^{-j} \xi$ for $2^j \le \xi < 2^{j+1}$, $j \in \mathbb{Z}$. In each octave it falls from $1$ to $0$ and then jumps to $1$. So its variation over $[2^j, 2^{j+1}]$ is $2$, and over $[2^{-k}, 1]$ it is $2k$.
:::

::: proof
*Preparation.* The function $m$ is the sum of $m 1_{(0, \infty)}$ and $m 1_{(-\infty, 0)}$ almost everywhere, and the reflection $\xi \mapsto -\xi$ keeps norms by rule 4. So we may assume that $m(\xi) = 0$ for $\xi \le 0$. For an interval $I$ let $S_I$ be the operator with the symbol $1_I$. Let $I_j = [2^j, 2^{j+1})$.

*Simple symbols.* Let $k \ge 1$. For $|j| \le k$ divide $I_j$ by the points $t_{j,i} = 2^j (1 + i 2^{-k})$, $0 \le i \le 2^k$, into $2^k$ equal parts. Let $m_k(\xi) = m(t_{j,i})$ for $t_{j,i} \le \xi < t_{j,i+1}$, and $m_k = 0$ outside these $I_j$. As in the proof of @prop:hml-bounded-variation, $m_k \to m$ almost everywhere. By rule 5 it is enough to bound $\lVert m_k \rVert_{\mathcal{M}_p}$ by $C_p A$ with $C_p$ independent of $k$.

*One octave.* Let $\delta_{j,0} = m(2^j)$ and $J_{j,0} = I_j$. For $1 \le i < 2^k$ let $\delta_{j,i} = m(t_{j,i}) - m(t_{j,i-1})$ and $J_{j,i} = [t_{j,i}, 2^{j+1})$. On $I_j$ we have
$$ m_k = \sum_i \delta_{j,i} \, 1_{J_{j,i}} , \qquad \sum_i |\delta_{j,i}| \le |m(2^j)| + A \le 2A . $$ {#eq:hml-steps}
Let $f \in L^2 \cap L^p$, $f_j = S_{I_j} f$ and $g_j = S_{I_j} T_{m_k} f$. Since $J_{j,i} \subset I_j$, we have $g_j = \sum_i \delta_{j,i} S_{J_{j,i}} f_j$. By the Cauchy-Schwarz inequality
$$ |g_j|^2 \le \Big( \sum_i |\delta_{j,i}| \Big) \sum_i |\delta_{j,i}| \, |S_{J_{j,i}} f_j|^2 \le 2A \sum_i \big| S_{J_{j,i}} \big( |\delta_{j,i}|^{1/2} f_j \big) \big|^2 . $$ {#eq:hml-weights}

*All octaves.* The pairs $(j, i)$ form a finite list. @lem:hlp-intervals for the intervals $J_{j,i}$ and the functions $|\delta_{j,i}|^{1/2} f_j$ gives
$$ \Big\lVert \Big( \sum_j |g_j|^2 \Big)^{1/2} \Big\rVert_p \le (2A)^{1/2} C \Big\lVert \Big( \sum_j \sum_i |\delta_{j,i}| \, |f_j|^2 \Big)^{1/2} \Big\rVert_p \le 2AC \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p , $$
where $C$ depends only on $p$. Let $F = S_{(0, \infty)} f$. With the operators $D_j$ of @thm:hlp-sharp we have $D_j F = f_j$ and $D_j T_{m_k} f = g_j$ for $|j| \le k$, and $D_j T_{m_k} f = 0$ for $|j| > k$. The upper bound of that theorem for $F$, its lower bound for $T_{m_k} f$ and @prop:hml-polygon give
$$ \lVert T_{m_k} f \rVert_p \le C \Big\lVert \Big( \sum_j |g_j|^2 \Big)^{1/2} \Big\rVert_p \le CA \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p \le CA \lVert F \rVert_p \le CA \lVert f \rVert_p . $$
None of the constants depends on $k$.
:::

If $m$ has a continuous derivative for $\xi \ne 0$, then its variation over $[2^j, 2^{j+1}]$ is $\int_{2^j}^{2^{j+1}} |m'| \, d\xi$. So the condition holds if
$$ |m(\xi)| \le A , \qquad |\xi \, m'(\xi)| \le A \qquad (\xi \ne 0) , $$ {#eq:hml-line-condition}
because then the integral is at most $A \log 2$.

::: example ex:hml-marcinkiewicz (Four symbols on the line)
1. *Signs.* Let $m = \varepsilon_j$ for $2^j \le |\xi| < 2^{j+1}$, with any $\varepsilon_j \in \{1, -1\}$. The variation over a closed octave is at most $2$, for the jump at its end. So all these symbols have norms below one constant $C_p$. The theorem contains the upper bound that we used for the pieces.
2. *Imaginary powers.* Let $m(\xi) = |\xi|^{is}$ with $s \in \mathbb{R}$. Then $|m| = 1$ and $|\xi m'(\xi)| = |s|$. So the norm is at most $C_p (1 + |s|)$.
3. *Smooth cuts.* Let $m(\xi) = \frac{1}{1 + \xi^2}$. The variation over $\mathbb{R}$ is $2$, so @prop:hml-bounded-variation is enough.
4. *A chirp.* Let $m(\xi) = e^{i\xi^2}$. Then $|\xi m'(\xi)| = 2\xi^2$, which has no bound. The theorem says nothing, and by @prop:hml-chirp the symbol is not a multiplier for $p \ne 2$.
:::

The condition is not necessary: the symbol $e^{i|\xi|}$ of @ex:hml-wave does not satisfy it. But like the norm it is invariant under dilations. A bound on $|m|$ and $|m'|$ is not, and it is not enough. Suppose that $|m|, |m'| \le 1$ implies $\lVert m \rVert_{\mathcal{M}_p} \le C$. By rule 4 we can replace $m(\xi)$ by $m(\xi / t)$ with a large $t$. So $\lVert m \rVert_{\mathcal{M}_p} \le C$ holds if $|m| \le 1$ and $m'$ has any bound. We can then multiply $e^{i\xi^2}$ by smooth cuts $\chi(\xi / R)$, let $R \to \infty$ and use rule 5. This contradicts @prop:hml-chirp for $p \ne 2$.

::: check chk:hml-marcinkiewicz
1. Does $m(\xi) = \sin(\log |\xi|)$ satisfy the condition of the theorem? Does $m(\xi) = \sin \xi$?
2. Where does the proof use that the number of points $t_{j,i}$ does not enter?
3. For which $a \in \mathbb{R}$ does $m(\xi) = |\xi|^a$ for $|\xi| \le 1$, $m(\xi) = 1$ for $|\xi| > 1$, satisfy the condition?
:::
