---
title: Exercises
---

::: exercise exr:corr-list-upsets {level=1}
List the up-sets of $\mathcal{P}([2])$. Which of them are also down-sets?
:::

::: exercise exr:corr-harris-g3 {level=1}
In $G(3, p)$ let $A$ be the event that the graph has at least one edge, and $B$ the event that it has at least two edges. Find $\mathbb{P}_p(A)$, $\mathbb{P}_p(B)$ and $\mathbb{P}_p(A \cap B)$, and check @thm:corr-harris. For which $p$ is the gap $0$?
:::

::: exercise exr:corr-daykin-check {level=1}
Check @eq:corr-daykin for $\mathcal{A} = \{\{1\}, \{2\}\}$ and $\mathcal{B} = \{\{1\}, [2]\}$. Find two nonempty families with equality in @eq:corr-daykin.
:::

::: exercise exr:corr-tree-edges {level=1}
The complete graph $K_4$ has $16$ spanning trees. Let $T$ be one of them, chosen uniformly. Find $\mathbb{P}(e \in T)$ for an edge $e$. Find $\mathbb{P}(e \in T, \, f \in T)$ for two edges with a common vertex, and for two disjoint edges, and compare with @prop:corr-spanning-tree.
:::

::: exercise exr:corr-conditioning {level=2}
Let $Q$ be an increasing and $R$ a decreasing property of graphs on $[n]$, with $\mathbb{P}_p(R) > 0$. Show that $\mathbb{P}_p(Q \mid R) \le \mathbb{P}_p(Q)$. Deduce that a planar $G(n, p)$ is at most as likely to be connected as $G(n, p)$ itself.
:::

::: exercise exr:corr-product-mixed {level=2}
Let $\mathcal{U}_1, \dots, \mathcal{U}_k$ be up-sets and $\mathcal{D}_1, \dots, \mathcal{D}_l$ down-sets of subsets of $[n]$, with $k, l \ge 1$. Let $\mathcal{I}$ be the intersection of all $k + l$ families. Show that $\mu_p(\mathcal{I}) \le \mu_p(\bigcap_i \mathcal{U}_i) \, \mu_p(\bigcap_j \mathcal{D}_j)$, and that $\mu_p(\mathcal{I}) \le \prod_i \mu_p(\mathcal{U}_i) \prod_j \mu_p(\mathcal{D}_j)$ can fail.
:::

::: exercise exr:corr-daykin-downsets {level=2}
Let $\mathcal{A}$ and $\mathcal{B}$ be down-sets of subsets of $[n]$. Show that $\mathcal{A} \wedge \mathcal{B} = \mathcal{A} \cap \mathcal{B}$, and deduce $|\mathcal{A}| \, |\mathcal{B}| \le 2^n \, |\mathcal{A} \cap \mathcal{B}|$ from @cor:corr-daykin.
:::

::: exercise exr:corr-product-lsm {level=2}
Let $\mu$ be a probability measure on $\mathcal{P}([n])$ with $\mu(S) > 0$ for each $S$, and with equality in @eq:corr-lsm for all $S, T$. Show that $\mu = \mu_p$ for some $p$ with each $p_i$ in $(0, 1)$.
:::

::: exercise exr:corr-holley-monotone {level=2}
Let $p, q \in [0, 1]^n$ with $p_i \le q_i$ for each $i$. Show that $\mu_1 = \mu_p$ and $\mu_2 = \mu_q$ satisfy @eq:corr-holley, and deduce that $\mu_p(\mathcal{U}) \le \mu_q(\mathcal{U})$ for each up-set $\mathcal{U}$.
:::

::: exercise exr:corr-bk-example {level=2}
Let $n = 3$, let $\mathcal{A}$ be the family of the sets that meet $\{1, 2\}$, and $\mathcal{B}$ the family of the sets that meet $\{2, 3\}$. Find $\mathcal{A} \square \mathcal{B}$. With $p_1 = p_2 = p_3 = p$, compare $\mu_p(\mathcal{A} \square \mathcal{B})$ with $\mu_p(\mathcal{A}) \, \mu_p(\mathcal{B})$ and with $\mu_p(\mathcal{A} \cap \mathcal{B})$.
:::

::: exercise exr:corr-compute {level=2 compute=true}
For $n = 2, \dots, 12$, draw $100$ pairs of random increasing functions on $\mathcal{P}([n])$ and a random product measure for each pair. Compute each gap $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g]$ by @alg:corr-exact-mean, and report the least and the largest. Then check @thm:corr-four-functions by @alg:corr-check-four on random log-supermodular measures for $n \le 6$.
:::

::: exercise exr:corr-lean {level=2 lean=true}
State and prove in Lean with Mathlib: for two down-sets $\mathcal{A}, \mathcal{B}$ of `Finset (Fin n)`, `#𝒜 * #ℬ ≤ 2 ^ n * #(𝒜 ∩ ℬ)`. Use `IsLowerSet.le_card_inter_finset`.
:::

::: exercise exr:corr-harris-chains {level=3}
Let $m \ge 1$, and let $X_1, \dots, X_n$ be independent random variables with values in $\{0, 1, \dots, m\}$. Let $f, g \colon \{0, \dots, m\}^n \to \mathbb{R}$ be increasing in each coordinate. Prove that $\mathbb{E}[f(X) g(X)] \ge \mathbb{E}[f(X)] \, \mathbb{E}[g(X)]$ by induction on $n$, as in the proof of @thm:corr-harris.
:::

::: exercise exr:corr-four-sublattice {level=3}
Let $\mathcal{L} \subseteq \mathcal{P}([n])$ be closed under unions and intersections. Let $\alpha, \beta, \gamma, \delta \colon \mathcal{L} \to [0, \infty)$ satisfy @eq:corr-four-hyp for all $S, T \in \mathcal{L}$. Show that @eq:corr-four holds for all $\mathcal{A}, \mathcal{B} \subseteq \mathcal{L}$. Deduce the FKG inequality for a log-supermodular measure on $\mathcal{L}$.
:::

::: exercise exr:corr-holley-to-fkg {level=3}
Let $\mu$ be a log-supermodular probability measure on $\mathcal{P}([n])$, and let $f, g$ be increasing with $g \ge 0$ and $\mathbb{E}[g] > 0$. Apply @thm:corr-holley to $\mu_1 = \mu$ and $\mu_2 = \mu g / \mathbb{E}[g]$, and deduce @thm:corr-fkg.
:::

::: exercise exr:corr-kleitman-sharp {level=3}
Let $n \ge 1$ and $k > n$. Find the largest size of the union of $k$ intersecting families of subsets of $[n]$.
:::

::: exercise exr:corr-fkg-paper {level=4 source=fortuin1971}
Read the paper of Fortuin, Kasteleyn and Ginibre. They state the inequality on a finite distributive lattice. Prove this form from @exr:corr-four-sublattice and the theorem of Birkhoff: each finite distributive lattice is isomorphic to a family of sets closed under unions and intersections.
:::

::: exercise exr:corr-ahlswede-paper {level=4 source=ahlswede1978}
Read the paper of Ahlswede and Daykin, and compare its proof with the proof of @thm:corr-four-functions. Then let $\mathcal{A}$ be a family of subsets of $[n]$, and let $\mathcal{A} - \mathcal{A}$ be the family of the sets $S \setminus T$ with $S, T \in \mathcal{A}$. Prove that $|\mathcal{A} - \mathcal{A}| \ge |\mathcal{A}|$.
:::
