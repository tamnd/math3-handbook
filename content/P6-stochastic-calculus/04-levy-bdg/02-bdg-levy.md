---
title: "Lévy's characterization"
---

An $(\mathcal{F}_t)$ Brownian motion $B$ in $\mathbb{R}^d$ gives continuous martingales $B^1, \dots, B^d$ with $B_0 = 0$ and $\langle B^i, B^j \rangle_t = \delta_{ij} t$: the processes $B^i$ and $(B^i)^2 - t$ are martingales by @prop:brown-martingales. For $i \ne j$, the product $B^i B^j$ is a martingale too, because the two factors are independent. The theorem of this section is the converse. No hypothesis on the laws is needed, only continuity and the brackets.

::: theorem thm:bdg-levy (Lévy's characterization)
Let $M = (M^1, \dots, M^d)$, where $M^1, \dots, M^d$ are continuous local martingales with $M_0 = 0$ and
$$ \langle M^i, M^j \rangle_t = \delta_{ij} \, t \qquad \text{for all } t \ge 0 \text{ and } i, j \le d . $$ {#eq:bdg-levy-brackets}
Then $M$ is an $(\mathcal{F}_t)$ Brownian motion in $\mathbb{R}^d$.
:::

::: proof
Fix $u \in \mathbb{R}^d$ and put $f(t, x) = \exp(i \, u \cdot x + \frac12 \lvert u \rvert^2 t)$ for $t \ge 0$ and $x \in \mathbb{R}^d$. Its real and imaginary parts are in $C^{1,2}$, with $\partial_t f = \frac12 \lvert u \rvert^2 f$, $\partial_j f = i u_j f$ and $\partial_{jk} f = -u_j u_k f$. @cor:itof-time, applied to the two parts, and @eq:bdg-levy-brackets give
$$ f(t, M_t) = 1 + \sum_{j=1}^d \int_0^t i u_j f(s, M_s) \, dM^j_s + \int_0^t \frac{\lvert u \rvert^2}{2} f(s, M_s) \, ds - \frac12 \sum_{j=1}^d u_j^2 \int_0^t f(s, M_s) \, ds . $$
The last two terms cancel. So the real and imaginary parts of $X_t = f(t, M_t)$ are continuous local martingales. For a fixed $T$ we have $\lvert X^T_t \rvert = e^{\lvert u \rvert^2 (t \wedge T)/2} \le e^{\lvert u \rvert^2 T/2}$, so the parts of $X^T$ are martingales by @prop:qvs-supermartingale. For $s < t \le T$ the martingale property, divided by $X_s$, reads
$$ \mathbb{E} \bigl[ e^{i u \cdot (M_t - M_s)} \bigm| \mathcal{F}_s \bigr] = e^{-\lvert u \rvert^2 (t - s)/2} . $$ {#eq:bdg-levy-chf}
Let $A \in \mathcal{F}_s$ with $\mathbb{P}(A) > 0$. Multiply @eq:bdg-levy-chf by $\mathbf{1}_A$ and take the mean: under $\mathbb{P}(\cdot \mid A)$, the increment $M_t - M_s$ has the characteristic function $e^{-\lvert u \rvert^2 (t - s)/2}$ of the normal law $\gamma_{t - s}$ with mean $0$ and covariance $(t - s) I$. By @prop:chf-vector-uniqueness,
$$ \mathbb{P}(A \cap \{M_t - M_s \in C\}) = \mathbb{P}(A) \, \gamma_{t - s}(C) $$
for each Borel set $C \subseteq \mathbb{R}^d$. With $A = \Omega$ this gives the law of the increment, and then it says that $M_t - M_s$ is independent of $\mathcal{F}_s$.

Now let $0 = t_0 < t_1 < \dots < t_n$. The increment $M_{t_n} - M_{t_{n-1}}$ is independent of $\mathcal{F}_{t_{n-1}}$, which contains the earlier increments, so by induction on $n$ the increments are independent, with the laws $\gamma_{t_k - t_{k-1}}$. So the $nd$ coordinates of the increments are independent normal variables, and the variable $M^j_{t_k} - M^j_{t_{k-1}}$ has the variance $t_k - t_{k-1}$. Hence each $M^j$ is a Gaussian process with the mean $0$ and the covariance $\min(s, t)$, and it has continuous paths: it is a Brownian motion (@def:brown-brownian). The vectors $(M^j_{t_1}, \dots, M^j_{t_n})$ for $j = 1, \dots, d$ are functions of disjoint groups of independent coordinates, so they are independent. Since the finite-dimensional laws determine the law of a process, $M^1, \dots, M^d$ are independent, and $M$ is a Brownian motion in $\mathbb{R}^d$ (@def:bmc-brownian-rd). It is an $(\mathcal{F}_t)$ Brownian motion by the independence shown above.
:::

The theorem is **Lévy's characterization of Brownian motion**. For $d = 1$ it reads: a continuous local martingale $M$ with $M_0 = 0$ is a Brownian motion if and only if $M_t^2 - t$ is a local martingale. Indeed, $M_t^2 - t$ is a local martingale exactly when $\langle M \rangle_t = t$, by the uniqueness of the bracket (@thm:qvs-bracket), and a Brownian motion has this property by @prop:brown-martingales. Continuity cannot be dropped: the compensated Poisson process $N_t - t$ is a martingale, and so is $(N_t - t)^2 - t$ (@prop:qvs-poisson-brackets), but its paths jump (@exr:bdg-poisson).

::: example ex:bdg-sgn-bm (The sign integral is a Brownian motion)
The process $Y$ of @eq:bdg-sgn is a continuous local martingale with $Y_0 = 0$ and $\langle Y \rangle_t = t$. By @thm:bdg-levy it is an $(\mathcal{F}_t)$ Brownian motion. This answers the first question of Section 4.1 and explains @fig:bdg-histogram: $Y_1$ is a standard normal variable. The process $Y$ of @ex:itoi-sign is $Y$ stopped at $T$. The pair $(B, Y)$ is not a Brownian motion in $\mathbb{R}^2$, since $\langle B, Y \rangle_t = \int_0^t \operatorname{sgn}(B_s) \, ds$ is not $0$ (@exr:bdg-sgn-pair).
:::

::: example ex:bdg-bessel-w (The Brownian motion of a Bessel process)
Let $B$ be a Brownian motion in $\mathbb{R}^d$ from $x \ne 0$, with $d \ge 2$. The process $W$ of @eq:itof-bessel is a continuous local martingale with $W_0 = 0$ and $\langle W \rangle_t = t$. By @thm:bdg-levy it is a Brownian motion. So the Bessel process $R = \lvert B \rvert$ solves $dR_t = dW_t + \frac{d - 1}{2 R_t} \, dt$ with a real Brownian motion $W$, as Chapter 3 announced.
:::

The same argument proves that rotations preserve Brownian motion. If $Q$ is an orthogonal $d \times d$ matrix and $B$ a Brownian motion in $\mathbb{R}^d$, then $QB$ has the components $\sum_k Q_{ik} B^k$ and the brackets $\sum_k Q_{ik} Q_{jk} t = \delta_{ij} t$. So $QB$ is a Brownian motion, which is @prop:bmc-rotation (@exr:bdg-rotation).

::: check chk:bdg-levy
1. Let $B^1, B^2$ be independent Brownian motions. Is $M = B^1 \cos \theta + B^2 \sin \theta$ a Brownian motion for a fixed $\theta$? Is it one for $\theta = B^1_1$?
2. The process $M_t = B_{2t}/\sqrt{2}$ is a Brownian motion. Is it a local martingale for the filtration $(\mathcal{F}_t)$ of $B$?
:::
