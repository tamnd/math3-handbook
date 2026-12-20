---
title: Exercises
---

::: exercise exr:girsn-sets {level=1}
Which of these sets are candidates? For each one that is not, name the condition that fails and a term at which it fails.

1. The set of the terms of SN in normal form.
2. The set of the neutral terms of SN.
3. The set of the terms of SN whose normal form is not $\lambda x.\lambda y.y$.
4. The set of the terms $M \in \mathrm{SN}$ with $\nu(M) \le 3$.
:::

::: exercise exr:girsn-universe {level=1}
Run `girsn -least` on $(\lambda x.x\,x)\,(\lambda y.y)$, on $(\lambda x.\lambda y.y)\,((\lambda z.z)\,w)$ and on $x\,((\lambda y.y)\,z)$. For each term of each universe, say why it is or is not in $\mathrm{N}_0$.
:::

::: exercise exr:girsn-arrow-example {level=1}
Show that $\lambda x.x\,x$ is in $\mathrm{N}_0 \to \mathrm{N}_0$ and not in $\mathrm{SN} \to \mathrm{SN}$.
:::

::: exercise exr:girsn-church-steps {level=1}
Give a term $M$ of System F in the style of Church with a reduction of three steps whose erasure has one step. Which steps of the reduction lower the count $\Lambda(M)$ of @lem:girsn-erasure?
:::

::: exercise exr:girsn-k {level=1}
Without @thm:girsn-adequacy, show that $\lambda x.\lambda y.x$ is in $[\![\forall X.\forall Y.X \to Y \to X]\!]\rho$, and that $\lambda x.\lambda y.y$ is not.
:::

::: exercise exr:girsn-neutral {level=1}
Which of the terms $x$, $\lambda x.x$, $x\,(\lambda y.y)$, $(\lambda x.\lambda y.y)\,z$, $(\lambda x.x\,x)\,y$ and $\lambda x.(\lambda y.y)\,x$ are neutral? Which of them are in $\mathrm{N}_0$?
:::

::: exercise exr:girsn-cr-graph {level=1}
Draw the reduction graph of $M = (\lambda x.x\,y)\,((\lambda z.z)\,((\lambda u.u)\,w))$, and give $\nu$ of each of its terms. Then show with CR3 only that $M$ is in every candidate, as in @fig:girsn-conditions. In which order does CR3 put the terms in?
:::

::: exercise exr:girsn-tait-agree {level=2}
Read the atoms of the simply typed λ-calculus as type variables. Let $\rho X = \mathrm{SN}$ for every $X$. Show that $[\![A]\!]\rho = \mathrm{Red}_A$ of @def:stlc-reducible for every simple type $A$. Which steps of the proof of @thm:girsn-girard then become the proof of @thm:stlc-tait?
:::

::: exercise exr:girsn-reach {level=2}
Let $E$ be a set of abstractions, and let $R_E$ be the set of the terms $M \in \mathrm{SN}$ such that no reduction of $M$ ends in a term of $E$.

1. Show that $R_E$ is a candidate.
2. Show that $R_E = \mathrm{N}_0$ when $E$ is the set of all abstractions, and $R_E = \mathrm{SN}$ when $E$ is empty.
3. Find two sets $E$ and $E'$ of abstractions such that $R_E$ and $R_{E'}$ are not contained in each other.
:::

::: exercise exr:girsn-nu {level=2}
Compute $\nu((\lambda x.x\,x)\,((\lambda y.y)\,z))$ by hand, and give a reduction of that length. Then write the longest reduction of the erased $\overline{2}\,\overline{0}$, and say why normal order is shorter. Check both values with `girsn -nu`.
:::

::: exercise exr:girsn-ack-steps {level=2}
`ExampleAckF` gives the steps of $\mathrm{ack}\,\overline{3}\,\overline{n}$ for $n \le 3$. Find the steps for $\mathrm{ack}\,\overline{3}\,\overline{4}$ and for $\mathrm{ack}\,\overline{4}\,\overline{0}$ with `girsn -ack`. Compare the ratio of steps to value along the row $m = 3$, and explain why the computation of $\mathrm{ack}\,\overline{4}\,\overline{1}$ is out of reach.
:::

::: exercise exr:girsn-ack-stlc {level=2}
Try to type the term $G$ of @prop:girsn-ackermann in the simply typed λ-calculus, with $f : N_A \to N_A$ for the numerals $N_A = (A \to A) \to A \to A$ of Chapter 2. Show that $G$ cannot have a type $B \to B$ with $B = N_A \to N_A$, so the iteration $m\,G\,\mathrm{succ}$ has no simple type of this form. Which instance in $\mathrm{ack}$ uses impredicativity?
:::

::: exercise exr:girsn-lean-cr2 {level=2}
Add to the Lean code of @sec:girsn-lean a function `App : T → T → T` and the hypothesis that `Step m m'` gives `Step (App m n) (App m' n)`. Define the arrow `Arrow R S` of @sec:girsn-candidates, and prove CR2 for it when `S` is a candidate. Compile it on your machine with `lake env lean`.
:::

::: exercise exr:girsn-closed {level=2}
This exercise shows why a candidate must contain the variables.

1. Let $S_c$ be the set of the closed terms in SN. Show that $S_c$ satisfies CR1 and CR2, and not CR3.
2. Show that the empty set satisfies CR1 and CR2, and that the set $\emptyset \to \mathrm{SN}$ does not satisfy CR1.
3. Name two steps in the proofs of this chapter that use a variable in a candidate.
:::

::: exercise exr:girsn-adequacy-trace {level=2}
Give a derivation of $\vdash \lambda f.\lambda x.f\,(f\,x) : \mathrm{Nat}$ in the style of Curry. Then follow the proof of @thm:girsn-adequacy on it, as @fig:girsn-adequacy does for $\lambda x.x$: for each judgement, say which case of the proof applies and which fact it gives.
:::

::: exercise exr:girsn-predicative {level=3}
Let System F$_0$ be System F with the rule ${\forall}\mathrm{E}$ restricted to types $C$ that contain no $\forall$. Define sets $\mathrm{Red}_A$ of pure terms by recursion on the number of symbols $\forall$ in $A$ and then on $A$. Let $\mathrm{Red}_X = \mathrm{SN}$, $\mathrm{Red}_{A \to B} = \mathrm{Red}_A \to \mathrm{Red}_B$, and let $\mathrm{Red}_{\forall X.A}$ be the set of the terms that are in $\mathrm{Red}_{A[X := C]}$ for every type $C$ with no $\forall$. Prove with these sets that every term that is typable in System F$_0$ is strongly normalizing. Explain why the definition needs no quantifier over all candidates.
:::

::: exercise exr:girsn-monotone {level=3}
The free occurrences of $X$ in a type have a sign. The occurrence $X$ in the type $X$ is positive. In $A \to B$, the positive occurrences are the negative ones of $A$ and the positive ones of $B$, and the negative occurrences are the positive ones of $A$ and the negative ones of $B$. In $\forall Y.A$ with $Y \ne X$, they are those of $A$. Let $\rho$ and $\rho'$ be valuations that agree except at $X$, with $\rho X \subseteq \rho' X$.

1. Show that $[\![A]\!]\rho \subseteq [\![A]\!]\rho'$ if $X$ has no negative free occurrence in $A$, and that $[\![A]\!]\rho' \subseteq [\![A]\!]\rho$ if $X$ has no positive free occurrence in $A$.
2. Deduce that $[\![\forall Y.(X \to Y) \to Y]\!]\rho$ grows with $\rho X$.
3. Show that for $\rho X = \mathrm{N}_0$ and $\rho' X = \mathrm{SN}$, neither of $[\![X \to X]\!]\rho$ and $[\![X \to X]\!]\rho'$ contains the other.
:::

::: exercise exr:girsn-gallier1990 {level=4 source=gallier1990}
A set $S$ of terms is saturated if $S \subseteq \mathrm{SN}$, if $x\,N_1 \cdots N_k \in S$ for every variable $x$ and all $N_1, \dots, N_k \in \mathrm{SN}$, and if $(\lambda x.P)\,N\,N_1 \cdots N_k \in S$ whenever $P[x := N]\,N_1 \cdots N_k \in S$ and $N \in \mathrm{SN}$. Show that SN is saturated, that the saturated sets are closed under the arrow of @sec:girsn-candidates and under nonempty intersections, and that @lem:girsn-abstraction holds for saturated sets. Conclude that the proof of @thm:girsn-girard works with saturated sets in place of candidates. Is every candidate saturated?
:::
