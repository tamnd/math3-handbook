---
title: The tail of the supremum
---

The mean of a supremum says little about one path. But each link of the chain has a sub-Gaussian tail, and we can use the union bound for the tails in place of the means.

::: theorem thm:chn-tails (Tail of the supremum) {lean="none: it rests on chaining, which Mathlib does not have"}
Let $(X_t)_{t \in T}$ be a separable process with sub-Gaussian increments for $d$ with the constant $K$, and let $I = \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ be finite. Then for each $u \ge 0$, with an exception of probability at most $2 e^{-u^2}$,
$$ \sup_{s, t \in T} \lvert X_s - X_t \rvert \le 19 K \big( I + u \, \Delta(T) \big) . $$ {#eq:chn-tails}
:::

The process need not be centred, because only its increments occur. The number $u$ stands only beside the diameter: a large deviation of the supremum comes from the few long links, and the many short links add nothing of this size.

The idea of the proof is a choice. At the level $k$ we allow links that are larger than normal by a factor $x_k$. Then the probability of an exception at this level is about $N_k e^{-x_k^2}$. The factor $x_k$ must be large enough that the sum of these probabilities is at most $2 e^{-u^2}$, and small enough that $\sum_k \varepsilon_k x_k$ is still of the order of the integral.

::: proof
Let $\Delta = \Delta(T)$. It is finite, because $I$ is. If $\Delta = 0$, then all variables of a countable separating set are equal almost surely, and the supremum is $0$. So let $\Delta > 0$, and take the nets $T_k$, the numbers $\varepsilon_k$ and $N_k$ and the parents $\pi_k$ from the proof of @thm:chn-dudley.

*The good event.* Put
$$ x_k = \sqrt{\log N_k + k \log 2 + u^2} \qquad (k \ge 1) . $$
By @thm:sgv-equivalence $\mathbb{P}(\lvert X_s - X_{\pi_k(s)} \rvert > K \varepsilon_{k-1} x_k) \le 2 e^{-x_k^2}$ for each $s \in T_k$. There are $N_k$ links at the level $k$. So the probability that some link of some level is larger than this bound is at most
$$ \sum_{k=1}^\infty N_k \cdot 2 e^{-x_k^2} = 2 e^{-u^2} \sum_{k=1}^\infty 2^{-k} = 2 e^{-u^2} . $$
From now on no link is larger.

*The sum of one chain.* A chain from $t_m \in T_m$ down to $t_0$ gives, with $\varepsilon_{k-1} = 2 \varepsilon_k$ and $\sqrt{a + b + c} \le \sqrt a + \sqrt b + \sqrt c$,
$$ \lvert X_{t_m} - X_{t_0} \rvert \le 2K \sum_{k=1}^\infty \varepsilon_k x_k \le 2K \Big( \sum_{k=1}^\infty \varepsilon_k \sqrt{\log N_k} + \Delta \sqrt{\log 2} \sum_{k=1}^\infty 2^{-k} \sqrt k + u \Delta \Big) . $$
The first sum is at most $2I$, as in the proof of @thm:chn-dudley. The second one is $1.347\ldots$ For $\varepsilon < \Delta/2$ one ball of radius $\varepsilon$ does not cover $T$, so $I \ge \frac{\Delta}{2} \sqrt{\log 2}$. Hence $\lvert X_{t_m} - X_{t_0} \rvert \le 2K ( 4.7 \, I + u \Delta )$.

*The limit.* Let $D$ be a countable separating set, and let $t \in D$. For each $m$ choose $t_m \in T_m$ with $d(t, t_m) < \varepsilon_m$. Then $\mathbb{P}(\lvert X_t - X_{t_m} \rvert > K \varepsilon_m m) \le 2 e^{-m^2}$. The sum over $m$ is finite, so by @thm:borel-cantelli-first $X_{t_m} \to X_t$ almost surely. This holds for all $t \in D$ together. So on the good event, up to an event of probability $0$, $\lvert X_t - X_{t_0} \rvert \le 2K ( 4.7 \, I + u \Delta )$ for all $t \in D$. For $s, t \in D$ this gives $\lvert X_s - X_t \rvert \le K ( 18.8 \, I + 4 u \Delta )$. By separability the supremum over $T$ is not larger.
:::

If the process is centred, the mean of the largest difference also follows from @thm:chn-dudley. The process $(-X_t)$ has the same increments, and $\sup_{s,t} \lvert X_s - X_t \rvert = \sup_s X_s + \sup_t ( -X_t )$. So
$$ \mathbb{E} \sup_{s, t \in T} \lvert X_s - X_t \rvert \le 16 K \int_0^{\Delta(T)/2} \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon , $$ {#eq:chn-two-point}
and for any fixed $t_0$ the mean of $\sup_t \lvert X_t \rvert$ is at most $\mathbb{E} \lvert X_{t_0} \rvert$ more than the right side.

::: example ex:chn-matrix-tail (The norm of a random matrix)
For the process $X_{x,y} = \langle Ax, y \rangle$ of @ex:chn-processes the integral is at most $C \sqrt{m + n}$ and the diameter is $4$. Since $X_{-x,y} = -X_{x,y}$, the largest difference is $2 \lVert A \rVert$. So with an exception of at most $2 e^{-u^2}$
$$ \lVert A \rVert \le C K ( \sqrt m + \sqrt n + u ) . $$
This is @thm:rmn-upper again, now without a special argument for matrices. For $u = \sqrt n$ the exception has a probability of at most $2 e^{-n}$, and the bound is still of the order $\sqrt m + \sqrt n$.
:::

For a Gaussian process @thm:lsi-herbst gives a sharper tail around the mean. If $T$ is finite, then $X_t = \langle g, a_t \rangle$ in law with vectors $a_t$, and $g \mapsto \max_t \langle g, a_t \rangle$ is Lipschitz with the constant $\sigma = \max_t \lvert a_t \rvert$. So $\mathbb{P}(\max_t X_t \ge \mathbb{E} \max_t X_t + \sqrt2 \, \sigma u) \le e^{-u^2}$. Chaining gives a worse constant, but it needs no Gaussian law.

::: check chk:chn-tails
1. For which $u$ is the exception in @eq:chn-tails at most $0.001$?
2. What goes wrong in the proof with $x_k = \sqrt{\log N_k + u^2}$?
3. Let $T$ have two points with the distance $\Delta$. Compare @eq:chn-tails with statement (1) of @thm:sgv-equivalence.
:::
