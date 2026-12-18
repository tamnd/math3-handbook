---
title: Dense classes
---

The function $f(x) = x$ on $[0, 1]$ is close in $L^1$ to the step function $s$ that is $\frac{i}{n}$ on $[\frac{i}{n}, \frac{i + 1}{n})$. On each piece, $f - s$ rises from $0$ to $\frac1n$, so $\lVert f - s \rVert_1 = n \cdot \frac{1}{2n^2} = \frac{1}{2n}$. This section shows that every function of $L^p(\mathbb{R}^n)$ with $p < \infty$ can be approximated in this way.

## The dense classes

A step function on $\mathbb{R}^n$ is a finite sum $\sum_i c_i \mathbf{1}_{B_i}$ with bounded boxes $B_i$. A function has compact support when it is $0$ outside a bounded set.

::: theorem thm:lsp-dense (Dense classes)
Let $1 \le p < \infty$.

1. The simple functions $s$ with $\mu\{s \ne 0\} < \infty$ are dense in $L^p(\mu)$.
2. The step functions are dense in $L^p(\mathbb{R}^n)$, and so are the continuous functions with compact support.
:::

::: proof
1. Let $f \in L^p$. Staircases of $f^+$ and $f^-$ (@thm:mfn-simple-approx) give simple functions $s_k \to f$ with $|s_k| \le |f|$. Each nonzero value $c$ of $|s_k|$ is taken on a subset of $\{|f| \ge c\}$, which has finite measure by Markov's inequality applied to $|f|^p$. Since $|s_k - f|^p \le 2^p |f|^p$, the dominated convergence theorem gives $\lVert s_k - f \rVert_p \to 0$.
2. By part 1 and Minkowski's inequality, it is enough to approximate $\mathbf{1}_E$ with $m(E) < \infty$. Let $\varepsilon > 0$. By @thm:omeas-regularity, which holds in $\mathbb{R}^n$ (@sec:omeas-rn), there is an open set $U \supseteq E$ with $m(U \setminus E) < \varepsilon$. The set $U$ is a union of open boxes $B_1, B_2, \dots$ with rational corners. By @thm:salg-continuity there is a $K$ with $m(U \setminus V) < \varepsilon$ for $V = B_1 \cup \dots \cup B_K$. The set $V$ can be cut into finitely many disjoint boxes, as in the proof of @prop:omeas-box, so $\mathbf{1}_V$ is a step function. Since $|\mathbf{1}_E - \mathbf{1}_V|$ is the indicator of a subset of $(U \setminus E) \cup (U \setminus V)$, we get $\lVert \mathbf{1}_E - \mathbf{1}_V \rVert_p^p < 2 \varepsilon$.

For a box $B$ and $\delta > 0$, the function $g(x) = \max\big(0, 1 - \delta^{-1} \operatorname{dist}(x, B)\big)$ is continuous, has compact support and lies between $\mathbf{1}_B$ and $\mathbf{1}_{B_\delta}$, where $B_\delta$ is the set of the points at distance at most $\delta$ from $B$. So $\lVert g - \mathbf{1}_B \rVert_p^p \le m(B_\delta \setminus B)$, which tends to $0$ as $\delta \to 0$, since $B_\delta$ decreases to the closed box, whose boundary is a null set.
:::

For $p = \infty$ the theorem fails. A step function $s$ is $0$ outside a bounded set, so $\lVert 1 - s \rVert_\infty \ge 1$ for the constant $1$ on $\mathbb{R}$.

## The space $L^1$ of N3

*Proof of @thm:leb-l1-complete.* First, the space $L^1[a, b]$ of N3 is $L^1$ of Lebesgue measure on $[a, b]$. By @sec:lint-riemann, each Lebesgue integrable function of N3 lies in $L^1[a, b]$ with the same integral. Conversely, let $f \in L^1[a, b]$. Extend $f$ by $0$ to $\mathbb{R}$, and cut the step functions of @thm:lsp-dense down to $[a, b]$. With the proof of @thm:lsp-riesz-fischer this gives step functions $t_k$ on $[a, b]$ with $\lVert t_{k+1} - t_k \rVert_1 \le 2^{-k}$ and $t_k \to f$ almost everywhere. Put
$$ u_k = t_1^+ + \sum_{j < k} (t_{j+1} - t_j)^+ , \qquad v_k = t_1^- + \sum_{j < k} (t_{j+1} - t_j)^- . $$
These are step functions that increase with $k$, and their integrals are at most $\int |t_1| + 1$. So their limits $u$ and $v$ are upper functions (@def:leb-upper-function), and $f = u - v$ almost everywhere. So $f$ is Lebesgue integrable in the sense of N3 (@def:leb-integrable).

The two spaces are the same, so @thm:lsp-riesz-fischer says that $L^1[a, b]$ is complete for $d_1(f, g) = \lVert f - g \rVert_1$, and @thm:lsp-dense says that the step functions on $[a, b]$ are dense in it. So $L^1[a, b]$ is a completion of the step functions (@def:cmpl-completion), as N3 stated. $\square$

## Translation is continuous

For $h \in \mathbb{R}^n$, let $\tau_h f$ be the function $x \mapsto f(x + h)$. By @prop:lint-translation applied to $|f|^p$, $\lVert \tau_h f \rVert_p = \lVert f \rVert_p$. Take $f = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$. Then $\tau_h f = \mathbf{1}_{[-h, 1 - h]}$, and for $|h| \le 1$ the two intervals differ by two pieces of length $|h|$. So
$$ \lVert \tau_h f - f \rVert_p = (2 |h|)^{1/p} \to 0 \quad (h \to 0), \qquad \lVert \tau_h f - f \rVert_\infty = 1 \quad (h \ne 0) . $$

::: proposition prop:lsp-translation (Continuity of translation)
Let $1 \le p < \infty$ and $f \in L^p(\mathbb{R}^n)$. Then $\lVert \tau_h f - f \rVert_p \to 0$ as $h \to 0$.
:::

::: proof
Let $g$ be continuous and $0$ outside the ball $|x| \le R$. It is uniformly continuous, so $\omega(\delta) = \sup \{ |g(x) - g(y)| : |x - y| \le \delta \} \to 0$ as $\delta \to 0$. For $|h| \le 1$, the function $\tau_h g - g$ is $0$ outside the ball $B = \{|x| \le R + 1\}$, and $|\tau_h g - g| \le \omega(|h|)$. So $\lVert \tau_h g - g \rVert_p \le \omega(|h|) \, m(B)^{1/p} \to 0$. Now let $\varepsilon > 0$, and choose such a $g$ with $\lVert f - g \rVert_p < \varepsilon$ (@thm:lsp-dense). By Minkowski's inequality,
$$ \lVert \tau_h f - f \rVert_p \le \lVert \tau_h (f - g) \rVert_p + \lVert \tau_h g - g \rVert_p + \lVert g - f \rVert_p < 2 \varepsilon + \lVert \tau_h g - g \rVert_p , $$
which is less than $3 \varepsilon$ for small $|h|$.
:::

::: check chk:lsp-dense
1. For $f(x) = x$ on $[0, 1]$, how many pieces does the step function of the first paragraph need for $\lVert f - s \rVert_1 \le 0.01$?
2. Find $\lVert \tau_h f - f \rVert_1$ for $f = \mathbf{1}_{[0, 2]}$ and $|h| \le 2$.
3. In the proof of @thm:leb-l1-complete, why is $u_k - v_k = t_k$?
:::
