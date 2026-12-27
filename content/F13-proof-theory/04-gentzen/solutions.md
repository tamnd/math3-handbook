---
title: Solutions
---

## Check yourself

::: answer chk:gent-opening

1. The cuts are on $0 + 0 = 0$ and $0 + S(0) = S(0)$. They join line 1 with line 2 for $y = 0$ and for $y = S(0)$, and they give $0 + 2 = 2$ for the numeral 2. The cut of line 5 stays, and now it can move up.
2. For closed terms. Such a term $t$ has a value $n$, and $n$ cuts lead to $A(\bar{n})$. The step from $A(\bar{n})$ to $A(t)$ needs only equations between closed terms. If $t$ contains a variable, one does not know how many cuts to take.
3. No. The theorem says that no formula of *arithmetic* defines the truth of the sentences of arithmetic. Set theory uses a formula of its own language.
:::

::: answer chk:gent-pax

1. The first formula is a theorem of pure logic. The second one is not a theorem, since it is false in $(\mathbb{N}, \emptyset)$.
2. No. Each number $x$ has the predecessor $S(x)$, so the relation is not well-founded. For $M = \emptyset$ the formula $\mathrm{Prog}_\sqsubset(X)$ is true: the predecessor of $x$ is never in $M$. But $\forall x \, X(x)$ is false.
3. All numbers. No code is below 0, so no number has a predecessor, and a progressive set contains each number without predecessors.
:::

::: answer chk:gent-omega-rule

1. For each $n$ the literal $\bar{n} < \overline{n + 1}$ is true, so it is an axiom. A step for $\exists$ gives $\exists y \, (n < y)$ with the height 1, and the ω-rule gives the sentence with the height 2.
2. Yes. $X(n), \neg X(n)$ is an axiom. A step for $\exists$ gives $X(n), \exists x \, \neg X(x)$ with the height 1. The ω-rule gives the sequent with the height 2.
3. The literal $X(n)$ can be needed for an axiom $X(n), \neg X(n)$. The sequent without it can be underivable, such as $\neg X(n)$.
4. The least ordinal above all $n$ is $\omega$.
:::

::: answer chk:gent-embedding

1. The axioms have the heights $\omega + 5$ and $\omega + 7$. Two cuts give $\omega + 9$.
2. The premises have the finite heights $2r + 2n$, and the height of the conclusion is the least ordinal above them. This is $\omega$. The ordinal sum gives the same number, because $2r + \omega = \omega$.
3. In the rule for $\forall$. The premises for the different numbers $n$ must have the same side formulas $\Gamma\sigma$. If $y$ were free in $\Gamma$, they would depend on $n$.
:::

::: answer chk:gent-elimination

1. We use $2_3(\omega + 1)$. The steps are $2^{\omega + 1} = \omega \cdot 2$, then $2^{\omega \cdot 2} = \omega^2$, then $2^{\omega^2} = 2^{\omega \cdot \omega} = \omega^\omega$.
2. The right derivation has a premise of the height $\beta' < \beta$, so $\beta \ne 0$. The natural sum grows strictly in each argument, so $\alpha = \alpha \oplus 0 < \alpha \oplus \beta$.
3. If the main formula is $C$ and the roles change, one needs $\alpha' + \beta < \alpha + \beta$ for $\alpha' < \alpha$. This is false for the ordinary sum: $0 + \omega = 1 + \omega$.
4. By @cor:gent-below-epsilon each step leads from an ordinal below $\varepsilon_0$ to an ordinal below $\varepsilon_0$, and there are only $\rho$ steps.
:::

::: answer chk:gent-boundedness

1. The predecessor of 5 is 3, and the one of 3 is 1. So $|5| = 2$. In general $|2k| = |2k + 1| = k$, and the type is $\omega$.
2. $\neg P$ contains the literal $\neg X(x)$ and is not positive. The theorem would also say nothing. The formula $\neg P$ is true in $(\mathbb{N}, M_\gamma)$ whenever some number has the place $\gamma$.
3. First $\beta$ itself, and then $\beta' = \beta + 2^{\alpha'}$.
4. The type of the order is $\omega$, so the ordinal of $\mathsf{PA}$ is at least $\omega$.
:::

::: answer chk:gent-jump

1. $A'(1)$: if $A$ holds below a place $\eta$, then it holds below $\eta + \omega$. $\mathrm{TI}(1, A')$: if $A'$ is progressive, then $A'(0)$ holds. By @lem:gent-jump $\mathrm{TI}(\omega, A)$ follows from it.
2. All of them, since $A(\zeta)$ is true for all $\zeta$.
3. Three. We have $e_2 = \omega^{\omega^\omega} < \alpha < e_3$.
4. In the case $\delta \ne 0$, for the formula $B(k)$, which says that $A$ holds below $\eta + \omega^{\xi'} \cdot k$.
:::

::: answer chk:gent-names

1. The last rule is the ω-rule with the main formula $\forall x \, X(x)$. The part number $n$ is $\mathsf{E}\mathsf{E}\,\mathsf{Ex}^n(\mathsf{Id}(X(n)))$. The rank of the formula is 1, so $\mathsf{Id}$ has the ordinal 2, and the name has $\omega^{\omega^2}$.
2. Then $\neg C$ is a literal too, and no rule has a literal as its main formula.
3. The cut on $B_j$ removes $\neg B_j$ from the last sequent. After all cuts none of them is left, and $\mathsf{E}$ does not change the last sequent.
4. The repetition at a cut. If both parts have the ordinal $\omega$, then $o(h) = \omega + 1$, but the new part has $\omega \oplus \omega = \omega \cdot 2$, which is larger.
:::

::: answer chk:gent-computing

1. The two lines `case r.Kind == AxR:` and `return h.Sub[0].Rule()`, where `r` is the rule of the second name.
2. Each sequent on the walk has no other formula than the false literal $\bar{0} = \bar{1}$, and this is not an axiom. But the walk has to end. So there is no such name.
3. `h1.Rule()`, where `h1` is `h.Sub[1]`, a part of the expression.
:::

## Exercises

::: solution exr:gent-forall-exists
The literal $\overline{n + 1} = \overline{n + 1}$ is true. A step for $\exists$ with the number $n + 1$ gives $\exists y \, (y = \overline{n + 1})$, and this is the premise number $n$ of the ω-rule. The height is 2.

The last sequent has one formula, and it is not a literal. So it is no axiom, and the last rule is the ω-rule. The premise number $n$ is contained in the set of the two formulas $\forall x \, \exists y \, (y = S(x))$ and $\exists y \, (y = \overline{n + 1})$. This is no axiom either, so its height is at least 1. Hence the height of the conclusion is at least 2.
:::

::: solution exr:gent-three-quantifiers
The rank is 4, so the height is 4. For $x = n$ take $y = n$. For each $z = k$ one of the literals $\neg (\bar{k} < \bar{n})$ and $\bar{k} < \bar{n}$ is true, and it is an axiom. A step for $\vee$ gives the height 1, the ω-rule for $z$ gives 2, the step for $\exists$ gives 3 and the ω-rule for $x$ gives 4. Each number $y \ge n$ would do as well.
:::

::: solution exr:gent-omega-two
Let $G(x)$ be the formula $\exists z \, (x = z + z)$. Then $y \sqsubset x$ is
$$ \bigl( G(y) \wedge \neg G(x) \bigr) \vee \bigl( y < x \wedge ( G(y) \leftrightarrow G(x) ) \bigr) , $$
and $\mathrm{Prog}_\sqsubset(X)$ is $\forall x \, ( \forall y \, (y \sqsubset x \rightarrow X(y)) \rightarrow X(x) )$. The predecessors of 6 are 0, 2 and 4, so $|6| = 3$. The predecessors of 7 are all even numbers and 1, 3, 5, so $|7| = \omega + 3$. The type is $\omega \cdot 2$. The set $M_\omega$ consists of the even numbers.
:::

::: solution exr:gent-power-normal-form
$2^{\omega \cdot 3 + 2} = (2^\omega)^3 \cdot 4 = \omega^3 \cdot 4$. The second step gives $2^{\omega^3 \cdot 4} = (2^{\omega^3})^4$. Since $\omega^3 = \omega \cdot \omega^2$, we have $2^{\omega^3} = \omega^{\omega^2}$. So the height is $\omega^{\omega^2 \cdot 4}$.
:::

::: solution exr:gent-inversion-proof

1. *Part 2.* We use induction on $\alpha$ and show the claim for $A$. If $\Gamma, A \wedge B$ is an axiom, the literals for this are in $\Gamma$, so $\Gamma, A$ is an axiom. If the main formula is $A \wedge B$, one premise is $\Gamma, A \wedge B, A$ with a height $\alpha_0 < \alpha$, after weakening. The hypothesis gives $\Gamma, A$ with the height $\alpha_0$, and weakening gives the height $\alpha$. Otherwise use the hypothesis for each premise, and then the same rule. *Part 4.* The same with $A, B$ in the place of $A \vee B$. If the main formula is $A \vee B$, the premise is $\Gamma, A \vee B, A$ or $\Gamma, A \vee B, B$. The hypothesis gives $\Gamma, A, B$ in both cases.
2. $\neg X(0), X(0)$ is an axiom, and a step for $\exists$ gives $\neg X(0), \exists x \, X(x)$. In the same way we get $\neg X(1), \exists x \, X(x)$. The step for $\wedge$ gives $\Gamma, \exists x \, X(x)$. Now look at $\Gamma, X(n)$. For $n = 0$ take $M = \{1\}$, and for $n \ne 0$ take $M = \{0\}$. In $(\mathbb{N}, M)$ the formula of $\Gamma$ is false and $X(n)$ is false. By @prop:gent-omega-sound the sequent is not derivable. The rule for $\exists$ makes a choice, and the choice can be different in different branches.
:::

::: solution exr:gent-induction-rule
Let $E = \exists x \, (A(x) \wedge \neg A(S(x)))$.

1. Let $\Gamma = \neg A(0), E$. The sequent $\Gamma, A(0)$ is derivable by @lem:focl-identity. The same lemma gives $A(y), \neg A(y)$ and $\neg A(S(y)), A(S(y))$. A step for $\wedge$ and a step for $\exists$ give $E, \neg A(y), A(S(y))$. The variable $y$ is not free in $\Gamma$. So the rule of induction gives $\Gamma, A(z)$ with a new variable $z$, and then $\Gamma, \forall x \, A(x)$. Four steps for $\vee$ give $J$, as in @lem:gent-induction.
2. Let $\Gamma, A(0)$ and $\Gamma, \neg A(y), A(S(y))$ be given. From the second sequent we get $\Gamma, \neg A(y) \vee A(S(y))$ by two steps for $\vee$, and then $\Gamma, \forall x \, (\neg A(x) \vee A(S(x)))$. With the first sequent a step for $\wedge$ gives $\Gamma, A(0) \wedge \forall x \, (\neg A(x) \vee A(S(x)))$. Also $A(t), \exists x \, \neg A(x)$ is derivable. One more step for $\wedge$ gives $\Gamma, A(t), \neg J$, because $\neg J$ is the conjunction of the two formulas. A cut with $J$ gives $\Gamma, A(t)$.
3. Let $A$ be a theorem. By @prop:gent-calculus a sequent $\neg B_1, \dots, \neg B_k, A$ is derivable, where some of the $B_i$ are axioms of induction. By part 1 these $B_i$ are derivable with the rule, together with their quantifiers in front. Cuts remove them. Conversely, a derivation with the rule becomes a derivation from axioms of induction by part 2. For the free variables of $J$ use the closure of $J$. So each derivable sequent is a consequence of axioms of $\mathsf{PA}(X)$.
:::

::: solution exr:gent-ti-height

1. Let the claim hold for all $m \sqsubset n$. We show that $\neg P, \neg (m \sqsubset n) \vee X(m)$ has a derivation of the height $c \cdot |n| + r + 1$, for each $m$. If $m \sqsubset n$, then $\neg P, X(m)$ has the height $c \cdot (|m| + 1) \le c \cdot |n|$, and we use one step for $\vee$. If not, then $\neg (m \sqsubset n)$ is true and has the height $r$ by @thm:gent-omega-complete, and we use one step for $\vee$. The ω-rule gives $\neg P, F(n)$ with the height $c \cdot |n| + r + 2$. The sequent $\neg X(n), X(n)$ is an axiom. A step for $\wedge$ and a step for $\exists$ with the main formula $\neg P$ give $\neg P, X(n)$ with the height $c \cdot |n| + r + 4 = c \cdot (|n| + 1)$.
2. For each $n$ we have $|n| + 1 \le \sigma$, so all these heights are at most $c \cdot \sigma$. The ω-rule gives $\neg P, \forall x \, X(x)$ with the height $c \cdot \sigma + 1$. Two steps for $\vee$ give the sentence.
3. We have $c \cdot \varepsilon_0 = \varepsilon_0$, and the heights $c \cdot (|n| + 1)$ are all below $\varepsilon_0$. So the ω-rule gives the height $\varepsilon_0$, and the sentence has the height $\varepsilon_0 + 2$. On the other side a derivation of the height $\alpha$ gives $|n| < 2^\alpha$ for all $n$. So $\varepsilon_0 \le 2^\alpha$, and this is false for $\alpha < \varepsilon_0$. The heights from $\varepsilon_0 + 2$ on are possible, and those below $\varepsilon_0$ are not.

   One can say more: the smallest height is $\varepsilon_0 + 1$. The sentence is a disjunction, so the last step is one for $\vee$. By inversion its premise gives a derivation of $\neg P, X(n)$ of the same height for each $n$. So the premise has at least the height $\varepsilon_0$. To reach $\varepsilon_0 + 1$, do the step for $\vee$ with the part $\neg P$ in each premise of the ω-rule, and not below it.
:::

::: solution exr:gent-no-free-variable

1. Let $A(x)$ be $x = x$, and take the order of @exr:gent-omega-two and $n = 1$. The sequent contains the true literal $\bar{1} = \bar{1}$, so it is an axiom. But $|1| = \omega$.
2. The relation is well-founded, so $\mathrm{TI}_\sqsubset(A)$ is a true sentence without $X$. By @thm:gent-omega-complete its rank is enough as the height.
3. In the case of the main formula $\neg P$. There $F(s)$ is true, and for $X = M_\gamma$ this says that all predecessors of $s$ have a place below $\gamma$. With $A$ in the place of $X$ it says only that $A$ holds for the predecessors of $s$. This gives no bound for $|s|$. The set of the $n$ with $A(n)$ does not grow with the height, as $M_\gamma$ does.
:::

::: solution exr:gent-pairs
Suppose the premise of the implication, and call it progressive. The outer induction is on $a$ for the formula $G(a) = \forall c < a \, \forall d \; A(c, d)$. $G(0)$ holds. Let $G(a)$ hold. The inner induction is on $b$ for the formula $H(b) = \forall d < b \; A(a, d)$. $H(0)$ holds. If $H(b)$ holds, then $A(c, d)$ holds for all $(c, d) < (a, b)$: for $c < a$ by $G(a)$ and for $c = a$ by $H(b)$. So $A(a, b)$ holds, and this gives $H(b + 1)$. The inner induction gives $\forall b \, H(b)$, so $A(a, d)$ for all $d$, and this is $G(a + 1)$. The outer induction gives $\forall a \, G(a)$, which is the claim.

For lists of $k$ numbers one needs $k$ inductions, one inside the other. This proves transfinite induction up to $\omega^k$ for each $k$. For $\omega^\omega$ the number of inductions would not be fixed.
:::

::: solution exr:gent-jump-quantifiers

1. $A'(\xi)$ is equivalent to $\forall \eta \, \bigl( \exists \zeta \, (\zeta \prec \eta \wedge \neg A(\zeta)) \vee \forall \zeta \, (\zeta \prec \eta + \omega^\xi \rightarrow A(\zeta)) \bigr)$. The first part in the brackets is equivalent to a $\Sigma_n$ formula, and the second to a $\Pi_n$ formula. Both are equivalent to $\Pi_{n + 1}$ formulas, and so is their disjunction. The quantifier $\forall \eta$ in front joins the first block.
2. By part 1 the $k$-th jump $A^{(k)}$ is equivalent to a $\Pi_{k + 1}$ formula. $\mathrm{TI}(\omega, A^{(k)})$ is proved by ordinary induction for "$A^{(k)}$ holds below $n$". @lem:gent-jump uses ordinary induction for "$A^{(j)}$ holds below $\eta + \omega^{\xi'} \cdot i$" with $j < k$, where $i$ is the variable. All these are equivalent to $\Pi_{k + 1}$ formulas. So induction for $\Pi_{k + 1}$ formulas is enough.
:::

::: solution exr:gent-true-pi-one

1. $B$ is true and has no $X$. By @thm:gent-omega-complete it has a derivation without cuts of a finite height. In the proof of @thm:gent-embedding cut $B$ as the axioms of $\mathsf{Q}$. The height is again $\omega + m$.
2. The elimination of cuts does not look at the axioms, so a theorem $A$ of $T$ has a derivation without cuts of a height below $\varepsilon_0$. $B$ is true, so all theorems of $T$ are true in $(\mathbb{N}, M)$ for each $M$. The rest of the proof of @thm:gent-ordinal does not change. So the ordinal is at most $\varepsilon_0$. It is at least $\varepsilon_0$, since $T$ contains $\mathsf{PA}(X)$.
3. No. The order $\prec_{\varepsilon_0}$ has the type $\varepsilon_0$, and part 2 allows only smaller types. But $T$ proves $\mathrm{Con}_{\mathsf{PA}}$, and $\mathsf{PA}$ does not. So two theories with the same ordinal can have different theorems of arithmetic. The ordinal measures which well-orders a theory can prove for arbitrary sets.
:::

::: solution exr:gent-true-any

1. A proof in $T$ uses finitely many true sentences. Each has a derivation of a finite height by @thm:gent-omega-complete. So the solution of @exr:gent-true-pi-one works again.
2. The codes are well-ordered by @thm:onot-order-type, so $\mathrm{TI}(\varepsilon_0, A)$ is true. It has no $X$, so it is an axiom of $T$.
3. In part 2 each formula $A$ has its own axiom, and the axiom speaks about the one set that $A$ defines. $\mathrm{TI}(\varepsilon_0, X)$ speaks about all sets of numbers, and most of them are defined by no formula. By part 1 and @thm:gent-ordinal for $T$, there is no proof of it.
:::

::: solution exr:gent-next-epsilon

1. Let $q$ be the rank of $A$. In the solution of @exr:gent-ti-height put $A$ for $X$. The only change is the axiom $\neg X(n), X(n)$. In its place we have $\neg A(n), A(n)$ with the height $2q$. With $c = r + 2q + 4$ the same count gives $\neg \mathrm{Prog}(A), A(n)$ with the height $c \cdot (|n| + 1) < \varepsilon_0$ for each code $n$. The parts $\operatorname{Code}(x)$ of the formula cost finitely many steps, and a larger number $c$ covers them. The ω-rule gives the height $\varepsilon_0$, and the steps for $\vee$ and for the quantifiers in front add a finite number.
2. By part 1 and the proof of @thm:gent-embedding each theorem of $T$ has a derivation of a height $\varepsilon_0 + m$ and a cut rank $\rho$. The natural sum of any two ordinals is defined by their normal forms with base $\omega$, and its laws hold in general. So @thm:gent-cut-elimination gives a derivation without cuts of the height $2_\rho(\varepsilon_0 + m)$. If $\gamma < \varepsilon_1$, then $2^\gamma \le \omega^\gamma < \varepsilon_1$, since $\varepsilon_1$ is the supremum of a sequence in which each member is $\omega$ to the power of the one before, from the second member on. All axioms of $T$ are true in each $(\mathbb{N}, M)$. So @thm:gent-boundedness gives types below $\varepsilon_1$, as in @thm:gent-ordinal.
3. The codes are $0$, the new sign $e$, and sums of powers $\omega^a$ and signs $e$ that do not go up. The sign $e$ is compared as the power $\omega^e$, and the expression $\omega^e$ itself is not allowed, because $\omega^{\varepsilon_0} = \varepsilon_0$. The codes below $e$ are the old codes. In $T$ let $A$ be progressive. The axiom $\mathrm{TI}(\varepsilon_0, A)$ gives $A(\zeta)$ for all $\zeta \prec e$, and so $A(e)$. This proves $\mathrm{TI}(\varepsilon_0 + 1, A)$ for each $A$. @lem:gent-jump uses only the laws of the codes, so it holds for the new codes. As in @thm:gent-lower we get $\mathrm{TI}(\alpha, A)$ for each $\alpha$ in the sequence that defines $\varepsilon_1$, and then for each $\alpha < \varepsilon_1$. As in @cor:gent-ordinal-of-pa the ordinal is $\varepsilon_1$.
:::

::: solution exr:gent-other-bases

1. Let $C = \forall x \, X(x)$ and $h = \mathsf{K}_C(\mathsf{Id}(C), \mathsf{Id}(C))$. The parts have the ordinal 2, and $o(h) = 3$. The part of $\mathsf{E} h$ is $\mathsf{R}_C(\mathsf{E} \, \mathsf{Id}(C), \mathsf{E} \, \mathsf{Id}(C))$. With powers of 2 it would have the ordinal $2^2 \oplus 2^2 = 8$, and $\mathsf{E} h$ would have $2^3 = 8$. The ordinal would not fall.
2. We have $3^\omega = \sup_n 3^n = \omega$. So $3^{\omega \cdot \beta + n} = (3^\omega)^\beta \cdot 3^n = \omega^\beta \cdot 3^n$ by @prop:oar-exp-laws. Let $\alpha \le \delta < \gamma$ and $\delta = \omega \cdot \beta + n$. Then $3^\alpha \oplus 3^\delta \le 3^\delta \oplus 3^\delta = \omega^\beta \cdot (2 \cdot 3^n)$. This is less than $\omega^\beta \cdot 3^{n + 1} = 3^{\delta + 1} \le 3^\gamma$.
3. The proof of @thm:gent-names uses two facts about the power in $o(\mathsf{E} h)$: it is strictly monotone, and the natural sum of two smaller powers is below the larger power. Part 2 gives both, and $\mathsf{PRA}$ can prove them from the laws of the codes. For the name in @eq:gent-small-name $o(h) = \omega + 1$. So $\mathsf{E} h$ has the ordinal $3^{\omega + 1} = \omega \cdot 3$, and $\mathsf{E}\mathsf{E} h$ has $3^{\omega \cdot 3} = \omega^3$.
:::

::: solution exr:gent-pi-one-by-descent

1. By @thm:gent-consistency $\mathsf{PRA}$ with the principle proves $\mathrm{Con}_{\mathsf{PA}}$. By part 3 of @exr:hilp-pi-one-reflection $\mathsf{PRA} \vdash \mathrm{Con}_{\mathsf{PA}} \rightarrow \theta(x)$, because $\mathsf{PA} \vdash \theta^{\circ}(x)$.
2. If $\mathrm{Con}_{\mathsf{PA}}$ holds, then no $p$ is a proof of $0 = 1$. So $d(p, i) = 0$ for all $p$ and $i$, by the definition of $d$. Then $d(p, 1) \prec d(p, 0)$ is false, and $i = 0$ is a witness for the descent principle.
3. As sentences the two say the same, over $\mathsf{PRA}$. The theorem shows more: a proof of $0 = 1$ would give a falling sequence in one fixed order. The order of the codes was defined without any thought of $\mathsf{PA}$, and we understand it by itself. In @prop:onot-pathological the order was made from the statement of consistency, and nothing about $\mathsf{PA}$ is learned from it. The descent principle for *all* functions, or the schema $\mathrm{TI}(\varepsilon_0, A)$, does not mention proofs at all, and it implies the principle for $d$.
:::

::: solution exr:gent-finite-derivations
Hints. The full proof is in Section 12 of Takeuti's book [@takeuti1987], for sequents with two sides.

1. In the end part there is no step for $\forall$, so no variable is needed as an eigenvariable there, except in the inductions.
2. The premises are $\Gamma, A(0)$ and $\Gamma, \neg A(y), A(S(y))$. Put $0, 1, \dots, n - 1$ for $y$ in copies of the second derivation, where $n$ is the value of $t$. This does not change the ordinals. The step from $A(\bar{n})$ to $A(t)$ is a finite derivation without induction, whose ordinal is a natural number.
3. Let $\alpha$ and $\beta$ be the ordinals of the premises, and let $\omega^\mu$ be the largest term of $\alpha \oplus \beta$. The natural sum of $\alpha$, finitely many copies of $\beta$ and a finite number is below $\omega^{\mu + 1}$. So give the induction the ordinal that a cut would get, with $\omega^{\mu + 1}$ in the place of $\alpha \oplus \beta$.
4. If a formula of a cut in the end part comes only from axioms, remove the cut. To find the right cut, go up from the last line. At each cut take a premise that contains a formula that comes from a logical rule. For the new cut on $C_k$, go down from the old cut to the first line whose level is smaller than the rank of $C$. Put the new cut there, with two copies of the derivation above it.
5. In each copy one logical rule is missing, so the ordinal of the copy is smaller at the line where the two copies meet. There the level goes down, so a new sign $\omega$ stands in front, and $\omega^{\alpha'} \oplus \omega^{\alpha''} < \omega^\alpha$ for $\alpha', \alpha'' < \alpha$. The descent principle for the sequence of the ordinals completes the proof, and $\mathsf{PRA}$ proves the rest.
:::

::: solution exr:gent-twenty

1. The first three names have the ordinals $\omega^{\omega^{\omega + 1}}$, $\omega^{\omega^\omega + \omega}$ and $\omega^{\omega^\omega + 1} + \omega^{\omega^\omega}$, as in @ex:gent-names. Then come $\omega^{\omega^{16}}, \omega^{\omega^{15}}, \dots, \omega^{\omega^1}$ and $\omega^{\omega^0} = \omega$. These are 17 names. The last one is an axiom, so the walk has exactly 20 names.
2. The numbers are $6, 8, 10, \dots, 22$, that is, $2n + 4$. After three repetitions the walk goes through the tooth number $n$, whose heights are $2n, 2n - 1, \dots, 0$. This gives $3 + (2n + 1)$ names.
3. The second premise of a step for $\wedge$ is the axiom $\neg X(i + 1), X(i + 1)$, for the number $i$ of the step for $\exists$ below it. So the walk ends at the next name, and its ordinal is $\omega$.
:::

::: solution exr:gent-lean-induction
The file below was checked with Lean 4 and Mathlib. It has no `sorry` and uses no axiom. In each rule the main formula is an element of the last sequent, and it stays in the premises. The theorem `tooth` is the first claim of @lem:gent-induction. The calculus has no heights.

```lean
import Mathlib.Data.Set.Insert

/-- Closed formulas. A quantifier has all its instances as an argument. -/
inductive Fm
  | pos (n : ℕ) | neg (n : ℕ)
  | and (A B : Fm) | or (A B : Fm)
  | all (A : ℕ → Fm) | ex (A : ℕ → Fm)

namespace Fm

/-- The negation: it exchanges the signs. -/
def not : Fm → Fm
  | pos n => neg n
  | neg n => pos n
  | and A B => or A.not B.not
  | or A B => and A.not B.not
  | all A => ex fun n => (A n).not
  | ex A => all fun n => (A n).not

end Fm

open Fm

/-- The infinite calculus without cuts. The main formula stays in the premises. -/
inductive Der : Set Fm → Prop
  | ax {Γ} (n : ℕ) : pos n ∈ Γ → neg n ∈ Γ → Der Γ
  | and {Γ A B} : Fm.and A B ∈ Γ → Der (insert A Γ) → Der (insert B Γ) → Der Γ
  | orl {Γ A B} : Fm.or A B ∈ Γ → Der (insert A Γ) → Der Γ
  | orr {Γ A B} : Fm.or A B ∈ Γ → Der (insert B Γ) → Der Γ
  | omega {Γ A} : all A ∈ Γ → (∀ n, Der (insert (A n) Γ)) → Der Γ
  | ex {Γ A} (n : ℕ) : ex A ∈ Γ → Der (insert (A n) Γ) → Der Γ

theorem Der.weaken {Γ : Set Fm} (h : Der Γ) : ∀ {Δ}, Γ ⊆ Δ → Der Δ := by
  induction h with
  | ax n hp hn => exact fun s => .ax n (s hp) (s hn)
  | and m _ _ iA iB =>
    exact fun s => .and (s m) (iA (Set.insert_subset_insert s)) (iB (Set.insert_subset_insert s))
  | orl m _ i => exact fun s => .orl (s m) (i (Set.insert_subset_insert s))
  | orr m _ i => exact fun s => .orr (s m) (i (Set.insert_subset_insert s))
  | omega m _ i => exact fun s => .omega (s m) fun n => i n (Set.insert_subset_insert s)
  | ex n m _ i => exact fun s => .ex n (s m) (i (Set.insert_subset_insert s))

/-- A sequent with `A` and its negation is derivable. -/
theorem Der.identity (A : Fm) : ∀ {Γ}, A ∈ Γ → A.not ∈ Γ → Der Γ := by
  induction A with
  | pos n => exact fun h g => .ax n h g
  | neg n => exact fun h g => .ax n g h
  | and A B iA iB =>
    exact fun h g => .and h (.orl (.inr g) (iA (.inr (.inl rfl)) (.inl rfl)))
      (.orr (.inr g) (iB (.inr (.inl rfl)) (.inl rfl)))
  | or A B iA iB =>
    exact fun h g => .and g (.orl (.inr h) (iA (.inl rfl) (.inr (.inl rfl))))
      (.orr (.inr h) (iB (.inl rfl) (.inr (.inl rfl))))
  | all A i => exact fun h g => .omega h fun n => .ex n (.inr g) (i n (.inr (.inl rfl)) (.inl rfl))
  | ex A i => exact fun h g => .omega g fun n => .ex n (.inr h) (i n (.inl rfl) (.inr (.inl rfl)))

/-- There is a step at which `A` gets lost. -/
def lost (A : ℕ → Fm) : Fm := ex fun n => and (A n) (A (n + 1)).not

/-- The tooth number `n` of the comb. -/
theorem tooth (A : ℕ → Fm) (n : ℕ) :
    ∀ {Γ}, (A 0).not ∈ Γ → lost A ∈ Γ → A n ∈ Γ → Der Γ := by
  induction n with
  | zero => exact fun h _ g => .identity _ g h
  | succ n i =>
    exact fun h e g => .ex n e (.and (.inl rfl) (i (.inr (.inr h)) (.inr (.inr e)) (.inl rfl))
      (.identity (A (n + 1)) (.inr (.inr g)) (.inl rfl)))

/-- The axiom of induction. -/
theorem induction_axiom (A : ℕ → Fm) : Der {or (or (A 0).not (lost A)) (all A)} :=
  .orl rfl <| .orl (.inl rfl) <| .orr (.inr (.inl rfl)) <| .orr (.inr (.inr (.inr rfl))) <|
    .omega (.inl rfl) fun n =>
      tooth A n (.inr (.inr (.inr (.inl rfl)))) (.inr (.inr (.inl rfl))) (.inl rfl)
```
:::
