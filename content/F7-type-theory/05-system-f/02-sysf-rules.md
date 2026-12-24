---
title: "The rules"
---

System F has two kinds of variables: term variables $x, y, z, \dots$ as before, and type variables $X, Y, Z, \dots$.

## Types and terms

::: definition def:sysf-types (Types of System F)
The types of System F are built by the grammar
$$ A, B ::= X \mid A \to B \mid \forall X.A. $$
In $\forall X.A$ the type variable $X$ is bound, with the scope $A$. The free type variables $\operatorname{FTV}(A)$ are defined as the free variables of a λ-term, and types that differ only in the names of bound variables are identified, as in @def:ulc-alpha. The substitution $A[X := B]$ replaces the free $X$ in $A$ by $B$ and renames bound variables of $A$ so that no free variable of $B$ is captured, as in @def:ulc-substitution. A type with a $\forall$ is a **polymorphic type**.
:::

::: lean def:sysf-types
:::

So $\forall X.X \to X$ and $\forall Y.Y \to Y$ are the same type, and $(\forall Y.X \to Y)[X := Y] = \forall Z.Y \to Z$. The arrow groups to the right, and $\forall X$ reaches as far right as it can: $\forall X.X \to X$ is $\forall X.(X \to X)$.

::: definition def:sysf-typing (System F)
The terms of System F in the style of Church are
$$ M, N ::= x \mid \lambda x{:}A.M \mid M N \mid \Lambda X.M \mid M\,[A]. $$
The term $\Lambda X.M$ binds $X$ in $M$, and $M\,[A]$ applies $M$ to the type $A$. A context $\Gamma$ is a list of distinct term variables with types, and $\operatorname{FTV}(\Gamma)$ is the set of the type variables free in its types. **System F** derives the judgements $\Gamma \vdash M : A$ with the rules var, ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ of @def:stlc-typing and two more:
$$ \dfrac{\Gamma \vdash M : A}{\Gamma \vdash \Lambda X.M : \forall X.A}\ {\forall}\mathrm{I}\ (X \notin \operatorname{FTV}(\Gamma)) \qquad \dfrac{\Gamma \vdash M : \forall X.A}{\Gamma \vdash M\,[B] : A[X := B]}\ {\forall}\mathrm{E} $$
The reduction $\to_\beta$ is the least relation closed under the term formers that contains the two rules
$$ (\lambda x{:}A.M)\,N \to_\beta M[x := N], \qquad (\Lambda X.M)\,[B] \to_\beta M[X := B], $$
where $M[X := B]$ substitutes $B$ for $X$ in the types inside $M$. When the two need to be told apart, the second is a $\beta\forall$-step. We write $\twoheadrightarrow_\beta$ for zero or more steps and $=_\beta$ for the equivalence they generate, as in Chapter 1.
:::

::: lean def:sysf-typing
:::

Each form of term has one rule, so the term fixes the last rule of a derivation. By induction on $M$, a term has at most one type in a context, up to the names of bound type variables, as in @prop:stlc-unique-type. The side condition of ${\forall}\mathrm{I}$ says that the type $X$ is arbitrary: no assumption of $\Gamma$ says anything about it. Without it, $x : X \vdash x : X$ would give $x : X \vdash \Lambda X.x : \forall X.X$, then $x : X \vdash (\Lambda X.x)\,[\mathrm{Bool}] : \mathrm{Bool}$ for the type $\mathrm{Bool}$ of @sec:sysf-encodings, and the term $\Lambda X.\lambda x{:}X.(\Lambda X.x)\,[\mathrm{Bool}]$ would have the type $\forall X.X \to \mathrm{Bool}$, though it returns its argument. The rule does apply to $\Lambda X.x$ in the context $x : X$ after a renaming to $\Lambda X_1.x$, and it gives the harmless type $\forall X_1.X$.

## A checker

The checker of `examples/F7/sysf` is the checker of Chapter 2 with two more cases. A term of the library, such as `id` or a numeral, is a leaf `def` with the type of its definition. Here are the new cases:

```go file=examples/F7/sysf/check.go region=sysf-check
case TLam:
    if g.freeIn(m.Name) { // rename the bound variable, so that it is not free in g
        y := fresh(m.Name, func(z string) bool { return g.freeIn(z) || ftv(z, m.M) })
        m = TL(y, SubstT(m.M, m.Name, TV(y)))
        d.Term = m
    }
    p, err := Check(g, m.M)
    if err != nil {
        return nil, err
    }
    d.Rule, d.Type, d.Premises = "∀I", All(m.Name, p.Type), []*Deriv{p}
case TApp:
    p, err := Check(g, m.M)
    if err != nil {
        return nil, err
    }
    if p.Type.Kind != Forall {
        return nil, fmt.Errorf("(∀E) %s has type %s, not a type ∀X.A", m.M, p.Type)
    }
    d.Rule, d.Type, d.Premises = "∀E", TSubst(p.Type.R, p.Type.Name, m.Ann), []*Deriv{p}
```

::: algorithm alg:sysf-check (Type checking in System F)
`Check(g, m)` follows the one rule for the form of `m`, checks the premises first, and returns the derivation or the rule that fails. At $\Lambda X.M$ it renames $X$ when $X$ is free in $\Gamma$; at $M\,[B]$ it requires a type $\forall X.A$ for $M$ and substitutes $B$ for $X$ with the capture-avoiding `TSubst`. It visits each subterm once, and at each subterm it compares or substitutes types.
:::

::: lean alg:sysf-check
:::

The command `sysf -check "id [Nat] 2"` prints the derivation, with the premises indented below their conclusion:

```text
(→E) ⊢ id [Nat] 2 : Nat
  (∀E) ⊢ id [Nat] : Nat → Nat
    (def) ⊢ id : ∀X.X → X
  (def) ⊢ 2 : Nat
```

The type $\mathrm{Nat}$ is defined in @sec:sysf-encodings. The term $\lambda x{:}\forall X.X \to X.x\,[\forall X.X \to X]\,x$ has the type $(\forall X.X \to X) \to \forall X.X \to X$: it applies its argument to itself, after an instance at the type of the argument. Its erasure $\lambda x.x x$ has no simple type.

## Substitution and subject reduction

::: proposition prop:sysf-substitution (Substitution)
1. If $\Gamma, x : A \vdash M : B$ and $\Gamma \vdash N : A$, then $\Gamma \vdash M[x := N] : B$.
2. If $\Gamma \vdash M : A$, then $\Gamma[X := B] \vdash M[X := B] : A[X := B]$, where $\Gamma[X := B]$ substitutes in each type of $\Gamma$.
:::

::: proof
1. By induction on $M$, as in @prop:stlc-substitution, with two more cases. If $M = \Lambda Y.P$, rename $Y$ so that it is not free in $\Gamma$, $A$ or $N$. Then $B = \forall Y.C$ with $\Gamma, x : A \vdash P : C$; the induction hypothesis gives $\Gamma \vdash P[x := N] : C$, and ${\forall}\mathrm{I}$ applies, since $Y \notin \operatorname{FTV}(\Gamma)$. If $M = P\,[C]$, apply the induction hypothesis to $P$ and then ${\forall}\mathrm{E}$.
2. By induction on the derivation. For var, $x : A$ in $\Gamma$ gives $x : A[X := B]$ in $\Gamma[X := B]$. The rules for $\to$ commute with the substitution. For ${\forall}\mathrm{I}$, let $M = \Lambda Y.P$ and $A = \forall Y.C$ with $\Gamma \vdash P : C$ and $Y \notin \operatorname{FTV}(\Gamma)$; rename $Y$ so that also $Y \ne X$ and $Y \notin \operatorname{FTV}(B)$. The induction hypothesis gives $\Gamma[X := B] \vdash P[X := B] : C[X := B]$, and $Y$ is not free in $\Gamma[X := B]$, so ${\forall}\mathrm{I}$ gives the type $\forall Y.C[X := B] = A[X := B]$. For ${\forall}\mathrm{E}$, let $M = P\,[D]$ and $A = C[Y := D]$ with $\Gamma \vdash P : \forall Y.C$, with $Y$ renamed as before. The induction hypothesis and ${\forall}\mathrm{E}$ give the type $C[X := B][Y := D[X := B]]$, which is $C[Y := D][X := B]$ by the substitution lemma for types, proved by induction on $C$ as @thm:ulc-substitution-lemma.
:::

::: lean prop:sysf-substitution
:::

::: theorem thm:sysf-subject-reduction (Subject reduction)
If $\Gamma \vdash M : A$ and $M \to_\beta N$, then $\Gamma \vdash N : A$.
:::

::: proof
By induction on the step, for all $\Gamma$ and $A$ at once. A $\beta$-step at the root is the case of @thm:stlc-subject-reduction, with part 1 of @prop:sysf-substitution. For a $\beta\forall$-step at the root, $M = (\Lambda X.P)\,[B]$ and $N = P[X := B]$. The last rule of the derivation is ${\forall}\mathrm{E}$, so $A = C[X := B]$ with $\Gamma \vdash \Lambda X.P : \forall X.C$, and the rule above it is ${\forall}\mathrm{I}$, so $\Gamma \vdash P : C$ with $X \notin \operatorname{FTV}(\Gamma)$, after a renaming of $X$ in $P$ and $C$ together. Part 2 gives $\Gamma[X := B] \vdash P[X := B] : C[X := B]$, and $\Gamma[X := B] = \Gamma$ since $X$ is not free in $\Gamma$. A step inside a term follows from the induction hypothesis and the rule for the form of the term, as in @thm:stlc-subject-reduction. For $\Lambda X.P$ and $P\,[B]$ the rules are ${\forall}\mathrm{I}$ and ${\forall}\mathrm{E}$, and the side condition of ${\forall}\mathrm{I}$ stays true, since $\Gamma$ does not change.
:::

::: lean thm:sysf-subject-reduction
:::

The test `TestArithmetic` of the package checks the theorem along each reduction it makes: every term of the reduction gets the type of the first one.

::: theorem thm:sysf-church-rosser (Church and Rosser for System F) {lean="none: the proof needs parallel reduction for the terms and types of System F with the lemmas on two kinds of substitution, which is long"}
If $M \twoheadrightarrow_\beta N_1$ and $M \twoheadrightarrow_\beta N_2$, then $N_1 \twoheadrightarrow_\beta P$ and $N_2 \twoheadrightarrow_\beta P$ for some $P$.
:::

::: proof
The proof of @thm:ulc-church-rosser goes through. Add to the parallel reduction of @def:ulc-parallel the rules: $\Lambda X.M \Rightarrow \Lambda X.M'$ and $M\,[B] \Rightarrow M'\,[B]$ if $M \Rightarrow M'$, and $(\Lambda X.M)\,[B] \Rightarrow M'[X := B]$ if $M \Rightarrow M'$. Add to the complete development the clauses $(\Lambda X.M)^* = \Lambda X.M^*$, $((\Lambda X.M)\,[B])^* = M^*[X := B]$, and $(M\,[B])^* = M^*\,[B]$ when $M$ is not a $\Lambda$. @lem:ulc-parallel holds with one more part, that $M \Rightarrow M'$ gives $M[X := B] \Rightarrow M'[X := B]$, proved by induction on the rules of $\Rightarrow$; types are not reduced, so a substitution in the types does not change the redexes. In the proof of @thm:ulc-triangle, the new case $M = (\Lambda X.P)\,[B]$ is case 4 with this part in place of part 3 of @lem:ulc-parallel. The rest of the proof is the same.
:::

## Church style and Curry style

The erasure $|M|$ of a term removes its types: $|x| = x$, $|\lambda x{:}A.M| = \lambda x.|M|$, $|M N| = |M|\,|N|$, $|\Lambda X.M| = |M|$ and $|M\,[A]| = |M|$. A $\beta$-step of $M$ gives a $\beta$-step of $|M|$, and a $\beta\forall$-step does not change $|M|$. So a reduction of $M$ and the reduction of $|M|$ that it gives have the same number of $\beta$-steps, and the typed reduction has the $\beta\forall$-steps in addition. For $\mathrm{add}\,\overline{2}\,\overline{3}$ and $\mathrm{mul}\,\overline{2}\,\overline{3}$, `sysf -norm` counts $10$ and $30$ $\beta$-steps, with $3$ and $9$ $\beta\forall$-steps, and $10$ and $30$ erased steps.

In the style of Curry the terms are pure λ-terms, and the rules for $\forall$ do not change the term:
$$ \dfrac{\Gamma \vdash M : A}{\Gamma \vdash M : \forall X.A}\ (X \notin \operatorname{FTV}(\Gamma)) \qquad \dfrac{\Gamma \vdash M : \forall X.A}{\Gamma \vdash M : A[X := B]} $$
By induction on derivations, $\Gamma \vdash M : A$ holds in the style of Curry exactly when $M = |M'|$ for a Church-style term $M'$ with $\Gamma \vdash M' : A$, where in $\Gamma$ the term variables carry the same types. The rules of Curry style are not directed by the syntax: nothing in $M$ shows where the two new rules were used, or with which $B$. For simple types, Chapter 2 found principal types by unification. For System F no such algorithm exists.

::: theorem thm:sysf-wells (Wells) {lean="none: the proof needs a reduction from the semi-unification problem, which is long"}
For pure λ-terms $M$, it is undecidable whether there are $\Gamma$ and $A$ with $\Gamma \vdash M : A$ in Curry-style System F. It is also undecidable, for given $\Gamma$, $M$ and $A$, whether $\Gamma \vdash M : A$.
:::

We state the theorem without proof [@wells1999]. The proof reduces semi-unification, an undecidable problem about equations between terms, to type checking. In the style of Church, @alg:sysf-check decides both questions, since the term carries the instances. This is why Lean asks for type arguments, or finds them from the other arguments.

::: check chk:sysf-rules
1. Give the derivation of $\vdash \mathrm{id}\,[\forall X.X \to X]\,\mathrm{id} : \forall X.X \to X$.
2. What is $(\forall Y.X \to Y \to Z)[Z := Y]$?
3. Which $\beta$- and $\beta\forall$-steps does $(\Lambda X.\lambda x{:}X.x)\,[A]\,N$ take, and what are the erasures of the terms?
:::
