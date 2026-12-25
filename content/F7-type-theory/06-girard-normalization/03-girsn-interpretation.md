---
title: "The interpretation of types"
---

A type with free type variables is read as a candidate once each free variable is given a candidate. The arrow becomes the arrow of candidates, and $\forall X$ becomes the intersection over all candidates.

::: definition def:girsn-interpretation (Interpretation of types)
A valuation $\rho$ assigns a candidate $\rho X$ to each type variable $X$, and $\rho[X \mapsto R]$ is $\rho$ with $X$ sent to $R$. The interpretation $[\![A]\!]\rho$ of a type $A$ is defined by recursion on $A$:
$$ [\![X]\!]\rho = \rho X, \qquad [\![A \to B]\!]\rho = [\![A]\!]\rho \to [\![B]\!]\rho, \qquad [\![\forall X.A]\!]\rho = \bigcap_{R \in \mathcal{C}} [\![A]\!]\rho[X \mapsto R]. $$
:::

::: lean def:girsn-interpretation
:::

The clause for $\forall X.A$ uses only $A$, with other valuations, so the definition is a recursion on the type. @fig:girsn-interpretation applies the clauses to the type $\mathrm{Nat}$. The interpretations of types are among the candidates $R$ of the third clause, as @thm:girsn-candidates shows, but the definition does not need this. As a first example, $[\![\forall X.X]\!]\rho$ is the intersection of all candidates, which is $\mathrm{N}_0$ by @prop:girsn-forall. The term $\lambda x.x$ is in $[\![\forall X.X \to X]\!]\rho$: for each candidate $R$ and each $N \in R$, the term $(\lambda x.x) N$ is neutral. Its reducts are $N$ and terms $(\lambda x.x) N'$ with $N \to_\beta N'$, so it is in $R$ by CR3 and an induction on $\nu(N)$. The term $\lambda x.\lambda y.y$ is not in it, since for $R = \mathrm{N}_0$ and $N = x$, the term $(\lambda x.\lambda y.y)\,x$ reduces to the abstraction $\lambda y.y$.

::: figure fig:girsn-interpretation {fig=f7-girsn-interpretation width=1.0}
The type $\mathrm{Nat} = \forall X.(X \to X) \to X \to X$ as a tree, with the set that @def:girsn-interpretation gives each node under $\rho[X \mapsto R]$. Each leaf $X$ gives $R$, each arrow gives the arrow of the candidates of its two children, and the root takes the intersection over all candidates $R$.
:::

::: theorem thm:girsn-candidates (Types are candidates)
For every type $A$ and every valuation $\rho$, the set $[\![A]\!]\rho$ is a candidate.
:::

::: proof
By induction on $A$. For a variable, $\rho X$ is a candidate. For $A \to B$, the sets $[\![A]\!]\rho$ and $[\![B]\!]\rho$ are candidates by the induction hypothesis, and so is their arrow by @prop:girsn-arrow. For $\forall X.A$, each $[\![A]\!]\rho[X \mapsto R]$ is a candidate by the induction hypothesis for $A$, with the valuation $\rho[X \mapsto R]$. The family has at least one member, since SN is a candidate (@prop:girsn-sn-candidate), so its intersection is a candidate by @prop:girsn-forall.
:::

::: lean thm:girsn-candidates
:::

The induction hypothesis is used for all valuations at once. For one fixed type $A$, the set $[\![A]\!]\rho$ is defined by a formula of second-order arithmetic, with terms coded by numbers and a quantifier over sets of terms for each $\forall$ of $A$. The number of these quantifiers grows with $A$, so these formulas do not give one formula for all types $A$, and the induction on $A$ is not an induction of second-order arithmetic. @sec:girsn-consistency shows that this cannot be avoided: by @thm:girsn-unprovable, no other formula can do the work of all of them.

## Substitution

The rule ${\forall}\mathrm{E}$ replaces $\forall X.A$ by an instance $A[X := B]$. Its case in the proof of the next section needs the interpretation of the instance, which the next proposition gives.

::: proposition prop:girsn-substitution (Substitution in types)
1. If $\rho X = \sigma X$ for each $X \in \operatorname{FTV}(A)$, then $[\![A]\!]\rho = [\![A]\!]\sigma$.
2. For all types $A$ and $B$, $[\![A[X := B]]\!]\rho = [\![A]\!]\rho[X \mapsto [\![B]\!]\rho]$.
:::

::: proof
Both parts are by induction on $A$, for all valuations at once.

1. The case of a variable holds by the hypothesis, and the case of $\to$ follows from the induction hypothesis. For $\forall Y.D$, the valuations $\rho[Y \mapsto R]$ and $\sigma[Y \mapsto R]$ agree on $\operatorname{FTV}(D) \subseteq \operatorname{FTV}(\forall Y.D) \cup \{Y\}$, so the induction hypothesis gives the same set for each $R$, and the intersections are equal.
2. Let $\rho' = \rho[X \mapsto [\![B]\!]\rho]$. For $A = X$ both sides are $[\![B]\!]\rho$, and for a variable $Y \ne X$ both are $\rho Y$. The case of $\to$ follows from the induction hypothesis. For $A = \forall Y.D$, rename $Y$ so that $Y \ne X$ and $Y \notin \operatorname{FTV}(B)$. Then $A[X := B] = \forall Y.D[X := B]$, and for each candidate $R$ the induction hypothesis gives
$$ [\![D[X := B]]\!]\rho[Y \mapsto R] = [\![D]\!]\rho[Y \mapsto R][X \mapsto [\![B]\!]\rho[Y \mapsto R]]. $$
By part 1, $[\![B]\!]\rho[Y \mapsto R] = [\![B]\!]\rho$, since $Y$ is not free in $B$. The updates at $X$ and at $Y$ commute, since $X \ne Y$, so the right side is $[\![D]\!]\rho'[Y \mapsto R]$. The intersection over $R$ gives $[\![A[X := B]]\!]\rho = [\![\forall Y.D]\!]\rho'$.
:::

::: lean prop:girsn-substitution
:::

The proposition has the form of @lem:sysf-relation, part 3, for the relational interpretation of Chapter 5. There a type is read as a relation and here as a set of terms, and in both readings $\forall$ ranges over all the objects of the reading.

::: check chk:girsn-interpretation
1. Let $\rho X = \mathrm{SN}$. Is $\lambda x.x\,x$ in $[\![X \to X]\!]\rho$?
2. Show that $[\![\forall X.\forall Y.X]\!]\rho = \mathrm{N}_0$.
3. Why does $[\![A]\!]\rho$ not depend on $\rho$ when $A$ is closed?
:::
