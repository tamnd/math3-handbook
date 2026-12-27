---
title: "Continuity in the level"
---

For Brownian motion the local times can be chosen continuous in both variables. Then the band estimates converge at every level and every time at once.

::: theorem thm:ltim-trotter (Trotter's theorem)
Let $B$ be an $(\mathcal{F}_t)$ Brownian motion from $0$. There is a version of $(L^a_t)$ such that $(a, t) \mapsto L^a_t$ is continuous on $\mathbb{R} \times [0, \infty)$ and, for every $T > 0$, $n$ and $\gamma < \frac12$, Hölder continuous of order $\gamma$ in $a \in [-n, n]$, uniformly in $t \le T$. For this version, almost surely, for all $a$ and $t$,
$$ L^a_t = \lim_{\varepsilon \to 0} \frac{1}{2 \varepsilon} \int_0^t \mathbf{1}\{\lvert B_s - a \rvert < \varepsilon\} \, ds . $$ {#eq:ltim-band-limit}
:::

::: proof
By @eq:ltim-tanaka, $L^a_t = \lvert B_t - a \rvert - \lvert a \rvert - I^a_t$ with $I^a_t = \int_0^t \operatorname{sgn}(B_s - a) \, dB_s$. The first two terms are continuous in $(a, t)$, so it suffices to find a continuous version of $(a, t) \mapsto I^a_t$. Fix $T$ and an integer $m \ge 2$.

*Step 1: a moment bound.* For $a < b$, $\operatorname{sgn}(x - a) - \operatorname{sgn}(x - b) = 2 \cdot \mathbf{1}\{a < x \le b\}$, so $I^a - I^b = 2 \int \mathbf{1}\{a < B_s \le b\} \, dB_s$. This is a continuous martingale with the bracket $4 \int_0^t \mathbf{1}\{a < B_s \le b\} \, ds$. The inequality of Burkholder, Davis and Gundy (@thm:bdg-bdg) with $p = 2m$ and the occupation times formula give
$$ \mathbb{E} \sup_{t \le T} \lvert I^a_t - I^b_t \rvert^{2m} \le C_{2m} 4^m \, \mathbb{E} \Big( \int_0^T \mathbf{1}\{a < B_s \le b\} \, ds \Big)^m = C_{2m} 4^m \, \mathbb{E} \Big( \int_a^b L^c_T \, dc \Big)^m . $$
By Jensen's inequality for the average over $[a, b]$, $(\int_a^b L^c_T \, dc)^m \le (b - a)^{m-1} \int_a^b (L^c_T)^m \, dc$. By Tanaka's formula, $L^c_T \le \lvert B_T \rvert + \lvert I^c_T \rvert$, since $\lvert B_T - c \rvert - \lvert c \rvert \le \lvert B_T \rvert$. The process $I^c$ is a continuous local martingale with the bracket $t$, so it is a Brownian motion by @thm:bdg-levy, as in @ex:bdg-sgn-bm. So $\mathbb{E} (L^c_T)^m \le 2^{m-1} (\mathbb{E} \lvert B_T \rvert^m + \mathbb{E} \lvert I^c_T \rvert^m) = 2^m T^{m/2} \, \mathbb{E} \lvert Z \rvert^m$ for a standard normal $Z$. With Fubini's theorem,
$$ \mathbb{E} \sup_{t \le T} \lvert I^a_t - I^b_t \rvert^{2m} \le C \, \lvert b - a \rvert^m , \qquad C = C_{2m} 8^m T^{m/2} \, \mathbb{E} \lvert Z \rvert^m . $$ {#eq:ltim-moment}

*Step 2: a continuous version.* Regard $a \mapsto Y_a = (I^a_t)_{t \le T}$ as a process indexed by $a \in [-n, n]$ with values in the space $C[0, T]$ with the norm $\lVert y \rVert = \sup_{t \le T} \lvert y(t) \rvert$. Then @eq:ltim-moment reads $\mathbb{E} \lVert Y_a - Y_b \rVert^{2m} \le C \lvert a - b \rvert^{1 + (m - 1)}$. The proof of @thm:bmc-kolmogorov-chentsov uses only the triangle inequality and the completeness of the values, so it applies to processes with values in the Banach space $C[0, T]$. In Step 1 of that proof $\lvert \cdot \rvert$ becomes the norm $\lVert \cdot \rVert$, and Step 2 is the triangle inequality. In Step 3 the extension from the dyadic points uses the completeness of $C[0, T]$. The norm $\lVert Y_a - Y_b \rVert$ is measurable because it is a supremum over rational $t$. The index set $[-n, n]$ is moved to $[0, 2n]$ by $a \mapsto a + n$. The theorem gives a version $\tilde Y$ that is Hölder continuous in $a$ of every order $\gamma < (m - 1)/(2m)$, for the norm of $C[0, T]$. Since $m$ is arbitrary, every $\gamma < \frac12$ occurs. Each $\tilde Y_a$ is a continuous function of $t$, and $a \mapsto \tilde Y_a$ is continuous in the supremum norm, so $(a, t) \mapsto \tilde Y_a(t)$ is continuous on $[-n, n] \times [0, T]$. The versions for different $n$ and $T$ agree almost surely at rational $a$, hence everywhere by continuity, and together they give a continuous version $\tilde I$ on $\mathbb{R} \times [0, \infty)$. Put $\tilde L^a_t = \lvert B_t - a \rvert - \lvert a \rvert - \tilde I^a_t$. For each $a$, $\tilde L^a$ and $L^a$ are indistinguishable.

*Step 3: the band limit.* For each $t$, $\tilde L^a_t$ and the version of @lem:ltim-measurable agree almost surely for each $a$, so by Fubini's theorem they agree for almost every $a$, almost surely. So the occupation times formula holds for $\tilde L$ at all rational $t$. For $g \ge 0$ both of its sides increase in $t$ and the left side is continuous, so it holds for all $t$. Then @eq:ltim-band-average holds for $\tilde L$, for all $a$, $t$ and $\varepsilon$. Its right side tends to $\tilde L^a_t$ as $\varepsilon \to 0$ by continuity in the level.
:::

From now on, $L^a_t$ is this continuous version for Brownian motion. @fig:ltim-surface shows the profiles $a \mapsto L^a_t$ of one path at four times. Each one is continuous, as the theorem says, and they increase with $t$.

For a general continuous semimartingale the local time need not be continuous in the level. There is a version that is continuous in $t$ and right continuous with left limits in $a$, with the jumps
$$ L^a_t - L^{a-}_t = 2 \int_0^t \mathbf{1}\{X_s = a\} \, dA_s ; $$
we state this without proof [@revuzyor1999, Chapter VI]. For example, $X = \lvert B \rvert$ has the decomposition $X = W + L^0(B)$ by @eq:ltim-tanaka, with $W = \int \operatorname{sgn}(B) \, dB$. Its local times at levels $a < 0$ are $0$, since $X \ge 0$, and its local time at $0$ is $2 \int_0^t \mathbf{1}\{\lvert B_s \rvert = 0\} \, dL^0_s(B) = 2 L^0_t(B)$. @exr:ltim-abs-local-time proves this directly.

::: check chk:ltim-continuity
1. The bound @eq:ltim-moment with $m = 1$ is also true. Why is it not enough for @thm:bmc-kolmogorov-chentsov?
2. Show that $L^a_1 = 0$ for every $a \ge \max_{s \le 1} B_s$, for the continuous version.
:::
