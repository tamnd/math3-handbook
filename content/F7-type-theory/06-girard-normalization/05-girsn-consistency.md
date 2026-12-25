---
title: "Consistency"
---

Through the Curry-Howard correspondence, a closed term of the type $\forall X.X$ is a proof of falsity in second-order propositional logic (@sec:sysf-logic). This section shows that there is none, and then asks what the proof costs.

## No closed term of the empty type

::: proposition prop:girsn-no-closed-normal (Closed normal terms)
Every closed pure term in normal form is an abstraction.
:::

::: proof
A term in normal form that is not an abstraction is a variable or an application. So it has the form $y\,P_1 \cdots P_k$ with $k \ge 0$, since an application $(\lambda z.Q)\,P_1$ at the head would be a redex. The head variable $y$ is free, so the term is not closed.
:::

::: lean prop:girsn-no-closed-normal
:::

::: theorem thm:girsn-consistency (Consistency)
No closed term of System F, in the style of Church or of Curry, has the type $\forall X.X$. So second-order propositional logic does not derive $\bot$: it is consistent.
:::

::: proof
A closed term of the style of Church with the type $\forall X.X$ erases to a closed term of the style of Curry with the same type. So it is enough to treat the style of Curry. Let $\vdash M : \forall X.X$ with $M$ closed. @thm:girsn-adequacy with no variables gives $M \in [\![\forall X.X]\!]\rho$ for any valuation $\rho$, and this set is $\mathrm{N}_0$ (@sec:girsn-interpretation). So $M \in \mathrm{SN}$, and no reduction of $M$ ends in an abstraction. The normal form of $M$ is closed, since reduction adds no free variable, and it is not an abstraction. This contradicts @prop:girsn-no-closed-normal. A derivation of $\bot = \forall X.X$ in second-order propositional logic, from no assumption, would give a closed term of this type by @sec:sysf-logic.
:::

::: lean thm:girsn-consistency
:::

The proof uses adequacy for one valuation and the least candidate, and no reduction strategy. @sec:sysf-logic gave a second route, from normal forms: a closed normal term of the type $\forall X.X$ would be $\Lambda X.N$ with $N$ a closed normal term of the type $X$, which cannot exist. With @thm:girsn-girard that route is complete too.

## What the proof needs

Second-order arithmetic $\mathsf{PA}_2$ has variables for numbers and for sets of numbers, the axioms of Peano arithmetic with induction for every set, and the comprehension axioms. For every formula $\varphi(n)$, which may quantify over sets, the set $\{ n \mid \varphi(n) \}$ exists. Terms are coded by numbers, so a set of terms is a set of numbers. The definition of a candidate is a formula of $\mathsf{PA}_2$. For a fixed type $A$ the set $[\![A]\!]\rho$ exists by comprehension, with a formula that quantifies over all candidates, the set being defined among them. For one fixed typed term $M$, the proof of adequacy uses finitely many types, and $\mathsf{PA}_2$ proves that $M$ is strongly normalizing. As @sec:girsn-interpretation noted, the uniform statement for all terms needs the interpretation of all types at once, and this is not a formula of $\mathsf{PA}_2$.

This limit cannot be removed. Girard's paper of 1971 and his thesis give an interpretation of $\mathsf{PA}_2$ in System F, in the style of Gödel's Dialectica interpretation of first-order arithmetic in System T. Each theorem of $\mathsf{PA}_2$ becomes a statement about terms of System F, and a proof of $0 = 1$ would give a term whose normal form is impossible [@girard1971; @girard1972]. This argument can be carried out in $\mathsf{PA}_2$.

::: theorem thm:girsn-unprovable (Strength of Girard's theorem) {lean="none: the statement needs second-order arithmetic and its consistency, which are not defined in Lean"}
$\mathsf{PA}_2$ proves that if every term of System F is strongly normalizing, then $\mathsf{PA}_2$ is consistent. So, if $\mathsf{PA}_2$ is consistent, it does not prove @thm:girsn-girard.
:::

The first sentence is Girard's theorem, stated here without proof [@girard1972; @girard1989]. The second follows from it and from Gödel's second incompleteness theorem. @thm:inc-second is stated for theories in the language of arithmetic, but its proof uses only the derivability conditions. These hold for $\mathsf{PA}_2$, with its formulas coded by numbers, since $\mathsf{PA}_2$ contains $\mathsf{PA}$ and has a decidable set of axioms. A proof of normalization in $\mathsf{PA}_2$ would give a proof of its own consistency in $\mathsf{PA}_2$. @fig:girsn-strength places the result next to the same result for System T and Peano arithmetic.

::: figure fig:girsn-strength {fig=f7-girsn-strength width=1.0}
Two normalization theorems and the theories that cannot prove them. Left, Gödel's System T of @exr:stlc-tait1967, which Tait's method normalizes: Peano arithmetic proves the normalization of each term, but not of all terms, since System T interprets Peano arithmetic. Right, System F: second-order arithmetic proves the normalization of each term, but not of all terms, since System F interprets second-order arithmetic. In each column the theory proves that the normalization of all terms implies its own consistency, so by Gödel's second incompleteness theorem it does not prove the normalization of all terms.
:::
