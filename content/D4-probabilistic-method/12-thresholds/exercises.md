---
title: Exercises
---

::: exercise exr:kkc-two-or-one {level=1}
Let $\mathcal{F}$ be the up-set of the subsets of $\{1, 2, 3\}$ that contain $\{1, 2\}$ or $\{3\}$. Find $\mu_p(\mathcal{F})$ as a polynomial, and find $p_c(\mathcal{F})$ to four places. Find the cheapest cover at each $p$, and compute $q(\mathcal{F})$.
:::

::: exercise exr:kkc-triangles {level=1}
Let $X$ be the $6$ edges of $K_4$, and let $\mathcal{F}$ be the up-set of the graphs on $[4]$ with a triangle. Find a cover of cost $1/2$ at $p = 1/2$, and a cover of cost $1/2$ at $p = 1/4$ with $2$ members. Show that $q(\mathcal{F}) \ge 1/2$.
:::

::: exercise exr:kkc-find-sunflower {level=1}
Find a sunflower with $3$ petals in the family $\{1, 2, 8\}$, $\{1, 3, 6\}$, $\{2, 5, 7\}$, $\{2, 6, 7\}$, $\{3, 4, 9\}$, $\{4, 7, 8\}$, $\{4, 8, 9\}$. Is it the only one? Does @thm:kkc-erdos-rado force one in a family of $7$ sets of size $3$?
:::

::: exercise exr:kkc-pm-four {level=1}
Show that the uniform measure on the $3$ perfect matchings of $K_4$, the minimal elements of $\mathcal{F}_3$ in @ex:kkc-three-families, is $\tau$-spread with $\tau = 1/\sqrt{3}$, and with no smaller $\tau$. Which bounds on $q$ and $q_f$ does @prop:kkc-spread-bound give? Compare them with $q = 1/\sqrt{6}$.
:::

::: exercise exr:kkc-rounds-ten {level=1}
For $\ell = 10$, list the bounds $\ell_0, \ell_1, \dots$ of the rounds in @sec:kkc-park-pham and find $r$. Compute the bound $\frac{1}{4} \sum_{i=1}^{r} 2^{-\ell_{i-1}}$ on $\mathbb{E}[C]$. For $\rho = 0.1$, compare $p' = 1 - (1 - \rho)^r$ with $r \rho$.
:::

::: exercise exr:kkc-cover-cost {level=2}
Let $\mathcal{F}$ be a nontrivial up-set, and let $c(p)$ be the least cost of a cover of $\mathcal{F}$ at $p$. Prove that $\mu_p(\mathcal{F}) \le c(p)$ for each $p \in [0, 1]$, and deduce @thm:kkc-q-le-pc. Show that equality holds for each $p$ when $\mathcal{F}$ is the up-set of the sets that contain a fixed set $A$.
:::

::: exercise exr:kkc-rows-m {level=2}
Let $m \ge 1$ and $n \ge 2$, and let $\mathcal{F}$ be the up-set of the subsets of $[m] \times [n]$ that meet each of the $m$ rows. Prove that $1/(2n) \le q(\mathcal{F}) < 1/n$. Let $L = \ln(m / \ln 2)$. Prove that $p_c(\mathcal{F}) \ge L/(n + L)$. For $m = n^3$, compare $p_c(\mathcal{F}) / q(\mathcal{F})$ with $\ln \ell(\mathcal{F})$.
:::

::: exercise exr:kkc-erdos-rado-most {level=2}
Prove that a family of more than $w! \, (r - 1)^w$ distinct sets, each with at most $w$ points, holds a sunflower with $r$ petals. Add new points to each set, distinct for distinct sets, so that all sets have size $w$.
:::

::: exercise exr:kkc-sunflower-graph {level=2}
Let $r \ge 2$. Prove without @thm:kkc-erdos-rado that a graph with more than $2 (r - 1)^2$ edges has $r$ pairwise disjoint edges or $r$ edges at one vertex. Show that $K_{r-1, r-1}$ has neither.
:::

::: exercise exr:kkc-fixed-set {level=2}
Let $g$ be a weak cover of a nontrivial up-set $\mathcal{F}$, with cost $c$ at $p$. Prove that $\mu_p(\mathcal{F}) \le c$, and deduce @prop:kkc-fractional. For the up-set of the sets that contain a fixed set $A$ with $a \ge 1$ points, compute $q$, $q_f$ and $p_c$.
:::

::: exercise exr:kkc-lean-upset {level=2 lean=true}
In Lean, let `kkcFamily` be the family of the subsets of `Fin 3` that contain `{0, 1}` or `2`. Prove `IsUpperSet kkcFamily`, and deduce with `IsUpperSet.compl` that its complement is a lower set. Do the same for the family of the sets that contain a member of a given `Finset` of sets.
:::

::: exercise exr:kkc-compute-ratio {level=2 compute=true}
Draw $50$ random families on at most $8$ points. For each, compute $\mu_p$ with @alg:kkc-mu-p, $p_c$ with @alg:kkc-critical and $q$ with @alg:kkc-expectation-threshold. Print $p_c / (q \ln \ell)$ for the families with $\ell \ge 2$. How far below $46.2$ is the largest ratio?
:::

::: exercise exr:kkc-fragment-uniform {level=3}
Let $\mathcal{H}'$, $m$ and $M_t$ be as in @lem:kkc-fragment, with $|X| = N$, but let $W$ be a uniform random subset of $X$ of size $w$, with $w + t \le N$. Prove that
$$ \mathbb{E}[M_t] \le \binom{m}{t} \binom{N}{w + t} \Big/ \binom{N}{w} . $$
:::

::: exercise exr:kkc-thirds {level=3}
Run the proof of @thm:kkc-park-pham with $\rho = 64 p$ and the bounds $\ell_i = \lfloor \ell_{i-1}/3 \rfloor$. Prove that $p_c(\mathcal{F}) \le 64 \, q(\mathcal{F}) \big( \lfloor \log_3 \ell \rfloor + 1 \big)$. Which bound is better for large $\ell$?
:::

::: exercise exr:kkc-hamilton-path {level=3}
Let $n \ge 2$, and let $\mathcal{F}$ be the up-set of the graphs on $[n]$ with a Hamilton path. Prove that the uniform measure on the Hamilton paths of $K_n$ is $(2e/n)$-spread, and deduce that $p_c(\mathcal{F}) \le 32 e \big( \lfloor \log_2 (n - 1) \rfloor + 1 \big) / n$.
:::

::: exercise exr:kkc-partite-matching {level=3}
Let $k \ge 2$ and $n \ge 1$. Let $V_1, \dots, V_k$ be disjoint sets of $n$ points, and let $X = V_1 \times \dots \times V_k$ be the possible edges, each with one point in each part. Let $\mathcal{F}$ be the up-set of the sets of edges with a perfect matching. Prove that $p_c(\mathcal{F}) \le 16 (e/n)^{k-1} \big( \lfloor \log_2 n \rfloor + 1 \big)$.
:::

::: exercise exr:kkc-epsilon {level=4}
Let $0 < \varepsilon \le 1$, let $\mathcal{F}$ be a nontrivial up-set, and let $p = 16 \, \varepsilon^{-2} q(\mathcal{F}) \big( \lfloor \log_2 \ell \rfloor + 1 \big)$. Prove that $\mu_p(\mathcal{F}) \ge 1 - \varepsilon$ when $p \le 1$. Change $\rho$ in the proof of @thm:kkc-park-pham.
:::

::: exercise exr:kkc-duality {level=4 source=frankston2021}
Let $\mathcal{F}$ be a nontrivial up-set that is not weakly $p$-small. Prove by linear programming duality that its minimal elements carry a $(2p)$-spread measure. Let $\tau^*$ be the infimum of the $\tau$ for which they carry a $\tau$-spread measure. Deduce that $q_f(\mathcal{F}) \le \tau^* \le 2 q_f(\mathcal{F})$.
:::
