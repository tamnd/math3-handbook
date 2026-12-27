---
title: Solutions
---

## Check yourself

::: answer chk:frag-opening

1. Yes. In the step $y$ stays the same, so the hypothesis is used for the same $y$. The price is a quantifier $\forall y$ without a bound in the induction formula. The proof then uses a stronger axiom without need.
2. At the places 1, 3, 5, 7 and 9. The last one gives $A(2, 4) = A(1, 9) = 11$.
3. The quantifiers of a theorem are not those of the induction formula. Fix $x$ as a parameter, prove $y + x = x + y$ by induction on $y$, and put the two $\forall$ in front at the end.
:::

::: answer chk:frag-principles

1. By its form $\exists y \, (x = y + y)$ is in $\Sigma_1$, and so in $\Sigma_n$ and $\Pi_n$ for all $n \ge 2$. The formula with the bound is in all classes. The two are equivalent, so the first one is also $\Pi_1$ in $\mathsf{I}\Sigma_0$.
2. In step 1 the formula is $\forall y < x \, \neg A(y)$ with $\neg A$ in $\Pi_n$. A bounded $\forall$ in front of $\Pi_n$ stays in $\Pi_n$. In step 4 $\neg A$ is in $\Sigma_n$, and here the quantifier has to move behind $\exists$.
3. If $A(x)$ is false for some $x \le a$, there is no $\vec{y}$ with $\theta(x, \vec{y})$. Then the hypothesis of the collection axiom for $\theta$ fails, and the axiom says nothing.
:::

::: answer chk:frag-isigma-one

1. $1562 = 7 \cdot 223 + 1 = 13 \cdot 120 + 2 = 19 \cdot 82 + 4$. The remainders are 1, 2 and 4.
2. That all numbers up to $n$ divide $d$ is used in step 3: from $d = e \cdot g$ we get the inverse of $m_i$ modulo $m_j$. That $d$ is large is used in step 4: the value $y$ is smaller than the divisor $m_k$, so it is equal to its remainder.
3. The old $d$ was chosen for the old values and the old length. The new value can be larger than the divisor at its place. So we need a new $d$, and with it a new $c$.
:::

::: answer chk:frag-free-cut

1. Only the last one. The first two are in $\Sigma_1$ and in $\Pi_1$, and so in $\Phi_1$. The conjunction begins with $\wedge$ and has quantifiers inside, so by its form it is in neither class, although it is equivalent to a $\Sigma_1$ formula.
2. A reduction of a cut with a formula outside $\Phi$ can make cuts with its parts. If a part is in $\Phi$, all its parts are too, and the rank over $\Phi$ goes down to 0. It is also used at the end: all formulas above a formula of $\Phi$ are in $\Phi$.
3. The premise with 0 and with $\bar{1}$ for $y$ gives $\Gamma, \neg A(0), A(\bar{1})$ and $\Gamma, \neg A(\bar{1}), A(\bar{2})$. One cut on $A(\bar{1})$ gives $\Gamma, \neg A(0), A(\bar{2})$.
:::

::: answer chk:frag-parsons

1. $h(3, 5) = 40$, by $5, 10, 20, 40$. The lemma speaks of the sequent of line 4: $\neg P(0, 5)$ is true, so the disjunction holds, and nothing is claimed of 40.
2. If $g_j$ is a witness, the formula $B(g)$ for the cut formula can be false. Then the second premise is satisfied by $\neg B(g)$, and $h_j(\dots, g)$ can be any number. So we cannot always take it.
3. For $y \le t \rightarrow B(y, h(y, v))$, with the variable $y$. It has no quantifiers.
4. At the tests. We cannot decide $\forall w \, B(y, v, w)$, so we cannot choose between two witnesses, and the induction at the end would have a quantifier.
:::

::: answer chk:frag-consistency

1. The formula of an induction axiom can be any $\Sigma_n$ formula. The proof speaks of all of them at once, by their codes. For this it needs one formula that says that a coded $\Sigma_n$ formula is true.
2. The case of the induction rule uses $\Sigma_n$ induction, for $\mathrm{Tr}_{\Sigma_n}$. The induction on $d$ is for $V(d)$, which is $\Pi_{n + 1}$. This needs $\mathsf{I}\Sigma_{n + 1}$.
3. Then formulas with many quantifiers occur as cut formulas. No single truth formula $\mathrm{Tr}$ covers all of them, and $V(d)$ could not be written down.
4. The first sentence means: for each $n$ there is a proof in $\mathsf{PA}$. We see this from outside, and the proofs are different. $\mathsf{PA}$ does not prove the one sentence "for all $n$, $\mathsf{I}\Sigma_n$ is consistent", and the conclusion would need it.
:::

::: answer chk:frag-functions

1. $\mathsf{I}\Sigma_3$, since $e_1 = \omega^\omega < \omega^{\omega + 1} < e_2$.
2. $t_0 = \omega \cdot 3$, $t_1 = \omega^3$, $t_2 = 2^{\omega^3} = \omega^{\omega^2}$ and $t_3 = \omega^{\omega^{\omega^2}}$.
3. At a cut with two parts of height $\gamma$ the reduction gives the natural sum. With $\gamma = 1$ we would have $2^1 \oplus 2^1 = 4 = 2^2$. This is not less than $2^2$, so the ordinals would not fall from $\mathsf{E} h$ with $o(h) = 2$ to its part.
4. Then $c = n + 2$, and we need $n + 1$ signs $\mathsf{E}$ and get the height $t_{n + 1}$. The bound is $\alpha < e_n$, one exponential too much.
:::

::: answer chk:frag-outlook

1. That the finitary methods are those of $\mathsf{PRA}$. "Finitary" is not defined exactly, and a theorem can only speak of exact notions.
2. It proves an implication. For the consistency of $\mathsf{I}\Sigma_1$ it would need $\mathrm{Con}_{\mathsf{PRA}}$, and $\mathsf{PRA}$ does not prove this.
3. No. The totality is a $\Pi_2$ sentence. By @thm:frag-paris-friedman with $n = 1$ then $\mathsf{I}\Sigma_1$ would prove it too, against @ex:frag-ackermann.
:::

::: answer chk:frag-computing

1. $\forall z \, B$ has $s = 2, p = 1$. With $\exists y$ we get $s = 2, p = 3$. The bounded $\forall$ keeps both and needs $c = 2$, since $0 < 2 \le 3$.
2. The test looks at 64 pairs, and the claim is for all numbers. A proof in $\mathsf{PRA}$ uses the equations for halving and an induction.
3. One could derive false sequents. Take $y = 0$ as the side formula and $z = 0$ as $A(z)$. The premise $y = 0, \neg (y = 0), S(y) = 0$ is true for all $y$. With $t = \bar{1}$ the rule would give $y = 0, \neg (0 = 0), \bar{1} = 0$. This is false for $y = 1$.
:::

## Exercises

::: solution exr:frag-six-classes

1. $\Sigma_1$, and $\Pi_2$. With the bound $y \le x$ it is even bounded, but this is a fact on the formula and not a rule.
2. $\Pi_2$, and $\Sigma_3$.
3. $\Sigma_2$, and $\Pi_3$, since the negation turns the classes around.
4. $\Sigma_2$ and $\Pi_2$. It is $\forall y \, \neg \theta \vee \exists z \, \eta$, and we can move either quantifier first.
5. $\Pi_1$, with collection for $\Sigma_1$, and $\Sigma_2$ without it.
6. $\Pi_1$, and $\Sigma_2$. No collection is needed.
:::

::: solution exr:frag-zero-plus
*$0 + x = x$, induction on $x$.* $0 + 0 = 0$ is the first equation. If $0 + x = x$, then $0 + S(x) = S(0 + x) = S(x)$.

*$S(y) + x = S(y + x)$, induction on $x$ with the parameter $y$.* For $x = 0$ both sides are $S(y)$. If the equation holds for $x$, then
$$ S(y) + S(x) = S(S(y) + x) = S(S(y + x)) = S(y + S(x)) . $$
Both induction formulas are equations.
:::

::: solution exr:frag-power-three
$$ \exists c \, \exists d \, \bigl( \beta(c, d, 0) = 1 \wedge \forall i < x \; \beta(c, d, S(i)) = \beta(c, d, i) + \beta(c, d, i) + \beta(c, d, i) \wedge \beta(c, d, x) = y \bigr) $$
For $d = 6$ the divisors are 7, 13 and 19. We have $484 = 7 \cdot 69 + 1 = 13 \cdot 37 + 3 = 19 \cdot 25 + 9$, so the sequence begins with 1, 3, 9.
:::

::: solution exr:frag-omega-three
We compare with $e_0 = \omega$, $e_1 = \omega^\omega$, $e_2 = \omega^{\omega^\omega}$ and $e_3$, and use @thm:frag-classification. $F_{\omega \cdot 3}$ is in $\mathsf{I}\Sigma_2$ and not in $\mathsf{I}\Sigma_1$, since $\omega \le \omega \cdot 3 < \omega^\omega$. $F_7$ is in $\mathsf{I}\Sigma_1$. $F_{\omega^5 + 7}$ is in $\mathsf{I}\Sigma_2$ and not before. The index $\omega^{\omega^\omega}$ is $e_2$, so $F_{\omega^{\omega^\omega}}$ needs $\mathsf{I}\Sigma_4$.
:::

::: solution exr:frag-least-pi
Call the formula $D(x)$. It is $\Sigma_1$, since the part after $\exists w$ is bounded. $D(0)$ holds with $w = 0$. Suppose $D(x)$ holds with $w$. Then $\neg A(y)$ for each $y < x$. If $A(x)$ were true, $x$ would be the least number with $A$. So $A(x)$ is false, and there is a $z$ with $\neg \theta(x, z)$. The larger one of $w$ and $z$ is good for $S(x)$. By induction $D(S(a))$ holds. So $\neg A(a)$, a contradiction.

The bound $w$ is carried along in the induction. So the collection is done by hand.
:::

::: solution exr:frag-two-bounds

1. The part $\exists u \le b \, \exists y \, \theta$ is equivalent to $\exists y \, \exists u \le b \, \theta$. The formula after $\exists y$ is bounded. By collection for $\Sigma_1$ the whole is equivalent to
$$ \exists w \; \forall x \le a \; \exists y \le w \; \exists u \le b \; \theta(x, u, y) . $$

2. We can choose $u \le 2$ as large as possible. The least witnesses are $y = 0$ for $x = 0$, $y = 0$ for $x = 1$ with $u = 1$, $y = 2$ for $x = 2$ and $y = 7$ for $x = 3$. So $w = 7$.
:::

::: solution exr:frag-pigeonhole-map
By @lem:frag-coding there are $c, d$ with $\theta(x, \beta(c, d, x))$ for all $x \le a$. Let $\mathrm{Inj}(c, d, m)$ say that $\beta(c, d, x) < m$ for all $x \le m$, and that $\beta(c, d, x) \ne \beta(c, d, x')$ for all $x < x' \le m$. This is bounded. We prove $\forall c \, \forall d \; \neg \mathrm{Inj}(c, d, m)$ by induction on $m$. It is a $\Pi_1$ formula, and $\mathsf{I}\Sigma_1$ proves $\Pi_1$ induction by @thm:frag-induction-least.

For $m = 0$ the value at the place 0 would be less than 0. Now suppose that $\mathrm{Inj}(c, d, S(m))$ holds. Let $v \le m$ be the value at the last place $S(m)$. Change the values at the places $x \le m$: keep each value that is not $m$, and replace the value $m$ by $v$. If $v = m$, the value $m$ does not occur at the places $x \le m$, and nothing changes. If $v < m$, the value $v$ was used only at the last place, so the new values are still different. In both cases they are less than $m$. By @lem:frag-coding the new sequence has a code $c', d'$. So $\mathrm{Inj}(c', d', m)$ holds, against the hypothesis.

For $m = a$ it follows that $c, d$ is not one-to-one. So two numbers have the same value.
:::

::: solution exr:frag-power-total

1. The formula $\exists y \, P(x, y)$ is $\Sigma_1$ after joining the three quantifiers in front. For $x = 0$ code the sequence with the one member 1. Let $c, d$ be codes for $x$, with the value $y$. We apply @lem:frag-coding to the $\Sigma_1$ formula
$$ \bigl( i \le x \wedge z = \beta(c, d, i) \bigr) \vee \bigl( i = S(x) \wedge z = y + y \bigr) $$
for $i \le S(x)$. It gives $c', d'$ whose sequence has the same members up to $x$ and then $y + y$. So $P(S(x), y + y)$.

2. Yes. $T$ is primitive recursive, so this is @cor:frag-primitive-recursive. Directly: by part 1 the function $2^z$ is defined in $\mathsf{I}\Sigma_1$, and @lem:frag-recursion applies with $h(i, z) = 2^z$. The induction is for "there is a code of the sequence $T(0), \dots, T(x)$", a $\Sigma_1$ formula. The tower grows much faster than $2^x$, but it needs no more quantifiers.
:::

::: solution exr:frag-power-parity
Let $R(y)$ say that $y$ has the remainder 1 on division by 3. This is bounded. $\mathsf{I}\Sigma_1$ proves that there is exactly one $y$ with $P(x, y)$. So
$$ \exists y \, \bigl( P(x, y) \wedge R(y) \bigr) \; \leftrightarrow \; \forall y \, \bigl( P(x, y) \rightarrow R(y) \bigr) . $$
The left side is $\Sigma_1$ and the right side is $\Pi_1$. So $E$ is $\Delta_1$ in $\mathsf{I}\Sigma_1$.

Let $R'(y)$ say that the remainder is 2, and let $E'(x)$ be $\exists y \, ( P(x, y) \wedge R'(y) )$. Use induction on $x$ for the formula "$x$ is even and $E(x)$, or $x$ is odd and $E'(x)$". It is $\Sigma_1$. $E(0)$ holds, since $2^0 = 1$. If $y$ has the remainder 1, then $y + y$ has the remainder 2. If $y$ has the remainder 2, then $y + y$ has the remainder of 4, which is 1. This is the step. Since $y$ is unique, $E(x)$ and $E'(x)$ do not hold together. So $E(x)$ holds only for even $x$.
:::

::: solution exr:frag-one-cut
Write $\lfloor x / 2 \rfloor$ for the quotient on division by 2. For the first sequent take $g_v(x) = g_u(x) = \lfloor x / 2 \rfloor$: if $x$ is even, $g_v$ is a witness, and if $x$ is odd, $g_u$ is one. For the second sequent take $h_w(x, v) = v \cdot S(x)$, since $v + v = x$ implies $v \cdot S(x) + v \cdot S(x) = x \cdot S(x)$.

The conclusion is $\exists u \, ( S(u + u) = x ), \exists w \, ( w + w = x \cdot S(x) )$. The formula with $u$ occurs only in the first premise, so $f_u(x) = \lfloor x / 2 \rfloor$. The formula with $w$ occurs only in the second premise, so $f_w(x) = \lfloor x / 2 \rfloor \cdot S(x)$.

For $x = 6$ we get $f_u = 3$, which is no witness, and $f_w = 21$, a witness since $21 + 21 = 42 = 6 \cdot 7$. For $x = 5$ we get $f_u = 2$, a witness since $S(2 + 2) = 5$, and $f_w = 12$, which is no witness since $24 \ne 30$. For each $x$ at least one is good.
:::

::: solution exr:frag-own-consistency
Use the second incompleteness theorem in the form @thm:hilp-second. We need three things. $\mathsf{I}\Sigma_1$ has a primitive recursive list of axioms, because one can decide whether a sentence is an induction axiom for a $\Sigma_1$ formula. It contains $\mathsf{PRA}$, by @thm:frag-pra-in-isigma. And it is consistent, since all its axioms are true in $\mathbb{N}$.

In the proof of @thm:frag-consistency with $n = 1$, free cuts can be removed in $\mathsf{I}\Sigma_1$, and the truth formula is there. The induction on $d$ fails. $V(d)$ is a $\Pi_2$ formula, and $\mathsf{I}\Sigma_1$ has induction for $\Sigma_1$ and $\Pi_1$ only.
:::

::: solution exr:frag-pa-no-fragment
Let $n \ge 1$. By @thm:frag-consistency, $\mathsf{I}\Sigma_{n + 1}$ and so $\mathsf{PA}$ proves $\mathrm{Con}_{\mathsf{I}\Sigma_n}$, and $\mathsf{I}\Sigma_n$ does not. For $n = 0$ take the same sentence as for $n = 1$, since $\mathsf{I}\Sigma_0$ proves less than $\mathsf{I}\Sigma_1$. The sentence is $\Pi_1$. A list of variables $\forall \vec{y}$ before a bounded formula can be replaced by $\forall x \, \forall \vec{y} \le x$. So it can have the form $\forall x \, \theta(x)$.
:::

::: solution exr:frag-boolean-least
By @prop:frag-signs we can use signs for primitive recursive functions. Let $\operatorname{bit}(s, x)$ be the digit of $s$ for $2^x$.

1. Let $Q(s)$ be $\forall x \le a \, ( \operatorname{bit}(s, x) = 1 \rightarrow A(x) )$. It is $\Sigma_n$ in $\mathsf{I}\Sigma_n$, by @lem:frag-bounded and part 1 of @thm:frag-collection. $Q(0)$ holds. We look for the largest $s < 2^{a + 1}$ with $Q(s)$. By @thm:frag-induction-least there is a least $z \le 2^{a + 1}$ with $z \ge 1$ and $Q(2^{a + 1} - z)$. Then $s = 2^{a + 1} - z$ is the largest one. If $x \le a$ satisfies $A(x)$ and the digit at $x$ is 0, then $s + 2^x$ is larger, it is below $2^{a + 1}$, and $Q$ holds for it. This is a contradiction. So $s$ is as claimed.
2. Suppose $B(a)$. Take the numbers $s_1, \dots, s_k$ for $A_1, \dots, A_k$ and $a$. For $x \le a$ replace $A_i(x)$ in $B$ by $\operatorname{bit}(s_i, x) = 1$. The result $B^*(x)$ has no quantifiers, and it is equivalent to $B(x)$ for all $x \le a$. $B^*(a)$ holds. So there is a least $x$ with $B^*(x)$, by induction for a formula without quantifiers. It is at most $a$, and it is the least one with $B(x)$.
:::

::: solution exr:frag-finite-extension
Let $n \ge 1$ be such that $\sigma$ is in $\Sigma_n$. We argue in $\mathsf{I}\Sigma_{n + 1} + \sigma$. Suppose that $\mathsf{I}\Sigma_n + \sigma$ proves $0 = 1$. Then $\mathsf{I}\Sigma_n$ proves $\neg \sigma$, which is in $\Pi_n$. By part 1 of @thm:frag-free-cut there is a derivation of $\neg \sigma$ without free cuts for $\Phi_n$. All its formulas are in $\Phi_n$, since each one is a part of $\neg \sigma$, of a cut formula or of a main formula of an axiom or an induction. By step 2 in the proof of @thm:frag-consistency, $V(d)$ holds for this derivation $d$. So $\mathrm{Tr}(\neg \sigma)$, and by part 5 of @lem:frag-truth $\neg \sigma$ holds. This contradicts the axiom $\sigma$. So $\mathsf{I}\Sigma_n + \sigma$ is consistent.

Suppose now that a finite list $F$ of axioms gives the same theorems as $\mathsf{PA} + \sigma$. The proofs of the sentences in $F$ use finitely many axioms of induction. So there is an $n \ge 1$ with $\sigma$ in $\Sigma_n$ such that $\mathsf{I}\Sigma_n + \sigma$ proves all of $F$. Then it proves all theorems of $\mathsf{PA} + \sigma$, and among them its own consistency, by the first part. By @thm:hilp-second it would be inconsistent. But its axioms are true in $\mathbb{N}$.
:::

::: solution exr:frag-pi-one-gap
$\mathrm{Con}_{\mathsf{I}\Sigma_1}$, by @thm:frag-consistency with $n = 1$. $\mathsf{B}\Sigma_2$ does not prove it: the sentence is also $\Pi_3$, so by @thm:frag-paris-friedman $\mathsf{I}\Sigma_1$ would prove it.

The totality of the function of Ackermann shows a difference too, but it is a $\Pi_2$ sentence. Each $\Pi_1$ sentence $\forall x \, \theta(x)$ says only that a test is always passed, and there is no function in it that could grow. So growth separates the theories for $\Pi_2$ sentences, and consistency separates them already for $\Pi_1$ sentences.
:::

::: solution exr:frag-pra-no-induction

1. If $g$ is a sign with two arguments, then $g(f_1(a), f_2(a))$ is $f(a)$ for the function $f(x) = g(f_1(x), f_2(x))$. The same holds for other numbers of arguments, and the constants are values of constant functions. The defining equations of $\mathsf{PRA}$ are formulas without quantifiers, true in $N$ for all elements, so they are true in $M$. Let $A(y, \vec{z})$ be a formula without quantifiers, and suppose that for some $\vec{z}$ and $b$ in $M$ we have $A(0, \vec{z})$ and not $A(b, \vec{z})$. There is a primitive recursive function $m(b, \vec{z})$ that gives the least $y < b$ with $A(y, \vec{z})$ and not $A(S(y), \vec{z})$. This is true in $\mathbb{N}$ and so in $N$. The number $m(b, \vec{z})$ is in $M$, and there the step of the induction fails. So induction for $A$ holds in $M$.
2. A computation contains its value, and a code is not less than the numbers in it. For a fixed $e$ the function $f_e$ is built from initial functions by finitely many compositions and recursions. A code of its computation is built along the same steps, so it is a primitive recursive function of $x$.
3. Let $k$ be a numeral. The largest of the numbers $t_0(a), \dots, t_k(a)$ is in $M$, and it is good for $w$. Now suppose $C(a)$ with some $w$ in $M$. Then $w = g(a)$ for some sign $g$. The function $g(x) + 1$ is primitive recursive, so it is $f_e$ for a number $e$, and $e \le a$. So $T(e, a, w)$ holds, and by part 2 we get $g(a) + 1 = f_e(a) \le w = g(a)$, a contradiction.
4. In the language of $\mathsf{PRA}$ the part $\forall e \le k \, T(e, a, w)$ is an equation, so $C(k)$ is $\Sigma_1$, with the parameter $a$. $C(0)$ holds. The argument in part 3 works for each $k$ that is above all numerals. So $C(k)$ holds in $M$ exactly for the numerals $k$, and then $C(k)$ implies $C(S(k))$. But $C(a)$ fails. So induction for $C$ fails in $M$, and $\mathsf{PRA}$ does not prove it. The theorem of Parsons speaks of $\Pi_2$ sentences. The axiom of induction for $C$, with $\forall$ for its parameter, has more changes of quantifiers.
:::

::: solution exr:frag-third-program
For $x = 0$ the quotient is $w = 0$. Let $v$ be the quotient for $y$. If $S(y) < 3 \cdot S(v)$, then $v$ is also the quotient for $S(y)$. If not, then $S(y) = 3 v + 3$, and $S(v)$ is the quotient. So $g(y, v) = v$ in the first case and $g(y, v) = S(v)$ in the second. The function is $h(0) = 0$ and $h(S(y)) = g(y, h(y))$.

The derivation is the function `Third` in `examples/F13/fragments/proofs.go`. The two leaves are the two cases, each with an $\exists$ rule, and the cut is on the formula $S(y) < 3 \cdot S(v)$. At this cut the program tests whether the first witness is good, and takes the other one if not. The witnesses for $x = 0, \dots, 7$ are 0, 0, 0, 1, 1, 1, 2, 2, and for $x = 100$ we get 33. The test of the package compares all $x < 200$ with $\lfloor x / 3 \rfloor$.
:::

::: solution exr:frag-lean-least
The proof is step 1 of @thm:frag-induction-least. Suppose that there is no least number. Then the predicate "no $y$ below $x$ satisfies $A$" is proved by induction.

```lean
import Mathlib.Data.Nat.Basic
import Mathlib.Data.Set.Basic

theorem least_of_induction (Γ : Set (ℕ → Prop))
    (neg : ∀ P ∈ Γ, (fun x => ¬ P x) ∈ Γ)
    (below : ∀ P ∈ Γ, (fun x => ∀ y < x, P y) ∈ Γ)
    (ind : ∀ P ∈ Γ, P 0 → (∀ x, P x → P (x + 1)) → ∀ x, P x)
    {A : ℕ → Prop} (hA : A ∈ Γ) (h : ∃ x, A x) :
    ∃ x, A x ∧ ∀ y < x, ¬ A y := by
  by_contra no
  obtain ⟨a, ha⟩ := h
  have all := ind _ (below _ (neg A hA))
    (fun y hy => absurd hy (Nat.not_lt_zero y))
    (fun x hx y hy => by
      rcases Nat.lt_succ_iff_lt_or_eq.mp hy with hlt | rfl
      · exact hx y hlt
      · exact fun hy => no ⟨y, hy, hx⟩)
  exact all (a + 1) a (Nat.lt_succ_self a) ha
```

For $\Sigma_1$ the closure under negation fails: the negation of a $\Sigma_1$ formula is $\Pi_1$. The predicate in the proof is then $\Pi_1$, and one needs $\Pi_1$ induction. @thm:frag-induction-least proves it from $\Sigma_1$ induction, by going down from the place where the claim fails.
:::
