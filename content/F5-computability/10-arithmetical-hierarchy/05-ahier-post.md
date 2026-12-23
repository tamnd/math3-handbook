---
title: Post's theorem
---

One more $\exists$ in front costs one jump of the oracle.

::: lemma lem:ahier-post-step (One level) {lean="none: the proof needs the jump theorem, which this library has not stated yet"}
Let $n \ge 0$ and $B \subseteq \mathbb{N}$. The following are equivalent:

1. $B$ is $\Sigma_{n + 1}$;
2. $B$ is c.e. in some $\Pi_n$ set;
3. $B$ is c.e. in some $\Sigma_n$ set.
:::

::: proof
($1 \Rightarrow 2$) Let $x \in B \iff \exists y \, P(x, y)$ with $P$ in $\Pi_n$. The set $C = \{ \pi(x, y) : P(x, y) \}$ is $\Pi_n$ (decidable if $n = 0$) by part 1 of @thm:ahier-closure, applied to $z \mapsto (\pi_1(z), \pi_2(z))$. A program with the oracle $C$ searches for $y$ with $\pi(x, y) \in C$, and halts exactly on $B$.

($2 \Leftrightarrow 3$) A set c.e. in $C$ is c.e. in $\overline{C}$ (@prop:ahier-preorder), and $\overline{C}$ is $\Sigma_n$ exactly when $C$ is $\Pi_n$.

($2 \Rightarrow 1$) Let $B = W^C_e$ with $C$ in $\Pi_n$. By the use principle (@prop:ahier-use),
$$ x \in B \iff \exists t \, \exists \sigma \, \big( D(x, t, \sigma) \wedge \forall i < |\sigma| \, ((\sigma(i) = 1 \wedge i \in C) \vee (\sigma(i) = 0 \wedge i \notin C)) \big), $$
where $\sigma$ runs over finite strings and $D(x, t, \sigma)$ says that the run of $e$ on $x$, answered by $\sigma$, halts within $t$ steps and asks only below $|\sigma|$. It is decidable by @prop:ahier-use. From left to right, take $t$ the length of the run and $\sigma$ as in @prop:ahier-use. From right to left, the second conjunct says $\sigma \subseteq C$, so $D$ checks the run with the oracle $C$. Now $i \in C$ and $i \notin C$ are $\Sigma_{n + 1}$. By @thm:ahier-closure so is $B$.
:::

::: theorem thm:ahier-post (Post's theorem) {lean="none: the proof needs the jump theorem, which this library has not stated yet"}
For every $n \ge 0$:

1. $\emptyset^{(n + 1)}$ is $\Sigma_{n + 1}$-complete;
2. a set $B$ is $\Sigma_{n + 1}$ if and only if $B$ is c.e. in $\emptyset^{(n)}$;
3. a set $B$ is $\Delta_{n + 1}$ if and only if $B \le_T \emptyset^{(n)}$.
:::

::: proof
We prove parts 1 and 2 together by induction on $n$, for all sets $B$ at once. Fix $n$, and suppose that part 1 holds for $n - 1$ if $n \ge 1$. Then $\emptyset^{(n)}$ is $\Sigma_n$, and every $\Sigma_n$ set $C$ has $C \le_T \emptyset^{(n)}$. For $n = 0$ both facts hold with $\Sigma_0$ read as decidable.

Part 2. If $B$ is c.e. in $\emptyset^{(n)}$, a $\Sigma_n$ set, then $B$ is $\Sigma_{n + 1}$ by @lem:ahier-post-step. If $B$ is $\Sigma_{n + 1}$, then $B$ is c.e. in some $\Sigma_n$ set $C \le_T \emptyset^{(n)}$, hence c.e. in $\emptyset^{(n)}$ by part 3 of @prop:ahier-preorder.

Part 1. $\emptyset^{(n + 1)}$ is c.e. in $\emptyset^{(n)}$ by part 1 of @thm:ahier-jump, so it is $\Sigma_{n + 1}$ by part 2. If $B$ is $\Sigma_{n + 1}$, then $B$ is c.e. in $\emptyset^{(n)}$ by part 2, and part 3 of @thm:ahier-jump gives $B \le_1 \emptyset^{(n + 1)}$.

Part 3. By part 2, $B$ is $\Delta_{n + 1}$ exactly when $B$ and $\overline{B}$ are c.e. in $\emptyset^{(n)}$, that is, by the complement theorem with an oracle (@sec:ahier-oracles), when $B \le_T \emptyset^{(n)}$.
:::

@fig:ahier-post draws the two arrows at each level.

::: figure fig:ahier-post {fig=f5-ahier-post width=1.0}
Post's theorem, level by level. An $\exists$ in front of a $\Pi_n$ relation gives a set c.e. in $\emptyset^{(n)}$, and the use principle turns it back into a $\Sigma_{n + 1}$ relation.
:::

::: theorem thm:ahier-proper (The hierarchy is proper) {lean="none: the proof needs Post's theorem, which this library has not stated yet"}
For every $n \ge 1$, the set $\emptyset^{(n)}$ is $\Sigma_n$ and not $\Pi_n$. So $\Delta_n \subsetneq \Sigma_n$, $\Sigma_n \neq \Pi_n$ and $\Sigma_n \subsetneq \Sigma_{n + 1}$.
:::

::: proof
$\emptyset^{(n)}$ is $\Sigma_n$ by part 1 of @thm:ahier-post. If it were $\Pi_n$, it would be $\Delta_n$, so $\emptyset^{(n)} \le_T \emptyset^{(n - 1)}$ by part 3 of @thm:ahier-post. This contradicts part 2 of @thm:ahier-jump for $A = \emptyset^{(n - 1)}$. For the last claim, $\overline{\emptyset^{(n)}}$ is $\Pi_n$, hence $\Sigma_{n + 1}$, and it is not $\Sigma_n$.
:::

Now $\mathrm{Tot}$ is not $\Sigma_2$: otherwise $\overline{\emptyset''}$, a $\Pi_2$ set, would be $\Sigma_2$ by @thm:ahier-tot and part 1 of @thm:ahier-closure. In the same way $\mathrm{Fin}$ is not $\Pi_2$ and $\mathrm{Cof}$ is not $\Pi_3$, and $\overline{\mathrm{Tot}} \equiv_m \mathrm{Fin} \equiv_m \emptyset''$.

::: check chk:ahier-post
1. By Post's theorem, is $\mathrm{Tot} \le_T \emptyset''$? Is $\mathrm{Tot} \le_T \emptyset'$?
2. In the proof of @lem:ahier-post-step, why must $\sigma$ record the answers "no" as well as the answers "yes"?
3. What does @thm:ahier-post say for $n = 2$ about the sets computable in $\emptyset''$?
:::
