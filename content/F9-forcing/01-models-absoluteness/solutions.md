---
title: Solutions
---

## Check yourself

::: answer chk:absm-opening
1. Three. The pair $\{a, b\}$ is in $V_3$ exactly when $a, b \in V_2 = \{0, 1\}$. The pairs are $\{0\}$, $\{1\}$ and $\{0, 1\}$.
2. In $V_3$ it is false: its elements $0$, $1$, $\{1\}$ and $2$ have 0, 1, 1 and 2 elements. In $V_4$ it is true, for example for $\{0, 1, 2\}$.
3. The sets $1 = \{0\}$ and $\{0, 2\}$. The element $2$ of the second set is not in $\{0, 1, \{0, 2\}\}$, so both sets have only the element $0$ there.
:::

::: answer chk:absm-relativization
1. First $\varphi$ is $\exists y\, \forall z\, (z \in y \leftrightarrow \forall u\, (u \in z \to u \in x))$. So $\varphi^M$ is
$$ \exists y\, \Bigl( y \in M \wedge \forall z\, \bigl( z \in M \to ( z \in y \leftrightarrow \forall u\, (u \in M \to (u \in z \to u \in x)) ) \bigr) \Bigr) . $$
2. Yes. The sentence is $\exists x \in M\ \forall y \in M\ (y \notin x)$. The set $1 = \{0\}$ is such an $x$, since $0 \notin M$. It looks empty from inside.
3. The hypothesis that $T$ proves $\exists x\, (x \in N)$ fails. For $N = \emptyset$ each sentence that starts with $\forall$ is true. So all axioms that start with $\forall$ are true. The axiom of infinity starts with $\exists$, and it is false. The sentence $\exists x\, (x = x)$, which logic proves, is false for this $N$ too.
:::

::: answer chk:absm-axioms
1. Pairing is true: for $a, b \in \omega$ take $c = \max(a, b) + 1$. Union is true, since $\bigcup n \subseteq n$. Separation is false: the subset $\{1\}$ of $2$ is defined by "$x$ is not empty", and $\{1\}$ is not a natural number.
2. $\mathbb{R}$ is uncountable, so it is not in $H(\omega_1)$. A cut is a set of rational numbers. Each rational number is hereditarily countable, and a cut is a countable set of them. So each real number is in $H(\omega_1)$, by part 3 of @lem:absm-h-kappa.
3. Replacement. Take $A = \omega$ and let $\psi(n, y)$ say $y = \omega + n$. In $V_{\omega + \omega}$ each value is there, but a set that contains all of them has rank at least $\omega + \omega$. In $H(\omega_1)$ the set $\{\omega + n : n \in \omega\}$ is a countable set of countable ordinals, so it is there.
:::

::: answer chk:absm-delta-zero
1. "$z = x \cap y$" is $\forall u \in z\ (u \in x \wedge u \in y) \wedge \forall u \in x\ (u \in y \to u \in z)$. "$x$ is a singleton" is $\exists y \in x\ \forall u \in x\ (u = y)$.
2. The statement "there is a bijection $f$ from $x$ onto $y$" is $\Sigma_1$, as "$f$ is a bijection from $x$ onto $y$" is $\Delta_0$. So it is upward absolute. Suppose that there is a countable transitive model $M$ of ZFC. Then the statement is not absolute for $M$, so by @cor:absm-sigma-one it is not equivalent to a $\Pi_1$ formula in ZFC. For $M$ contains infinite sets that are equinumerous in $\mathbf{V}$ and not in $M$, as $\omega$ and $\omega_1^M$.
3. Yes. "$\alpha$ is a cardinal" is $\Pi_1$. If a function $f \in M$ maps an element of $\alpha$ onto $\alpha$, then $f \in N$, and it does the same there. So the statement goes down from $N$ to $M$.
:::

::: answer chk:absm-recursion
1. The least domain is $\{x\} \cup \operatorname{TC}(x) = \{0, 1, \{1\}, \{\{1\}\}, x\}$. The approximation is
$$ \{(0, 0), \ (1, 1), \ (\{1\}, 2), \ (\{\{1\}\}, 3), \ (x, 4)\} . $$
2. The sum of ordinals is an absolute function by @prop:absm-recursive-notions, and by @def:absm-absolute its values at elements of $M$ are in $M$. As $\omega \in M$, also $\omega + \omega \in M$.
3. The proof wants a function $\rho \in M$ with $\rho(y) < \rho(x)$ whenever $y \mathrel{R} x$. There is no such function, in $M$ or outside, since $\rho(0) > \rho(2) > \rho(4) > \cdots$ would be a decreasing sequence of ordinals. The step that fails is the recursion inside $M$. Its proof builds approximations and cuts out the set $X$ of the points that no approximation reaches. In $\mathbf{V}$ this $X$ is the set of the even numbers. $M$ has neither this set nor the approximations, so the proof cannot be carried out in $M$.
:::

::: answer chk:absm-well-founded-sets
1. $\emptyset$ is in $\mathrm{WF}$. Also $a \cap b$ is empty, since $b \ne a$, so it is in $\mathrm{WF}$. The set $a$ is not: $\{a, b\}$ has no $\in$-minimal element, since $b \in a$ and $a \in b$. The set $\{a, 1\}$ has the element $a \notin \mathrm{WF}$, and $\mathrm{WF}$ is transitive. So $\{a, 1\}$ is not in $\mathrm{WF}$.
2. In part 2 of @lem:absm-wf, where the ranks of the elements of $x$ must form a set. The steps for separation, pairing, union, power set, replacement and choice use that part. Replacement is needed also for the definition of the stages $V_\alpha$ by recursion on all ordinals.
3. We need a theory $T$ that proves each axiom of ZF in $V_\alpha$. For one $\alpha$ and all axioms, ZF without foundation does not prove that there is such a stage, if it is consistent. Such a proof would give the consistency of ZF, against Gödel's second theorem.
:::

::: answer chk:absm-ctm
1. The collapse. Mostowski's theorem needs an extensional relation, and this is the axiom of extensionality in $N$.
2. We have $\pi(0) = 0$, $\pi(\{0\}) = \{0\} = 1$ and $\pi(\omega) = \{\pi(0), \pi(1)\} = 2$, since $\omega \cap N = \{0, 1\}$. $N$ is not an elementary submodel. In each $V_\beta$ with $\omega \in V_\beta$ the set $2$ can be defined, so it would be in $N$.
3. $M$ contains each finite set of natural numbers, by induction on the number of elements, with pairing and union in $M$. It contains also each set that a program lists. "The program $p$ lists $n$" says that a finite computation exists. Such a computation can be coded by a natural number, so the statement means the same in $M$, and separation gives the set.
4. ZFC proves, for each finite list, that this list has a model. This is one theorem for each list, with infinitely many proofs. Compactness inside ZFC needs the one sentence "each finite list of axioms of ZFC has a model". From infinitely many separate theorems ZFC does not get this sentence in one finite proof. By @prop:absm-no-model it cannot prove it, if it is consistent.
:::

::: answer chk:absm-elementary-submodels
1. No, $\delta_X \notin X$: as $\delta_X = X \cap \omega_1$ is a countable ordinal, $\delta_X \in X$ would give $\delta_X \in \delta_X$. The set $\mathcal{P}(\omega)$ is in $H(\omega_2)$ exactly if $2^{\aleph_0} \le \aleph_1$. So if CH is true, $\mathcal{P}(\omega)$ can be defined in $H(\omega_2)$, and it is in $X$. If CH is false, it is not even in $H(\omega_2)$.
2. Let $\alpha < \delta_X$. Then $\alpha \in X$. The set $f(\alpha)$ can be defined from $f$ and $\alpha$, so $f(\alpha) \in X$. Also $f(\alpha) < \omega_1$, so $f(\alpha) \in X \cap \omega_1 = \delta_X$.
3. It is $X$ itself. Each element of $X$ is countable, so $X$ is transitive by part 1 of @prop:absm-submodels, and the collapse of a transitive set is the identity.
:::

::: answer chk:absm-computing
1. $9 = 8 + 1 = 2^3 + 2^0$, so the set is $\{0, 2\}$. It is not transitive, as $1 \in 2$ and $1$ is not an element.
2. In $V_3$ it is false: $\{1\}$ is not empty, and its only element $1$ is not empty. In $\{0, 1\}$ it is true, since the only nonempty set is $1 = \{0\}$.
3. $M$ has a nonempty element. Take one, $x$, of least rank among them. Each element of $x$ is in $M$ and has a smaller rank, so it is empty. So $x = \{0\} = 1$.
:::

## Exercises

::: solution exr:absm-union
1. $V_3 = \{0, 1, \{1\}, 2\}$. The union of its elements is $0 \cup \{0\} \cup \{1\} \cup \{0, 1\} = \{0, 1\} = 2$. In general, let $A \in V_4$. Then $A \subseteq V_3$, and each element of an element of $A$ is in $V_2$. So $\bigcup A$ is a subset of $V_2$, and it is in $V_3 \subseteq V_4$. By part 4 of @prop:absm-axiom-tests the axiom is true.
2. Let $A = \{1, \{1\}\}$. Then $\bigcup A = \{0\} \cup \{1\} = \{0, 1\}$. An element $u$ of the set must contain $0$ and $1$. But $0$ has no element, $1$ has only $0$, $\{1\}$ has only $1$, and $\{1, \{1\}\}$ does not contain $0$. So there is no such $u$.
:::

::: solution exr:absm-code
The code of $\{1\}$ is 2, so the code of $\{0, \{1\}\}$ is $2^0 + 2^2 = 5$. For the other direction, $20 = 2^4 + 2^2$. The code 2 belongs to $\{1\}$, and the code $4 = 2^2$ belongs to $\{\{1\}\}$. So 20 is the code of $\{\{1\}, \{\{1\}\}\}$. Neither of the two sets is transitive: both have the element $\{1\}$, and $1$ is not an element of them.
:::

::: solution exr:absm-natural
A natural number is a transitive set $x$ that is linearly ordered by $\in$, such that $x$ and each element of $x$ is empty or a successor. Let $Z(y)$ be the formula
$$ \forall u \in y\ (u \ne u) \ \vee\ \exists u \in y\ \forall v \in y\ (v \in u \vee v = u) . $$
For an ordinal $y$, it says that $y$ is empty or has a largest element. So the formula is
$$ \forall y \in x\ \forall z \in y\ (z \in x) \ \wedge\ \forall y \in x\ \forall z \in x\ (y \in z \vee y = z \vee z \in y) \ \wedge\ Z(x) \ \wedge\ \forall y \in x\ Z(y) . $$
All quantifiers are bounded. For $x = \{1\}$ the first part is false: $y = 1$ and $z = 0$ have $z \in y \in x$ and $z \notin x$. The other parts are true.
:::

::: solution exr:absm-pairing-infinity
$V_\omega$ is such a set. If $a, b \in V_n$, then $\{a, b\} \in V_{n+1}$, so pairing is true. An inductive set is infinite, and each element of $V_\omega$ is finite, so infinity is false.

Such a set cannot be finite and nonempty. Let $a$ be an element of the largest rank in a finite transitive set $M \neq \emptyset$. A set $c \in M$ with $a \in c$ would have a larger rank. So pairing is false for $a, a$. In the empty set pairing is true, but we do not count it as a model.
:::

::: solution exr:absm-onto
"$f$ is a function" is $\Delta_0$ by @prop:absm-basic-notions. In general, a coordinate of a pair in $f$ needs three bounds. The rest of the formula says that each pair in $f$ goes from $a$ to $b$, that each $x \in a$ has a value, and that each $y \in b$ is a value:
$$ \begin{aligned} &\forall p \in f\ \exists x \in a\ \exists y \in b\ (p = (x, y)) \\ &\wedge\ \forall x \in a\ \exists p \in f\ \exists y \in b\ (p = (x, y)) \\ &\wedge\ \forall y \in b\ \exists p \in f\ \exists x \in a\ (p = (x, y)) . \end{aligned} $$
Here the bounds are $a$ and $b$, since all three sets are given.

For the example, let $a = b = 1$ and $f = \{(0, 0)\}$, which maps $1$ onto $1$. Let $M' = \{0, 1, f\}$. The only element of $f$ is the pair $(0, 0) = \{1\}$, and it is not in $M'$. So from inside $M'$ the set $f$ is empty. For $y = 0 \in b$ there is no $p \in f$ in $M'$, and the last part is false.
:::

::: solution exr:absm-countable
1. "$x$ is countable" says that there is a one-to-one function $f$ from $x$ into $\omega$. Let $f \in M$ be such a function in the sense of $M$. "One-to-one function from $x$ into $\omega$" is absolute for $M$ and for $N$, and $f \in N$. So $f$ shows that $x$ is countable in $N$.
2. Let $M$ be a countable transitive model of ZFC, and let $x = \omega_1^M$, the least ordinal that is uncountable in $M$. It is a subset of the countable set $M$, so it is countable in $\mathbf{V}$. By definition it is not countable in $M$.
3. The negation of an upward absolute formula is downward absolute. So "$x$ is uncountable" goes down from $N$ to $M$.
:::

::: solution exr:absm-h-omega
By part 1 of @lem:absm-h-kappa with $\kappa = \omega$, we have $H(\omega) \subseteq V_\omega$. For the other inclusion let $x \in V_\omega$. Then $x \in V_n$ for some $n$. The set $V_n$ is transitive, so $\operatorname{TC}(x) \subseteq V_n$. By induction $V_n$ is finite, since a finite set has a finite power set. So $\operatorname{TC}(x)$ is finite and $x \in H(\omega)$.

The axiom of infinity is false, since each element of $V_\omega$ is finite. All other axioms of ZFC are true there (@thm:zfc-hf-model). This does not contradict @thm:absm-h-kappa, which needs an uncountable $\kappa$.
:::

::: solution exr:absm-h-omega-one
*Lower bound.* Each subset of $\omega$ is in $H(\omega_1)$, so $|H(\omega_1)| \ge 2^{\aleph_0}$.

*Upper bound.* Let $x \in H(\omega_1)$. The set $\{x\} \cup \operatorname{TC}(x)$ is countable and not empty, so there is a function $f$ from $\omega$ onto it. We can take $f$ with $f(0) = x$. Let
$$ E = \{(m, n) \in \omega \times \omega : f(m) \in f(n)\} . $$
We claim that $E$ determines $x$. The set $\{x\} \cup \operatorname{TC}(x)$ contains the elements of its elements, and $f$ is onto. So $f(n) = \{f(m) : m \mathrel{E} n\}$ for each $n$. Let $f'$ and $x'$ lead to the same relation $E$. If $f \ne f'$, take $n$ with $f(n) \ne f'(n)$ such that $\operatorname{rank}(f(n))$ is as small as possible. For $m \mathrel{E} n$ the rank of $f(m)$ is smaller, so $f(m) = f'(m)$. Then
$$ f(n) = \{f(m) : m \mathrel{E} n\} = \{f'(m) : m \mathrel{E} n\} = f'(n) , $$
which is a contradiction. So $f = f'$ and $x = f(0) = f'(0) = x'$.

With the axiom of choice we choose one $f$ for each $x$. This gives a one-to-one function from $H(\omega_1)$ into $\mathcal{P}(\omega \times \omega)$, which has $2^{\aleph_0}$ elements.
:::

::: solution exr:absm-v-omega-one
Let $A$ be the set of all relations $W \subseteq \omega \times \omega$ that well-order $\omega$. Its rank is less than $\omega + \omega$, so $A \in V_{\omega_1}$. Let $\psi(W, \alpha)$ be the formula "$\alpha$ is an ordinal, and there is an isomorphism $f$ from $(\omega, W)$ onto $(\alpha, \in)$".

For $W \in A$ the order type $\alpha$ is a countable ordinal, so $\alpha \in V_{\omega_1}$. The isomorphism $f$ is a subset of $\omega \times \alpha$, so its rank is countable and $f \in V_{\omega_1}$. The part of $\psi$ after "there is" can be written as a $\Delta_0$ formula. So $\psi$ means the same in $V_{\omega_1}$ and in $\mathbf{V}$, for these $W$ and all $\alpha < \omega_1$. For each $W \in A$ there is exactly one such $\alpha$.

Suppose that replacement is true in $V_{\omega_1}$. Then some $B \in V_{\omega_1}$ contains all these order types. For each infinite $\alpha < \omega_1$ a bijection from $\omega$ onto $\alpha$ gives a relation $W \in A$ of type $\alpha$. So $B$ contains all infinite countable ordinals, and $\operatorname{rank}(B) \ge \omega_1$. This is false for an element of $V_{\omega_1}$.
:::

::: solution exr:absm-intersection
1. The set $M \cap N$ is transitive, since $M$ and $N$ are. Let $a, b \in M \cap N$. Then $\{a, b\}$ is in $M$ and in $N$, so it is in $M \cap N$. By part 3 of @prop:absm-axiom-tests pairing is true.
2. In $\omega$ take $c = \max(a, b) + 1$. For $N$, first each $N_n$ is transitive: this is true for $N_0$, and the elements of the new element $N_n$ are in $N_n$. So $N$ is transitive. If $a, b \in N$, then both are in some $N_n$, and $N_n \in N$. So pairing is true in $N$.

   An element $N_n$ of $N$ contains $\{1\}$, which is not an ordinal. So $N_n$ is not an ordinal, and $N_n \notin \omega$. Also $\{1\} \notin \omega$. So $\omega \cap N = \{0, 1\} = 2$. No element of $2$ contains $1$, so pairing is false for $1, 1$. In $\omega$ the witness for this pair is $2$, in $N$ it is $N_0$, and the two models have no witness in common.
:::

::: solution exr:absm-cofinality
1. Let $\mu = \operatorname{cf}^M(\lambda)$. There is a function $f \in M$ from $\mu$ into $\lambda$ whose range is unbounded in $\lambda$. This is a $\Delta_0$ statement on $f$, $\mu$, $\lambda$: for each $\beta \in \lambda$ some value of $f$ is not less than $\beta$. So it is true in $N$, and $f \in N$. The cofinality in $N$ is the least ordinal with such a function in $N$, so $\operatorname{cf}^N(\lambda) \le \mu$.

   If $\lambda$ is a regular cardinal in $N$, then $\lambda = \operatorname{cf}^N(\lambda) \le \operatorname{cf}^M(\lambda) \le \lambda$. So $\operatorname{cf}^M(\lambda) = \lambda$, and $\lambda$ is a regular cardinal in $M$.
2. Let $M$ be a countable transitive model of ZFC, $N = \mathbf{V}$ and $\lambda = \omega_1^M$. In $M$ this is a successor cardinal, so $\operatorname{cf}^M(\lambda) = \lambda$. In $\mathbf{V}$ it is a countable limit ordinal, so its cofinality is $\omega$.
:::

::: solution exr:absm-height
1. If $\beta \in M$ is an ordinal and $\gamma < \beta$, then $\gamma \in M$, since $M$ is transitive. So the ordinals in $M$ are exactly the ordinals below $\alpha$, and $M \cap \mathbf{Ord} = \alpha$. The rank of an ordinal $\beta$ is $\beta$, so $\beta \in V_{\omega + \omega}$ exactly if $\beta < \omega + \omega$, and here $\alpha = \omega + \omega$. For $H(\omega_1)$ we get $\alpha = \omega_1$, by part 2 of @lem:absm-h-kappa.
2. By @prop:absm-recursive-notions the three functions are absolute for $M$. So their values at ordinals of $M$ are elements of $M$, and they are ordinals below $\alpha$. As $\omega \in M$, also $\omega^\omega \in M$, so $\alpha > \omega^\omega$. The ordinal $\alpha$ is also larger than each of $\omega^{\omega^\omega}, \omega^{\omega^{\omega^\omega}}, \dots$
:::

::: solution exr:absm-compute
There are 111 such sets. By the number of elements they are:

| elements | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| sets | 1 | 1 | 2 | 9 | 24 | 74 |

Extensionality and foundation are true in all 111 sets. Separation is true in 15, union in 107, choice in 6, and replacement only in $\{0\}$. Here choice is the form with a choice function. The form for disjoint families is true in 107 of the sets. Pairing, power set and infinity are true in none. This agrees with @prop:absm-finite-models.

The set $\{0\}$ satisfies the most axioms, six of the nine. The set $\{0, 1\}$ comes next with five: it lacks replacement. The function `TestSmall` in the package `examples/F9/models` checks these numbers.
:::

::: solution exr:absm-lean
```lean
import Mathlib.SetTheory.ZFC.Rank

open Order

example (x y : ZFSet) :
    (ZFSet.pair x y).rank = succ (succ (max x.rank y.rank)) := by
  rw [ZFSet.pair, ZFSet.rank_pair, ZFSet.rank_singleton, ZFSet.rank_pair,
    ← succ_max, ← succ_max, max_eq_right (succ_le_succ (le_max_left _ _))]
```

The first `rw` step unfolds the pair. The next three steps give the maximum of $\operatorname{rank}(x) + 2$ and $\max(\operatorname{rank}(x) + 1, \operatorname{rank}(y) + 1) + 1$. The lemma `succ_max` takes the successors out of the maximum, and the last step removes the smaller term.
:::

::: solution exr:absm-wrong-numbers
1. Let $E$ be well-founded. As extensionality is in $\Lambda$, Mostowski's theorem gives an isomorphism $\pi$ from $(M, E)$ onto $(N, \in)$ with $N$ transitive. In $(N, \in)$ the element $\pi(\omega^M)$ satisfies the formula "$x$ is a limit ordinal, and no element of $x$ is a limit ordinal". This formula is $\Delta_0$, so it is true in $\mathbf{V}$, and $\pi(\omega^M) = \omega$. So $\pi$ is an isomorphism from the set of the $n$ with $n \mathrel{E} \omega^M$ onto $\omega$.
2. We add a new constant $c$ to the language. Let $T$ be $\Lambda$ with the sentence $c \in \omega$ and the sentences $c \ne n$ for $n = 0, 1, 2, \dots$, where we write out the definition of the number $n$. By @thm:absm-ctm, $\Lambda$ has a transitive model $M_0$. A finite part of $T$ has only finitely many of the sentences $c \ne n$. We get a model of it from $M_0$, if we give $c$ a large natural number as its value. By the compactness theorem (@thm:lsk-compactness), $T$ has a model $(M, E)$.

   Let $n^M$ be the element that $(M, E)$ takes for $n$. Suppose that $M$ does not have the wrong natural numbers, and let $h$ be an isomorphism from the numbers of $M$ onto $\omega$. $\Lambda$ proves that the elements of $n$ are $0, \dots, n-1$. By induction on $n$ this gives $h(n^M) = n$. So the elements $n^M$ take all values in $\omega$. But $c^M \mathrel{E} \omega^M$, and $c^M$ differs from each $n^M$, so $h(c^M)$ has no place. This is a contradiction. So $M$ has the wrong natural numbers, and by part 1 the relation $E$ is not well-founded.
:::

::: solution exr:absm-inaccessible-ctm
Let $\kappa$ be inaccessible. By @thm:cum-inaccessible-model, $(V_\kappa, \in)$ is a model of ZFC. By @thm:lsk-downward there is a countable $N$ with $(N, \in) \preccurlyeq (V_\kappa, \in)$. All axioms of ZFC are true in $N$. The relation $\in$ is well-founded on $N$, and it is extensional there. The collapse of $N$ is a countable transitive set $M$ that is isomorphic to $(N, \in)$. So all axioms of ZFC are true in $M$.

The second step takes one set $N$ for all formulas at the same time. So "all axioms of ZFC are true in $V_\kappa$" must be one sentence, about satisfaction in the set $V_\kappa$. A schema with one theorem for each axiom is not enough here: it gives a model for each finite list, but no $N$ for all axioms. The same proof works from any $\alpha$ such that $V_\alpha$ is a model of ZFC.
:::

::: solution exr:absm-least-model
The ordinal $\alpha$ is a limit. In $V_{\gamma + 1}$ pairing is false, since no element of $V_{\gamma + 1}$ contains $V_\gamma$. Suppose that $\operatorname{cf}(\alpha) > \omega$.

*One step.* Let $\beta < \alpha$, and let $\varphi(y, x_1, \dots, x_n)$ be a formula. We show that there is $\gamma < \alpha$ with this property: for all $\bar{a} \in V_\beta$, if $V_\alpha \models \exists y\, \varphi[\bar{a}]$, then $V_\alpha \models \varphi[b, \bar{a}]$ for some $b \in V_\gamma$. The set $A$ of all $n$-tuples from $V_\beta$ is in $V_\alpha$. The function that sends $\bar{a} \in A$ to the least rank of a witness $b$, and to $0$ if there is none, can be defined in $V_\alpha$. By replacement in $V_\alpha$ its range is a subset of an element of $V_\alpha$. So the range is bounded by some ordinal below $\alpha$, and this gives $\gamma$. Let $g_\varphi(\beta)$ be the least such $\gamma$.

*Infinitely many steps.* Let $\beta_0 = \omega$, and let $\beta_{n+1}$ be the supremum of $\beta_n + 1$ and all $g_\varphi(\beta_n)$. There are countably many formulas, and $\operatorname{cf}(\alpha) > \omega$. So $\beta_{n+1} < \alpha$, and also $\beta = \sup_n \beta_n < \alpha$.

*The contradiction.* We use the test of Tarski and Vaught. Let $\bar{a} \in V_\beta$ and $V_\alpha \models \exists y\, \varphi[\bar{a}]$. The finitely many parameters are in some $V_{\beta_n}$, so there is a witness in $V_{\beta_{n+1}} \subseteq V_\beta$. So $V_\beta \preccurlyeq V_\alpha$, and $V_\beta$ is a model of ZFC. But $\beta < \alpha$, against the choice of $\alpha$. So $\operatorname{cf}(\alpha) \le \omega$, and as $\alpha$ is a limit, $\operatorname{cf}(\alpha) = \omega$.
:::

::: solution exr:absm-quine-atom
We have $F(0) = 1$, $F(1) = 0$ and $F(F(x)) = x$ for each $x$. Call $x$ an *$E$-element* of $y$ if $x \mathrel{E} y$. So $F(y)$ is the set of the $E$-elements of $y$.

1. $x \mathrel{E} 0$ means $x \in F(0) = 1 = \{0\}$, so $x = 0$. The set $1$ has no $E$-element, since $F(1) = 0$. So $1$ is the empty set of the new world, and $0$ is a set there whose only element is itself.
2. For a set $s$ take $y = F(s)$. Then $x \mathrel{E} y$ means $x \in F(F(s)) = s$. If $y'$ has the same $E$-elements as $y$, then $F(y') = F(y)$, so $y' = F(F(y')) = F(F(y)) = y$. This is extensionality for $E$. So each set $s$ has a name $F(s)$ in the new world.
3. In each case we form a set $s$ in ZF and take its name $F(s)$.
   - *Pairing:* $s = \{a, b\}$.
   - *Union:* $s = \bigcup \{F(y) : y \in F(A)\}$. Then $z \in s$ if and only if $z \mathrel{E} y$ for some $y \mathrel{E} A$.
   - *Power set:* each $E$-element of $x$ is an $E$-element of $A$ if and only if $F(x) \subseteq F(A)$. So $s = \{F(t) : t \subseteq F(A)\}$, which is a set by power set and replacement.
   - *Separation:* $s = \{x \in F(A) : \varphi^E(x, \bar{p})\}$.
   - *Replacement:* let $\psi^E$ give for each $x \in F(A)$ exactly one $y$. By replacement for the formula $\psi^E$ the set $s$ of these $y$ exists.
4. *Infinity.* Let $x_0 = 1$, the empty set of the new world, and $x_{n+1} = F(F(x_n) \cup \{x_n\})$. The $E$-elements of $x_{n+1}$ are the $E$-elements of $x_n$ and $x_n$ itself, so $x_{n+1}$ is the successor of $x_n$ in the new world. The name of $s = \{x_n : n \in \omega\}$ is an inductive set there.

   *Choice.* Let the $E$-elements $y$ of $A$ be nonempty and disjoint in the new world. Then the sets $F(y)$ with $y \in F(A)$ are nonempty and disjoint. By choice there is a set $s$ that meets each of them in exactly one element, and $F(s)$ does this in the new world.
5. Let $S$ be ZF without foundation, with the sentence $\exists x\, (x = \{x\})$ added. Part 1 proves this sentence for $E$, with $x = 0$, and parts 2 to 4 prove the other axioms for $E$. Suppose that $S$ is inconsistent. In the derivation of a contradiction from axioms $\sigma_1, \dots, \sigma_k$ of $S$ we replace each atomic formula $x \in y$ by the formula $x \in F(y)$. The rules of logic do not look inside atomic formulas, so this is a derivation from $\sigma_1^E, \dots, \sigma_k^E$, after a change of bound variables if necessary. ZF proves each $\sigma_i^E$, so ZF is inconsistent.

This is the argument of @thm:absm-relative-consistency with a new meaning for $\in$ in place of a smaller class. Foundation is false for $E$: the set $0$ has the only $E$-element $0$, and the two have the $E$-element $0$ in common.
:::
