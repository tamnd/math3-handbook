---
title: Topological entropy
---

Suppose that we watch an orbit of $f$ for $n$ steps with an instrument that cannot tell apart two points closer than $\varepsilon$. How many orbits can we tell apart? For the doubling map $D$, @fig:chao-separated shows that the $16$ points $j/16$ can all be told apart in $3$ steps at the resolution $\frac14$, although some of them are closer than $\frac14$. Each step doubles a small distance, so the number of distinguishable orbits doubles with each extra step. The topological entropy is the rate of this growth.

::: figure fig:chao-separated {fig=n10-chao-separated panels=1 width=0.8}
The points $j/16$, $0 \le j \le 15$, under the doubling map on the circle, cut open at $0$. Row $i$ shows $D^i(j/16)$ for $i = 0, 1, 2$. Every two of the points are at least $\frac14$ apart in some row, so they form a $(3, \frac14)$-separated set; two rows do not suffice. The pair $0$, $\frac1{16}$ in the accent reaches the distance $\frac14$, the bracket, in row $2$.
:::

Let $f \colon X \to X$ be a continuous map of a compact metric space. For $n \ge 1$ let
$$ d_n(x, y) = \max_{0 \le i < n} d(f^i(x), f^i(y)) , $$ {#eq:chao-bowen-metric}
the largest distance of the two orbits during the first $n$ steps. This is a metric on $X$, and it gives the same topology as $d$, since each $f^i$ is continuous.

::: definition def:chao-separated (Separated and spanning sets)
Let $n \ge 1$ and $\varepsilon > 0$. A set $E \subseteq X$ is an $(n, \varepsilon)$-**separated set** if $d_n(x, y) \ge \varepsilon$ for all $x \ne y$ in $E$. A set $F \subseteq X$ is an $(n, \varepsilon)$-**spanning set** if for each $x \in X$ there is a $y \in F$ with $d_n(x, y) < \varepsilon$. Let $s(n, \varepsilon)$ be the largest number of points of an $(n, \varepsilon)$-separated set, and $r(n, \varepsilon)$ the least number of points of an $(n, \varepsilon)$-spanning set.
:::

Both numbers are finite, since $X$ is compact for $d_n$. A separated set to which no point can be added is spanning, and two points of a separated set cannot be within $\frac\varepsilon2$ of the same point. So
$$ r(n, \varepsilon) \le s(n, \varepsilon) \le r(n, \tfrac\varepsilon2) . $$ {#eq:chao-r-s}

::: definition def:chao-entropy (Topological entropy)
Let
$$ h(f, \varepsilon) = \limsup_{n \to \infty} \frac1n \log s(n, \varepsilon) . $$
It does not decrease as $\varepsilon$ decreases. The **topological entropy** of $f$ is $h(f) = \lim_{\varepsilon \to 0} h(f, \varepsilon) = \sup_{\varepsilon > 0} h(f, \varepsilon)$, a number in $[0, \infty]$.
:::

By @eq:chao-r-s, the same limit comes out with $r(n, \varepsilon)$ in place of $s(n, \varepsilon)$. Upper bounds are usually proved with spanning sets and lower bounds with separated sets, as in the next example.

::: example ex:chao-doubling-entropy (The doubling map)
On the circle with $d(x, y) = \min(|x - y|, 1 - |x - y|)$, the doubling map doubles every distance less than $\frac14$. Two points $j 2^{-n-1} \ne k 2^{-n-1}$ are at a distance at least $2^{-n-1}$, and doubling it at most $n - 1$ times brings it to $\frac14$ or more. So these $2^{n+1}$ points form an $(n, \frac14)$-separated set, as in @fig:chao-separated for $n = 3$, and $h(D) \ge \log 2$. Conversely, let $\varepsilon \le \frac14$. If $d(x, y) < \varepsilon 2^{1-n}$, then $d(D^i x, D^i y) = 2^i d(x, y) < \varepsilon$ for $i < n$. So the points $k \varepsilon 2^{1-n}$ form an $(n, \varepsilon)$-spanning set, $r(n, \varepsilon) \le 2^{n-1}/\varepsilon + 1$, and $h(D) = \log 2$.
:::

The entropy depends only on the topology. The reason is that it does not grow under a semiconjugacy, and a different metric with the same topology gives a conjugacy, the identity map.

::: theorem thm:chao-entropy-conjugacy (Entropy and semiconjugacy)
Let $f \colon X \to X$ and $g \colon Y \to Y$ be continuous maps of compact metric spaces, and let $\varphi$ be a semiconjugacy from $f$ to $g$. Then $h(g) \le h(f)$. If $\varphi$ is a conjugacy, then $h(g) = h(f)$.
:::

::: proof
Let $\varepsilon > 0$. The map $\varphi$ is uniformly continuous, so there is an $\eta > 0$ with $d(\varphi(x), \varphi(x')) < \varepsilon$ whenever $d(x, x') < \eta$. Let $F$ be an $(n, \eta)$-spanning set for $f$. Each $y \in Y$ is $\varphi(x)$ for some $x$, and there is an $x' \in F$ with $d(f^i x, f^i x') < \eta$ for $i < n$. Then
$$ d(g^i(\varphi(x)), g^i(\varphi(x'))) = d(\varphi(f^i x), \varphi(f^i x')) < \varepsilon \qquad (0 \le i < n) . $$
So $\varphi(F)$ is $(n, \varepsilon)$-spanning for $g$, and $r_g(n, \varepsilon) \le r_f(n, \eta)$. With @eq:chao-r-s this gives $s_g(n, 2\varepsilon) \le r_g(n, \varepsilon) \le r_f(n, \eta) \le s_f(n, \eta)$, so $h(g, 2\varepsilon) \le h(f, \eta) \le h(f)$ for each $\varepsilon$. For a conjugacy, apply the same to $\varphi^{-1}$.
:::

So the logistic map $L$ has the entropy of the tent map, by @prop:orb-tent-logistic. Isometries are at the other extreme.

::: proposition prop:chao-rotation (Rotations have entropy zero)
Every isometry of a compact metric space has entropy $0$. In particular every rotation $R_\alpha$ of the circle has $h(R_\alpha) = 0$.
:::

::: proof
For an isometry $d_n = d$, so $s(n, \varepsilon) = s(1, \varepsilon)$ for all $n$, and $\frac1n \log s(n, \varepsilon) \to 0$.
:::

An irrational rotation has dense orbits and yet entropy $0$: positive entropy needs separation, and a rotation separates nothing.

For subshifts, the entropy is the growth rate of the words that Chapter 8 computed.

::: theorem thm:chao-sft-entropy (Entropy of a subshift of finite type)
Let $A$ be an irreducible $N \times N$ matrix of $0$s and $1$s with the Perron root $\lambda$. The shift of $\Sigma_A$ has the entropy $\log \lambda$. In particular the full shift on $N$ symbols has the entropy $\log N$.
:::

::: proof
Let $W_m$ be the number of allowed words of length $m$. Every row of $A$ has a $1$, so every allowed word extends to a point of $\Sigma_A$. Fix $k \ge 1$ and let $\varepsilon = 2^{-(k-1)}$. By @prop:symb-cylinders, points that differ at a place $i < k$ have $d \ge \varepsilon$, and points that agree at all places $i \le k$ have $d < \varepsilon$.

Choose one point of $\Sigma_A$ in each allowed cylinder of length $n + k - 1$. Two of them differ at some place $j < n + k - 1$, and with $i = \max(0, j - k + 1) \le n - 1$ the points $\sigma^i(s)$ and $\sigma^i(t)$ differ at the place $j - i < k$. So the points are $(n, \varepsilon)$-separated, and $s(n, \varepsilon) \ge W_{n + k - 1}$. One point in each allowed cylinder of length $n + k$ gives an $(n, \varepsilon)$-spanning set in the same way, so $r(n, \varepsilon) \le W_{n + k}$. By @eq:symb-growth, $\frac1n \log W_{n + m} \to \log \lambda$ for each fixed $m$, so $h(\sigma, \varepsilon) = \log \lambda$ for every such $\varepsilon$.
:::

For the golden mean shift of @ex:symb-golden-mean the entropy is $\log \frac{1 + \sqrt5}{2} = 0.4812$. The full shift on $2$ symbols has the entropy $\log 2$, and the binary digits give a semiconjugacy from it onto the doubling map, which agrees with @ex:chao-doubling-entropy and @thm:chao-entropy-conjugacy. In the same way a Markov partition of the cat map, which this chapter does not construct, gives $h(f_A) = \log \lambda = 0.9624$ with $\lambda = \frac{3 + \sqrt5}{2}$ [@adler1970].

::: check chk:chao-entropy
1. Show that $d_n(x, y) \le d_{n+1}(x, y)$, and deduce that $s(n, \varepsilon) \le s(n + 1, \varepsilon)$.
2. Find $h(f)$ for $f(x) = x/2$ on $[0, 1]$.
3. What is the entropy of the full shift on $3$ symbols, and of the subshift of $\Sigma_3$ in which the symbol $2$ never follows itself?
:::
