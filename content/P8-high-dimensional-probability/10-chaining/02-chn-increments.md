---
title: Processes with sub-Gaussian increments
---

In @eq:chn-dyadic the Gaussian law was used only for the tails of the increments. So we ask for these tails and nothing else.

::: definition def:chn-process (Process with sub-Gaussian increments) {lean="none: Mathlib has no Orlicz norm"}
Let $T$ be a nonempty set with a distance $d$, and let $K > 0$. A family $(X_t)_{t \in T}$ of random variables is a **process with sub-Gaussian increments** for $d$ with the constant $K$ if
$$ \lVert X_s - X_t \rVert_{\psi_2} \le K \, d(s, t) \qquad (s, t \in T) . $$ {#eq:chn-increments}
The process is *centred* if each $X_t$ is integrable with $\mathbb{E} X_t = 0$.
:::

A change of the distance by a factor changes $K$, so we could always take $K = 1$. But often $d$ is given, for example as the distance of $\mathbb{R}^n$. If $d(s, t) = 0$, then $X_s = X_t$ almost surely.

Let the process be centred, and consider $M$ pairs $(s_i, t_i)$ with distances of at most $r$. We call them *links* of length at most $r$. By @thm:sgv-equivalence $\mathbb{E} e^{\lambda(X_{s_i} - X_{t_i})} \le e^{K^2 r^2 \lambda^2}$ for all $\lambda$, and @prop:sgv-maximum with $\sigma = \sqrt2 \, K r$ gives
$$ \mathbb{E} \max_{i \le M} ( X_{s_i} - X_{t_i} ) \le 2 K r \sqrt{\log M} . $$ {#eq:chn-links}
Many processes satisfy a sharper bound with the best constant for a Gaussian variable:
$$ \mathbb{E} e^{\lambda (X_s - X_t)} \le e^{\lambda^2 d(s, t)^2/2} \qquad (\lambda \in \mathbb{R}) . $$ {#eq:chn-exponential}
Then @eq:chn-increments holds with $K = \sqrt{8/3}$ (@thm:sgv-equivalence with $d/\sqrt2$ in place of $K$), and the right side of @eq:chn-links becomes $\sqrt2 \, r \sqrt{\log M}$. So in every bound below that comes from @eq:chn-links the factor $2K$ can be replaced by $\sqrt2$.

## Four examples

::: example ex:chn-processes (Where such processes come from)
*Gaussian processes.* For a centred Gaussian process and its canonical metric $d$ the variable $X_s - X_t$ has the law $\mathcal{N}(0, d(s, t)^2)$, and @eq:chn-exponential is an equality. For Brownian motion on $[0, 1]$ we have $d(s, t) = \sqrt{\lvert s - t \rvert}$.

*Sums of signs.* Let $T \subset \mathbb{R}^n$ and $X_t = \sum_{i=1}^n \varepsilon_i t_i$ with independent random signs. Since $\cosh u \le e^{u^2/2}$,
$$ \mathbb{E} e^{\lambda(X_s - X_t)} = \prod_{i=1}^n \cosh(\lambda (s_i - t_i)) \le e^{\lambda^2 \lvert s - t \rvert^2/2} . $$
So @eq:chn-exponential holds with the Euclidean distance, as for the process $\langle g, t \rangle$.

*Empirical processes.* Let $\mathcal{F}$ be a class of bounded measurable functions, and let $P_N$ be the empirical measure of a sample $\xi_1, \ldots, \xi_N$ with the law $P$. Put $X_f = \sqrt N ( P_N f - Pf )$. The variable $f(\xi_i) - h(\xi_i)$ has its values in an interval of length $2 \lVert f - h \rVert_\infty$. By Hoeffding's lemma (@lem:lln-hoeffding-lemma)
$$ \mathbb{E} e^{\lambda(X_f - X_h)} \le \exp\Big( N \cdot \frac{\lambda^2}{N} \cdot \frac{4 \lVert f - h \rVert_\infty^2}{8} \Big) = e^{\lambda^2 \lVert f - h \rVert_\infty^2/2} . $$
So @eq:chn-exponential holds with $d(f, h) = \lVert f - h \rVert_\infty$.

*Random matrices.* Let $A$ be an $m \times n$ matrix with independent entries of mean $0$ and $\lVert A_{ij} \rVert_{\psi_2} \le K$. For $x \in S^{n-1}$ and $y \in S^{m-1}$ put $X_{x,y} = \langle Ax, y \rangle = \sum_{i,j} A_{ij} y_i x_j$. The supremum of this process is the operator norm $\lVert A \rVert$. By @prop:sgv-sum
$$ \lVert X_{x,y} - X_{x',y'} \rVert_{\psi_2} \le \frac{4K}{\sqrt3} \Big( \sum_{i,j} (y_i x_j - y_i' x_j')^2 \Big)^{1/2} \le \frac{4K}{\sqrt3} \big( \lvert x - x' \rvert + \lvert y - y' \rvert \big) , $$
because $y_i x_j - y_i' x_j' = y_i (x_j - x_j') + (y_i - y_i') x_j'$ and the vectors have the length $1$.
:::

In the last two examples the index is a function or a pair of vectors. This makes no difference to the method: it needs only a set with a distance.

## The supremum of uncountably many variables

For an infinite $T$ we use the rule of Section 8.1: for a centred process
$$ \mathbb{E} \sup_{t \in T} X_t = \sup \big\{ \mathbb{E} \max_{t \in F} X_t : F \subseteq T \text{ finite and nonempty} \big\} \in [0, \infty] . $$ {#eq:chn-sup-finite}
This number depends only on the laws of finitely many of the variables. Is it the mean of the supremum of the paths? Not always.

::: example ex:chn-bad-version (A process that jumps at one random time)
Let $U$ be uniform on $[0, 1]$. For $t \in [0, 1]$ let $X_t = 0$, and let $Y_t = 1$ if $U = t$ and $Y_t = 0$ otherwise. For each fixed $t$ we have $Y_t = X_t$ almost surely. So both processes satisfy @eq:chn-increments with every $K$, and the number @eq:chn-sup-finite is $0$ for both. But $\sup_t Y_t = 1$ for every $\omega$.
:::

A *version* of $(X_t)$ is a process $(\tilde X_t)$ on the same probability space with $\tilde X_t = X_t$ almost surely for each $t$. We need a version whose paths are determined by countably many points. Let $T_0$ be a countable dense subset of $T$. The process $(\tilde X_t)$ is a **separable process** with the separating set $T_0$ if for every $\omega$ and every $t \in T$ there are points $s_k \in T_0$ with $s_k \to t$ and $\tilde X_{s_k}(\omega) \to \tilde X_t(\omega)$. Then for every $\omega$
$$ \sup_{t \in T} \tilde X_t = \sup_{t \in T_0} \tilde X_t , $$ {#eq:chn-separable-sup}
and the right side is a random variable. The process $(Y_t)$ of the example is not separable, because $Y_t = 0$ on $T_0$ for all $\omega$ with $U \notin T_0$.

::: proposition prop:chn-separable (Separable versions) {lean="none: Mathlib has no separable version of a process"}
Let $T$ have a countable dense subset $T_0$, and let $(X_t)_{t \in T}$ be continuous in probability: $X_{s_k} \to X_t$ in probability if $s_k \to t$. Then there is a version $(\tilde X_t)$ with values in $[-\infty, \infty]$ that is separable with the separating set $T_0$. If the process is centred with sub-Gaussian increments, then $\mathbb{E} \sup_{t \in T} \tilde X_t$ is the number in @eq:chn-sup-finite.
:::

A process with sub-Gaussian increments is continuous in probability, because $\mathbb{P}(\lvert X_s - X_t \rvert \ge u) \le 2 e^{-u^2/(K d(s,t))^2}$. The idea of the proof: with probability $1$ the number $X_t$ is a limit of values $X_{s_k}$ with $s_k \in T_0$. On the event of probability $0$ where it is not, we replace $X_t$ by such a limit, which may be infinite. The details are @exr:chn-separable. The section on continuity gives a condition for finite and continuous paths.

From now on $\sup_{t \in T} X_t$ means the supremum of a separable version, or the supremum over $T_0$, which is the same. For $\langle g, t \rangle$ and for sums of signs with $T \subset \mathbb{R}^n$ it is the usual supremum, since these paths are continuous.

::: check chk:chn-increments
1. Let $X_t = t g$ for $t \in \mathbb{R}$, with a standard Gaussian variable $g$. For which distance on $\mathbb{R}$ is @eq:chn-exponential an equality?
2. The class $\mathcal{F}$ holds $f$ and $f + 1$. What is $X_{f+1} - X_f$ for the empirical process? What does this say about the distance $\lVert f - h \rVert_\infty$?
3. In @ex:chn-bad-version, find $\mathbb{E} \sup_{t \in T_0} Y_t$ for a countable dense set $T_0$.
:::
