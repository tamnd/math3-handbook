---
title: Exercises
---

In these exercises $M$ is a countable transitive model of ZFC. We write $\mathfrak{c}$ for $2^{\aleph_0}$.

::: exercise exr:itma-smaller {level=1}
Let $\lambda < \kappa$ be infinite cardinals.

1. Why does $\mathrm{MA}(\kappa)$ imply $\mathrm{MA}(\lambda)$?
2. Assume $\mathrm{MA}(\kappa)$. Let $p$ be a condition in a ccc poset, and let $\mathcal{D}$ be a set of at most $\kappa$ dense sets. Show that there is a filter that contains $p$ and meets each $D \in \mathcal{D}$.
:::

::: exercise exr:itma-collapse {level=1}
Find $\aleph_1$ dense subsets of $\operatorname{Fn}(\omega, \omega_1)$ such that no filter meets all of them. Which hypothesis of @def:itma-ma is missing?
:::

::: exercise exr:itma-four {level=1}
Find an almost disjoint family of four sets of natural numbers in which any two members have exactly one common element and no three members have one. Then find a set that meets two of the members finitely and the other two infinitely.
:::

::: exercise exr:itma-aleph-one {level=1}
Assume $\mathrm{MA}$ and $\mathfrak{c} = \aleph_2$. Let $X$ be a set of $\aleph_1$ reals, and let $f: \mathbb{R} \to \mathbb{R}$ be any function. Show that $f[X]$ has measure zero and is meagre.
:::

::: exercise exr:itma-closed {level=2}
Can we replace the ccc in Martin's axiom by the condition that each decreasing sequence $p_0 \ge p_1 \ge \dots$ has a lower bound?

1. Show in ZFC: if $\mathbb{P}$ has this property and $\mathcal{D}$ is a set of $\aleph_1$ dense sets, then there is a filter that meets each $D \in \mathcal{D}$.
2. Find a poset with this property and $\aleph_2$ dense sets for which there is no such filter.
:::

::: exercise exr:itma-boolean {level=2}
Suppose that the statement of $\mathrm{MA}(\kappa)$ is true for all posets $\mathbb{B} \setminus \{0\}$, where $\mathbb{B}$ is a complete Boolean algebra. Show $\mathrm{MA}(\kappa)$. (Use @lem:itma-small and @thm:fpos-completion.)
:::

::: exercise exr:itma-centered {level=2}
Assume $\mathrm{MA}(\aleph_1)$.

1. Let $Y$ be an uncountable subset of a ccc poset. Show that $Y$ has an uncountable subset $Z$ such that any finitely many elements of $Z$ have a common extension.
2. Let $(\mathbb{P}_i)_{i \in I}$ be a family of ccc posets. The *finite support product* consists of the functions $p$ on finite sets $s \subseteq I$ with $p(i) \in \mathbb{P}_i$. Let $p' \le p$ if $\operatorname{dom}(p) \subseteq \operatorname{dom}(p')$ and $p'(i) \le p(i)$ for all $i \in \operatorname{dom}(p)$. Show that it has the ccc.
:::

::: exercise exr:itma-dominate {level=2}
Assume $\mathrm{MA}(\kappa)$, and let $F \subseteq \omega^\omega$ have at most $\kappa$ elements. Find a poset whose conditions are pairs $(s, E)$ with a finite sequence $s$ and a finite $E \subseteq F$, and use it to get a $g$ with $f \le^* g$ for all $f \in F$. Do not use Section 9.8.
:::

::: exercise exr:itma-check-product {level=2}
Let $\mathbb{P}, \mathbb{Q} \in M$ be posets.

1. Show that $(p, q) \mapsto (p, \check{q})$ is an isomorphism from $\mathbb{P} \times \mathbb{Q}$ onto $\mathbb{P} * \check{\mathbb{Q}}$.
2. Let $\dot{\mathbb{Q}}$ be another name with $\mathbb{1} \Vdash \dot{\mathbb{Q}} = \check{\mathbb{Q}}$ and the same order, and let all $\check{q}$ be in its domain. Show that the map is a dense embedding into $\mathbb{P} * \dot{\mathbb{Q}}$. Why is it in general not onto?
:::

::: exercise exr:itma-limit-cohen {level=2}
Let $\mathbb{P}_\omega$ be a finite support iteration of $\dot{\mathbb{Q}}_n$ with $n \in \omega$. Suppose that each $\dot{\mathbb{Q}}_n$ is forced to have two incompatible elements. Let $\dot{a}_n, \dot{b}_n$ be names for such elements. Let $G$ be generic on $\mathbb{P}_\omega$, and let $c(n) = 1$ if the value of $\dot{a}_n$ is in $H_n$, and $c(n) = 0$ otherwise. Show that $\{p \in \operatorname{Fn}(\omega, 2) : p \subseteq c\}$ is a generic filter over $M$. So $M[G]$ has a Cohen real over $M$.
:::

::: exercise exr:itma-not-maximal {level=2}
1. Show that a countably infinite almost disjoint family on $\omega$ is not maximal: we can add a further infinite set.
2. Assume $\mathrm{MA}$. Show that each infinite maximal almost disjoint family on $\omega$ has size $\mathfrak{c}$.
:::

::: exercise exr:itma-weak-power {level=2}
1. Show that $\mathrm{MA}$ implies $2^{<\mathfrak{c}} = \mathfrak{c}$.
2. Show that both hypotheses on $\kappa$ in @thm:itma-solovay-tennenbaum are necessary: if a ccc extension of $M$ satisfies $\mathrm{MA}$ and $2^{\aleph_0} = \kappa$, then $\kappa$ is regular in $M$ and $2^{<\kappa} = \kappa$ in $M$.
:::

::: exercise exr:itma-luzin {level=3}
Assume $\mathrm{MA}$. Show that there is a set $X \subseteq \mathbb{R}$ with $|X| = \mathfrak{c}$ such that $|X \cap N| < \mathfrak{c}$ for each meagre set $N$. (There are $\mathfrak{c}$ meagre sets that are unions of countably many closed sets.)
:::

::: exercise exr:itma-special {level=3}
Assume $\mathrm{MA}(\aleph_1)$, and let $T$ be an Aronszajn tree. We show that $T$ is special: it is a union of countably many antichains. Let $\mathbb{S}$ be the poset of the finite partial functions $p$ from $T$ to $\omega$ with $p(s) \ne p(t)$ for all $s <_T t$ in $\operatorname{dom}(p)$, ordered by $\supseteq$.

1. Show that $T$ is special if $\mathbb{S}$ has the ccc.
2. Suppose that $\mathbb{S}$ does not have the ccc. Find $n \ge 1$ and pairwise disjoint sets $\{x^\alpha_1, \dots, x^\alpha_n\} \subseteq T$ for $\alpha < \omega_1$, such that for all $\alpha < \beta$ there are $i, j$ with $x^\alpha_i <_T x^\beta_j$.
3. Take an ultrafilter $U$ on $\omega_1$ that contains all sets with countable complement. Show that for some $i, j$ and uncountably many $\alpha$ we have $\{\beta : x^\alpha_i <_T x^\beta_j\} \in U$. Find an uncountable chain in $T$.
:::

::: exercise exr:itma-random {level=3}
Let GCH be true in $M$. Work in $M$ first. Let $I = \omega_2 \times \omega$, and let $\mu$ be the product measure on $2^I$ in which each coordinate is $0$ or $1$ with probability $\frac{1}{2}$. Let $\mathbb{B}$ be the poset of the sets of positive measure in the σ-algebra that the coordinates generate, ordered by $\subseteq$.

1. Show that $\mathbb{B}$ has the ccc and that $|\mathbb{B}| = \aleph_2$.
2. Let $p \Vdash \dot{f} \in \omega^\omega$. Find $q \le p$ and $g \in M$ with $q \Vdash \dot{f}(n) \le \check{g}(n)$ for all $n$. (For each $n$ keep finitely many possible values, and lose little measure.)
3. Show that $\mathfrak{d} = \aleph_1$ and $\mathfrak{c} = \aleph_2$ in the extension.
:::

::: exercise exr:itma-tower {level=4 source=rothberger1948}
Show that $\mathfrak{p} = \aleph_1$ implies $\mathfrak{t} = \aleph_1$. Suppose that $\mathfrak{p} = \aleph_1 < \mathfrak{t}$, and let $\mathcal{F} = \{B_\alpha : \alpha < \omega_1\}$ have the strong finite intersection property and no pseudo-intersection.

1. Why may we assume that $\mathcal{F}$ is closed under finite intersections?
2. Let $C_0 \supseteq C_1 \supseteq \dots$ be sets such that all $C_n \cap B$ with $B \in \mathcal{F}$ are infinite. Use $\aleph_1 < \mathfrak{b}$ to find a set $C$ with $C \subseteq^* C_n$ for all $n$ such that all $C \cap B$ with $B \in \mathcal{F}$ are infinite.
3. Build a sequence $(A_\alpha)_{\alpha < \omega_1}$ with $A_\beta \subseteq^* A_\alpha$ for $\alpha < \beta$ and $A_{\alpha + 1} \subseteq B_\alpha$. Find a contradiction.
4. Where does the proof fail for $\mathfrak{p} = \aleph_2$?
:::

::: exercise exr:itma-wait {level=2 compute=true}
A task $(\beta, \gamma)$ *waits* from step $\beta$ to its turn. Look at the tasks with $\beta, \gamma < 100$.

1. Compute the longest wait and the average wait for @alg:itma-bookkeeping. Guess formulas for side $n$ and prove them.
2. Find the longest wait for the walk along the diagonals $\beta + \gamma = 0, 1, 2, \dots$, from $(0, d)$ to $(d, 0)$.
:::

::: exercise exr:itma-lean {level=2 lean=true}
Prove in Lean the main part of @lem:itma-branches for sequences `x : ℕ → Bool`: each branch is infinite, and the branches of two different sequences have a finite intersection. The branch of `x` is the set of the lists `(List.range n).map x`.
:::

## Talk about it

- *Explain to a friend.* Why does Martin's axiom ask for the ccc, and why for fewer than $2^{\aleph_0}$ dense sets?
- Under $\mathbf{V} = \mathbf{L}$ there is a Suslin line, and under $\mathrm{MA}(\aleph_1)$ there is none. Is one of the two axioms closer to the truth? What would count as a reason?
- *Teach it.* Draw a binary tree with five levels on the floor. Two people walk down from the root by coin tosses. Compare how long they stay together with the numbers of Section 9.9.
