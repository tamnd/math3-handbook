---
title: Cramér's theorem
---

The upper bound of @thm:ldev-upper has a matching lower bound, and together they say that $\frac1n \log \mathbb{P}(S_n/n \in A)$ tends to $-\inf_A I$ for nice sets $A$. This section proves it by tilting, first for the coin and then for every law with a finite moment generating function.

## The lower bound for a coin

Return to @eq:ldev-coin-tilt, with $\theta = \log 1.5$ and $I = I(0.6)$. Fix $\delta > 0$, and look only at the window $0.6n \le S_n < (0.6 + \delta) n$. There
$$ W = e^{-\theta S_n + n\Lambda(\theta)} = e^{-nI} \, e^{-\theta (S_n - 0.6n)} \ge e^{-nI} \, e^{-\theta\delta n} , $$
and so
$$ \mathbb{P}(S_n \ge 0.6n) \ge e^{-n(I + \theta\delta)} \, \mathbb{P}_\theta\big(0.6n \le S_n < (0.6 + \delta) n\big) . $$ {#eq:ldev-window}
Under $\mathbb{P}_\theta$ the tosses have the mean $0.6$ and the variance $0.24$. By the central limit theorem (@thm:chf-clt), the window probability tends to $\frac12$: it is the probability that $(S_n - 0.6n)/\sqrt{0.24 n}$ lies in $[0, \delta\sqrt{n/0.24})$. For $\delta = 0.05$ the Go program gives $0.36383$ at $n = 100$ and $0.51308$ at $n = 1000$. Take $\frac1n \log$ of @eq:ldev-window:
$$ \liminf_{n \to \infty} \frac1n \log \mathbb{P}(S_n \ge 0.6n) \ge -I - \theta\delta . $$
This holds for each $\delta > 0$, so the left side is at least $-I$, and @eq:ldev-coin-limit follows again without any counting.

@fig:ldev-proof shows the idea. The fair law at a point $k$ is the tilted law at $k$ times the weight $W(k)$. Near $k = 60$ the tilted law is large, and the weight is $e^{-nI}$ up to the factor $e^{-\theta(k - 60)}$, which is close to $1$ in a narrow window.

::: figure fig:ldev-proof {fig=p3-ldev-proof width=1.0 panels=2}
The lower bound by tilting, for $n = 100$ tosses and $x = 0.6$. (a) The law of $S_n$ under the fair coin (dots) and under the tilted coin with the head probability $0.6$ (circles); the shaded window $60 \le k < 65$ holds the mass $0.364$ of the tilted law. (b) On a $\log_{10}$ scale, the fair law (dots) is the sum of the tilted law (circles) and the weight $\log_{10} W(k)$ (line), which is $-nI(0.6)/\log 10 = -0.874$ at $k = 60$.
:::

## The large deviation principle

Single points are too small for a general statement: if $X$ has a density, then $\mathbb{P}(S_n/n = x) = 0$ for each $x$. So the statement uses closed sets for the upper bound and open sets for the lower bound.

::: definition def:ldev-ldp (Large deviation principle)
Let $I : \mathbb{R} \to [0, \infty]$ be lower semicontinuous. Probabilities $\nu_1, \nu_2, \ldots$ on $\mathbb{R}$ satisfy the **large deviation principle** with the rate function $I$ if
$$ \begin{gathered} \limsup_{n \to \infty} \frac1n \log \nu_n(F) \le -\inf_{x \in F} I(x) \quad \text{for each closed } F , \\ \liminf_{n \to \infty} \frac1n \log \nu_n(G) \ge -\inf_{x \in G} I(x) \quad \text{for each open } G . \end{gathered} $$
The same definition applies to probabilities on a metric space, such as the set of laws on a finite set in @sec:ldev-sanov.
:::

::: lean def:ldev-ldp
:::

If $A$ is a set with $\inf_{\bar A} I = \inf_{A^\circ} I$, where $\bar A$ is the closure and $A^\circ$ the interior, the two bounds meet, and $\frac1n \log \nu_n(A) \to -\inf_A I$. An interval $[x, \infty)$ with $x$ above the mean and $I$ continuous at $x$ is such a set.

## The theorem and its proof

::: theorem thm:ldev-cramer (Cramér's theorem)
Let $X_1, X_2, \ldots$ be i.i.d. real random variables with a cumulant generating function $\Lambda$ that is finite on all of $\mathbb{R}$, the mean $m$ and the rate function $I$. Let $S_n = X_1 + \cdots + X_n$.

1. The laws of $S_n / n$ satisfy the large deviation principle with the rate function $I$.
2. For each $x \ge m$ with $\mathbb{P}(X_1 \ge x) > 0$, $\frac1n \log \mathbb{P}(S_n \ge nx) \to -I(x)$.
:::

::: lean thm:ldev-cramer
:::

This is **Cramér's theorem**. The proof has five steps. Write $r$ and $s$ for the least and the largest values of $X_1$ in the sense of the essential infimum and supremum: $\mathbb{P}(r \le X_1 \le s) = 1$, and $\mathbb{P}(X_1 \ge a) > 0$ for each $a < s$ and $\mathbb{P}(X_1 \le b) > 0$ for each $b > r$. They may be infinite. If $X_1$ is constant, then $S_n/n = m$ and $I$ is $0$ at $m$ and $\infty$ elsewhere, and both parts are direct. So let $r < s$.

::: proof
Step 1, the upper bound. Part 3 of @thm:ldev-upper gives $\frac1n \log \mathbb{P}(S_n/n \in F) \le \frac1n \log 2 - I(F)$, and $\frac1n \log 2 \to 0$.

Step 2, a reduction. Let $G$ be open. For each $x \in G$ there is a $\delta > 0$ with $(x - \delta, x + \delta) \subseteq G$. So it suffices to prove, for each $x$ with $I(x) < \infty$ and each $\delta > 0$,
$$ \liminf_{n \to \infty} \frac1n \log \mathbb{P}\big(\lvert S_n/n - x \rvert < \delta\big) \ge -I(x) , $$ {#eq:ldev-local-lower}
and then take the supremum of $-I(x)$ over $x \in G$.

Step 3, the points with $I(x) < \infty$ lie in $[r, s]$. Let $x > s$. Since $X_1 \le s$, $\Lambda(\theta) \le \theta s$ for $\theta \ge 0$, so $\theta x - \Lambda(\theta) \ge \theta (x - s) \to \infty$ as $\theta \to \infty$, and $I(x) = \infty$. The case $x < r$ is the same.

Step 4, the points $x$ with $r < x < s$. Let $g(\theta) = \theta x - \Lambda(\theta)$, which is concave and differentiable on $\mathbb{R}$ by @prop:ldev-convex. Choose $a$ with $x < a < s$. Then $\mathbb{E}[e^{\theta X_1}] \ge e^{\theta a} \mathbb{P}(X_1 \ge a)$ for $\theta \ge 0$, so
$$ g(\theta) \le \theta (x - a) - \log \mathbb{P}(X_1 \ge a) \to -\infty \qquad (\theta \to \infty) . $$
In the same way, $g(\theta) \to -\infty$ as $\theta \to -\infty$. So the continuous function $g$ has a maximum at some $\theta$, where $g'(\theta) = 0$, that is $\Lambda'(\theta) = x$, and $I(x) = g(\theta)$. Tilt with this $\theta$. By part 3 of @prop:ldev-tilted-mean, with $A = \{\lvert S_n - nx \rvert < n\delta\}$,
$$ \mathbb{P}(A) = \mathbb{E}_\theta\big[ e^{-\theta S_n + n\Lambda(\theta)} \mathbf{1}_A \big] \ge e^{-n(\theta x - \Lambda(\theta)) - n\lvert\theta\rvert\delta} \, \mathbb{P}_\theta(A) = e^{-n I(x) - n\lvert\theta\rvert\delta} \, \mathbb{P}_\theta(A) , $$
since $-\theta S_n \ge -\theta n x - \lvert\theta\rvert n\delta$ on $A$. By part 2 of @prop:ldev-tilted-mean, under $\mathbb{P}_\theta$ the $X_i$ are i.i.d. with the mean $x$ and the finite variance $\Lambda''(\theta)$. By the weak law (@thm:weak-law), $\mathbb{P}_\theta(A) \to 1$. So the left side of @eq:ldev-local-lower is at least $-I(x) - \lvert\theta\rvert\delta$. The window probability decreases as $\delta$ decreases, so the same bound holds with each smaller $\delta' > 0$ in place of $\delta$ on the right side. Let $\delta' \to 0$.

Step 5, the end points. Let $s$ be finite. For $\theta \ge 0$, $\theta s - \Lambda(\theta) = -\log \mathbb{E}[e^{\theta(X_1 - s)}]$, and $e^{\theta(X_1 - s)}$ decreases to $\mathbf{1}\{X_1 = s\}$ as $\theta \to \infty$, with the bound $1$. By dominated convergence and part 3 of @prop:ldev-rate-properties (here $s \ge m$), $I(s) = -\log \mathbb{P}(X_1 = s)$. If this is finite, then
$$ \mathbb{P}\big(\lvert S_n/n - s \rvert < \delta\big) \ge \mathbb{P}(X_1 = \cdots = X_n = s) = e^{-n I(s)} , $$
which gives @eq:ldev-local-lower at $x = s$. The point $r$ is the same. This proves part 1.

For part 2, the upper bound is part 1 of @thm:ldev-upper. If $x < s$, then $I$ is finite on $[m, s)$ by Step 4, and a convex function is continuous inside an interval where it is finite. Part 1 with the open set $G = (x, \infty)$ gives $\liminf \frac1n \log \mathbb{P}(S_n \ge nx) \ge -\inf_{y > x} I(y) = -I(x)$. If $x = s$, then $\mathbb{P}(S_n \ge ns) = \mathbb{P}(X_1 = s)^n = e^{-nI(s)}$ exactly.
:::

So the Chernoff bound is sharp in the exponent: no better exponential rate is possible. The proof also suggests a picture. Given that $S_n/n$ lies near $x$, the terms behave like a sample from the tilted law $\mu_\theta$, the cheapest law with the mean $x$. @sec:ldev-sanov makes this precise for finite laws.

The theorem holds with no condition on $\Lambda$ at all [@dembozeitouni1998, Theorem 2.2.3]. When $D_\Lambda \ne \mathbb{R}$, the range of $\Lambda'$ can be smaller than the interior of the support. An example is the density proportional to $e^{-x}/(1 + x)^3$ on $[0, \infty)$, where $\Lambda'$ stays bounded at the edge $\theta = 1$ of $D_\Lambda$. Step 4 then fails at the points $x$ outside the range of $\Lambda'$, and the general proof truncates $X_1$ there. When $D_\Lambda = \{0\}$, as for the Cauchy law, the rate is $0$ everywhere and the theorem says only that the probabilities do not decay exponentially.

::: check chk:ldev-cramer
1. For the fair coin, what does part 2 of @thm:ldev-cramer give for $x = 1$? Check it against $\mathbb{P}(S_n = n)$.
2. Let $X$ be standard normal. Compute $\mathbb{P}(S_n \ge nx)$ exactly with $\Phi$, and check part 2 directly for $x > 0$.
3. Why does Step 4 need $x < s$, and not only $x \le s$?
:::
