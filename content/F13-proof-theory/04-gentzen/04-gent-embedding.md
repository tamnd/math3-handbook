---
title: The embedding
---

Now we translate proofs in $\mathsf{PA}(X)$ into infinite derivations. There are two parts. The logic stays finite: a derivation in the calculus of Chapter 2 becomes an infinite derivation of the same height. The axioms of induction need the ordinal $\omega$. In the end the height is $\omega$ plus a finite number.

## Two small derivations

::: lemma lem:gent-identity (Each formula or its negation) {lean="none: planned in math3-lean for a calculus as an inductive type"}
For each closed formula $A$ in value form and each sequent $\Gamma$, $\vdash^{2 \operatorname{rk}(A)}_{0} \Gamma, A, \neg A$.
:::

::: proof
By weakening we can take $\Gamma$ empty. For a literal without $X$, one of $A$ and $\neg A$ is true. For $X(n)$ we have the second kind of axiom. Let $A = \forall x \, B(x)$ with $\operatorname{rk}(B) = r$. The hypothesis gives $B(n), \neg B(n)$ with the height $2r$, for each $n$. A step for $\exists$ gives $B(n), \exists x \, \neg B(x)$ with the height $2r + 1$. This holds for all $n$, so the ω-rule gives $A, \neg A$ with the height $2r + 2$. The case $\exists$ is the same with $A$ and $\neg A$ exchanged. For $A = B_0 \wedge B_1$ use a step for $\vee$ and then the step for $\wedge$.
:::

::: lemma lem:gent-induction (The axiom of induction) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $A(x)$ be a formula in value form with no other free variable and with the rank $r$, and let $E = \exists x \, (A(x) \wedge \neg A(S(x)))$. Then for each $n$
$$ \vdash^{2r + 2n}_{0} \neg A(0), \; E, \; A(n) , \qquad \text{and so} \qquad \vdash^{\omega}_{0} \neg A(0), \; E, \; \forall x \, A(x) . $$ {#eq:gent-teeth}
An axiom of induction whose closure has $k$ quantifiers in front has a derivation without cuts of the height $\omega + 4 + k$.
:::

::: proof
The proof of the first claim is an induction on $n$. For $n = 0$ it is @lem:gent-identity. Suppose that we have a derivation of $\neg A(0), E, A(n)$ with the height $2r + 2n$. The lemma gives $\neg A(n + 1), A(n + 1)$ with the height $2r$. A step for $\wedge$ gives
$$ \neg A(0), \; E, \; A(n) \wedge \neg A(n + 1), \; A(n + 1) $$
with the height $2r + 2n + 1$. The new formula is the instance of $E$ for the number $n$. So a step for $\exists$ puts it into $E$, and the height is $2r + 2n + 2$.

All these heights are finite, and the ω-rule gives the second claim. The axiom itself is $J = (\neg A(0) \vee E) \vee \forall x \, A(x)$ by @eq:gent-induction-nnf. Two steps for $\vee$ replace $\neg A(0)$ and $E$ by $\neg A(0) \vee E$. A third step replaces this formula by $J$, and a fourth one replaces $\forall x \, A(x)$ by $J$. This gives $J$ with the height $\omega + 4$.

If $A$ has more free variables $y_1, \dots, y_k$, put numbers in their place. For each choice we have the height $\omega + 4$, since this number does not depend on $A$. Then $k$ steps by the ω-rule give the closure with the height $\omega + 4 + k$.
:::

::: example ex:gent-teeth (The first four heights)
Let $r$ be the rank of $A$. The derivations of $\neg A(0), E, A(n)$ for $n = 0, 1, 2, 3$ have the heights
$$ 2r, \quad 2r + 2, \quad 2r + 4, \quad 2r + 6 . $$
Each derivation contains the one before it. The derivation for $n = 3$ uses $E$ with the numbers 2, 1 and 0, from the bottom to the top. If $A(x)$ is the literal $X(x)$, then $r = 0$ and the heights are $0, 2, 4, 6$. In @fig:gent-induction the derivations hang on the ω-rule like the teeth of a comb, and each tooth is longer than the one before it. For a sentence without $X$ the finite heights of @thm:gent-omega-complete are smaller, but these derivations do not ask if $A$ is true.
:::

::: figure fig:gent-induction {fig=f13-gent-induction width=0.95}
The derivation of the axiom of induction for $X(x)$ as a comb. The tooth number $n$ is a derivation of $\neg X(0), E, X(n)$ of the height $2n$. The ω-rule joins the teeth at the height $\omega$. Two steps lead from one tooth to the next, a step for $\wedge$ and a step for $\exists$.
:::

This lemma says what induction is. For each fixed $n$ it is a finite chain of $n$ steps. The axiom joins the chains of all lengths, and this one step costs the ordinal $\omega$.

## From finite to infinite derivations

::: lemma lem:gent-finite (Finite derivations) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $\vdash^{m}_{\rho} \Gamma$ in the calculus of @def:focl-calculus for the language $\mathcal{L}_A(X)$. Let $\sigma$ put a number in the place of each free variable, and let $\Gamma\sigma$ be the set of the value forms of the closed formulas that arise. Then $\vdash^{m}_{\rho} \Gamma\sigma$ in the infinite calculus.
:::

::: proof
We use induction on $m$.

*Axioms.* Let $\Lambda$ be the set of the literals of $\Gamma$. It is valid. Suppose that $\Gamma\sigma$ is not an axiom of the infinite calculus. Let $M$ be the set of all $n$ for which $\neg X(n)$ is in $\Gamma\sigma$. Look at the structure $(\mathbb{N}, M)$ and give the variables the values of $\sigma$. The literals without $X$ in $\Lambda$ are false. A literal $\neg X(t)$ in $\Lambda$ is false, since the value of $t$ is in $M$. For a literal $X(t)$ in $\Lambda$, where $t$ has the value $n$, the literal $\neg X(n)$ is not in $\Gamma\sigma$. So $n$ is not in $M$, and $X(t)$ is false. All literals of $\Lambda$ are false in one structure, and this contradicts the choice of $\Lambda$.

*The rule for* $\forall$. The premise is $\Gamma, A[y/x]$, and $y$ is not free in the conclusion $\Gamma, \forall x \, A$. Let $\sigma_n$ be $\sigma$ with $n$ for $y$. By the hypothesis for $\sigma_n$ we have $\Gamma\sigma, A(n)$, where $A(n)$ has the numbers of $\sigma$ for the other variables. The heights are at most $m - 1$ for all $n$. The ω-rule gives the claim.

*The rule for* $\exists$. The premise is $\Gamma, A[t/x]$. Let $n$ be the value of $t$ under $\sigma$. The value form of $A[t/x]\sigma$ is $A(n)$, so the hypothesis gives the premise of the rule for $\exists$ with the number $n$.

*The other rules.* They stay the same, and the rank of a cut formula does not change.
:::

@fig:gent-embedding shows the case of the rule for $\forall$. One finite derivation with a free variable $y$ becomes infinitely many derivations of the same form.

::: figure fig:gent-embedding {fig=f13-gent-embedding width=1.0}
A finite derivation and its infinite picture. On the left the variable $y$ stands for any number. On the right there is one copy of the derivation above the last rule for each number $n$. The height is the same on both sides.
:::

::: theorem thm:gent-embedding (Embedding) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $A$ be a sentence with $\mathsf{PA}(X) \vdash A$. Then there are natural numbers $m$ and $\rho$ such that $\vdash^{\omega + m}_{\rho} A$, where $A$ stands for its value form.
:::

::: proof
By @prop:gent-calculus there are axioms $B_1, \dots, B_k$ of $\mathsf{PA}(X)$ and a derivation of $\neg B_1, \dots, \neg B_k, A$ in the calculus of Chapter 2. By @lem:gent-finite we get the same sequent in the infinite calculus, with a finite height. Each $B_i$ has a derivation without cuts too. The axioms of $\mathsf{Q}$ are true sentences without $X$, so their heights are finite by @thm:gent-omega-complete. The axioms of induction have the heights $\omega + 4 + k_i$ by @lem:gent-induction.

Now cut $B_1$, then $B_2$, and so on. Let $c$ be the largest of the numbers $4 + k_i$. All given derivations have a height of at most $\omega + c$. The first cut gives $\neg B_2, \dots, \neg B_k, A$ with the height $\omega + c + 1$, and after $k$ cuts we have $A$ with the height $\omega + c + k$. Let $\rho$ be a number that is larger than the ranks of all $B_i$ and at least the cut rank of the first derivation.
:::

::: example ex:gent-embedding (A small theorem)
The sentence $\forall x \, (0 + x = x)$ has a proof in $\mathsf{PA}$ from three axioms: Q4, Q5 and the axiom of induction $J$ for $0 + x = x$. A derivation of $\neg J, \neg \mathrm{Q4}, \neg \mathrm{Q5}, \forall x \, (0 + x = x)$ in the calculus of Chapter 2 has the height 7 and no cut. There are no other free variables in $J$, so its height is $\omega + 4$. The three cuts give the height $\omega + 7$. The formula $J$ has the rank 4, so the cut rank is 5.

We know a derivation of the height 1 from @ex:gent-left-identity. The embedding does not look for a short derivation. It translates the proof that we have.
:::

The embedding already shows that $\mathsf{PA}(X)$ is consistent, by @prop:gent-omega-sound. In the next section we get a second proof, and it will not use that the lines of the derivation are true.

::: check chk:gent-embedding

1. A proof in $\mathsf{PA}(X)$ uses two axioms of induction, with one and with three quantifiers in front, and no axiom of $\mathsf{Q}$. Give a bound for the height of the infinite derivation.
2. In @lem:gent-induction, why is the height of the ω-rule $\omega$ and not $2r + \omega$ or $\omega \cdot 2$? Compute $2r + \omega$.
3. Where does the proof of @lem:gent-finite use that $y$ is not free in the conclusion?
:::
