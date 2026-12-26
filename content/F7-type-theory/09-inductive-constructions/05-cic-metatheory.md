---
title: "Metatheory"
---

The metatheory of Chapter 7 carries over to the calculus, with two cases to add for constants and recursors, and one hard theorem, normalization, which is stated here.

::: theorem thm:cic-confluence (Confluence) {lean="none: the proof of confluence for beta, delta and iota with eta on typed terms is long"}
1. The relation $\to$ of β-steps, δ-steps and ι-steps is confluent on all terms. So $A \equiv B$ holds, in the conversion without η, exactly when $A$ and $B$ reduce to a common term.
2. With the η-equation, confluence holds on the typed terms of the system of @thm:cic-sn, and fails on untyped terms [@werner1994].
:::

The idea of part 1 is the parallel reduction of the proof of Church and Rosser in Chapter 1. The steps never overlap: a β-redex has a λ at the head, a δ-redex a definition, and an ι-redex a recursor with a constructor as its major premise. Each left side has each variable once. Such a system is confluent, by the same method. The η-equation breaks this on untyped terms. The term $\lambda x{:}A.\,(\lambda y{:}B.\,y)\,x$ is $\lambda x{:}A.\,x$ by a β-step under the λ, and $\lambda y{:}B.\,y$ by η. If $A$ and $B$ are distinct normal types, the two results have no common reduct. In a typed term $A \equiv B$, and Werner proves confluence for typed terms after normalization.

Part 1 gives Π-injectivity: if $\Pi x{:}A.B \equiv \Pi x{:}A'.B'$ in the conversion without η, then both reduce to one Π-type, so $A \equiv A'$ and $B \equiv B'$. It also shows that $\mathrm{Sort}\,u \equiv \mathrm{Sort}\,v$ only for $u = v$. The substitution lemma, generation and the typing of types of @lem:dept-pts-basic hold for the calculus with the same proofs, with $\equiv$ for β-equality and a case for the rule of constants.

::: theorem thm:cic-subject-reduction (Subject reduction) {lean="none: this library has only the case of a fragment with simple types and Nat, not the full calculus"}
If $\mathcal{E}; \Gamma \vdash t : C$ and $t \to t'$, then $\mathcal{E}; \Gamma \vdash t' : C$.
:::

::: proof
We prove it for the conversion without η, where Π-injectivity comes from part 1 of @thm:cic-confluence. With η, it needs Π-injectivity, which part 2 gives only for the system of @thm:cic-sn. By induction on the derivation, the cases where the step is inside a part of $t$ go as in @thm:dept-subject-reduction. The induction hypothesis types the part again, and the rule applies with the same type, or with a type convertible with it. Three cases remain, with the step at the root.

A β-step $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$ goes as in @thm:dept-subject-reduction. Generation gives $\Gamma, x : A' \vdash b : B'$ with $\Pi x{:}A'.B' \equiv \Pi x{:}A.B$, and $\Gamma \vdash a : A$ with $C \equiv B[x := a]$. Π-injectivity gives $A \equiv A'$ and $B \equiv B'$, and the substitution lemma gives $b[x := a] : B'[x := a]$, which converts to $C$.

A δ-step $c \to_\delta d$ for a definition $c : A := d$ of $\mathcal{E}$. Generation gives $C \equiv A$. The environment is well formed, so $d : A$ in the part of $\mathcal{E}$ before $c$, hence in $\mathcal{E}$ and in $\Gamma$ by weakening, and conversion gives $d : C$.

An ι-step $T.\mathrm{rec}\,\vec{p}\,M\,\vec{f}\,\vec{\imath}\,(c_j\,\vec{q}\,\vec{a}) \to_\iota f_j\,\vec{a}\,\vec{h}$. Generation on the applications gives the types of the parts and $C \equiv M\,\vec{\imath}\,(c_j\,\vec{q}\,\vec{a})$. This is the case of @thm:indt-recursor-type, which shows that the right side has the type $M\,\vec{e}\,(c_j\,\vec{p}\,\vec{a})$, with $\vec{e}$ the indices that $c_j$ gives. The type of the major premise gives $T\,\vec{q}\,\vec{e} \equiv T\,\vec{p}\,\vec{\imath}$, and by part 1 of @thm:cic-confluence the arguments are convertible, so $\vec{q} \equiv \vec{p}$ and $\vec{e} \equiv \vec{\imath}$, and the two types are convertible.
:::

::: proposition prop:cic-unique-type (Uniqueness of types) {lean="none: uniqueness is proved in Lean only for a fragment with simple types, where conversion is equality, and the calculus with sorts and Π-types is not in Lean yet"}
If $\mathcal{E}; \Gamma \vdash t : A$ and $\mathcal{E}; \Gamma \vdash t : B$, then $A \equiv B$.
:::

::: proof
By induction on $t$, with generation. A sort $\mathrm{Sort}\,u$ has types convertible with $\mathrm{Sort}\,(u+1)$, a variable with its type in $\Gamma$, and a constant with its type in $\mathcal{E}$. For $\Pi x{:}A_0.B_0$, both types are convertible with sorts $\mathrm{Sort}\,(\mathrm{imax}(u, v))$, where $u$ and $v$ are levels of the sorts of $A_0$ and $B_0$. By the induction hypothesis these sorts are convertible, so their levels are equal by part 1 of @thm:cic-confluence. For $\lambda x{:}A_0.b$, both types are convertible with $\Pi x{:}A_0.B$ for types $B$ of $b$, and these are convertible by the induction hypothesis. For $f\,a$, both types of $f$ are convertible with Π-types, which are convertible with each other by the induction hypothesis. Π-injectivity gives convertible codomains $B$ and $B'$, and then $B[x := a] \equiv B'[x := a]$.
:::

The next theorem is the hard one. Strong normalization of the calculus of constructions (@thm:dept-coc-sn) uses candidates of reducibility, as in Chapter 6. Recursors into $\square$ define types by recursion, so the candidates must be defined by recursion as well. Werner did this in his thesis, for the following system.

::: theorem thm:cic-sn (Strong normalization, after Werner) {lean="none: the proof of strong normalization for the calculus with inductive types is long"}
Take the calculus of constructions of @def:dept-coc, with inductive types in $*$ that satisfy @def:cic-inductive and their recursors into $*$. Add recursors into $\square$ for each inductive type whose constructors take no argument of a type in $\square$. With conversion by β, ι and η, every term that has a type is strongly normalizing for $\to$ [@werner1994].
:::

The recursors into $\square$ are the strong elimination. The theorem does not cover the hierarchy $\mathrm{Sort}\,u$ of this chapter, the theory of Coq, or the theory of Lean. For Lean it fails, by @prop:cic-abel-coquand. Definitions add nothing: replace each constant by its value, from the last declaration back to the first. Each δ-step then disappears, each other step becomes at least one step, and there are finitely many δ-steps in a row, since each definition uses only the constants before it.

::: theorem thm:cic-decidable (Decidable type checking) {lean="none: decidability is proved in Lean only for a fragment with simple types, which needs no normalization, and the case of the calculus, from strong normalization and confluence, is not in Lean yet"}
Let $\mathcal{E}$ be a well-formed environment of a system in which every typed term is strongly normalizing and the typed terms are confluent, as in @thm:cic-sn and @thm:cic-confluence. Then, for a context $\Gamma$ and terms $t$ and $A$, it is decidable whether $\mathcal{E}; \Gamma \vdash t : A$, and it is decidable whether a declaration is admissible in $\mathcal{E}$.
:::

::: proof
The proof of part 3 of @thm:dept-decidable carries over. Infer a type of $t$ by the rules read from the bottom up. A sort, a variable or a constant has its type. For Π, infer the sorts of the two parts and take $\mathrm{imax}$. For λ, infer the type of the body. For $f\,a$, reduce the type of $f$ to a Π-type $\Pi x{:}A'.B$, infer the type of $a$, test that it is convertible with $A'$, and return $B[x := a]$. Each step is a case of generation, so the type found exists when $t$ has a type, and by @prop:cic-unique-type it is the only one up to conversion. The algorithm reduces only types of typed terms, which are typed, so each reduction ends. The conversion test on two typed terms reduces both to normal forms and compares them up to η and the names of bound variables; by confluence this decides $\equiv$. Then $\mathcal{E}; \Gamma \vdash t : A$ holds exactly when $A$ has a sort and the type found is convertible with $A$.

For a declaration, conditions 1, 2 and 5 of @def:cic-inductive are type checks and comparisons of levels. Conditions 3 and 4 are tests on the syntax of the constructors, which the program of Chapter 8 runs.
:::

The kernel of the next section does not reduce to full normal forms. It uses weak head normal forms and compares the parts, which is faster and gives the same answers on typed terms. Its hierarchy of sorts is outside @thm:cic-sn, so as in @rem:dept-sn-hypothesis its termination rests on a hypothesis of strong normalization.
