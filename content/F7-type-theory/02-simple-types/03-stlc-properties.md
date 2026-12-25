---
title: Basic properties
---

This section proves the facts about typing that every later proof uses. A context can grow, a typing can be taken apart rule by rule, a typed term can be put for a variable of its type, and a β-step keeps the type. The last of these is **subject reduction**. Its converse fails, and the section ends with a term that shows it.

The statements are given in the style of Curry, for pure λ-terms. The proofs work in the style of Church with no change, since the rules have the same shapes in both styles (@sec:stlc-rules), and each proof goes through the rules one at a time. Where the two styles differ, the statement says so.

## Weakening and generation

Write $\Gamma \subseteq \Delta$ when every entry $x : A$ of $\Gamma$ is an entry of $\Delta$. Then $\Delta$ may have more entries than $\Gamma$, and in another order.

::: proposition prop:stlc-weakening (Free variables and weakening)
Let $\Gamma \vdash M : A$.

1. Every free variable of $M$ is in $\operatorname{dom}(\Gamma)$.
2. If $\Gamma \subseteq \Delta$, then $\Delta \vdash M : A$.
3. If $\Gamma'$ is the part of $\Gamma$ with the variables in $\operatorname{FV}(M)$, then $\Gamma' \vdash M : A$.
:::

::: proof
Parts 1 and 2 are proved by induction on the height of the derivation of $\Gamma \vdash M : A$, for all $\Delta$ at once. If the last rule is var, then $M = x$ with $x : A$ in $\Gamma$, so $x \in \operatorname{dom}(\Gamma)$, and $x : A$ is in $\Delta$, so var gives $\Delta \vdash x : A$. If the last rule is ${\to}\mathrm{E}$, both parts follow from the induction hypothesis for the two premises, since $\operatorname{FV}(P Q) = \operatorname{FV}(P) \cup \operatorname{FV}(Q)$.

If the last rule is ${\to}\mathrm{I}$, then $M = \lambda x.P$, $A = B \to C$ and $\Gamma, x : B \vdash P : C$. For part 1, the induction hypothesis gives $\operatorname{FV}(P) \subseteq \operatorname{dom}(\Gamma) \cup \{ x \}$, and $\operatorname{FV}(\lambda x.P) = \operatorname{FV}(P) \setminus \{ x \}$. For part 2, the variable $x$ may be in $\operatorname{dom}(\Delta)$. Rename it first: choose $x'$ that does not occur in $\Delta$ or anywhere in the derivation. Replacing $x$ by $x'$ everywhere in the derivation of $\Gamma, x : B \vdash P : C$ gives a derivation of $\Gamma, x' : B \vdash P[x := x'] : C$ of the same height, since each rule stays a rule. The induction is on the height, so the hypothesis applies to this derivation, with $\Gamma, x' : B \subseteq \Delta, x' : B$, and gives $\Delta, x' : B \vdash P[x := x'] : C$. Then ${\to}\mathrm{I}$ gives $\Delta \vdash \lambda x'.P[x := x'] : B \to C$, and $\lambda x'.P[x := x'] =_\alpha \lambda x.P$. Part 3 is @exr:stlc-strengthening.
:::

::: lean prop:stlc-weakening
:::

Part 2 with $\Delta$ a reordering of $\Gamma$ shows that the order of a context does not matter. Part 3 shows that a closed typable term has a type in the empty context.

::: proposition prop:stlc-generation (Generation lemma)
1. If $\Gamma \vdash x : A$, then $x : A$ is in $\Gamma$.
2. If $\Gamma \vdash M N : B$, then there is a type $A$ with $\Gamma \vdash M : A \to B$ and $\Gamma \vdash N : A$.
3. If $\Gamma \vdash \lambda x.M : C$ and $x \notin \operatorname{dom}(\Gamma)$, then $C = A \to B$ for some $A$ and $B$ with $\Gamma, x : A \vdash M : B$. In the style of Church, with the term $\lambda x{:}A.M$, the type $A$ is the type written on the $\lambda$.
4. Every subterm of a typable term is typable.
:::

::: proof
Each form of term is the conclusion of one rule only. So the last rule of a derivation of $\Gamma \vdash M : A$ is var if $M$ is a variable, ${\to}\mathrm{E}$ if $M$ is an application and ${\to}\mathrm{I}$ if $M$ is an abstraction. Parts 1 and 2 are the premises of var and ${\to}\mathrm{E}$. For part 3 the last rule is ${\to}\mathrm{I}$, with the premise $\Gamma, x' : A \vdash M' : B$ for some $\lambda x'.M' =_\alpha \lambda x.M$; renaming $x'$ to $x$ in this derivation, as in the proof of @prop:stlc-weakening, gives $\Gamma, x : A \vdash M : B$. Part 4 follows from parts 2 and 3 by induction on the term: the parts of an application have types in $\Gamma$, and the body of an abstraction has a type in $\Gamma, x : A$.
:::

::: lean prop:stlc-generation
:::

The generation lemma is used in each proof below, to go from a judgement about a term to judgements about its parts. It is the reason that every proof by induction on derivations can also be read as a proof by induction on terms.

::: proposition prop:stlc-unique-type (Uniqueness of types)
In the style of Church, if $\Gamma \vdash M : A$ and $\Gamma \vdash M : A'$, then $A = A'$.
:::

::: proof
By induction on $M$. If $M = x$, then $x : A$ and $x : A'$ are both in $\Gamma$ by part 1 of @prop:stlc-generation, and $\Gamma$ has one entry for $x$, so $A = A'$. If $M = \lambda x{:}B.P$, then $A = B \to C$ and $A' = B \to C'$ with $\Gamma, x : B \vdash P : C$ and $\Gamma, x : B \vdash P : C'$, by part 3; the induction hypothesis gives $C = C'$. If $M = P Q$, part 2 gives $\Gamma \vdash P : B \to A$ and $\Gamma \vdash P : B' \to A'$, and the induction hypothesis for $P$ gives $B \to A = B' \to A'$, so $A = A'$.
:::

::: lean prop:stlc-unique-type
:::

In the style of Curry the proposition fails: $\vdash \lambda x.x : o \to o$ and $\vdash \lambda x.x : (o \to o) \to o \to o$. The case of the abstraction is where the proof needs the type on the $\lambda$. Lean is in the style of Church, and its `#check` prints the one type of a term:

```lean
#check fun (x : Nat) => x
#check fun (f : Nat → Nat) (x : Nat) => f (f x)
```

Lean prints `fun x => x : Nat → Nat` and `fun f x => f (f x) : (Nat → Nat) → Nat → Nat`.

::: proposition prop:stlc-no-omega (Self-application has no type)
No typable term has a subterm of the form $x x$, for a variable $x$. So the terms $\lambda x.x x$, $\Omega = (\lambda x.x x)(\lambda x.x x)$ and $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$ have no type, in any context.
:::

::: proof
By part 4 of @prop:stlc-generation, it is enough to show that $x x$ has no type. If $\Gamma \vdash x x : B$, then part 2 gives a type $A$ with $\Gamma \vdash x : A \to B$ and $\Gamma \vdash x : A$, and part 1 gives $x : A \to B$ and $x : A$ in $\Gamma$. Since $\Gamma$ has one entry for $x$, $A = A \to B$. But the type $A \to B$, as a tree, has more nodes than its part $A$, so the two types are not equal.
:::

::: lean prop:stlc-no-omega
:::

## Substitution and subject reduction

::: proposition prop:stlc-substitution (Substitution lemma for typing)
If $\Gamma, x : A \vdash M : B$ and $\Gamma \vdash N : A$, then $\Gamma \vdash M[x := N] : B$.
:::

::: proof
By induction on $M$, for all $\Gamma$ and $B$ at once. Let $\Gamma, x : A \vdash M : B$ and $\Gamma \vdash N : A$.

If $M = x$, then $B = A$ by part 1 of @prop:stlc-generation, and $M[x := N] = N$ has the type $A$. If $M = y$ with $y \ne x$, then $y : B$ is in $\Gamma$, and $M[x := N] = y$ has the type $B$ in $\Gamma$ by var. If $M = P Q$, then part 2 gives $\Gamma, x : A \vdash P : C \to B$ and $\Gamma, x : A \vdash Q : C$ for some $C$, the induction hypothesis gives $\Gamma \vdash P[x := N] : C \to B$ and $\Gamma \vdash Q[x := N] : C$, and ${\to}\mathrm{E}$ gives $\Gamma \vdash (P Q)[x := N] : B$.

If $M = \lambda y.P$, rename $y$ so that $y \ne x$, $y \notin \operatorname{dom}(\Gamma)$ and $y \notin \operatorname{FV}(N)$. Then $M[x := N] = \lambda y.P[x := N]$ by @def:ulc-substitution. Part 3 gives $B = C \to D$ with $\Gamma, x : A, y : C \vdash P : D$, and by @prop:stlc-weakening this is also $\Gamma, y : C, x : A \vdash P : D$, and $\Gamma, y : C \vdash N : A$. The induction hypothesis, with the context $\Gamma, y : C$, gives $\Gamma, y : C \vdash P[x := N] : D$, and ${\to}\mathrm{I}$ gives $\Gamma \vdash \lambda y.P[x := N] : C \to D$.
:::

::: lean prop:stlc-substitution
:::

The lemma is the typed form of a rule of logic: if $B$ follows from $\Gamma$ and $A$, and $A$ follows from $\Gamma$, then $B$ follows from $\Gamma$. The proof of $A$ is put in each place where the proof of $B$ used the assumption $A$. This is the reading of substitution in Chapter 3.

::: theorem thm:stlc-subject-reduction (Subject reduction)
If $\Gamma \vdash M : A$ and $M \to_\beta N$, then $\Gamma \vdash N : A$. So if $\Gamma \vdash M : A$ and $M \twoheadrightarrow_\beta N$, then $\Gamma \vdash N : A$.
:::

::: proof
By induction on the definition of $\to_\beta$ (@def:ulc-beta-eta), for all $\Gamma$ and $A$ at once. The case that carries the idea is the step at the root, $M = (\lambda x.P) Q \to_\beta P[x := Q] = N$, with $x \notin \operatorname{dom}(\Gamma)$ after a renaming. Part 2 of @prop:stlc-generation gives a type $B$ with $\Gamma \vdash \lambda x.P : B \to A$ and $\Gamma \vdash Q : B$. Part 3, applied to the first of these, gives $\Gamma, x : B \vdash P : A$; the type $B$ of $x$ is the same $B$, since $B \to A = B' \to A'$ forces $B = B'$. Now @prop:stlc-substitution gives $\Gamma \vdash P[x := Q] : A$.

The other cases are the steps inside a term. If $M = P Q \to_\beta P' Q = N$ with $P \to_\beta P'$, then part 2 gives $\Gamma \vdash P : B \to A$ and $\Gamma \vdash Q : B$; the induction hypothesis gives $\Gamma \vdash P' : B \to A$, and ${\to}\mathrm{E}$ gives $\Gamma \vdash P' Q : A$. A step in the argument is the same. If $M = \lambda x.P \to_\beta \lambda x.P' = N$, then part 3 gives $A = B \to C$ and $\Gamma, x : B \vdash P : C$, the induction hypothesis gives $\Gamma, x : B \vdash P' : C$, and ${\to}\mathrm{I}$ gives $\Gamma \vdash \lambda x.P' : A$. The second sentence follows by induction on the number of steps.
:::

::: lean thm:stlc-subject-reduction
:::

So β-steps keep types. This is the property of a typed language that its programs do not go wrong as they run: the value that a program of type $A$ computes is again of type $A$. In the style of Curry a step can make the set of types larger: $N$ keeps every type of $M$ and may have more. `ExampleTypable` tests the theorem on all the closed terms of size at most $10$, where the size is the number of nodes of the tree, as in Chapter 1. For each typable term $M$ and each one-step reduct $N$, it computes the principal types, which @sec:stlc-inference defines, and checks that $N$ is typable and that each type of $M$ is a type of $N$. Its output begins with the line `10180 6376 5417 301`.

There are $10180$ closed terms of size at most $10$, and $6376$ of them are typable. They have $5417$ one-step reducts in all, and the test finds no failure. In $301$ of the pairs the reduct has strictly more types than the term. The first of them, in the order of the search, is
$$ \lambda x.\lambda y.(\lambda z.y)(y x) \;:\; \alpha \to (\alpha \to \beta) \to \alpha \to \beta, \qquad \lambda x.\lambda y.y \;:\; \alpha \to \beta \to \beta. $$
The term on the left applies $y$ to $x$, so the type of $y$ must take the type of $x$ as its argument. The step deletes $y x$, and the reduct no longer ties the two types.

The converse of the theorem, subject expansion, fails: a term with a typable reduct need not be typable. `ExampleTypable_expansion` searches the closed terms by size, and the first term with no type and a typable reduct is
$$ \lambda x.(\lambda y.x)(x x) \to_\beta \lambda x.x \;:\; \alpha \to \alpha. $$
The left side has the subterm $x x$, so it has no type by @prop:stlc-no-omega, but the step deletes $x x$. The function $\lambda y.x$ ignores its argument, and the argument is the part that has no type. So the set of typable terms is closed under reduction but not under expansion. The typed calculus also has fewer equations than the untyped one: $(\lambda y.x)(x x) =_\beta x$ holds between untyped terms, but only one side is a typed term.

::: check chk:stlc-properties
1. Use @prop:stlc-generation to show that $\lambda x.\lambda y.x y(y x)$ has no type in the empty context.
2. In the step $(\lambda x.x)(\lambda y.y) \to_\beta \lambda y.y$, the reduct has the principal type $\alpha \to \alpha$. What is the principal type of the term on the left, and does the step make the set of types larger?
3. Where does the proof of @prop:stlc-substitution use the condition $y \notin \operatorname{FV}(N)$?
:::
