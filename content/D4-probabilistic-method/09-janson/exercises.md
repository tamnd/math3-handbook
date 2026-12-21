---
title: Exercises
---

::: exercise exr:jsn-triangle-sums {level=1}
Compute $\mu$ and $\Delta$ for the triangles of $G(10, 0.2)$. Decide whether @thm:jsn-extended applies, and give the best bound of @sec:jsn-janson on the probability of no triangle.
:::

::: exercise exr:jsn-harris-20 {level=1}
For $G(20, 0.1)$, compute Harris's lower bound @eq:jsn-harris with the exact product, and Janson's upper bound, on the probability of no triangle.
:::

::: exercise exr:jsn-k0-1000 {level=1}
Find $k_0$ for $n = 1000$ with a program or a calculator. Then evaluate the right side of @eq:jsn-clique-tail for $n = 1000$. What does it say?
:::

::: exercise exr:jsn-k4-pairs {level=1}
In @ex:jsn-k4, explain the counts $6 \binom{n-4}{2}$ and $4(n - 4)$ of the $4$-sets that share $2$ or $3$ vertices with a fixed $4$-set, and the exponents $11$ and $9$.
:::

::: exercise exr:jsn-c4 {level=2}
Let $p > 0$ and $p \, n^{2/3} \to 0$. Show that the probability that $G(n, p)$ has no $4$-cycle is $\exp\big( -(1 + o(1)) \, 3 \binom{n}{4} p^4 \big)$.
:::

::: exercise exr:jsn-alpha-p {level=2}
Let $0 < p < 1$ be fixed, and let $b = 1/(1 - p)$. Show that $\alpha(G(n, p)) < 2 \log_b n + 1$ whp.
:::

::: exercise exr:jsn-colorings {level=2}
Let $\varepsilon > 0$ and $k \le (1 - \varepsilon) \, n / (2 \log_2 n)$. Bound the mean number of proper colorings $V \to [k]$ of $G(n, 1/2)$, and deduce the lower bound of @thm:jsn-chromatic without @cor:jsn-independence-number.
:::

::: exercise exr:jsn-degree-one {level=2}
Let $c$ be a real constant and $p = (\ln n + \ln \ln n + c)/n$. Show with @thm:jsn-brun that the number of vertices of degree $1$ in $G(n, p)$ tends in law to the Poisson law with mean $e^{-c}$.
:::

::: exercise exr:jsn-fixed-points {level=2}
Let $X_n$ be the number of fixed points of a uniform random permutation of $[n]$. Compute $S_r$ exactly, and deduce from @thm:jsn-brun that $X_n$ tends in law to the Poisson law with mean $1$.
:::

::: exercise exr:jsn-four-term {level=2}
Let $p > 0$ and $p \, n^{1/3} \to 0$. Show that the probability that the random set $R \subseteq [n]$ of @sec:jsn-arithmetic has no $4$-term progression is $\exp\big( -(1 + o(1)) \, n^2 p^4 / 6 \big)$.
:::

::: exercise exr:jsn-compute {level=2 compute=true}
For $n = 100$ and $p = 0.003, 0.006, \dots, 0.030$, estimate the probability that $G(n, p)$ has no triangle from $20000$ samples with a fixed seed. Print each estimate with its standard error and the bounds of @alg:jsn-bounds.
:::

::: exercise exr:jsn-lean {level=2 lean=true}
State and prove in Lean with Mathlib that the clique number of a graph is at most its chromatic number, with `SimpleGraph.cliqueNum` and `SimpleGraph.chromaticNumber`. Use `SimpleGraph.cliqueNum_le_chromaticNumber`.
:::

::: exercise exr:jsn-lower-tail {level=3}
In the setting of @def:jsn-setting, let $X$ be the number of events $A_i$ that occur, let $\mu > 0$, and let $0 \le t \le 1$. Prove that
$$ \mathbb{P}\big( X \le (1 - t) \mu \big) \le \exp\Big( -\frac{t^2 \mu^2}{2 (\mu + \Delta)} \Big) . $$
:::

::: exercise exr:jsn-k4-extended {level=3}
Show that there is a constant $c > 0$ with $\mathbb{P}(G(n, p) \text{ has no } K_4) \le e^{-c n^2 p}$ for all large $n$ and $n^{-2/5} \le p \le 1$. Show that the order $n^2 p$ of the exponent is correct for $p \le 1/2$.
:::

::: exercise exr:jsn-clique-p {level=3}
Let $0 < p < 1$ be fixed, let $f(k) = \binom{n}{k} p^{\binom{k}{2}}$, and let $k_0$ be the largest $k$ with $f(k) \ge 1$. Show that $\mathbb{P}(\omega(G(n, p)) < k_0 - 3) \le e^{-n^{2 - o(1)}}$.
:::

::: exercise exr:jsn-chromatic-p {level=3}
Let $0 < p < 1$ be fixed, and let $b = 1/(1 - p)$. Show that $\chi(G(n, p)) = (1 + o(1)) \, n / (2 \log_b n)$ whp.
:::

::: exercise exr:jsn-bollobas {level=4 source=bollobas1988}
Read the paper of Bollobás. Let $k = k_0 - 4$, and let $Y$ be the largest number of cliques of size $k$ in $G(n, 1/2)$ with pairwise at most one common vertex. Prove that $\mathbb{E} Y \ge n^{2 - o(1)}$, and deduce from @cor:expo-graph-lipschitz that $\mathbb{P}(\omega(G(n, 1/2)) < k) \le e^{-n^{2 - o(1)}}$.
:::

::: exercise exr:jsn-laplace {level=4 source=jansonluczakrucinski2000}
Read Chapter 2 of the book of Janson, Łuczak and Ruciński. With $\mu > 0$ and the function $\Psi(s) = \mathbb{E} e^{-sX}$, prove $\mathbb{P}(X = 0) \le e^{-\mu^2/(\mu + \Delta)}$: bound $-(\ln \Psi)'(s)$ from below with @thm:corr-harris, integrate, and let $s \to \infty$. Deduce @eq:jsn-combined from this bound.
:::
