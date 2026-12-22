---
title: "Why Tait's method fails"
---

Tait's method defines a set $\mathrm{Red}_A$ for each type $A$ by recursion on $A$, and the set of $A \to B$ uses the sets of the smaller types $A$ and $B$. This section tries to extend the definition to $\forall X.A$, finds a circle, and describes Girard's way around it.

## The terms of the proof

As in @sec:stlc-tait, the proof works with pure λ-terms and with System F in the style of Curry (@sec:sysf-rules). The term of a typing judgement is a pure term, and the two rules for $\forall$ do not change it. SN is the set of strongly normalizing pure terms, and $\nu(M)$ for $M \in \mathrm{SN}$ is the length of the longest reduction of $M$. A result for Curry style gives one for Church style through the erasure $|M|$, by the next lemma.

::: lemma lem:girsn-erasure (Erasure and strong normalization)
Let $M$ be a term of System F in the style of Church. If $|M|$ is strongly normalizing, then so is $M$.
:::

::: proof
Let $\Lambda(M)$ be the number of the symbols $\Lambda$ in $M$. A $\beta\forall$-step $(\Lambda X.P)\,[B] \to_\beta P[X := B]$ removes one $\Lambda$ and adds none, since the substitution of a type for $X$ puts no term anywhere. So it lowers $\Lambda(M)$ by $1$, and it does not change the erasure. A $\beta$-step of $M$ gives a $\beta$-step of $|M|$ (@sec:sysf-rules). Suppose that $M$ has an infinite reduction. Between two $\beta$-steps there are at most finitely many $\beta\forall$-steps, since each lowers $\Lambda$, so the reduction has infinitely many $\beta$-steps. Their erasures form an infinite reduction of $|M|$, which is not possible.
:::

::: lean lem:girsn-erasure
:::

So it is enough to prove that every term that is typable in the style of Curry is in SN. In the rest of the chapter, "term" means a pure λ-term.

## The circle

The first clause to try for $\forall$ reads a polymorphic term as a term that is reducible at every instance:
$$ M \in \mathrm{Red}_{\forall X.A} \quad\text{if}\quad M \in \mathrm{Red}_{A[X := B]} \text{ for every type } B. $$ {#eq:girsn-tait-forall}
In the style of Curry the rule ${\forall}\mathrm{E}$ does not change the term, so the clause asks that $M$ be reducible at all the types $A[X := B]$. This is not a definition by recursion on the type. The instance $A[X := B]$ can be larger than $\forall X.A$, and for $B = \forall X.A$ it contains $\forall X.A$ itself. For $A = X \to X$, the set $\mathrm{Red}_{\forall X.X \to X}$ would be defined by a condition on $\mathrm{Red}_{(\forall X.X \to X) \to (\forall X.X \to X)}$, which is defined from $\mathrm{Red}_{\forall X.X \to X}$ (@fig:girsn-circle). The impredicativity of @sec:sysf-impredicative is the cause: the quantifier ranges over a class of types that contains the type being defined.

::: figure fig:girsn-circle {fig=f7-girsn-circle width=1.0}
The circle in Tait's clause for $\forall$. Left, the definition of $\mathrm{Red}_{A \to B}$ uses the sets of the two smaller types, and the arrows go down. Right, the set of $\forall X.X \to X$ would use the set of each instance $B \to B$, and the instance at $B = \forall X.X \to X$ uses the set being defined, so the arrow comes back.
:::

## Girard's way out

The proof of @thm:stlc-tait uses only three properties of the sets $\mathrm{Red}_A$: CR1, CR2 and CR3 of @prop:stlc-reducible-sn. Girard called any set of terms with these properties a reducibility candidate, and let $\forall X$ range over the candidates instead of over the types [@girard1971]. The set of $\forall X.A$ is then the intersection, over all candidates $R$, of the set of $A$ with $X$ read as $R$. This definition is by recursion on $A$: the right side uses $A$ and not $A[X := B]$. The candidates are sets, not types, so the definition does not depend on the set being defined. The circle has moved into the candidates: the set of $\forall X.A$ is itself a candidate, and so it is one of the sets over which its own intersection is taken. This is harmless for the definition, which quantifies over all sets of terms with a property, as a definition in set theory may. It is not harmless for the strength of the proof, and @sec:girsn-consistency comes back to this.

The proof then has the plan of @fig:girsn-opening. The candidates are closed under the arrow and under intersections (@sec:girsn-candidates). A type, with a candidate for each free type variable, is read as a candidate, and substitution in types matches the reading (@sec:girsn-interpretation). Every typed term lies in the reading of its type, and so it is in SN (@sec:girsn-girard).
