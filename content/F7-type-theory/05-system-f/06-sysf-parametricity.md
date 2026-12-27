---
title: "Parametricity"
---

A term of the type $\forall X.X \to X$ receives a type $B$ and an element of $B$, and it has to return an element of $B$. It knows nothing about $B$: System F has no test of the form "if $X$ is $\mathrm{Bool}$". So the only thing it can return is its argument. Reynolds turned this idea into a theorem. A term of a polymorphic type, used at two types, maps related arguments to related results, for every relation between the two types.

## Relations between types

In this section a closed type has no free type variable, and all terms are closed and typed. For closed types $B$ and $C$, a relation $R : B \leftrightarrow C$ is a set of pairs $(b, c)$ with $\vdash b : B$ and $\vdash c : C$, closed under conversion: if $(b, c) \in R$, $b =_\beta b'$ and $c =_\beta c'$, with $\vdash b' : B$ and $\vdash c' : C$, then $(b', c') \in R$.

::: definition def:sysf-relation (Relational interpretation)
An environment $\rho$ assigns to each type variable $X$ of a finite set $\operatorname{dom}(\rho)$ two closed types $\rho_1 X$ and $\rho_2 X$ and a relation $\rho X : \rho_1 X \leftrightarrow \rho_2 X$. For a type $A$ with $\operatorname{FTV}(A) \subseteq \operatorname{dom}(\rho)$, let $\rho_1 A$ and $\rho_2 A$ be $A$ with each free $X$ replaced by $\rho_1 X$ and by $\rho_2 X$. The relation $[\![A]\!]\rho : \rho_1 A \leftrightarrow \rho_2 A$ is defined by recursion on $A$:

1. $[\![X]\!]\rho = \rho X$;
2. $(f, g) \in [\![A \to B]\!]\rho$ if $(f\,a, g\,b) \in [\![B]\!]\rho$ for all $(a, b) \in [\![A]\!]\rho$;
3. $(f, g) \in [\![\forall X.A]\!]\rho$ if $(f\,[B], g\,[C]) \in [\![A]\!]\rho[X \mapsto R]$ for all closed types $B$, $C$ and all relations $R : B \leftrightarrow C$.

Here $\rho[X \mapsto R]$ is $\rho$ with $X$ sent to $B$, $C$ and $R$. For a closed type $A$ we write $[\![A]\!]$ for $[\![A]\!]\rho$ with any $\rho$.
:::

::: lean def:sysf-relation
:::

Clause 3 says that related polymorphic terms give related instances at any two types, for any relation between them. @fig:sysf-relation draws clause 2 for the type $X \to X$.

::: figure fig:sysf-relation {fig=f7-sysf-relation width=1.0}
The relation of $X \to X$. Left, a relation $R : \mathrm{Nat} \leftrightarrow \mathrm{Bool}$, drawn as lines for the numerals up to $\overline{4}$: $\overline{n}$ is related to $\mathrm{true}$ when $n$ is even and to $\mathrm{false}$ when $n$ is odd. Right, the pair $(\mathrm{succ}, \mathrm{not})$ is in $[\![X \to X]\!]\rho$ with $\rho X = R$. The two dashed lines are the results for the related pairs $(\overline{1}, \mathrm{false})$ and $(\overline{2}, \mathrm{true})$.
:::

Clause 3 quantifies over all relations, among them $[\![\forall X.A]\!]\rho$ itself. This is impredicative, but it is not circular: the definition is by recursion on the type, and the relations $R$ are only used at the smaller type $A$.

::: lemma lem:sysf-relation (Properties of the interpretation)
1. Each $[\![A]\!]\rho$ is a relation $\rho_1 A \leftrightarrow \rho_2 A$: it is closed under conversion.
2. If $X$ is not free in $A$, then $[\![A]\!]\rho[X \mapsto R] = [\![A]\!]\rho$.
3. $[\![A[X := B]]\!]\rho = [\![A]\!]\rho[X \mapsto [\![B]\!]\rho]$, where $X$ is sent to $\rho_1 B$, $\rho_2 B$ and $[\![B]\!]\rho$.
:::

::: proof
Each part is by induction on $A$.

1. For $X$ this holds since $\rho X$ is a relation. If $(f, g) \in [\![A \to B]\!]\rho$ and $f =_\beta f'$, $g =_\beta g'$, then $f'\,a =_\beta f\,a$ and $g'\,b =_\beta g\,b$, so the induction hypothesis for $B$ gives $(f'\,a, g'\,b) \in [\![B]\!]\rho$. The case of $\forall$ is the same with $f'\,[B] =_\beta f\,[B]$.
2. The relation of a type depends only on the values of $\rho$ at its free variables.
3. For $A = X$ both sides are $[\![B]\!]\rho$, and for another variable both are its value. The case of $\to$ follows from the induction hypothesis. For $A = \forall Y.D$, rename $Y$ so that $Y \ne X$, $Y \notin \operatorname{dom}(\rho)$ and $Y \notin \operatorname{FTV}(B)$. Then $A[X := B] = \forall Y.D[X := B]$, and for each $R$ the induction hypothesis gives $[\![D[X := B]]\!]\rho[Y \mapsto R] = [\![D]\!]\rho[Y \mapsto R][X \mapsto [\![B]\!]\rho[Y \mapsto R]]$. By part 2, $[\![B]\!]\rho[Y \mapsto R] = [\![B]\!]\rho$, and the two updates commute since $X \ne Y$.
:::

::: lean lem:sysf-relation
:::

## The abstraction theorem

For a term $M$ with $\operatorname{FTV}(M) \subseteq \operatorname{dom}(\rho)$ let $\rho_1 M$ and $\rho_2 M$ be $M$ with $\rho_1 X$ and $\rho_2 X$ put for each free $X$ in its types.

::: theorem thm:sysf-abstraction (Abstraction theorem) {lean="none: the proof by induction on the typing, with closed substitutions of types and terms, is long"}
Let $x_1 : C_1, \dots, x_k : C_k \vdash M : A$, let $\rho$ be an environment whose domain contains the free type variables of $M$, $A$ and the $C_i$, and let $(a_i, b_i) \in [\![C_i]\!]\rho$ for each $i$. Write $\vec{x} := \vec{a}$ for the substitution of each $a_i$ for $x_i$, and let $M_1 = (\rho_1 M)[\vec{x} := \vec{a}]$ and $M_2 = (\rho_2 M)[\vec{x} := \vec{b}]$. Then $(M_1, M_2) \in [\![A]\!]\rho$. In particular $(M, M) \in [\![A]\!]$ for every closed term $M$ of a closed type $A$.
:::

::: proof
By induction on the derivation, for all $\rho$, $\vec{a}$ and $\vec{b}$ at once. For a subterm $P$, $P_1$ and $P_2$ are defined as $M_1$ and $M_2$.

If $M$ is $x_i$, then $(M_1, M_2) = (a_i, b_i)$, which is in $[\![C_i]\!]\rho$ by assumption. If $M = P\,N$ with $P : B \to A$ and $N : B$, the induction hypothesis gives $(P_1, P_2) \in [\![B \to A]\!]\rho$ and $(N_1, N_2) \in [\![B]\!]\rho$, and clause 2 gives $(P_1 N_1, P_2 N_2) \in [\![A]\!]\rho$.

If $M = \lambda y{:}B.P$ with $A = B \to D$, let $(a, b) \in [\![B]\!]\rho$. Then $M_1\,a \to_\beta (\rho_1 P)[\vec{x} := \vec{a}, y := a]$, and the same holds for $M_2\,b$, with $\vec{b}$ and $b$. The induction hypothesis for $P$, with the pair $(a, b)$ for $y$, puts these two terms in $[\![D]\!]\rho$, and part 1 of @lem:sysf-relation puts $(M_1\,a, M_2\,b)$ there.

If $M = \Lambda X.P$ with $A = \forall X.D$ and $X$ not free in the $C_i$, rename $X$ so that $X \notin \operatorname{dom}(\rho)$. Let $B$, $C$ be closed types, $R : B \leftrightarrow C$, and $\rho' = \rho[X \mapsto R]$. Then $M_1\,[B] \to_\beta (\rho'_1 P)[\vec{x} := \vec{a}]$, since the $a_i$ are closed, and the same holds for $M_2\,[C]$. By part 2 of @lem:sysf-relation, $(a_i, b_i) \in [\![C_i]\!]\rho'$, as $X$ is not free in $C_i$. So the induction hypothesis with $\rho'$ and part 1 give $(M_1\,[B], M_2\,[C]) \in [\![D]\!]\rho'$. This holds for all $B$, $C$ and $R$, so $(M_1, M_2) \in [\![\forall X.D]\!]\rho$.

If $M = P\,[B]$ with $P : \forall X.D$ and $A = D[X := B]$, the induction hypothesis gives $(P_1, P_2) \in [\![\forall X.D]\!]\rho$. Clause 3 with the types $\rho_1 B$, $\rho_2 B$ and the relation $[\![B]\!]\rho$ gives $(P_1\,[\rho_1 B], P_2\,[\rho_2 B]) \in [\![D]\!]\rho[X \mapsto [\![B]\!]\rho]$, which is $[\![D[X := B]]\!]\rho$ by part 3 of @lem:sysf-relation. The two terms are $M_1$ and $M_2$.
:::

The theorem says that every term of System F is related to itself: this is **parametricity**. The proof needs no normalization.

## Free theorems

The abstraction theorem gives facts about a closed term from its type, with no look at the term. Wadler called them **free theorems** [@wadler1989b].

::: theorem thm:sysf-identity (Identity) {lean="none: the proof needs the abstraction theorem, which is not yet in Lean"}
If $\vdash M : \forall X.X \to X$, then $M\,[B]\,b =_\beta b$ for every closed type $B$ and every closed term $b$ of the type $B$.
:::

::: proof
By @thm:sysf-abstraction, $(M, M) \in [\![\forall X.X \to X]\!]$. Let $R : B \leftrightarrow B$ be the set of pairs $(u, v)$ with $u =_\beta b$ and $v =_\beta b$, a relation. Clause 3 with $B$, $B$ and $R$ gives $(M\,[B], M\,[B]) \in [\![X \to X]\!]\rho$ with $\rho X = R$. Since $(b, b) \in R$, clause 2 gives $(M\,[B]\,b, M\,[B]\,b) \in R$, so $M\,[B]\,b =_\beta b$.
:::

With the normalization of Chapter 6 there is a second proof from normal forms, as in @prop:sysf-booleans.

A term $r$ of the type $\forall X.\mathrm{List}\,X \to \mathrm{List}\,X$ rearranges lists without looking at their entries: it may drop, copy or reorder them, but it does this in the same way at every type. So it commutes with $\mathrm{map}$. For closed $b_1, \dots, b_n$ of the type $B$, the standard list $[b_1, \dots, b_n]_B$ is $\mathrm{cons}\,[B]\,b_1\,(\cdots (\mathrm{cons}\,[B]\,b_n\,(\mathrm{nil}\,[B])) \cdots)$.

::: proposition prop:sysf-map (Free theorem of lists) {lean="none: the proof needs the abstraction theorem, which is not yet in Lean"}
Let $\vdash r : \forall X.\mathrm{List}\,X \to \mathrm{List}\,X$, let $f$ be a closed term of the type $B \to C$, and let $l = [b_1, \dots, b_n]_B$ and $l' = [f\,b_1, \dots, f\,b_n]_C$. Then
$$ \mathrm{map}\,[B]\,[C]\,f\,(r\,[B]\,l) =_\beta r\,[C]\,l'\,[\mathrm{List}\,C]\,(\mathrm{cons}\,[C])\,(\mathrm{nil}\,[C]). $$
:::

::: proof
Let $R : B \leftrightarrow C$ be the set of pairs $(u, v)$ with $f\,u =_\beta v$, a relation, and $\rho X = R$.

First, $(l, l') \in [\![\mathrm{List}\,X]\!]\rho$. Let $D$, $E$ be closed types, $S : D \leftrightarrow E$, $(c_1, c_2) \in [\![X \to Y \to Y]\!]\rho[Y \mapsto S]$ and $(n_1, n_2) \in S$. Since $\mathrm{cons}\,[B]\,b\,t\,[D]\,c\,n$ reduces to $c\,b\,(t\,[D]\,c\,n)$, the term $l\,[D]\,c_1\,n_1$ is β-equal to $c_1\,b_1\,(\cdots (c_1\,b_n\,n_1) \cdots)$, and $l'\,[E]\,c_2\,n_2$ to $c_2\,(f\,b_1)\,(\cdots (c_2\,(f\,b_n)\,n_2) \cdots)$. Each pair $(b_i, f\,b_i)$ is in $R$, so by clause 2, from the inside out, these two terms are related by $S$, using part 1 of @lem:sysf-relation.

By @thm:sysf-abstraction and clauses 3 and 2, $(r\,[B]\,l, r\,[C]\,l') \in [\![\mathrm{List}\,X]\!]\rho$. Use clause 3 with $D = E = \mathrm{List}\,C$ and the relation $S$ of β-equality, and then clause 2 with
$$ c_1 = \lambda a{:}B.\lambda t{:}\mathrm{List}\,C.\mathrm{cons}\,[C]\,(f\,a)\,t, \qquad c_2 = \mathrm{cons}\,[C], \qquad n_1 = n_2 = \mathrm{nil}\,[C]. $$
The pair $(c_1, c_2)$ is in $[\![X \to Y \to Y]\!]\rho[Y \mapsto S]$: if $f\,a =_\beta a'$ and $t =_\beta t'$, then $c_1\,a\,t =_\beta \mathrm{cons}\,[C]\,a'\,t'$. So $r\,[B]\,l\,[\mathrm{List}\,C]\,c_1\,n_1 =_\beta r\,[C]\,l'\,[\mathrm{List}\,C]\,c_2\,n_2$. The left side is β-equal to $\mathrm{map}\,[B]\,[C]\,f\,(r\,[B]\,l)$ by the definition of $\mathrm{map}$.
:::

The right side rebuilds the list $r\,[C]\,l'$ with $\mathrm{cons}$ and $\mathrm{nil}$. If $r\,[C]\,l'$ is β-equal to a standard list, the rebuild gives the same list, and the theorem reads $\mathrm{map}\,f \circ r_B = r_C \circ \mathrm{map}\,f$ on standard lists (@fig:sysf-free-theorem). The function `FreeTheorem` tests the equation on erased terms:

```go file=examples/F7/sysf/reduce.go region=sysf-free
// FreeTheorem gives the erased normal forms of map f (r l) and
// r l' [List] cons nil, for l = [u, v, w] and l' = [f u, f v, f w],
// and whether they are equal.
func FreeTheorem(r *Term) (lhs, rhs *ulc.Term, equal bool) {
    f, u, v, w := ulc.NVar("f"), ulc.NVar("u"), ulc.NVar("v"), ulc.NVar("w")
    l := list(u, v, w)
    l2 := list(app(f, u), app(f, v), app(f, w))
    left := app(Erase(defs["map"]), f, app(Erase(r), l))
    right := app(Erase(r), l2, Erase(defs["cons"]), Erase(defs["nil"]))
    lhs, rhs = nf(left), nf(right)
    return lhs, rhs, ulc.Equal(lhs, rhs)
}
```

The command `sysf -free` tests three terms. For $r = \mathrm{rev}$ it prints the two normal forms, which are the same:

```text
r = rev : ∀A.List A → List A
  map f (r l)    λc.λn.c(fw)(c(fv)(c(fu)n))
  r l′ cons nil  λc.λn.c(fw)(c(fv)(c(fu)n))
  equal true
```

::: figure fig:sysf-free-theorem {fig=f7-sysf-free-theorem width=1.0}
The free theorem of lists for $r = \mathrm{rev}$. The top row is $\mathrm{rev}\,[B]$ on the list $[u, v, w]$, the bottom row is $\mathrm{rev}\,[C]$ on $[f\,u, f\,v, f\,w]$, and the vertical arrows are $\mathrm{map}\,f$. Both paths from the top left corner give $[f\,w, f\,v, f\,u]$, the normal forms that `sysf -free` prints.
:::

::: check chk:sysf-parametricity
1. Spell out $(f, g) \in [\![\forall X.X \to X \to X]\!]$ with clauses 3 and 2.
2. In the proof of @thm:sysf-identity, why is $R$ closed under conversion?
3. What does @prop:sysf-map say for $r = \Lambda X.\lambda l{:}\mathrm{List}\,X.\mathrm{nil}\,[X]$?
:::
