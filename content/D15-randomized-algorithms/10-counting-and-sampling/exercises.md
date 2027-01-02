---
title: Exercises
---

::: exercise exr:cntg-kmn {level=1}
Count the matchings of the complete bipartite graphs $K_{2,2}$ and $K_{3,3}$ by their sizes. Show that $K_{m,n}$ has $\sum_{k \ge 0} \binom{m}{k} \binom{n}{k} k!$ matchings.
:::

::: exercise exr:cntg-fibonacci {level=1}
Let $P_n$ be the path with $n$ vertices. Show that $|\mathcal{M}(P_n)| = F_{n+1}$, where $F_1 = F_2 = 1$ and $F_{r+1} = F_r + F_{r-1}$. Split the matchings by whether they contain the last edge. Give the values for $P_2, \dots, P_8$.
:::

::: exercise exr:cntg-p4-ratio {level=1}
Take the path $P_4$ with the edges $e_1 = 12$, $e_2 = 23$, $e_3 = 34$ in this order.

1. Find $|\mathcal{M}(G_i)|$ for $0 \le i \le 3$ and the three ratios of @prop:cntg-matching-ratios.
2. Each $X_i$ is the share of $s = 10$ exact samples of $\mathcal{M}(G_i)$ that miss $e_i$. Find the exact value of $\operatorname{Var} Y/(\mathbb{E} Y)^2$ for $Y = X_1 X_2 X_3$, and compare it with the bound of @thm:cntg-product-estimator with $c = 1$.
:::

::: exercise exr:cntg-log-estimate {level=1}
Let $0 < \varepsilon \le 1$. An algorithm outputs a number $L$ with $|L - \ln f(x)| \le \varepsilon/2$ with probability at least $1 - \delta$. Show that $e^L$ is an $(\varepsilon, \delta)$ estimate of $f(x)$.
:::

::: exercise exr:cntg-two-clauses {level=1}
Take the formula $(x_1 \wedge x_2) \vee (x_2 \wedge x_3)$ in the variables $x_1, x_2, x_3$. Find the sets $S_1$ and $S_2$ of @alg:cntg-karp-luby, the number $W$, the number of solutions and the probability $p$ of a hit. For $\varepsilon = \frac12$, find the number $N$ of trials of @thm:cntg-karp-luby, and the exact relative variance $\operatorname{Var} Z/|S|^2$ for this $N$.
:::

::: exercise exr:cntg-variance-bound {level=2}
The proof of @thm:cntg-product-estimator uses $e^t \le 1 + t + (e - 2) t^2$ for $0 \le t \le 1$.

1. Prove this inequality from the series of $e^t$.
2. Show that the bound $\varepsilon^2/8$ of the theorem is at most twice too large: if $\operatorname{Var} X_i = c\mu_i^2/s$ for all $i$ and $s = 16 c\ell/\varepsilon^2$, then $\operatorname{Var} Y/(\mathbb{E} Y)^2 \ge \varepsilon^2/16$.
:::

::: exercise exr:cntg-plain-monte-carlo {level=2}
The plain Monte Carlo estimator for a formula in $n$ variables draws $N$ uniform assignments and outputs $2^n$ times the share that satisfy the formula.

1. For the formula $x_1 \wedge \dots \wedge x_n$, show that the estimate is $0$ with probability at least $1 - N 2^{-n}$.
2. Conclude that the estimator needs $N \ge 3 \cdot 2^{n-2}$ for the guarantee of @def:cntg-fpras on this formula, for every $\varepsilon < 1$.
3. Why does the estimator of Karp and Luby not have this problem?
:::

::: exercise exr:cntg-independent-sets {level=2}
Let $\mathcal{I}(H)$ be the set of independent sets of a graph $H$.

1. Show that independent sets are self-reducible (@def:cntg-self-reducible): give the children of a node and the bijection.
2. Let $e = uv$ be an edge of $H$. Show that $|\mathcal{I}(H)| \ge \frac12 |\mathcal{I}(H - e)|$.
3. For the path $P_3$ with the edges $12$ and $23$, find $|\mathcal{I}(G_0)|$, $|\mathcal{I}(G_1)|$ and $|\mathcal{I}(G_2)|$. Do the same for the cycle $C_4$ with the edges $12, 23, 34, 41$.
4. Explain how @thm:cntg-jvv-counting turns a fully polynomial almost uniform sampler for independent sets into a fully polynomial randomized approximation scheme for their number. Which of its two forms do you use?
:::

::: exercise exr:cntg-exact-sampler {level=2}

1. Let $\Omega$ be self-reducible, and suppose that $f$ can be computed exactly. Show that the walk down the tree that goes to each child with its exact share outputs a uniform element of $\Omega(x)$ when $\Omega(x) \ne \emptyset$.
2. Take the matchings of the path $P_3$ with the tree of @ex:cntg-self-reducible, and $\eta = \frac18$. A counter gives $2e^{-\eta}$ for the node $P_3 - 1$ and the exact count at all other nodes. Find the estimated probability $\tilde p$ of each of the $3$ matchings. Find the law of the output and its distance from uniform when every trial accepts.
3. Do the same with the rejection of step 5 of @alg:cntg-jvv-sampler, first with $\beta = \frac13$ and then with the value $\beta$ of step 2, where $d = 3$ and $\hat C = 3$.
:::

::: exercise exr:cntg-colouring-sharp {level=2}

1. Show that equality holds in @prop:cntg-colouring-ratios for $H = K_{\Delta + 1}$ and any edge $e$, for each $q \ge \Delta + 1$.
2. Take $K_3$ with the edges $12, 13, 23$ and $q = 3$. Find the sizes of $\Omega_3(G_i)$ for $0 \le i \le 3$ and the three ratios.
3. Show that for $q = \Delta$ the ratio can be $0$, so the bound $\frac12$ fails.
:::

::: exercise exr:cntg-grid {level=2 compute=true}
Write a program that counts the matchings of a graph by the recursion of @ex:cntg-self-reducible, and that draws exact uniform matchings by the walk of @exr:cntg-exact-sampler.

1. Find the number of matchings of the $4 \times 4$ grid graph, with its $24$ edges.
2. Run the product estimator of @sec:cntg-product with exact samples for $\varepsilon = \frac12$, so with $s = \lceil 64 \cdot 24 \cdot 4 \rceil$ samples for each ratio, $20$ times with fixed seeds. How many estimates lie within $25\%$ of the true count? Compare with the promise of the theorem.
:::

::: exercise exr:cntg-boxes {level=2}
Let $R_1, \dots, R_n$ be rectangles in the plane with sides parallel to the axes. Adapt @alg:cntg-karp-luby to estimate the area of their union. Prove that the estimate is unbiased, and that $N = \lceil 4n/\varepsilon^2 \rceil$ trials give an error of at most $\varepsilon$ times the area with probability at least $\frac34$. What is the cost of one trial?
:::

::: exercise exr:cntg-bias-constants {level=3}
Change @thm:cntg-jvv-counting so that it asks only $\rho_i \ge 1/k$ for an integer $k \ge 2$.

1. Show that with the tolerance $\eta = \varepsilon/(3k\ell)$, each mean $\mu_i$ lies between $(1 - \frac{\varepsilon}{3\ell}) \rho_i$ and $(1 + \frac{\varepsilon}{3\ell}) \rho_i$, and $\mu_i \ge 2/(3k)$.
2. Show that $\operatorname{Var} X_i \le c\mu_i^2/s$ with $c = \frac{3k}{2} - 1$.
3. Conclude that $s = \lceil 288 (3k - 2) \ell/\varepsilon^2 \rceil$ samples for each ratio give the same conclusion as the theorem. Check that $k = 2$ gives the constants of the theorem.
:::

::: exercise exr:cntg-bootstrap {level=3}
This exercise makes a sampler with one fixed tolerance into a sampler with any tolerance. Take the matchings of a graph $G$ with $n$ vertices and $m \ge 1$ edges. Suppose that a sampler, for each graph $H$ with at most $n$ vertices and at most $m$ edges, outputs a matching of $H$ whose law lies within $1/(24m(n + 1))$ of uniform, in time $t$.

1. Show that the proof of @thm:cntg-jvv-sampling uses the scheme only with the accuracy $\eta/2$, where $\eta = 1/(2d + 2)$, and that the depth of the tree of @ex:cntg-self-reducible for $G$ satisfies $d \le n$.
2. Use @thm:cntg-jvv-counting to build, from the sampler, a counter for each node $H$ of the tree that is within the factor $1 \pm \frac{1}{4(n + 1)}$ of $|\mathcal{M}(H)|$ with probability at least $\frac34$.
3. Conclude that there is an almost uniform sampler for the matchings of $G$ whose running time for the tolerance $\delta$ is at most $t$ times a polynomial in $n$, $m$ and $\ln(1/\delta)$.
:::

::: exercise exr:cntg-cnf {level=3}
A formula in conjunctive normal form is a conjunction of clauses, each a disjunction of literals. Suppose that the number of its satisfying assignments has a fully polynomial randomized approximation scheme. Show that the satisfiability of these formulas has a randomized algorithm that runs in polynomial time and never errs on a formula without solutions, in the following steps.

1. Show that an estimate within the factor $1 \pm \frac12$ is positive exactly when the formula has a solution.
2. Fix the variables one at a time: put $x_1 = 1$ if the median of the estimates for the formula with $x_1 = 1$ is positive, and $x_1 = 0$ otherwise, and go on with $x_2, \dots, x_n$. Use medians with the failure probability $\frac{1}{4n}$ for each call.
3. Output "satisfiable" only if the final assignment satisfies the formula. Show that the algorithm never errs on a formula without solutions, and that it answers "satisfiable" with probability at least $\frac34$ on a formula with solutions. (D14 Chapter 7 draws the consequence NP $=$ RP.)
:::

::: exercise exr:cntg-volume {level=4}
Let $K$ be a convex set in the plane with $B(0, 1) \subseteq K \subseteq B(0, r)$, where $B(0, t)$ is the disc of radius $t$ about $0$ and $r > 1$. Put $k = \lceil 2 \log_2 r \rceil$ and $K_i = K \cap B(0, 2^{i/2})$ for $0 \le i \le k$.

1. Show that $K_0 = B(0, 1)$ and $K_k = K$.
2. Show that $K_i \subseteq \sqrt{2} \, K_{i-1}$ for $1 \le i \le k$. Use that $K$ is convex and contains $0$. Conclude that $\mathrm{area}(K_{i-1}) \ge \frac12 \mathrm{area}(K_i)$.
3. Write $\mathrm{area}(K)$ as $\pi$ times a product of $k$ ratios, each at least $1$.
4. Suppose that for each $i$ a sampler gives points of $K_i$ whose law lies within $\eta = \varepsilon/(6k)$ of the uniform law on $K_i$ in total variation. Show that the proof of @thm:cntg-jvv-counting still works with areas in place of sizes, and give the estimate of $\mathrm{area}(K)$.
5. For the square $[-5, 5]^2$, find $r$, $k$ and the number of samples for each ratio at $\varepsilon = \frac12$.
:::

::: exercise exr:cntg-lean-median {level=2 lean=true}
The median trick rests on a fact about order. Let $z_0, \dots, z_{2k}$ be real numbers, and let $m$ be a median: at least $k + 1$ of the $z_j$ are at most $m$, and at least $k + 1$ are at least $m$. If at least $k + 1$ of the $z_j$ lie in the interval $[a, b]$, then $m \in [a, b]$. Prove this on paper, and then in Lean.

```lean
import Mathlib

theorem median_mem (k : ℕ) (z : Fin (2 * k + 1) → ℝ) (m a b : ℝ)
    (hle : k + 1 ≤ (Finset.univ.filter (fun j => z j ≤ m)).card)
    (hge : k + 1 ≤ (Finset.univ.filter (fun j => m ≤ z j)).card)
    (hin : k + 1 ≤ (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)).card) :
    a ≤ m ∧ m ≤ b := by
  sorry
```
:::
