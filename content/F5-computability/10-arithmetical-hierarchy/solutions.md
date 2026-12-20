---
title: Solutions
---

## Check yourself

::: answer chk:ahier-classes
1. $\Pi_2$, with blocks $\forall \forall$ and $\exists \exists$.
2. Yes: $W_e \ne \emptyset \iff \exists x \, \exists s \, T(e, x, s)$, and contraction gives one $\exists$.
3. The witness $v$ depends on $y$, and one number must hold all the witnesses $v_0, \dots, v_{z - 1}$.
:::

::: answer chk:ahier-index-sets
1. $e \in E \iff \forall x \, \forall s \, \neg T(e, x, s)$, so $\Pi_1$.
2. $W_{g(x)} = \mathbb{N}$: each search ends at $z = 0$.
3. That would need $\mathrm{Tot}$ to be $\Sigma_2$, and @sec:ahier-post shows that it is not.
:::

::: answer chk:ahier-oracles
1. It asks about $14$, $15$, $16$ and $17$, four questions, and outputs $17$.
2. With the oracle $\emptyset$ the program is an ordinary one, and $K$ is not decidable (@thm:halt-halting).
3. Yes, by @prop:ahier-preorder. Not always $\le_m$: $K \le_m \overline{K}$ would make $K$ co-c.e., hence decidable (@thm:cenum-complement).
:::

::: answer chk:ahier-jump
1. $\emptyset'$ is c.e. by @thm:ahier-jump. $\emptyset''$ is not $\Pi_2$ (@thm:ahier-proper), so not $\Sigma_1$.
2. $A \equiv_T \emptyset$, so $A' \equiv_T \emptyset' \equiv_T K$ by @prop:ahier-jump-monotone.
3. Yes: $A \le_m B$ gives $A \le_T B$, and then $A' \le_1 B'$.
:::

::: answer chk:ahier-post
1. $\mathrm{Tot}$ is $\Pi_2$, hence $\Delta_3$, so $\mathrm{Tot} \le_T \emptyset''$. $\mathrm{Tot} \le_T \emptyset'$ would make it $\Delta_2$, hence $\Sigma_2$, and it is not.
2. Otherwise $D$ could check a run in which $\sigma$ answers "no" for a member of $C$.
3. They are the $\Delta_3$ sets, among them $\mathrm{Fin}$ and $\mathrm{Tot}$.
:::

::: answer chk:ahier-limit
1. $1 - g(e, s)$, with $g$ the guess for $K$. It changes at most once.
2. $0$ for every $s$: $P_{22}$ halts on no input.
3. $g(x, s)$ runs only $s$ steps.
:::

::: answer chk:ahier-truth
1. It is $\Sigma_1$, so c.e. Its complement is not: $K \le_m \mathrm{Tr}_{\Sigma_1}$ by part 1 of @prop:ahier-truth, so $\overline{K}$ would be c.e.
2. Different $x$ give different numerals $\bar{x}$.
3. Yes. Moving $\neg$ through a $\Pi_2$ sentence $\psi$ computably gives a $\Sigma_2$ sentence $\psi^*$ logically equivalent to $\neg \psi$. Then $\psi$ is true exactly when $\ulcorner \psi^* \urcorner \notin \mathrm{Tr}_{\Sigma_2}$, a $\Pi_2$ condition.
:::

::: answer chk:ahier-link-ordinals
1. No. $\emptyset^{(n + 1)} \le_m \emptyset^{(\omega)}$, so this would give $\emptyset^{(n + 1)} \le_T \emptyset^{(n)}$, against @thm:ahier-jump.
2. The pair $(1, 0)$.
3. $x \prec y$ if $x \ne 0$ and ($y = 0$ or $x < y$): $0$ comes last.
:::

## Exercises

::: solution exr:ahier-place
1. Bounded, so $\Delta_1$: $\bar{1} < x \wedge \forall y < x \, \forall z < x \, \neg (y \cdot z = x)$.
2. $\forall n \, \exists x \, \exists s \, (n < x \wedge T(e, x, s))$, so $\Pi_2$. This is $\overline{\mathrm{Fin}}$, which is $\Pi_2$-complete by @prop:ahier-fin, so not $\Sigma_2$.
3. $\exists s \, (T(e, 0, s) \wedge U(s) = 7)$, so $\Sigma_1$. Not $\Pi_1$: the program $h(e)$ that ignores its input, runs $P_e$ on $e$ and outputs $7$ reduces $K$ to it (s-m-n).
:::

::: solution exr:ahier-one-quantifier
$\forall w \, R(\pi_1(w), \pi_2(w), z)$. The second becomes $\exists x \, \forall v \, \exists w \, R(x, \pi_1(v), \pi_2(v), w)$, a $\Sigma_3$ form. In general no shorter form exists: $\mathrm{Cof}$ has this shape and is $\Sigma_3$-complete.
:::

::: solution exr:ahier-sigma-two
Yes: add a $\forall$ on a new variable at the end. No: $\mathrm{Fin}$ is $\Sigma_2$ and not $\Pi_2$ (@sec:ahier-post), and every $\Sigma_1$ set is $\Pi_2$.
:::

::: solution exr:ahier-both
$\mathrm{ask}(1, 6), \mathrm{inc}(1), \mathrm{ask}(1, 6), \mathrm{inc}(0), \mathrm{halt}, \mathrm{halt}$. A "no" jumps to instruction $6$ with $R_0 = 0$. The test `TestBoth` checks it with the primes for $x < 40$.
:::

::: solution exr:ahier-rec
$W_e$ is decidable exactly when $\exists d \, \forall x \, \big( (x \in W_e \vee x \in W_d) \wedge \neg (x \in W_e \wedge x \in W_d) \big)$. The bracket is $\Sigma_1 \wedge \Pi_1$, hence $\Delta_2$, so its $\forall x$ is $\Pi_2$ by @thm:ahier-closure, and the whole is $\Sigma_3$.
:::

::: solution exr:ahier-eq
$\pi(a, b) \in \mathrm{Eq}$ exactly when for all $x$ and $s$, $T(a, x, s)$ implies $\exists t \, (T(b, x, t) \wedge U(t) = U(s))$, and the same with $a$ and $b$ swapped. This is $\Pi_2$. By the s-m-n theorem let $h(e)$ run $P_e$ on $x$ and output $0$, and let $z$ compute the constant $0$. Then $e \in \mathrm{Tot} \iff \pi(h(e), z) \in \mathrm{Eq}$. Then use @thm:ahier-tot and @prop:rice-transitive.
:::

::: solution exr:ahier-empty
$E$ is $\Pi_1$ by @chk:ahier-index-sets. If $\overline{A} = W_a$, let $f(x)$ ignore its input and run $P_a$ on $x$. Then $W_{f(x)} = \emptyset \iff x \in A$.
:::

::: solution exr:ahier-delta-two
With the oracle $K$, ask about $\lfloor x / 2 \rfloor$ and swap the answer for odd $x$. So $A \le_T K \le_T \emptyset'$ (@prop:ahier-empty-jump), and $A$ is $\Delta_2$ by @thm:ahier-limit. The map $x \mapsto 2x + 1$ reduces $\overline{K}$ to $A$, and $x \mapsto 2x$ reduces $\overline{K}$ to $\overline{A}$, so neither $A$ nor $\overline{A}$ is c.e.
:::

::: solution exr:ahier-once
If $A = W_e$, let $g(x, 0) = 0$ and, for $s \ge 1$, $g(x, s) = 1$ when $P_e$ halts on $x$ within $s - 1$ steps. Conversely, such a guess never returns from $1$ to $0$, so $x \in A \iff \exists s \, g(x, s) = 1$, so $A$ is c.e. by @prop:cenum-projection.
:::

::: solution exr:ahier-pairs-jump
$e \mapsto \pi(e, e)$ reduces $A'$ to $A'_0$. By the s-m-n theorem and padding, let $f$ be injective computable such that oracle program $f(z)$ ignores its input and computes $\varphi^A_{\pi_1(z)}(\pi_2(z))$. Then $f(z) \in A' \iff z \in A'_0$.
:::

::: solution exr:ahier-tot-jump
$\mathrm{Tot}$ is $\Delta_3$, so $\mathrm{Tot} \le_T \emptyset''$ by @thm:ahier-post. Also $\overline{\emptyset''}$ is $\Pi_2$, so $\overline{\emptyset''} \le_m \mathrm{Tot}$ by @thm:ahier-tot, and $\emptyset'' \le_T \mathrm{Tot}$ by @prop:ahier-preorder.
:::

::: solution exr:ahier-two-changes
The $x$ whose guess changes at least once form a c.e. set $C$, those with two changes a c.e. set $D$, and $A = C \setminus D$. Conversely, let $C_s$ and $D_s$ be the numbers on which programs for $C$ and $D$ halt within $s$ steps. Put $g(x, 0) = 0$ and, for $s \ge 1$, $g(x, s) = 1$ exactly when $x \in C_{s - 1} \setminus D_{s - 1}$. The guess changes at most twice, with limit $\chi_{C \setminus D}(x)$. So $A$ is $\Delta_2$ by @thm:ahier-limit.
:::

::: solution exr:ahier-low
If $A$ is decidable, $A' \equiv_T \emptyset'$ by @prop:ahier-jump-monotone. If $A$ is low, $A \le_T A' \le_T \emptyset'$, so $A$ is $\Delta_2$. If $\emptyset'$ were low, $\emptyset'' \le_T \emptyset'$ would contradict @thm:ahier-jump.
:::

::: solution exr:ahier-limit-direct
The relation $Q(x, s) \iff \exists t \ge s \, g(x, t) \ne g(x, s)$ is $\Sigma_1$, so by @exr:rice-k-complete, via the pairing function, $Q(x, s) \iff f(x, s) \in K$ for a computable $f$. Ask whether $f(x, s) \in K$ for $s = 0, 1, 2, \dots$, and at the first "no" output $g(x, s)$. Such an $s$ exists, and $g(x, s)$ is then the limit $\chi_A(x)$.
:::

::: solution exr:ahier-kleene1943
Let $U_1(e, x) \iff x \in W_e$ and $U_{n + 1}(e, x) \iff \exists y \, \neg U_n(e, \pi(x, y))$. By induction $U_n$ is $\Sigma_n$ and lists the $\Sigma_n$ sets. If $x \in B \iff \exists y \, P(x, y)$ with $P$ in $\Pi_n$, the complement of $\{ \pi(x, y) : P(x, y) \}$ is $\{ z : U_n(e, z) \}$ for some $e$, and then $x \in B \iff U_{n + 1}(e, x)$. If $\{ x : \neg U_n(x, x) \} = \{ x : U_n(e, x) \}$, then $U_n(e, e) \iff \neg U_n(e, e)$.
:::

::: solution exr:ahier-shoenfield1959
The proof of @thm:ahier-limit relativizes: if $A \le_T B'$, approximate $B'$ by $\{ d < s : \varphi^B_d(d) \text{ halts within } s \text{ steps} \}$. Conversely, the questions of @exr:ahier-limit-direct are c.e. in $B$, so $B'$ answers them by @thm:ahier-jump. For the last claim take $B = \emptyset'$, and write a total $g \le_T \emptyset'$ as $\lim_t h(x, s, t)$ by the same proof for functions.
:::

::: solution exr:ahier-compute
1. $450$ of the $500$ guesses reach $1$ by stage $100000$: $418$ change once and $32$ are $1$ from stage $0$. The last change is at stage $749$.
2. $P_{374} = \mathrm{dec}(1, 0), \mathrm{dec}(0, 1)$. Each round of two steps lowers $R_1$ by $1$. After $374$ rounds $\mathrm{dec}(1, 0)$ jumps to $0$ and halts: $2 \cdot 374 + 1 = 749$ steps.
3. For $P_{1298}$ the guess is $1$ at the $30$ odd stages up to $60$, with $60$ changes. For `Three` it is $1$ at stages $1$, $2$ and $3$, with $2$ changes up to stage $20$.
:::

::: solution exr:ahier-lean
```lean
open Nat.Partrec in
example : REPred (fun c : Code => (c.eval 0).Dom) ∧
    ¬ComputablePred (fun c : Code => (c.eval 0).Dom) :=
  ⟨ComputablePred.halting_problem_re 0, ComputablePred.halting_problem 0⟩
```
This is the analogue, for Mathlib's codes, of $\{ e : \varphi_e(0) \downarrow \}$, which is $\Sigma_1$-complete by the reduction $h$ of @exr:ahier-place without the output $7$.
:::
