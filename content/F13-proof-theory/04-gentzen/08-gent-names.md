---
title: A consistency proof with finite objects
---

The proof in Section 4.5 shows that $\mathsf{PA}$ is consistent, but it speaks about infinite trees. A finitary proof may not do this. Yet all our infinite trees come from finite proofs by a few operations. So we can write down the operations and not the tree. A finite expression says how the tree was made, and from it a machine computes the last rule and the next sequents on demand. This idea is due to G. Mints, and W. Buchholz gave it the form that we use [@mints1978; @buchholz1997].

## One small name

We follow one derivation through this section, the cut of @ex:gent-one-cut. Let $C = \forall x \, X(x)$ and $E = \exists x \, (X(x) \wedge \neg X(S(x)))$. The derivation has a cut on $C$. On the left is the comb with the teeth $\neg X(0), E, X(n)$, and on the right $C$ is used once, for the number 3. We write its *name* as
$$ h \; = \; \mathsf{K}_C \bigl( \mathsf{Comb}(X) , \; \mathsf{Ex}^3 ( \mathsf{Id}(X(3)) ) \bigr) . $$ {#eq:gent-small-name}
$\mathsf{K}_C$ stands for a cut on $C$. The sign $\mathsf{Comb}(X)$ stands for the whole comb, and it is a finite sign for infinitely many teeth. $\mathsf{Id}(X(3))$ is the axiom $X(3), \neg X(3)$, and $\mathsf{Ex}^3$ is a step for $\exists$ with the number 3.

What can we ask about a name? We ask for the last sequent, the last rule, the premise number $n$, and the ordinal. All answers for $h$ can be read off. The sequent is $\neg X(0), E, X(3)$. The rule is a cut, and the two parts are the names in the brackets. The ordinal is $\omega + 1$. If we ask $\mathsf{Comb}(X)$ for its part number 1000, it answers with a name of the tooth of the height 2000.

Now let us eliminate the cut. We put a sign $\mathsf{E}$ in front of $h$, and this is all. The name $\mathsf{E} h$ stands for the derivation after one step of @thm:gent-cut-elimination. But what is its last rule? The proof of the theorem looks at the last rule of $h$, a cut on $C$. It eliminates cuts in both premises and then uses the reduction lemma. So the result has the name $\mathsf{R}_C(\mathsf{E} h_0, \mathsf{E} h_1)$, where $h_0$ and $h_1$ are the parts of $h$ and $\mathsf{R}_C$ is a sign for the lemma. To find the last rule of $\mathsf{E} h$ we would have to look at this new name, which can send us on to another one. The search might be long.

A small trick stops the search. We allow one more rule in the infinite calculus, the *repetition rule*: from $\Gamma$ infer $\Gamma$. The rule changes neither the sequent nor its truth. For a machine it is a way to say "I am still at work, ask my part". The last rule of $\mathsf{E} h$ is now a repetition, and its only part is $\mathsf{R}_C(\mathsf{E} h_0, \mathsf{E} h_1)$. We can give this answer at once. The ordinal must be smaller at the premise of each rule, and we ask this for the repetition too. So a machine cannot be at work for ever. This will be the consistency proof.

## Names and their parts

For a formula $C$ that is a conjunction or begins with $\forall$ let $C_k$ be its part number $k$: if $C = C_0 \wedge C_1$, then $k$ is 0 or 1, and if $C = \forall x \, B(x)$, then $C_k = B(k)$. Then $\neg C$ is a disjunction or a formula with $\exists$, and $\neg C_k$ are its parts.

::: definition def:gent-names (Names) {lean="none: the program in examples/F13/omegaproofs has the names as a Go type, and there is no version in Lean yet"}
A *name* is a finite expression $h$. It has a last sequent $\operatorname{End}(h)$, a code $o(h)$ and a number $c(h)$ that bounds its cut rank. It has a last rule $\operatorname{rule}(h)$ with its main formula or cut formula, and parts $h[n]$ for the premises of this rule. The *basic names* are in this table.

| Name | Last sequent | $o(h)$ | Last rule and parts |
| --- | --- | --- | --- |
| $\mathsf{F}(d, \sigma)$ | the value form $\Gamma\sigma$ | the height of $d$ | those of @lem:gent-finite |
| $\mathsf{T}(A)$ | $A$ | $\operatorname{rk}(A)$ | those of @thm:gent-omega-complete |
| $\mathsf{Id}(A)$ | $A, \neg A$ | $2 \operatorname{rk}(A)$ | those of @lem:gent-identity |
| $\mathsf{Comb}(A)$ | $\neg A(0), E, \forall x \, A(x)$ | $\omega$ | ω-rule, the teeth of @lem:gent-induction |
| $\mathsf{Ind}(B)$ | $B$ | $\omega + 4 + k$ | those of @lem:gent-induction |

Here $d$ is a finite derivation of $\Gamma$ in the calculus of Chapter 2, and $\sigma$ gives numbers to the free variables in it. $A$ in $\mathsf{T}(A)$ is an axiom of $\mathsf{Q}$ or a true formula that one reaches from it by going to parts. $B$ is an axiom of induction with $k$ quantifiers in front. $c(\mathsf{F}(d, \sigma))$ is the cut rank of $d$, and the other basic names have $c(h) = 0$.

If $h_0$ and $h_1$ are names, then there are names $\mathsf{And}(h_0, h_1)$, $\mathsf{Or}^i(h_0)$, $\mathsf{Ex}^n(h_0)$ and $\mathsf{K}_C(h_0, h_1)$ for one more step by a rule. The main formula of the step belongs to the name, and we leave it out when the text shows it. The last sequent of $\mathsf{K}_C(h_0, h_1)$ has the formulas of $\operatorname{End}(h_0)$ except $C$ and those of $\operatorname{End}(h_1)$ except $\neg C$. For the other three, take the formulas of the parts without the minor formulas, and add the main formula. The ordinal is one more than the larger ordinal of the parts, and $c$ is the maximum of the numbers $c$ of the parts. For $\mathsf{K}_C$ it is also at least $\operatorname{rk}(C) + 1$.

There are three *operations* on names.

1. *Inversion* $\mathsf{I}_C^k(h)$, where $C$ is a conjunction or begins with $\forall$. The last sequent has $C_k$ and all formulas of $\operatorname{End}(h)$ except $C$, and $o$ and $c$ are those of $h$. If $\operatorname{rule}(h)$ has the main formula $C$, the last rule is a repetition with the part $\mathsf{I}_C^k(h[k])$. In all other cases it is $\operatorname{rule}(h)$ with the parts $\mathsf{I}_C^k(h[n])$.
2. *Reduction* $\mathsf{R}_C(h_0, h_1)$, where $C$ is a conjunction, a formula with $\forall$, a literal $X(m)$ or a true literal without $X$. Its last sequent has the formulas of $\operatorname{End}(h_0)$ except $C$ and those of $\operatorname{End}(h_1)$ except $\neg C$. We put
$$ o = o(h_0) \oplus o(h_1) , \qquad c = \max \bigl( c(h_0), c(h_1), \operatorname{rk}(C) \bigr) . $$
The last rule comes from the first of these cases that applies.

   (a) If the last sequent is an axiom, the rule is this axiom.

   (b) If $\operatorname{rule}(h_1)$ has the main formula $\neg C$ and the minor formula $\neg C_k$, it is a cut on $C_k$ with the parts $\mathsf{I}_C^k(h_0)$ and $\mathsf{R}_C(h_0, h_1[0])$.

   (c) If $\operatorname{rule}(h_1)$ is an axiom, the rule and the parts are those of $h_0$.

   (d) Otherwise it is $\operatorname{rule}(h_1)$ with the parts $\mathsf{R}_C(h_0, h_1[n])$.
3. *Elimination* $\mathsf{E} h$. The last sequent is $\operatorname{End}(h)$, $o(\mathsf{E} h) = \omega^{o(h)}$, and $c(\mathsf{E} h)$ is $c(h) - 1$, or 0 if $c(h) = 0$. If $\operatorname{rule}(h)$ is a cut on $C$, the last rule is a repetition with the part $\mathsf{R}_C(\mathsf{E} h[0], \mathsf{E} h[1])$. In all other cases it is $\operatorname{rule}(h)$ with the parts $\mathsf{E} h[n]$.

If $C$ has none of the forms in 2, then $\neg C$ has one of them, and $\mathsf{R}_C(h_0, h_1)$ stands for $\mathsf{R}_{\neg C}(h_1, h_0)$.
:::

The three operations are the proofs of @lem:gent-inversion, @lem:gent-reduction and @thm:gent-cut-elimination, read as programs. The cases (a) to (d) are the cases of the reduction lemma. In case (c) the axiom $\operatorname{End}(h_1)$ needs its formula $\neg C$, so $C$ is a literal $X(m)$, and $h_0$ is good enough for the result.

In Section 4.5 one elimination led from $\alpha$ to $2^\alpha$, and here it leads to $\omega^\alpha$. At a cut the parts have ordinals $\gamma < \alpha$, and $2^\gamma \oplus 2^\gamma = 2^{\gamma + 1}$ can be equal to $2^\alpha$. The repetition needs a premise with a smaller ordinal, and $\omega^\gamma \oplus \omega^\gamma$ is always below $\omega^\alpha$. The iterated bounds stay below $\varepsilon_0$ in both cases.

@fig:gent-names shows the first names above $\mathsf{E} h$ for our small $h$.

::: figure fig:gent-names {fig=f13-gent-names width=1.0}
The name $\mathsf{E} h$ of the small example, with its parts from the bottom to the top. Each box has a name, its last rule and its ordinal. The boxes on the way up have smaller ordinals. The box $\mathsf{I}_C^3(\mathsf{E} \, \mathsf{Comb}(X))$ picks the tooth number 3 of the comb.
:::

::: theorem thm:gent-names (The parts of a name) {lean="none: planned in math3-lean for a calculus as an inductive type"}
The functions $\operatorname{End}$, $o$, $c$, $\operatorname{rule}$ and $h, n \mapsto h[n]$ are primitive recursive. $\mathsf{PRA}$ proves for each name $h$:

1. if $\operatorname{rule}(h)$ is an axiom, then $\operatorname{End}(h)$ is an axiom;
2. in all other cases $\operatorname{End}(h)$ contains the main formula, if the rule has one, and the formulas of $\operatorname{End}(h[n])$ are in $\operatorname{End}(h)$, except for the minor formula of the premise number $n$;
3. $o(h[n]) \prec o(h)$ and $c(h[n]) \le c(h)$ for each premise $n$, and a cut formula has a rank less than $c(h)$.
:::

::: proof
*The functions.* $\operatorname{End}$, $o$ and $c$ are given by recursion on the expression $h$, and $\operatorname{rule}(h)$ needs $\operatorname{End}(h)$ and the rules of the parts of the expression. The value of a term with the signs $0, S, +, \cdot$ is primitive recursive in its code. In $\mathsf{T}(A)$ one has to know which part of $A$ is true. The formulas with quantifiers that occur have the forms $\exists y \, (n = S(y))$, $\exists z \, (n + S(z) = m)$ and $\forall z \, (n + S(z) \ne m)$, apart from the quantifiers in front of the axioms. The first is true if $n \ne 0$, the second if $n < m$, the third if $m \le n$, and the only witness is $n - 1$ or $m - n - 1$. For $h[n]$ the recursion needs parts $h'[m]$ of smaller expressions $h'$, where $m$ is $n$, 0, 1 or a number that is written in $h$. So one computes a table of all $h'[m]$ for $h' \le h$ and $m \le \max(n, h, 1)$, and this is a primitive recursion.

*Basic names.* For the last four rows of the table and for the steps by one rule, the claims are the computations in the proofs that the table quotes. They are inductions on numbers and formulas. We check $\mathsf{F}(d, \sigma)$ at an axiom, since the proof of @lem:gent-finite used a structure $(\mathbb{N}, M)$ there. Let $\Lambda$ be the literals of the axiom, and suppose that no value form of a literal in $\Lambda$ is a true literal without $X$. Then $t$ and $u$ have equal values whenever $t \ne u$ is in $\Lambda$. By induction on the steps that build the relation $\sim$ of @lem:focl-axioms, all terms with $t \sim u$ have equal values. The first condition of that lemma is impossible, since $\top$ is true. In the second condition $t = u$ would be a true literal. So there are $P(\vec t\,)$ and $\neg P(\vec u)$ with equal values. If $P$ were the sign $<$, one of them would be true. So $P$ is $X$, and the value form contains $X(n)$ and $\neg X(n)$. For the other rules of $d$ the claims are clear from @lem:gent-finite.

Now we go through the operations. The proof is an induction on the expression $h$, so the claims hold for the names under the first sign. An induction in $\mathsf{PRA}$ allows no unbounded quantifier. So fix a bound $H$ for the expressions and a number $N$, and prove the claims for all $h \le H$ and all $n \le \max(N, H, 1)$. The induction uses only parts with such numbers, as in the table above.

*Inversion.* Let $h' = \mathsf{I}_C^k(h)$. If $\operatorname{rule}(h)$ is an axiom, then $\operatorname{End}(h)$ is an axiom, and it does not need $C$, which is no literal. So $\operatorname{End}(h')$ is an axiom. If the main formula is $C$, then $\operatorname{End}(h[k])$ has only formulas of $\operatorname{End}(h)$ and $C_k$. After the inversion only formulas of $\operatorname{End}(h')$ remain. The ordinal is $o(h[k]) \prec o(h) = o(h')$. In all other cases the main formula is not $C$, so it is in $\operatorname{End}(h')$, and the claims for $h[n]$ and $h$ give those for $h'[n]$ and $h'$.

*Reduction.* Let $h' = \mathsf{R}_C(h_0, h_1)$. Note that $c(h_0)$ and $c(h_1)$ are at most $c(h')$.

(a) There is nothing to show.

(b) $\operatorname{End}(\mathsf{I}_C^k(h_0))$ has formulas of $\operatorname{End}(h')$ and $C_k$. $\operatorname{End}(h_1[0])$ has formulas of $\operatorname{End}(h_1)$ and $\neg C_k$, so the last sequent of $\mathsf{R}_C(h_0, h_1[0])$ has only formulas of $\operatorname{End}(h')$ and $\neg C_k$. This is right for a cut on $C_k$. Since $o(h_1[0]) \prec o(h_1)$, we have $o(h_1) \ne 0$. Therefore
$$ o(h_0) \prec o(h_0) \oplus o(h_1) \qquad \text{and} \qquad o(h_0) \oplus o(h_1[0]) \prec o(h_0) \oplus o(h_1) , $$
by part 2 of @prop:onot-arithmetization. The numbers $c$ do not grow, and $\operatorname{rk}(C_k) < \operatorname{rk}(C) \le c(h')$.

(c) $\operatorname{End}(h_1)$ is an axiom and $\operatorname{End}(h')$ is not. So the axiom needs the formula $\neg C$. If $C$ is a true literal, $\neg C$ is false, and no axiom needs it. Hence $C = X(m)$, and $X(m)$ is in $\operatorname{End}(h_1)$. This formula is not $\neg C$, so it is in $\operatorname{End}(h')$. Thus all formulas of $\operatorname{End}(h_0)$ are in $\operatorname{End}(h')$, also $C$. Then $\operatorname{End}(h_0)$ is no axiom, so $\operatorname{rule}(h_0)$ is not one either. Parts 2 and 3 for $h_0$ give those for $h'$, because $o(h_0) \preceq o(h')$ and $c(h_0) \le c(h')$.

(d) The main formula of $\operatorname{rule}(h_1)$, if there is one, is not $\neg C$. So it is in $\operatorname{End}(h')$. The formulas of $\operatorname{End}(h'[n])$ are in $\operatorname{End}(h')$, except for the minor formula. The ordinal falls because $o(h_1[n]) \prec o(h_1)$. A cut formula of $\operatorname{rule}(h_1)$ has a rank less than $c(h_1) \le c(h')$.

*Elimination.* Let $h' = \mathsf{E} h$. Suppose first that $\operatorname{rule}(h)$ is a cut on $C$. Then $\operatorname{rk}(C) < c(h)$, so $c(h') = c(h) - 1$ and $\operatorname{rk}(C) \le c(h')$. The part is $g = \mathsf{R}_C(\mathsf{E} h[0], \mathsf{E} h[1])$, and
$$ c(g) = \max \bigl( c(\mathsf{E} h[0]), \; c(\mathsf{E} h[1]), \; \operatorname{rk}(C) \bigr) \le c(h') . $$
$\operatorname{End}(h[0])$ has formulas of $\operatorname{End}(h)$ and $C$, and $\operatorname{End}(h[1])$ has formulas of $\operatorname{End}(h)$ and $\neg C$. So $\operatorname{End}(g)$ has only formulas of $\operatorname{End}(h)$. The two ordinals $\omega^{o(h[0])}$ and $\omega^{o(h[1])}$ are below $\omega^{o(h)}$, and so is their natural sum (part 3 of @prop:onot-arithmetization). In all other cases the rule is that of $h$ and no cut. The ordinal falls because $\omega^x$ is strictly monotone.
:::

Elimination acts on every cut, whatever its rank. A cut on a formula of small rank disappears too, and case (b) puts cuts of a rank that is smaller again in its place. A cut on a literal leaves no new cut, since case (b) cannot occur. So the number $c$ falls by one for each sign $\mathsf{E}$, until it is 0. If $c(h) = 0$, no name above $h$ has a cut as its rule.

::: example ex:gent-names (The small name without cuts)
The name $h$ in @eq:gent-small-name has $c(h) = 2$, since $\operatorname{rk}(C) = 1$. So $\mathsf{E}\mathsf{E} h$ has no cuts. We go up from it and take the first premise at each rule. The program of the next section gives this list.

| Step | Last rule | Ordinal |
| --- | --- | --- |
| 0 | repetition | $\omega^{\omega^{\omega + 1}}$ |
| 1 | repetition | $\omega^{\omega^\omega + \omega}$ |
| 2 | repetition | $\omega^{\omega^\omega + 1} + \omega^{\omega^\omega}$ |
| 3 | exists, number 2 | $\omega^{\omega^6}$ |
| 4 | and | $\omega^{\omega^5}$ |
| 5 | exists, number 1 | $\omega^{\omega^4}$ |
| 6 | and | $\omega^{\omega^3}$ |
| 7 | exists, number 0 | $\omega^{\omega^2}$ |
| 8 | and | $\omega^\omega$ |
| 9 | axiom | $\omega$ |

Step 0 has the name $\mathsf{E}\mathsf{E} h$. The last rule of $\mathsf{E} h$ is a repetition, and the outer $\mathsf{E}$ passes it on. So step 1 has the name $\mathsf{E} \, \mathsf{R}_C(\mathsf{E} \, \mathsf{Comb}(X), \mathsf{E} \, \mathsf{Ex}^3(\mathsf{Id}(X(3))))$. Under the outer $\mathsf{E}$ there is a cut on $X(3)$ now, by case (b). The outer $\mathsf{E}$ turns it into one more reduction, and step 2 has the name
$$ \mathsf{R}_{X(3)} \bigl( \mathsf{E} \, \mathsf{I}_C^3 (\mathsf{E} \, \mathsf{Comb}(X)) , \; \mathsf{E} \, \mathsf{R}_C(\mathsf{E} \, \mathsf{Comb}(X), \mathsf{E} \, \mathsf{Id}(X(3))) \bigr) . $$
The right name in the brackets has an axiom as its last sequent, and it needs $\neg X(3)$. This is case (c), and the rule and the parts come from the left name. There the inversion meets the ω-rule and answers with a repetition. Its part belongs to the tooth number 3. The steps 3 to 9 go through this tooth, whose heights were $6, 5, \dots, 0$. The last sequent of step 9 is $X(0), X(3), \neg X(0)$.
:::

The ordinals are far larger than the height of the tree. This does no harm. They only have to fall at each step, and a machine must be able to compute them.

## The consistency of Peano arithmetic

The formula $\mathrm{Prf}_{\mathsf{PA}}(p, \ulcorner A \urcorner)$ says that $p$ is the code of a proof of $A$ in $\mathsf{PA}$ (@eq:hilp-prf). As in Chapter 1 we can use $0 = 1$ in the place of $\bot$ in $\mathrm{Con}_{\mathsf{PA}}$.

::: theorem thm:gent-consistency (Gentzen's theorem) {lean="none: Mathlib has no theory PRA"}
There is a function sign $d$ of $\mathsf{PRA}$ such that
$$ \mathsf{PRA} \vdash \; \mathrm{Prf}_{\mathsf{PA}}(p, \ulcorner 0 = 1 \urcorner) \rightarrow \operatorname{Code}(d(p, i)) \wedge d(p, i + 1) \prec d(p, i) . $$ {#eq:gent-descent}
So $\mathsf{PRA}$ with the descent principle for $d$ (@def:onot-descent) proves $\mathrm{Con}_{\mathsf{PA}}$.
:::

::: proof
Let $p$ be a proof of $0 = 1$ in $\mathsf{PA}$. By the remark after @prop:gent-calculus a primitive recursive function finds axioms $B_1, \dots, B_k$ of $\mathsf{PA}$ and a finite derivation $e$ of $\neg B_1, \dots, \neg B_k, 0 = 1$. Let $\sigma$ put 0 in the place of each free variable that occurs in $e$. As in the proof of @thm:gent-embedding cut the axioms one after another, with the names $\mathsf{T}(B_j)$ and $\mathsf{Ind}(B_j)$. This gives a name $g$ whose last sequent has no other formula than $\bar{0} = \bar{1}$. Now define
$$ h_0 = \mathsf{E} \cdots \mathsf{E} \, g \;\; \text{with } c(g) \text{ signs } \mathsf{E} , \qquad h_{i + 1} = h_i[0] , \qquad d(p, i) = o(h_i) . $$
If $p$ is not a proof of $0 = 1$, let $d(p, i) = 0$. By @thm:gent-names $d$ is primitive recursive.

We show by induction on $i$ that $c(h_i) = 0$ and that $\operatorname{End}(h_i)$ has no other formula than $\bar{0} = \bar{1}$. For $i = 0$ this holds by the choice of $h_0$. Suppose that it holds for $i$, and look at $\operatorname{rule}(h_i)$.

1. It is not an axiom, since $\bar{0} = \bar{1}$ is a false literal without $X$.
2. It is not a rule for $\wedge$, $\vee$, $\forall$ or $\exists$. Its main formula would be in $\operatorname{End}(h_i)$, and there are only literals.
3. It is not a cut. The cut formula would have a rank less than $c(h_i) = 0$.

So it is the repetition rule. By @thm:gent-names the name $h_{i + 1} = h_i[0]$ satisfies the claim again, and $o(h_{i + 1}) \prec o(h_i)$. The claim is primitive recursive in $p$ and $i$, so this is an induction that $\mathsf{PRA}$ allows. This proves @eq:gent-descent.

The descent principle for $d$ says that for each $p$ there is an $i$ where $d(p, i)$ or $d(p, i + 1)$ is no code or $d(p, i + 1) \prec d(p, i)$ is false. So no $p$ is a proof of $0 = 1$.
:::

A proof of $0 = 1$ would give a machine that says "repetition" at each step for ever, while the ordinals fall. The proof uses no infinite object, and it does not use the truth of formulas with many quantifiers. Such formulas are only finite expressions on which a program works. The only thing that goes beyond $\mathsf{PRA}$ is the sentence that this sequence of codes cannot fall for ever. The proof works for $\mathsf{PA}(X)$ in the same way.

::: corollary cor:gent-not-provable (What $\mathsf{PA}$ does not prove) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Suppose that $\mathsf{PA}$ is consistent.

1. $\mathsf{PA}$ does not prove the descent principle for the function $d$ of @thm:gent-consistency. $\mathsf{PRA}$ does not prove it either.
2. There is a formula $D(x)$ of arithmetic, without $X$ but perhaps with a further free variable, such that $\mathsf{PA}$ does not prove $\mathrm{TI}(\varepsilon_0, D)$.
:::

::: proof

1. $\mathsf{PA}$ contains $\mathsf{PRA}$ in the sense of @def:hilp-contains-pra. If $\mathsf{PA}$ proved the translation of the descent principle for $d$, it would prove $\mathrm{Con}_{\mathsf{PA}}^{\circ}$, by @thm:gent-consistency. This contradicts @thm:hilp-second. If $\mathsf{PRA}$ proved the principle, then $\mathsf{PA}$ would prove its translation.
2. Take the formula $D$ of @lem:onot-ti-descent for the function $d$. $\mathsf{PA}$ with the axiom $\mathrm{TI}(\varepsilon_0, D)$ proves the descent principle for $d$. By part 1 this axiom is not a theorem.
:::

Compare this with the other parts of the chapter. @thm:gent-lower says that $\mathsf{PA}$ proves $\mathrm{TI}(\alpha, D)$ for each single $\alpha$ below $\varepsilon_0$. @thm:gent-ordinal says that $\mathsf{PA}(X)$ does not prove $\mathrm{TI}(\varepsilon_0, X)$, and its proof does not use the incompleteness theorem. The corollary is about one formula $D$ of arithmetic, and this is more than the theorem says. @fig:gent-square puts the results together.

::: figure fig:gent-square {fig=f13-gent-square width=1.0}
What $\mathsf{PA}$ proves and what it does not prove. In the upper row it proves each single case, by @thm:gent-lower on the left and by @lem:hilp-computes on the right. In the lower row all cases are put into one sentence, and $\mathsf{PA}$ does not prove it. The reasons are @cor:gent-not-provable and @thm:hilp-second. The arrow is @thm:gent-consistency.
:::

::: pitfall pit:gent-what-is-proved (What has been proved?)
@thm:gent-consistency does not say that $\mathsf{PA}$ is consistent without any assumption. It says that the consistency follows from one principle, and a large part of it is proved in $\mathsf{PRA}$. We proved in @thm:onot-order-type that the codes are well-ordered, but that was a proof in set theory. By the corollary no proof of the principle can be carried out in $\mathsf{PA}$, if $\mathsf{PA}$ is consistent. By @thm:hilp-second each proof that $\mathsf{PA}$ is consistent uses something that $\mathsf{PA}$ does not prove. Gentzen's proof shows exactly what is enough: one sentence about one computable function.
:::

::: check chk:gent-names

1. Give the last rule and the parts of $\mathsf{E}\mathsf{E}\,\mathsf{Id}(\forall x \, X(x))$. Which ordinal does it have?
2. Why is case (b) impossible if $C$ is a literal?
3. In the proof of @thm:gent-consistency, why does $\operatorname{End}(h_0)$ contain no negation of an axiom of $\mathsf{PA}$?
4. Which step of the proof would fail if $o(\mathsf{E} h)$ were $o(h)$?
:::
