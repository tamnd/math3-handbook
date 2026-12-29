---
title: Choice and excluded middle
---

In set theory with classical logic, excluded middle is part of the logic, and choice is an extra axiom. In a topos, choice implies excluded middle. This is **Diaconescu's theorem on choice**, and its proof is short in the internal language.

## Two forms of choice

::: definition def:intl-choice (External and internal choice) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos.

1. $\mathcal{E}$ satisfies the **external axiom of choice** if each epi $e \colon X \twoheadrightarrow Y$ has a section, that is, an arrow $s \colon Y \to X$ with $e s = 1_Y$.
2. $\mathcal{E}$ satisfies the **internal axiom of choice** if for each object $A$ and each epi $e \colon X \twoheadrightarrow Y$ the arrow $e^A \colon X^A \to Y^A$ is an epi.
:::

Two arrows $s, s' \colon T \to Y^A$ are equal when their transposes $T \times A \to Y$ are equal. So the sequent $\forall a \, (\operatorname{ev}(s, a) = \operatorname{ev}(s', a)) \vdash_{s, s'} s = s'$ holds, and by part 2 of @prop:intl-mono-epi the internal axiom says that this sentence is valid:
$$ \forall h \colon Y^A \;\, \exists s \colon X^A \;\, \forall a \colon A \;\; e(\operatorname{ev}(s, a)) = \operatorname{ev}(h, a) . $$
In words: if each $y$ has a preimage, then each family of $y$ has a family of preimages.

*Countable choice* is the internal axiom of choice for the object $A = N$ only. It has this consequence: let $R \rightarrowtail N \times X$ be a relation for which $\forall n \, \exists x \, R(n, x)$ is valid. Then the projection $e \colon R \to N$ is an epi. The sentence above, with $h$ the name of $1_N$, gives the valid sentence $\exists s \colon R^N \; \forall n \, ( e(\operatorname{ev}(s, n)) = n )$. Let $f(n)$ be the second component of $\operatorname{ev}(s, n)$. Then $\exists f \colon X^N \; \forall n \, R(n, f(n))$ is valid.

The same argument works with a parameter $p \colon P$. Let $R \rightarrowtail P \times N \times X$ be a relation for which $\forall p \, \forall n \, \exists x \, R(p, n, x)$ is valid. Take the epi $e \colon R \to P \times N$, and let $h$ be the name of $n \mapsto (p, n)$ in the context $p$. This shows that $\forall p \, \exists f \colon X^N \; \forall n \, R(p, n, f(n))$ is valid.

The external form gives the internal one. A section $s$ of $e$ gives the section $s^A$ of $e^A$, and an arrow with a section is an epi. The converse fails, as the examples below show.

## The theorem of Diaconescu

Let $2 = 1 + 1$, with the two points $0$ and $1$. As sums are disjoint and the two injections cover $2$ (@prop:etop-exactness), the sequents $\top \vdash_{x \colon 2} x = 0 \vee x = 1$ and $0 = 1 \vdash \bot$ hold. Let $I \rightarrowtail P2$, with the inclusion $i$, be the meaning of $\exists x \, (x \in u)$ in the context $u \colon P2$, and let $M \rightarrowtail I \times 2$ be the meaning of $x \in i(v)$ in the context $v \colon I, x \colon 2$. The projection $e \colon M \to I$ is an epi, since its image is the meaning of $\exists x \, (x \in i(v))$, which is all of $I$.

::: theorem thm:intl-diaconescu (Diaconescu's theorem) {lean="none: this chapter has no Lean ties"}
A topos that satisfies the external axiom of choice is Boolean.
:::

::: proof
*Plan.* A choice of an element from each inhabited subset of $2$ decides each truth value $p$. We compare two subsets that are equal exactly when $p$ holds.

Let $e$ have a section, and let $s \colon I \to 2$ be its composite with the projection $M \to 2$. Then $\top \vdash_v s(v) \in i(v)$ holds. Work in the context $p \colon \Omega$, and let
$$ U_0 = \{ x \colon 2 \mid x = 0 \vee p \} , \qquad U_1 = \{ x \colon 2 \mid x = 1 \vee p \} . $$
By @prop:intl-comprehension, $0 \in U_0$ and $1 \in U_1$. So the arrows $\Omega \to P2$ of these terms factor through $I$, by arrows $u_0, u_1 \colon \Omega \to I$. Let $a = s(u_0(p))$ and $b = s(u_1(p))$, both of the type $2$. Then $a \in U_0$ and $b \in U_1$, that is, $a = 0 \vee p$ and $b = 1 \vee p$. By distributivity, $p \vee (a = 0 \wedge b = 1)$.

In the first case, $p \vee \neg p$ follows. In the second case, assume $p$. Then $x \in U_0$ and $x \in U_1$ both hold for each $x$, and @prop:intl-comprehension gives $U_0 = U_1$. As $i$ is a mono, part 1 of @prop:intl-mono-epi gives $u_0(p) = u_1(p)$. So $a = b$, and then $0 = 1$, which gives $\bot$. So $\neg p$ holds, and again $p \vee \neg p$.

So $\top \vdash_p p \vee \neg p$ is derivable from sequents that hold. By @thm:intl-soundness and @prop:intl-excluded-middle the topos is Boolean.
:::

@fig:intl-diaconescu shows the two subsets. Where $p$ holds they are the same, and the chosen points agree. Where $p$ fails they are $\{0\}$ and $\{1\}$, and the chosen points differ.

::: figure fig:intl-diaconescu {fig=f10-intl-diaconescu width=0.9}
The subsets $U_0$ and $U_1$ of $2 = \{ 0, 1 \}$ in the two cases. Left: $p$ holds, and $U_0 = U_1 = \{ 0, 1 \}$. Right: $p$ fails, and $U_0 = \{ 0 \}$, $U_1 = \{ 1 \}$. A choice function picks one point in each set. If it picks two different points, then $p$ fails. The program builds both cases and checks each claim of the picture.
:::

The internal form is enough.

::: corollary cor:intl-internal-choice (Internal choice gives excluded middle) {lean="none: this chapter has no Lean ties"}
A topos that satisfies the internal axiom of choice is Boolean.
:::

::: proof
Apply the internal axiom to $e \colon M \twoheadrightarrow I$ with $A = I$, and take for $h$ the name of $1_I$, so that $\operatorname{ev}(h, v) = v$. This gives the valid sentence $\exists t \colon M^I \; \forall v \, ( e(\operatorname{ev}(t, v)) = v )$. Work in the context $p \colon \Omega, t \colon M^I$ with the hypothesis $\forall v \, (e(\operatorname{ev}(t, v)) = v)$. Let $s(v)$ be the second component of $\operatorname{ev}(t, v)$. Then $s(v) \in i(v)$, and the proof of @thm:intl-diaconescu gives $p \vee \neg p$. The variable $t$ is not free in $p \vee \neg p$, so rule 6 and the valid sentence give $\top \vdash_p p \vee \neg p$.
:::

Diaconescu proved the result for toposes [@diaconescu1975], and Goodman and Myhill proved it for intuitionistic set theory [@goodmanmyhill1978]. The proof in Section 7.2 of [@barrwells1985] splits the quotient map $1 + 1 \to 1 +_A 1$ in place of the two subsets.

## Choice in examples

::: example ex:intl-group-choice (A Boolean topos without external choice)
Let $G$ be a group with more than one element, and take $G$-sets. The topos is Boolean (@thm:pshf-boolean). The $G$-set $G$, with $G$ acting on itself, maps onto the one-point set $1$. A section would be a point of $G$ that each $g$ fixes, and there is none. So external choice fails. @exr:intl-group-iac shows that internal choice holds.

For the smallest case, let $\mathbb{Z} / 2$ act on a pair of points by swapping them. The sentence $\exists x \, \top$ is valid, as the map to $1$ is surjective. But there is no global element, as no point is fixed. "There is an $x$" holds and names no $x$.
:::

::: example ex:intl-countable-choice (Countable choice fails on the line)
In $\mathsf{Sh}(\mathbb{R})$ let $N = L \mathbb{N}$ and $2 = L \{ 0, 1 \}$. Let $R \subseteq N \times 2$ be the subsheaf of the pairs $(n, i)$ of locally constant functions on $V$ such that for each $t \in V$,
$$ \big( i(t) = 0 \wedge \lvert t \rvert < 1/(n(t) + 1) \big) \vee \big( i(t) = 1 \wedge t \neq 0 \big) . $$
The condition is checked at each point, so $R$ is closed under restriction and gluing.

*Each $n$ has a partner.* As in the proof of @thm:intl-dedekind-reals, it is enough to take a constant $n$. The open sets $V \cap (-1/(n + 1), 1/(n + 1))$ with $i = 0$ and $V \setminus \{ 0 \}$ with $i = 1$ cover $V$. So $\forall n \, \exists i \, R(n, i)$ is valid.

*No choice near $0$.* Suppose that $\exists f \colon 2^N \, \forall n \, R(n, f(n))$ holds at an open set that contains $0$. Then some open $W \ni 0$ carries such an $f$. For each constant $n$, $f(n)$ is a locally constant function on $W$, so it is constant on the interval $W'$ of $W$ that contains $0$. At $t = 0$ only the first case of the condition is possible, so $f(n) = 0$ on $W'$. Then $W' \subseteq (-1/(n + 1), 1/(n + 1))$ for each $n$, so $W' = \{ 0 \}$, which is not open. So countable choice is not valid. Here $\mathsf{Sh}(\mathbb{R})$ is not Boolean, so @cor:intl-internal-choice already says that full internal choice fails.
:::

::: pitfall
In a proof in the language, "there is $x$ with $\phi$, so let $x$ be one" is correct: it is rule 6. "For each $y$ there is $x$, so let $x = f(y)$ for a function $f$" is choice, and it is not a rule. It is correct only when $x$ is unique, by @thm:intl-unique-choice.
:::

::: check chk:intl-choice
1. Show that each epi in $\mathsf{Set}$ has a section, so that $\mathsf{Set}$ satisfies both forms of choice.
2. In the proof of @thm:intl-diaconescu, why are $U_0$ and $U_1$ inhabited for each $p$?
3. Does @ex:intl-group-choice contradict @thm:intl-diaconescu?
:::
