---
title: The extension theorem
---

Here is the main theorem. The state space is a Polish space $S$ (@def:cplt-polish) with its Borel sets $\mathcal{B}(S)$, and the index set is arbitrary.

::: theorem thm:kext-extension (Kolmogorov's extension theorem)
Let $S$ be a Polish space, $T$ a nonempty set, and $(\mu_J)$ a projective family of probabilities on the spaces $(S^J, \mathcal{B}(S)^{\otimes J})$, for the finite nonempty sets $J \subseteq T$. Then there is exactly one probability $\mu$ on $(S^T, \mathcal{B}(S)^{\otimes T})$ with
$$ \mu \circ \pi_J^{-1} = \mu_J \qquad \text{for each finite nonempty } J \subseteq T . $$ {#eq:kext-extension}
:::

::: lean thm:kext-extension
:::

This is **Kolmogorov's extension theorem**. For $S = \mathbb{R}$ and $T = \mathbb{N}$ it is @thm:indep-kolmogorov-extension, since a consistent sequence $\nu_n$ on $\mathbb{R}^n$ gives a projective family by @eq:kext-permute and @eq:kext-remove.

The plan of the proof is the plan of N6 for the Lebesgue measure. The measurable cylinders form an algebra $\mathcal{A}$, by @prop:kext-cylinder-product. On $\mathcal{A}$ the formula
$$ \mu_0\big(\pi_J^{-1}(B)\big) = \mu_J(B) $$ {#eq:kext-mu0}
defines a function. We show that $\mu_0$ is a premeasure (@def:omeas-premeasure), and then N6 extends it. The hard step is countable additivity, and there the topology of $S$ enters through compact sets.

## Compact sets carry the mass

::: lemma lem:kext-ulam (Ulam's lemma)
Let $\mu$ be a probability on the Borel sets of a Polish space $S$. For each Borel set $B$ and each $\varepsilon > 0$ there is a compact set $K \subseteq B$ with $\mu(B \setminus K) < \varepsilon$.
:::

::: proof
Fix a complete metric $d$ on $S$ and a dense sequence $(x_i)$. First we find a compact $K_0$ with $\mu(S \setminus K_0) \le \varepsilon$. For each $n$ the closed balls $\bar{B}(x_i, 1/n)$ cover $S$. By the continuity of $\mu$ from below (@thm:salg-continuity) there is a $k_n$ with
$$ \mu\Big( \bigcup_{i \le k_n} \bar{B}(x_i, 1/n) \Big) > 1 - \varepsilon 2^{-n} . $$
Let $K_0$ be the intersection over $n$ of these finite unions. It is closed, and for each $n$ finitely many balls of radius $1/n$ cover it, so it is totally bounded. Since $S$ is complete, $K_0$ is compact (@cor:cpt-closed-totally-bounded), and $\mu(S \setminus K_0) \le \sum_n \varepsilon 2^{-n} = \varepsilon$.

Next, let $\mathcal{G}$ be the family of Borel sets $B$ such that for each $\varepsilon > 0$ there are a closed $F$ and an open $G$ with $F \subseteq B \subseteq G$ and $\mu(G \setminus F) < \varepsilon$. A closed set $F$ is in $\mathcal{G}$, since the open sets $G_n = \{x : d(x, F) < 1/n\}$ decrease to $F$. If $F \subseteq B \subseteq G$, then $S \setminus G \subseteq S \setminus B \subseteq S \setminus F$, so $\mathcal{G}$ is closed under complements. Let $B_k \in \mathcal{G}$, with $F_k \subseteq B_k \subseteq G_k$ and $\mu(G_k \setminus F_k) < \varepsilon 2^{-k-1}$, and let $G = \bigcup_k G_k$. For a large $N$ the closed set $F = F_1 \cup \cdots \cup F_N$ has $\mu(G \setminus F) < \varepsilon$. So $\mathcal{G}$ is a σ-algebra that contains the closed sets, and it is the Borel σ-algebra. Then for a Borel set $B$ take such an $F$. The set $K = F \cap K_0$ is compact, $K \subseteq B$, and $\mu(B \setminus K) \le \mu(B \setminus F) + \mu(S \setminus K_0) < 2 \varepsilon$.
:::

::: lean lem:kext-ulam
:::

For a finite $J$, the product $S^J$ is again Polish, with the metric $\max_{t \in J} d(x_t, y_t)$. So Ulam's lemma applies to each $\mu_J$. The second lemma says that cylinders with compact bases cannot shrink to the empty set while each finite part is nonempty.

::: lemma lem:kext-compact-class (Cylinders with compact bases)
Let $J_1 \subseteq J_2 \subseteq \cdots$ be finite subsets of $T$, let $K_n \subseteq S^{J_n}$ be compact, and let $C_n = \pi_{J_n}^{-1}(K_n)$. If $C_1 \cap \cdots \cap C_n$ is nonempty for each $n$, then $\bigcap_n C_n$ is nonempty.
:::

::: proof
Pick $x^n \in C_1 \cap \cdots \cap C_n$. For $k \le n$, the restriction $x^n|_{J_k}$ lies in the compact metric space $K_k$. So for $k = 1$ a subsequence of $(x^n|_{J_1})$ converges, a further subsequence converges on $J_2$, and so on. The diagonal sequence $(x^{n_i})$ converges on each $J_k$, to a point $y_k \in K_k$, since $K_k$ is closed. The limits agree: $y_{k+1}|_{J_k} = y_k$. Fix a point $s_0 \in S$, and let $y(t) = y_k(t)$ for $t \in J_k$ and $y(t) = s_0$ for $t$ outside $\bigcup_k J_k$. Then $y|_{J_k} = y_k \in K_k$, so $y \in C_k$ for each $k$.
:::

::: lean lem:kext-compact-class
:::

@fig:kext-compact shows both lemmas at work.

::: figure fig:kext-compact {fig=p4-kext-compact width=1.0 panels=2}
The compact sets of the proof. (a) A base $B$ in the plane $S^J$ for $J = \{t_1, t_2\}$, and a compact set $K \subseteq B$ that carries all but $\varepsilon$ of its mass. (b) Compact windows at the times $t_1, t_2, t_3, t_4$ for the decreasing cylinders $C_1 \cap \cdots \cap C_n$, with paths $x^n$ in them and a limit path $y$ through all the windows.
:::

## The proof

::: proof (Proof of @thm:kext-extension)
*Step 1: the function $\mu_0$.* Suppose that $\pi_J^{-1}(B) = \pi_K^{-1}(C)$, and let $L = J \cup K$. By @eq:kext-proj-compose both sets are $\pi_L^{-1}$ of $\pi_{LJ}^{-1}(B)$ and of $\pi_{LK}^{-1}(C)$. The map $\pi_L$ is onto, so these two subsets of $S^L$ are equal. By @eq:kext-projective, $\mu_J(B) = \mu_L(\pi_{LJ}^{-1}(B)) = \mu_L(\pi_{LK}^{-1}(C)) = \mu_K(C)$, so @eq:kext-mu0 is well defined. Two disjoint cylinders are cylinders over one set $L$ with disjoint bases, so $\mu_0$ is additive. Also $\mu_0(S^T) = 1$.

*Step 2: continuity at the empty set.* Let $A_n \in \mathcal{A}$ decrease, with $\mu_0(A_n) \ge \varepsilon > 0$ for each $n$. We show that $\bigcap_n A_n$ is nonempty. Write $A_n = \pi_{J_n}^{-1}(B_n)$. We may take $J_1 \subseteq J_2 \subseteq \cdots$, since we may replace $J_n$ by $J_1 \cup \cdots \cup J_n$. By @lem:kext-ulam on $S^{J_n}$ there is a compact $K_n \subseteq B_n$ with $\mu_{J_n}(B_n \setminus K_n) < \varepsilon 2^{-n-1}$. Let $C_n = \pi_{J_n}^{-1}(K_n)$ and $D_n = C_1 \cap \cdots \cap C_n$. Since $A_n \subseteq A_k$ for $k \le n$,
$$ \mu_0(A_n \setminus D_n) \le \sum_{k \le n} \mu_0(A_k \setminus C_k) = \sum_{k \le n} \mu_{J_k}(B_k \setminus K_k) < \frac{\varepsilon}{2} . $$
So $\mu_0(D_n) > \varepsilon / 2$, and $D_n$ is nonempty. By @lem:kext-compact-class, $\bigcap_n C_n$ is nonempty, and it lies in $\bigcap_n A_n$.

*Step 3: countable additivity.* Let $A \in \mathcal{A}$ be the disjoint union of $A_1, A_2, \ldots \in \mathcal{A}$. The sets $R_n = A \setminus (A_1 \cup \cdots \cup A_n)$ are in $\mathcal{A}$, and they decrease to the empty set. By Step 2, $\mu_0(R_n) \to 0$. By additivity, $\mu_0(A) - \sum_{j \le n} \mu_0(A_j) = \mu_0(R_n)$, so $\mu_0(A) = \sum_j \mu_0(A_j)$. So $\mu_0$ is a premeasure.

*Step 4: extension and uniqueness.* By @thm:omeas-extension, $\mu_0$ extends to a measure $\mu$ on $\sigma(\mathcal{A})$. This σ-algebra is $\mathcal{B}(S)^{\otimes T}$ by @prop:kext-cylinder-product. Then $\mu(S^T) = 1$, and @eq:kext-extension is @eq:kext-mu0. Two probabilities with @eq:kext-extension agree on the algebra $\mathcal{A}$, so they are equal by @thm:pspace-law-unique.
:::

The topology enters only through the two lemmas. Without some condition on the state space the theorem can fail (@exr:kext-doob1953). When the laws come from kernels, the Ionescu-Tulcea theorem needs no topology at all (@sec:kext-ionescu).

::: check chk:kext-extension
1. For a finite set $S$ with the discrete metric, which subsets of $S^J$ are compact? What does Ulam's lemma say then?
2. Let the coordinates be independent standard normal, and let $A_n = \{\omega \in \mathbb{R}^{\mathbb{N}} : \omega(k) > 0 \text{ for } k \le n\}$. Find $\mu_0(A_n)$ and $\bigcap_n A_n$. Why does this not contradict the second step of the proof?
3. Where does the proof use that $\pi_L$ is onto? What happens if $S$ is empty?
:::
