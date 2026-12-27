---
title: "The occupation times formula"
---

The local times of all levels together describe how the clock $\langle X \rangle$ is spent along the levels.

::: theorem thm:ltim-occupation (The occupation times formula)
Let $X$ be a continuous semimartingale. Almost surely, for all $t \ge 0$ and every Borel function $g \ge 0$ or bounded Borel $g$,
$$ \int_0^t g(X_s) \, d\langle X \rangle_s = \int_{\mathbb{R}} g(a) \, L^a_t \, da . $$ {#eq:ltim-occupation}
:::

::: proof
Let $g \ge 0$ be continuous with compact support, and $F(x) = \int_0^x \int_0^y g(u) \, du \, dy$. Then $F \in C^2$ is convex, $F'_- = F'$ and $\mu(da) = g(a) \, da$. Itô's formula (@thm:itof-ito) and @thm:ltim-ito-tanaka both hold almost surely for all $t$, and comparing them gives
$$ \frac12 \int_0^t g(X_s) \, d\langle X \rangle_s = \frac12 \int_{\mathbb{R}} g(a) \, L^a_t \, da \quad \text{for all } t . $$
Let $\mathcal{G}$ be the countable family of hat functions $g_{q,r}(x) = (1 - \lvert x - q \rvert/r)^+$ with rational $q$ and $r > 0$. There is a null set $N$ such that off $N$ the identity holds for all $g \in \mathcal{G}$ and all $t$.

Fix $\omega \notin N$ and $t$, and compare the measures $\nu_1(E) = \int_0^t \mathbf{1}_E(X_s) \, d\langle X \rangle_s$ and $\nu_2(E) = \int_E L^a_t \, da$ on $\mathbb{R}$. For rational $c < d$ and $m \ge 1$, the hats of width $r = (d - c)/2^m$ centred at $c + jr$, $j = 1, \ldots, 2^m - 1$, add up to a trapezoid that is $1$ on $[c + r, d - r]$ and $0$ outside $(c, d)$. As $m$ grows these trapezoids increase to $\mathbf{1}_{(c, d)}$. By monotone convergence (@thm:mct-monotone), $\nu_1((c, d)) = \nu_2((c, d))$. Letting $(c, d)$ increase to $\mathbb{R}$, $\nu_2(\mathbb{R}) = \nu_1(\mathbb{R}) = \langle X \rangle_t < \infty$. The open intervals with rational ends form a π-system that generates the Borel sets, so $\nu_1 = \nu_2$ by @thm:salg-pi-lambda. This is @eq:ltim-occupation for indicators, and so for simple functions, for Borel $g \ge 0$ by monotone convergence, and for bounded Borel $g$ by splitting $g = g^+ - g^-$.
:::

We call @eq:ltim-occupation the **occupation times formula**. Two consequences come at once. With $g = \mathbf{1}_{\{a\}}$, the right side is $0$, so
$$ \int_0^t \mathbf{1}\{X_s = a\} \, d\langle X \rangle_s = 0 . $$ {#eq:ltim-level-set}
So the local martingale $\int \mathbf{1}\{X_s = a\} \, dM_s$ has the bracket $0$ and vanishes, by @cor:qvs-bracket-zero. Changing the value of $\operatorname{sgn}$ at $0$ changes $\int \operatorname{sgn}(X - a) \, dX$ only by a multiple of $\int \mathbf{1}\{X = a\} \, dA$. For a local martingale the convention does not matter at all; for a process with a drift it can (Section 9.5).

For Brownian motion $\langle B \rangle_t = t$, and @eq:ltim-occupation says that $a \mapsto L^a_t$ is a density of the occupation measure, the time spent in each Borel set $E$ up to $t$:
$$ \int_0^t \mathbf{1}_E(B_s) \, ds = \int_E L^a_t \, da . $$
@fig:ltim-density shows this density for the path of @ex:ltim-one-path. With $g = 1$, $\int L^a_t \, da = t$. On the grid, the sums of @alg:ltim-tanaka at the levels $a = 0.01 j$ give $\sum_j L^a_1 \cdot 0.01 = 0.9970$, against $1$. By Fubini's theorem (@thm:fub-fubini), $\int \mathbb{E} L^a_t \, da = t$ as well. With $g = \mathbf{1}_{(a - \varepsilon, a + \varepsilon)}$, the band estimate of Section 9.1 is an average of local times:
$$ \frac{1}{2 \varepsilon} \int_0^t \mathbf{1}\{\lvert B_s - a \rvert < \varepsilon\} \, ds = \frac{1}{2 \varepsilon} \int_{a - \varepsilon}^{a + \varepsilon} L^b_t \, db . $$ {#eq:ltim-band-average}
It tends to $L^a_t$ as $\varepsilon \to 0$ if $b \mapsto L^b_t$ is continuous at $a$. That is the subject of the next section.

::: figure fig:ltim-density {fig=p6-ltim-density width=0.75}
The local times $a \mapsto L^a_1$ of the path of @ex:ltim-one-path at the levels $a = 0.01 j$ (solid), and the time that the path spends in each interval of length $0.05$, divided by $0.05$ (steps). The largest local time is $2.0199$, at $a = -0.15$.
:::

::: check chk:ltim-occupation
1. Let $\sigma > 0$ and $X = \sigma B$. Use @eq:ltim-occupation for $X$ and for $B$ to show that $L^a_t(\sigma B) = \sigma L^{a/\sigma}_t(B)$ for almost every $a$. Check it with Tanaka's formula.
2. Let $C \subset \mathbb{R}$ be the Cantor set. How much time does $B$ spend in $C$?
:::
