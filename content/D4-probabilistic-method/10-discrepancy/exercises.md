---
title: Exercises
---

::: exercise exr:dsc-subsets-four {level=1}
Let $\mathcal{S}$ be the system of the 15 nonempty subsets of $[4]$. Show that $\operatorname{disc}(\mathcal{S}) = 2$. Then show that the system of all nonempty subsets of $[n]$ has discrepancy $\lceil n/2 \rceil$.
:::

::: exercise exr:dsc-set-sums {level=1}
Let $n = 6$, with the sets $S_1 = \{1, 2, 3\}$, $S_2 = \{2, 4, 6\}$, $S_3 = \{1, 4, 5\}$ and $S_4 = \{3, 5, 6\}$, and let $\chi = (1, -1, -1, 1, 1, -1)$. Compute the four sums $\chi(S_i)$ and $\operatorname{disc}(\mathcal{S}, \chi)$. Find a coloring with discrepancy 1, and show that none has discrepancy 0.
:::

::: exercise exr:dsc-sylvester-four {level=1}
Write down the Sylvester matrix $H_4$ and check that $H_4^{\mathsf T} H_4 = 4 I$. Find the four sets of @thm:dsc-hadamard-lower and show that their discrepancy is 2. Which bound does the theorem give?
:::

::: exercise exr:dsc-progression-count {level=1}
List the arithmetic progressions in $[5]$, and check that there are 22. Show that every set of two points of $[n]$ is an arithmetic progression, so that $\mathcal{P}_n$ has at least $n(n - 1)/2$ sets with two points.
:::

::: exercise exr:dsc-binary-numbers {level=1}
Compute $h(0.1)$ and $h(0.2)$ to three places, and find the least $n$ with $0.6 n - 1 > 0.469 n$. Compare the number of points of $\{-1, 1\}^{20}$ at Hamming distance at most 2 from a given point with the bound $2^{20 h(0.1)}$ of @prop:dsc-binomial-sum.
:::

::: exercise exr:dsc-random-small-sets {level=2}
Let $\mathcal{S}$ be a system of $m \ge 1$ sets, each with at most $s \ge 1$ points. Prove that $\operatorname{disc}(\mathcal{S}) \le \sqrt{2 s \ln(2m)}$. Compute the bound for $m = 10^6$ sets of at most 100 points each, and compare it with the bound of @thm:dsc-random for $n = 10^6$ points.
:::

::: exercise exr:dsc-binomial-lower {level=2}
Let $0 < \alpha < 1$, and let $k = \alpha n$ be an integer. Prove that
$$ \binom{n}{k} \ge \frac{2^{h(\alpha) n}}{n + 1} . $$
Show that the binomial distribution with parameters $n$ and $\alpha$ has its largest value at $k$. What does this say about @prop:dsc-binomial-sum?
:::

::: exercise exr:dsc-hadamard-weak {level=2}
In the proof of @thm:dsc-hadamard-lower, use only $(s + x_1)^2 \ge 0$ in place of the parity step. Show that some set has $\lvert \chi(S_i) \rvert \ge \sqrt{n - 1}/2$, and that $\sqrt{n - 1}/2 \ge (\sqrt{n} - 1)/2$ for $n \ge 1$. For the Sylvester matrix $H_8$, which lower bound follows from @thm:dsc-hadamard-lower and the fact that the discrepancy is an integer?
:::

::: exercise exr:dsc-disc-lindisc {level=2}
For the system of the one set $S_1 = [n]$ with $n \ge 1$, find $\operatorname{disc}$, $\operatorname{herdisc}$ and $\operatorname{lindisc}$. Deduce that the two bounds $\operatorname{disc} \le \operatorname{lindisc}$ and $\operatorname{disc} \le \operatorname{herdisc}$ after @def:dsc-hereditary can be strict. Show also that $\operatorname{lindisc}(\mathcal{S}) \ge 1$ for every system with a nonempty set.
:::

::: exercise exr:dsc-lindisc-start {level=2}
Let $H = \operatorname{herdisc}(\mathcal{S})$, and let $w$ have its entries in $\{-1, -1/2, 0, 1/2, 1\}$. Find $x \in \{-1, 1\}^n$ with $\lvert \sum_{j \in S_i} (x_j - w_j) \rvert \le 3H/2$ for each $i$, with one coloring of the points with $w_j = \pm 1/2$ and then one of the points still at 0.
:::

::: exercise exr:dsc-lean-choose {level=2 lean=true}
In Lean 4 with Mathlib, prove that $\binom{n}{k} \le n^k/k!$ over the real numbers and $\binom{n}{k} \le n^k$ over the natural numbers. Use `Nat.choose_le_pow_div` and `Nat.choose_le_pow`. Prove also $\sum_{i \le k} \binom{n}{i} \le \sum_{i \le k} n^i/i!$, and check that $\sum_{i \le 2} \binom{20}{i} = 211$.
:::

::: exercise exr:dsc-compute-walk {level=2 compute=true}
With the programs in `examples/D4/discrepancy`, draw a random system of 200 sets on 200 points with incidence probability $1/2$. Compute the discrepancy of 20 random colorings and of the coloring `Greedy`. It gives each point in turn the color that makes the sum of the squared set sums smaller. Do the same for @alg:dsc-beck-fiala, and for @alg:dsc-walk with $\gamma = 0.05$, $\delta = \sqrt{n}/2$, $\sqrt{n}$ and $2 \sqrt{n}$, and five seeds each. Which coloring is best, and how do they compare with @thm:dsc-random?
:::

::: exercise exr:dsc-box-count-r {level=3}
Let $r > 1$. Change @eq:dsc-box-condition to $\sum_i \mathbb{E}[\log_2 (1/w_i(B_i))] \le cn/r$. Prove that some box holds at least $(1 - 1/r) \, 2^{(1 - c) n}$ colorings. Check that $r = 2$ gives @prop:dsc-box-count.
:::

::: exercise exr:dsc-partial-fifth {level=3}
Let $n \ge 13$, $m \ge 1$ and $\lambda \ge 2$, with $m \, e^{-\lambda^2/2} (\lambda^2/\ln 2 + 6) \le n/10$. Prove that a system of $m$ sets on $n$ points has a partial coloring with at least $n/5$ colored points and $\lvert y(S_i) \rvert < \lambda \sqrt{n}$ for each $i$. Use $h(0.2) < 0.722$.
:::

::: exercise exr:dsc-beck-fiala-lindisc {level=3}
Let each point lie in at most $t \ge 1$ sets. Start the floating coloring of @thm:dsc-beck-fiala at $w \in [-1, 1]^n$, with the rule $x(S) = w(S)$ for the active sets. Prove that it ends at a coloring $x$ with $\lvert \sum_{j \in S} (x_j - w_j) \rvert < 2t$ for each set $S$. Deduce that $\operatorname{lindisc}(\mathcal{S}) < 2t$. Compare with the bound that @thm:dsc-beck-fiala and @thm:dsc-lindisc give together.
:::

::: exercise exr:dsc-intervals {level=3}
Let $\mathcal{S}$ be the system of the intervals of $[n]$. Prove $\operatorname{lindisc}(\mathcal{S}) \le 2$ without @thm:dsc-lindisc. For $w \in [-1, 1]^n$, choose $x_1, x_2, \dots$ in turn so that every sum $P_k = \sum_{j \le k} (x_j - w_j)$ lies in $[-1, 1]$. Find also a vector $w$ that shows $\operatorname{lindisc}(\mathcal{S}) \ge 1$.
:::

::: exercise exr:dsc-six {level=4 source=spencer1985}
Use @exr:dsc-partial-fifth in the rounds of @thm:dsc-spencer for $m = n$, with the least $\lambda_j \ge 2$ that the exercise allows in round $j$. Show that $n$ sets on $n$ points have discrepancy less than $40 \sqrt{n}$ for all large $n$.
:::

::: exercise exr:dsc-beck-fiala-matrix {level=4 source=beckfiala1981}
Let $A$ be a real $m \times n$ matrix whose columns have $\sum_i \lvert a_{ij} \rvert \le 1$. Prove that for each $w \in [-1, 1]^n$ there is $x \in \{-1, 1\}^n$ with $\lvert (A (x - w))_i \rvert < 2$ for each $i$. Deduce @thm:dsc-beck-fiala.
:::
