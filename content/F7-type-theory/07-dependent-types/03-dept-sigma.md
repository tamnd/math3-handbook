---
title: "Σ-types"
---

A vector of some length is a pair of a number $n$ and a vector of the type $\mathrm{Vec}\,n$. The product $A \times B$ cannot express this, since its second type is fixed. The Σ-type is the product with a dependent second part.

::: definition def:dept-sigma (Σ-type)
Let $\Gamma \vdash A : \mathrm{Type}$ and $\Gamma, x : A \vdash B : \mathrm{Type}$. The **Σ-type** $\Sigma x{:}A.B$ is the type of the pairs $(a, b)$ with $a : A$ and $b : B[x := a]$. Its rules are
$$ \dfrac{\Gamma \vdash A : \mathrm{Type} \quad \Gamma, x : A \vdash B : \mathrm{Type}}{\Gamma \vdash \Sigma x{:}A.B : \mathrm{Type}}\ \Sigma\mathrm{F} \qquad \dfrac{\Gamma \vdash a : A \quad \Gamma \vdash b : B[x := a]}{\Gamma \vdash (a, b) : \Sigma x{:}A.B}\ \Sigma\mathrm{I} $$
$$ \dfrac{\Gamma \vdash p : \Sigma x{:}A.B}{\Gamma \vdash \mathrm{fst}\,p : A}\ \Sigma\mathrm{E}_1 \qquad \dfrac{\Gamma \vdash p : \Sigma x{:}A.B}{\Gamma \vdash \mathrm{snd}\,p : B[x := \mathrm{fst}\,p]}\ \Sigma\mathrm{E}_2 $$
with the computation rules $\mathrm{fst}\,(a, b) \to a$ and $\mathrm{snd}\,(a, b) \to b$. The dependent eliminator is the rule
$$ \dfrac{\Gamma, z : \Sigma x{:}A.B \vdash C : \mathrm{Type} \quad \Gamma, x : A, y : B \vdash c : C[z := (x, y)] \quad \Gamma \vdash p : \Sigma x{:}A.B}{\Gamma \vdash \mathrm{rec}_{z.C}(x.y.c,\ p) : C[z := p]}\ \Sigma\mathrm{E} $$
with the computation rule $\mathrm{rec}_{z.C}(x.y.c,\ (a, b)) \to c[x := a, y := b]$. In $\mathrm{rec}_{z.C}(x.y.c,\ p)$ the variable $z$ is bound in $C$, and $x, y$ are bound in $c$.
:::

::: lean def:dept-sigma
:::

When $x$ is not free in $B$, the Σ-type is the product $A \times B$. The type of the second projection uses the first. For $p : \Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$, $\mathrm{snd}\,p : \mathrm{Vec}\,(\mathrm{fst}\,p)$. @fig:dept-sigma draws a Σ-type as a family of types.

::: figure fig:dept-sigma {fig=f7-dept-sigma width=1.0}
The Σ-type $(n : \mathrm{Nat}) \times \mathrm{Fin}\,(n + 1)$ as a family of fibers over $\mathrm{Nat}$. Over each $n$ stands the type $\mathrm{Fin}\,(n + 1)$, drawn as a column of its $n + 1$ terms. A term of the Σ-type is a point of one column: the pair $(3, 2)$ lies in the column over $3$, and $\mathrm{fst}$ goes down to its base point.
:::

The eliminator $\Sigma\mathrm{E}$ defines a function on all pairs by its value on $(x, y)$, with a type $C$ that can depend on the pair.

::: proposition prop:dept-projections (Projections from the eliminator)
In a system with $\Sigma\mathrm{F}$, $\Sigma\mathrm{I}$ and $\Sigma\mathrm{E}$, define
$$ \mathrm{fst}\,p := \mathrm{rec}_{z.A}(x.y.x,\ p), \qquad \mathrm{snd}\,p := \mathrm{rec}_{z.B[x := \mathrm{fst}\,z]}(x.y.y,\ p). $$
Then the rules $\Sigma\mathrm{E}_1$ and $\Sigma\mathrm{E}_2$ hold, and so do their computation rules.
:::

::: proof
For $\mathrm{fst}$ take $C = A$. The premise for $c$ is $\Gamma, x : A, y : B \vdash x : A$, and the conclusion is $\mathrm{fst}\,p : A$, and $\mathrm{fst}\,(a, b) = \mathrm{rec}_{z.A}(x.y.x,\ (a, b)) \to x[x := a, y := b] = a$.

For $\mathrm{snd}$ take $C = B[x := \mathrm{fst}\,z]$. The premise for $c$ asks for $y : B[x := \mathrm{fst}\,(x, y)]$, and $\mathrm{fst}\,(x, y)$ computes to $x$, so this type is equal up to computation to $B$. The conclusion is $\mathrm{snd}\,p : B[x := \mathrm{fst}\,p]$, and $\mathrm{snd}\,(a, b)$ computes to $b$ in the same way.
:::

::: lean prop:dept-projections
:::

The converse needs the η-rule: $p$ equals $(\mathrm{fst}\,p, \mathrm{snd}\,p)$ up to computation (@exr:dept-elim-from-proj). A Σ-type with the projections, or with the dependent eliminator, is the strong sum.

Under propositions as types, a term of $\Sigma x{:}A.\,P\,x$ is a proof that there is an $x$ with $P\,x$, and $\mathrm{fst}$ returns its witness. The weak sum has only the eliminator with a type $C$ in which $z$ is not free. With $C := A$ it still gives $\mathrm{fst}$, but it gives no $\mathrm{snd}$.

Lean has four Σ-types, which differ in the sorts of their two parts:

```lean
example : (n : Nat) × Vector Nat n := ⟨2, #v[0, 0]⟩
example : (n : Nat) ×' Vector Nat n := ⟨2, #v[0, 0]⟩
example : { n : Nat // n > 2 } := ⟨3, by decide⟩
example : ∃ n : Nat, n > 2 := ⟨3, by decide⟩
example (h : ∃ n : Nat, n > 2) : ∃ n : Nat, n > 1 :=
  h.elim fun n hn => ⟨n, by omega⟩
```

`Sigma` has its parts in universes `Type u` and `Type v`, `PSigma` has parts in any sort, `Subtype` pairs a term with a proof about it, and `Exists` is itself a proposition. The first three are strong sums. `Exists` is weaker than a weak sum: `Exists.elim` gives only proofs of propositions, so not even the witness comes out.

::: proposition prop:dept-exists (Exists has no first projection)
In Lean there is no function `w : (∃ n : Nat, True) → Nat` such that `w ⟨n, trivial⟩ = n` for each `n : Nat`.
:::

::: proof
In Lean any two proofs of a proposition are equal (@prop:typ-proof-irrelevance), so the proofs `⟨0, trivial⟩` and `⟨1, trivial⟩` of `∃ n : Nat, True` are equal. If `w` existed, then `0 = w ⟨0, trivial⟩ = w ⟨1, trivial⟩ = 1`, but `0 ≠ 1` in `Nat`.
:::

::: lean prop:dept-exists
:::

A `match` that returns the witness as a number fails: the recursor `Exists.casesOn` can only eliminate into `Prop` (@exr:dept-exists-snd).

::: check chk:dept-sigma
1. What are the types of the two projections of $(\mathrm{zero}, \mathrm{nil})$ in $\Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$?
2. Which of `Sigma`, `PSigma`, `Subtype` and `Exists` allow a proposition as the type of the first part?
:::
