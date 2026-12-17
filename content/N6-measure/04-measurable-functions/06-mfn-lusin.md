---
title: Lusin's theorem
---

A measurable function can be discontinuous at every point. Lusin's theorem says that it is still continuous on a closed set whose complement has small measure. It is the second of the claims that measurable functions are nearly nice, after Egorov's theorem.

## A worked case

The Dirichlet function $\mathbf{1}_{\mathbb{Q}}$ is discontinuous at each point of $\mathbb{R}$. List the rationals as $q_1, q_2, \dots$, fix $\varepsilon > 0$, and let $U = \bigcup_k (q_k - \varepsilon 2^{-k-1}, q_k + \varepsilon 2^{-k-1})$. This open set contains $\mathbb{Q}$, and $m(U) \le \sum_k \varepsilon 2^{-k} = \varepsilon$. The set $F = \mathbb{R} \setminus U$ is closed and contains no rational, so $\mathbf{1}_{\mathbb{Q}} = 0$ on $F$. The restriction of $\mathbf{1}_{\mathbb{Q}}$ to $F$ is the constant $0$, a continuous function on $F$.

The restriction is continuous as a function on $F$. This does not make $\mathbf{1}_{\mathbb{Q}}$ continuous at the points of $F$, since near each point of $F$ there are rationals in $U$.

@fig:mfn-lusin shows the theorem for a function with two jumps. Remove small open intervals around the jumps. On the closed set that remains, the function is continuous, and a continuous function on all of $[0, 1]$ agrees with it there.

::: figure fig:mfn-lusin {fig=n6-mfn-lusin width=0.8}
The step function $f = \frac12 \mathbf{1}_{[1/3, 2/3)} + \mathbf{1}_{[2/3, 1]}$ on $[0, 1]$ with small open intervals of length $0.06$ around its jumps, shaded. On the closed set $F$ that remains, $f$ is continuous, drawn thick. The dashed function $g$ is continuous on $[0, 1]$, equal to $f$ on $F$, and linear across the two gaps.
:::

## The theorem

::: theorem thm:mfn-lusin (Lusin)
Let $f : \mathbb{R} \to \mathbb{R}$ be Lebesgue measurable and let $\varepsilon > 0$. There is a closed set $F \subseteq \mathbb{R}$ with $m(\mathbb{R} \setminus F) < \varepsilon$ such that the restriction of $f$ to $F$ is continuous. There is also a continuous $g : \mathbb{R} \to \mathbb{R}$ with $g = f$ on $F$.
:::

::: proof
Step 1: simple functions. Let $f = \sum_{i=1}^k a_i \mathbf{1}_{A_i}$ in standard form. By statement 4 of @thm:omeas-regularity there are closed sets $F_i \subseteq A_i$ with $m(A_i \setminus F_i) < \varepsilon / k$. Let $F = F_1 \cup \dots \cup F_k$, a closed set. Its complement is the union of the sets $A_i \setminus F_i$, so $m(\mathbb{R} \setminus F) < \varepsilon$. The sets $F_i$ are disjoint and closed. So each $F_i$ is open in $F$, since its complement in $F$ is the closed set $\bigcup_{j \ne i} F_j$. The function $f$ is constant on each $F_i$, so $f$ is continuous on $F$.

Step 2: the restriction. Let $h = \arctan \circ f$, a measurable function with values in $(-\frac{\pi}{2}, \frac{\pi}{2})$. Apply @thm:mfn-simple-approx to $h + \frac{\pi}{2}$, which is bounded by $\pi$. This gives simple functions $\psi_n$ with $\psi_n \to h$ uniformly on $\mathbb{R}$. By step 1 there are closed sets $G_n$ with $m(\mathbb{R} \setminus G_n) < \varepsilon 2^{-n}$ on which $\psi_n$ is continuous. Let $F = \bigcap_n G_n$, a closed set with $m(\mathbb{R} \setminus F) < \sum_n \varepsilon 2^{-n} = \varepsilon$. On $F$ each $\psi_n$ is continuous, and $\psi_n \to h$ uniformly. A uniform limit of continuous functions is continuous, so $h$ is continuous on $F$, and so is $f = \tan \circ h$.

Step 3: the extension. The real line is a metric space, so it is normal, and $F$ is closed. By @thm:ury-tietze-unbounded the continuous function $f|_F$ has a continuous extension $g : \mathbb{R} \to \mathbb{R}$.
:::

On $\mathbb{R}$ step 3 needs no general theorem. The complement of $F$ is a countable union of disjoint open intervals, and we can join the values of $f$ at the ends of each bounded interval by a line, as in @fig:mfn-lusin. On an unbounded interval we use a constant. The same proof works on $\mathbb{R}^n$ once Lebesgue measure there has the regularity of @thm:omeas-regularity.

Lusin's theorem with Egorov's theorem gives the three principles that J. E. Littlewood stated: every measurable set is nearly a finite union of intervals (Chapter 3), every measurable function is nearly continuous, and every convergent sequence of measurable functions is nearly uniformly convergent.

::: check chk:mfn-lusin
1. Let $f = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$. Find a closed set $F$ with $m(\mathbb{R} \setminus F) < 0.01$ on which $f$ is continuous, and a continuous $g$ with $g = f$ on $F$.
2. Can we ask for $m(\mathbb{R} \setminus F) = 0$ in the theorem? Look at $f = \mathbf{1}_{[0, \infty)}$.
:::
