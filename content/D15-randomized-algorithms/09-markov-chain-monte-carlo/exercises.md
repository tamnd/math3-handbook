---
title: Exercises
---

::: exercise exr:mcmc-c5-count {level=1}
Show that the cycle $C_5$ has exactly $30$ proper colourings with $3$ colours. Colour the vertices $1, 2, 3, 4$ first, and count the cases where the vertices $1$ and $4$ have the same colour.
:::

::: exercise exr:mcmc-metropolis-uniform {level=1}
Let $G$ be a connected graph with the largest degree $\Delta$. Write the Metropolis chain (@def:mcmc-metropolis) for the uniform law on the vertices of $G$, with $H = G$ and $M = \Delta$. How does it differ from the simple random walk on $G$, and which law is stationary for the simple random walk?
:::

::: exercise exr:mcmc-hardcore-p3 {level=1}
Write the transition matrix of Glauber dynamics for the hardcore model with $\lambda = 1$ on the path $1, 2, 3$. Check that the uniform law on the $5$ independent sets satisfies detailed balance.
:::

::: exercise exr:mcmc-two-states {level=1}
A chain on $\{0, 1\}$ has $P(0, 1) = 1$ and $P(1, 0) = P(1, 1) = \frac12$. Find its stationary law.
:::

::: exercise exr:mcmc-threshold-values {level=1}
Show that $\lambda_c(3) = 4$ and $\lambda_c(4) = \frac{27}{16}$. For $\Delta = 4$, by what factor is $\lambda_c(\Delta)$ larger than the bound $1/(\Delta - 1)$ of @prop:mcmc-hardcore-fast?
:::

::: exercise exr:mcmc-lean {level=2 lean=true}
Let $0 \le p, q \le 1$ with $p + q > 0$. The chain on two states with $P(0, 1) = p$ and $P(1, 0) = q$ has the stationary law $\big(\frac{q}{p + q}, \frac{p}{p + q}\big)$. Prove this in Lean. The Lean statement is the equation $\pi P = \pi$ for this vector; that its entries are nonnegative and add up to $1$ is clear.

```lean
import Mathlib

theorem two_state_stationary (p q : ℝ) (h : p + q ≠ 0) :
    Matrix.vecMul ![q / (p + q), p / (p + q)] !![1 - p, p; q, 1 - q] =
      ![q / (p + q), p / (p + q)] := by
  sorry
```
:::

::: exercise exr:mcmc-cycle-count {level=2}
Show that $C_n$ with $n \ge 3$ has $(q - 1)^n + (-1)^n (q - 1)$ proper colourings with $q$ colours. Count the proper colourings of the path with $n$ vertices whose ends have different colours, and use induction on $n$.
:::

::: exercise exr:mcmc-few-colours {level=2}
With $q = \Delta + 1$ colours, irreducibility depends on the graph.

1. Show that each proper colouring of the complete graph $K_{\Delta + 1}$ with $\Delta + 1$ colours is frozen: $P(x, x) = 1$.
2. Show that Glauber dynamics on the proper $3$-colourings of a path is irreducible. Use induction on the number of vertices, and move the last vertex out of the way when its neighbour must change.
:::

::: exercise exr:mcmc-outside {level=2}
Let $\Omega$ be the set of proper $3$-colourings of $C_5$, and let $H$ join two maps that differ at one vertex.

1. Show that $ababc$ and $acbac$ differ at $3$ vertices, but that no path in $H$ inside $\Omega$ joins them.
2. Explain why @thm:mcmc-path-coupling lets the edges of $H$ leave $\Omega$, and why the proof of @thm:mcmc-colourings needs this even when the chain is irreducible on $\Omega$.
:::

::: exercise exr:mcmc-knn {level=2}
Take the hardcore model with $\lambda = 1$ on $K_{n, n}$.

1. For $n = 1$, compute $d(t)$ for $t = 1, 2, 3$, and show that $t_{\mathrm{mix}}(\frac14) = 3$.
2. Find the least $n$ for which the bound of @prop:mcmc-bipartite-bottleneck is larger than $10^6$.
3. For a general $\lambda > 0$ and $n \ge 1$, show that the bound is at least $\frac12 (1 + \lambda)^n$.
:::

::: exercise exr:mcmc-forward {level=2}
Use the chain of @exr:mcmc-two-states with the random map $f(0, u) = 1$, $f(1, u) = u$, where $u$ is $0$ or $1$ with the chance $\frac12$ each.

1. Run two copies forward from $0$ and $1$ with the same inputs until they first meet. Show that they always meet at $1$, so this output does not have the stationary law.
2. Show that @alg:mcmc-cftp with this map outputs $0$ with the chance $\frac13$.
:::

::: exercise exr:mcmc-compute {level=2 compute=true}
Write a program that builds Glauber dynamics on the proper colourings of a cycle as an exact matrix and computes $d(t)$ in exact rationals.

1. Find $t_{\mathrm{mix}}(\frac14)$ for $C_6$ with $4$ colours. Is this case covered by @thm:mcmc-colourings?
2. Find $t_{\mathrm{mix}}(\frac14)$ for $C_5$ with $5$ colours, and compare it with the bound of @thm:mcmc-colourings.
3. Run the chain on $C_5$ with $5$ colours $10^5$ times from $abcde$ with a fixed seed. Estimate the chance that the vertex $1$ has the colour $a$ at the times $5$, $10$ and $20$, with $95\%$ intervals, and compare with the exact values.
:::

::: exercise exr:mcmc-bipartite-monotone {level=2}
Let $G$ be a bipartite graph with the sides $L$ and $R$. For independent sets put $I \preceq J$ if $I \cap L \subseteq J \cap L$ and $I \cap R \supseteq J \cap R$. Show that this order has the least element $R$ and the greatest element $L$. Show that Glauber dynamics for the hardcore model, with the same vertex and the same coin in both copies, is a monotone random map.
:::

::: exercise exr:mcmc-metropolis-colouring {level=3}
The Metropolis chain for colourings picks a vertex $w$ and a colour $c \in [q]$ uniformly, and gives $w$ the colour $c$ if no neighbour of $w$ has $c$. It runs on all of $[q]^V$. Let $x$ and $y$ differ only at $v$. Couple the steps by the same $w$ and $c$, except that for $w$ a neighbour of $v$ the copy $y$ uses the colour $c$ with $x(v)$ and $y(v)$ swapped. Show that $\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac{q - 2\Delta}{qn}$, and conclude that $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{qn}{q - 2\Delta} \ln \frac{n}{\varepsilon} \rceil$ for $q > 2\Delta$.
:::

::: exercise exr:mcmc-cftp-time {level=3}
Let $f$ be a monotone random map on $S$ with $\hat 0$ and $\hat 1$. Let $h(x)$ be the length of the longest chain $\hat 0 = x_0 \prec x_1 \prec \dots \prec x_m = x$, and $\ell = h(\hat 1)$. Let $T^{*}$ be the least $t$ with $f_t \circ \dots \circ f_1$ constant, for independent maps $f_1, f_2, \dots$. Let $T_{\mathrm{mix}}$ be the least $k$ with $\bar d(k) \le 1/e$.

1. Let $X_k$ and $Y_k$ be the forward copies from $\hat 0$ and $\hat 1$. Show that $\mathbb{P}(X_k \ne Y_k) \le \mathbb{E}[h(Y_k) - h(X_k)] \le \ell \, \bar d(k)$.
2. Show that $\mathbb{P}(T^{*} > k_1 + k_2) \le \mathbb{P}(T^{*} > k_1) \, \mathbb{P}(T^{*} > k_2)$.
3. Let $k = T_{\mathrm{mix}} \lceil 1 + \ln \ell \rceil$. Show that $\mathbb{P}(T^{*} > k) \le 1/e$ and $\mathbb{E} T^{*} < 2k$.
:::

::: exercise exr:mcmc-ising-high {level=3}
Take Glauber dynamics for the Ising model with $\beta \ge 0$ on a graph with $n$ vertices and the largest degree $\Delta$.

1. Show that $p_v = \frac12 (1 + \tanh(\beta s_v))$. If $\sigma$ and $\tau$ differ only at a neighbour of $w$, show that $|p_w(\sigma) - p_w(\tau)| \le \tanh \beta$.
2. Couple one step by the same vertex and the same $K$. Show that if $\Delta \tanh \beta < 1$, then $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{n}{1 - \Delta \tanh \beta} \ln \frac{n}{\varepsilon} \rceil$. This is Theorem 15.1 of [@levin2017].
:::

::: exercise exr:mcmc-star {level=3}
Take the star $K_{1, n}$ with $n \ge 2$ leaves and $3$ colours.

1. Show that Glauber dynamics on its $3 \cdot 2^n$ proper colourings is irreducible, although $q < \Delta + 2$.
2. Let $A$ be the set of colourings with the colour $1$ at the centre. Show that $\pi(A) = \frac13$ and $\Phi(A) = \frac{1}{(n + 1) 2^n}$, and conclude that $t_{\mathrm{mix}}(\frac14) \ge (n + 1) 2^{n} / 4$.
:::

::: exercise exr:mcmc-trees {level=4}
Lucier and Molloy proved a bound for $k \ge 4$ colours and each fixed $\Delta$ [@luciermolloy2011]. Glauber dynamics in continuous time on the $k$-colourings of a tree with $n$ vertices and the largest degree $\Delta$ mixes in time $n^{O(1 + \Delta/(k \ln \Delta))}$. The star shows that the bound on $\Delta$ is needed. This exercise proves their lower bound. In continuous time each vertex has a clock that rings at the rate $1$, and when it rings the vertex takes a uniform allowed colour. Let $T$ be the complete tree of height $h$ in which each vertex that is not a leaf has $b$ children, let $k \ge 3$, and start from a uniform proper colouring. Put
$$
\gamma = \frac{1}{20 (k - 1)^2} \Big(1 - \frac{9}{10 (k - 1)}\Big)^{-b},
    \qquad T_i = \frac{\gamma^i}{10 (k - 1)} .
$$

1. Show that the colouring at each time is uniform, and that given the colour of a vertex $v$ the subtrees of its children have independent colourings, with each child uniform on the other $k - 1$ colours.
2. Say that the children of $v$ avoid a colour at the time $t$ if some colour other than that of $v$ is on none of them. Let $v$ have the height $i \ge 1$, and let $\gamma > 1$. Show by induction on $i$ that, given the colour of $v$ at the start, the children of $v$ avoid a colour in a time interval of length $T_i$ with the chance at most $\frac{1}{10(k - 1)}$. Cut the interval into pieces of length $T_{i-1}$, bound the chance for one piece and one colour by a product over the children, and use Markov's inequality on the number of bad pieces.
3. Conclude that the root keeps its colour up to the time $T_h$ with the chance at least $1 - \frac{1}{10(k - 1)}$, and that $d(T_h) > \frac13$. Show that $T_h$ is at least a power of $n$ whose exponent grows like $9b/(10 (k - 1) \ln b)$.
:::

## Talk about it

- The chain of @sec:mcmc-opening fails with $3$ colours on $C_5$ and works with $5$. Which step of the proof of @thm:mcmc-colourings needs $q > 2\Delta$, and which only $q \ge \Delta + 2$?
- Coupling from the past gives exact samples. Why do people still run chains for a fixed number of steps?
- *Teach it.* Explain at a blackboard, in ten minutes, why coupling from the past must keep its old inputs, with the chain of @exr:mcmc-forward as the example.
