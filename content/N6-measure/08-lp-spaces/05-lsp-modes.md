---
title: Modes of convergence
---

A sequence of functions can converge at each point, almost everywhere, uniformly, or in $L^p$. Convergence in $L^p$ says that $|f_n - f|$ is small on most of the space, but it allows a small bad set that moves. The next example shows how far this goes.

## The typewriter

Cut $[0, 1]$ into $2$ halves, then into $4$ quarters, then into $8$ eighths, and so on, and list the pieces in this order: $[0, \frac12], [\frac12, 1], [0, \frac14], [\frac14, \frac12], \dots$. Let $f_n$ be the indicator of piece number $n$. @fig:lsp-typewriter shows the first pieces.

::: figure fig:lsp-typewriter {fig=n6-lsp-typewriter width=0.85}
The typewriter sequence: the indicators $f_1, \dots, f_{14}$ of the pieces of the halves, the quarters and the eighths of $[0, 1]$, one row for each $n$. The pieces sweep across $[0, 1]$ again and again and get shorter. The point $x = 0.3$ (dashed) lies in one piece of each sweep.
:::

Piece number $n$ has the length $2^{-k}$, where $2^k \le n + 1 < 2^{k+1}$. So $\lVert f_n \rVert_p = 2^{-k/p} \to 0$ for every $p < \infty$. But each $x \in [0, 1]$ lies in a piece of each sweep, and each sweep from the second one on also has a piece that misses $x$. So $f_n(x) = 1$ and $f_n(x) = 0$ each happen for infinitely many $n$, and $f_n(x)$ converges for no $x$. The first pieces $[0, 2^{-k}]$ of the sweeps give a subsequence that tends to $0$ at every $x \ne 0$, as @thm:lsp-riesz-fischer says.

## Convergence in measure

The typewriter has a property weaker than convergence in $L^p$: the set where $f_n$ is far from $0$ has a small measure.

::: definition def:lsp-in-measure (Convergence in measure)
Let $f_n$ and $f$ be functions that are finite almost everywhere. The sequence $(f_n)$ **converges in measure** to $f$ if, for every $\varepsilon > 0$,
$$ \mu \{ |f_n - f| > \varepsilon \} \to 0 \quad (n \to \infty) . $$
:::

::: proposition prop:lsp-modes (Modes of convergence)
Let $f_n$ and $f$ be functions that are finite almost everywhere.

1. If $\lVert f_n - f \rVert_p \to 0$ for some $1 \le p < \infty$, then $f_n \to f$ in measure.
2. If $\mu(X) < \infty$ and $f_n \to f$ almost everywhere, then $f_n \to f$ in measure.
3. If $f_n \to f$ almost everywhere and $|f_n| \le g$ for one $g \in L^p$, with $p < \infty$, then $\lVert f_n - f \rVert_p \to 0$.
:::

::: proof
1. By Markov's inequality applied to $|f_n - f|^p$, $\mu\{|f_n - f| > \varepsilon\} \le \varepsilon^{-p} \lVert f_n - f \rVert_p^p \to 0$.
2. Fix $\varepsilon > 0$. Where $f_n \to f$, the indicator of $\{|f_n - f| > \varepsilon\}$ is $0$ for large $n$. So these indicators tend to $0$ almost everywhere, and they are at most $1$. By @cor:mct-bounded their integrals tend to $0$.
3. Then $|f| \le g$ almost everywhere, and $|f_n - f|^p \le 2^p g^p$. Apply the dominated convergence theorem.
:::

The converse of part 2 fails (the typewriter), and a subsequence is the most we can get back.

::: proposition prop:lsp-riesz-subsequence (Riesz's subsequence theorem)
If $f_n \to f$ in measure, then a subsequence of $(f_n)$ converges to $f$ almost everywhere.
:::

::: proof
Choose $n_1 < n_2 < \cdots$ such that the set $A_k = \{|f_{n_k} - f| > 2^{-k}\}$ has $\mu(A_k) < 2^{-k}$. Since $\sum_k \mu(A_k) < \infty$, the lemma of Borel and Cantelli (@prop:mct-borel-cantelli) says that almost every $x$ lies in only finitely many $A_k$. For such an $x$, at which $f$ is also finite, $|f_{n_k}(x) - f(x)| \le 2^{-k}$ for all large $k$.
:::

## The diagram of the modes

@fig:lsp-modes collects the implications. Uniform convergence gives convergence at every point, and if $\mu(X) < \infty$ also convergence in $L^p$, since $\lVert f_n - f \rVert_p \le \mu(X)^{1/p} \sup |f_n - f|$. The three sequences of Chapter 6 that lose their mass show that the other arrows are missing. The spikes $n \mathbf{1}_{(0, 1/n)}$ converge to $0$ almost everywhere and in measure, but $\lVert f_n \rVert_1 = 1$. The plateaus $\frac1n \mathbf{1}_{[0, n]}$ converge to $0$ uniformly, but $\lVert f_n \rVert_1 = 1$. The bumps $\mathbf{1}_{[n, n + 1]}$ on $\mathbb{R}$ converge to $0$ at every point, but $m\{f_n > \frac12\} = 1$, so they do not converge in measure. The typewriter converges in $L^p$ and in measure, but at no point.

::: figure fig:lsp-modes {fig=n6-lsp-modes width=0.95}
The modes of convergence. A solid arrow is an implication, with its condition. Each crossed arrow is false, and its label names a counterexample: the spikes $n \mathbf{1}_{(0, 1/n)}$, the plateaus $\frac1n \mathbf{1}_{[0, n]}$, the bumps $\mathbf{1}_{[n, n + 1]}$ on $\mathbb{R}$, and the typewriter.
:::

::: check chk:lsp-modes
1. Let $f_n = \mathbf{1}_{[0, 1/n]}$ on $[0, 1]$. Does $f_n \to 0$ almost everywhere, in measure, in $L^1$, in $L^\infty$?
2. Find $m\{n \mathbf{1}_{(0, 1/n)} > \varepsilon\}$ for $0 < \varepsilon < n$.
3. Which hypothesis of part 2 of @prop:lsp-modes fails for the bumps $\mathbf{1}_{[n, n + 1]}$ on $\mathbb{R}$?
:::
