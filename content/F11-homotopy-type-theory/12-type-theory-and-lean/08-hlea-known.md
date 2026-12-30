---
title: Other systems, and a map of the volume
---

Lean 4 cannot take the theorems of this book as they stand. Other programs can, and some people work with such theorems inside Lean in other ways. This section lists them, and then looks back at the axioms of the whole volume. The dates matter here: we opened each library on 29 or 30 December 2026.

## Programs that check this type theory

Each of these libraries has an identity type with possibly many elements.

1. *Lean 2* had a second mode with no proof irrelevant universe. Van Doorn, von Raumer and Buchholtz describe its library, which is built for synthetic homotopy theory [@vandoornvonraumerbuchholtz2017]. Its only primitive higher inductive types are quotients and truncations. Lean 2 is no longer developed.
2. *Rocq*, the program that was called Coq, has two large libraries. The HoTT library contains univalence, higher inductive types and much synthetic homotopy theory [@baueretal2017; @coqhott2026]. UniMath starts from univalence and builds mathematics on it, such as the Rezk completion of Chapter 11 [@unimath2026].
3. *Agda* can be asked to check a file without axiom K. The library agda-unimath uses this and assumes univalence as an axiom [@agdaunimath2026].
4. *Cubical Agda* changes the rules. A path is a function on an interval, univalence is a theorem, and transport along $\mathrm{ua}(e)$ computes [@vezzosimortbergabel2021]. So there is no axiom on which a program can get stuck. This book used the older rules, where $\mathrm{ua}$ is a constant with no computation rule.

## Work inside Lean

A library for homotopy type theory in Lean 3 or Lean 4 must avoid the step `Ident.ofEq` of @sec:hlea-sets. The library hott3 for Lean 3 and the library Ground Zero for Lean 4 do this in the same way [@hott3lean2020; @groundzero2026]. They use an identity type in `Type`, and a program looks through each proof and rejects it if it eliminates a proposition into data. Univalence is an axiom there. With all the rules of Lean this axiom is false, by @prop:hlea-own-identity. So all trust rests on that check. The authors of hott3 call its consistency a conjecture.

The other way treats the type theory as an object of study. HoTTLean defines the syntax of a type theory with Π-types, Σ-types and identity types in Lean 4, and it interprets this syntax in groupoids [@hottlean2026]. On 30 December 2026 it had no higher inductive types, and its authors call it work in progress. Here nothing clashes with proof irrelevance, since the identity type is a piece of syntax and a set of arrows, and not the `Eq` of Lean.

## A map of the volume

How much does each theorem of this book assume? @fig:hlea-volume places the main results by the axioms of their proofs. Each proof uses the rules for the types that occur in its statement, and the rules for higher inductive types are among them from Chapter 6 on.

::: figure fig:hlea-volume {fig=f11-hlea-volume width=0.98}
The main results of Chapters 1 to 11, sorted by the axioms that their proofs use. The first column needs the rules of type theory and no axiom. The second needs function extensionality. The third needs univalence for one or two universes, and most of its proofs use function extensionality too.
:::

These are the theorems behind the names, from the left column to the right one.

- *No axiom.* These are @thm:mltt-based-induction, @thm:mltt-choice-map, @thm:pths-sigma-paths, @thm:pths-eckmann-hilton, @thm:eqvt-contractible-fibres, @thm:eqvt-fundamental-identity, @thm:ntyp-hedberg and @thm:hits-circle-suspension. The principle of @thm:sipr-principle belongs here too: it assumes that a category is univalent, and it uses no axiom.
- *Function extensionality.* These are @thm:uafe-equivalence-property, @thm:ntyp-closure in its parts on Π-types, @thm:hits-circle-universal, @thm:hits-pushout-universal and @thm:trnc-join-connectivity.
- *Univalence.* These are @thm:uafe-funext, @prop:uafe-universe-not-set, @thm:ntyp-type-of-types, @prop:hits-loop-nontrivial, @thm:hits-flattening, @thm:trnc-image-factorization, @thm:trnc-quotient-effective, @thm:scir-loops, @thm:scir-bouquet, @thm:hfib-coverings, @thm:hfib-long-exact, @thm:hfib-hopf, @thm:freu-freudenthal, @thm:freu-spheres and @cor:sipr-groups.

The pattern has a reason. Read the rules of this book in Lean, with `Ident` as the identity type. Then every type is a set. The rules of Chapters 1 and 2 hold, with one exception that we name below. Function extensionality holds too, and the rules of Chapters 6 and 7 hold in a collapsed form.

- *The circle.* Read it as `Unit`, with `base := ()` and `loop := refl`. For a family $P$ over `Unit` and $b : P(\mathrm{base})$, the function with the value $b$ gives circle induction. Its rule for $\mathrm{loop}$ asks for a path between two elements of one type `Ident x y`, so it holds by @prop:hlea-own-identity and `Ident.ofEq`.
- *Pushouts.* Read them as the quotients of @exr:hlea-set-pushout. The induction principle is that of the quotient, `Quot.rec`. It asks for the condition on $\mathrm{glue}$ as an equation `Eq` along `Quot.sound`, for each related pair. The given paths yield these equations by `Ident.toEq`, since transport along `Ident.ofEq h` agrees with transport along `h`. On a class `Quot.mk` it computes by definition, so the rules for $\mathrm{inl}$ and $\mathrm{inr}$ stay judgements. The rule for $\mathrm{glue}$ holds as for the circle. Suspensions, joins and coequalizers are pushouts.
- *Truncations.* For $n \ge 0$ read $\lVert A \rVert_n$ as $A$, which is a set and so an $n$-type. Read $\lVert A \rVert_{-1}$ as the quotient of $A$ by the relation that always holds. Any two of its elements are equal, by `Quot.ind` and `Quot.sound`, so it is a proposition. Here `Quot.rec` asks that certain elements of a type $P(z)$ are equal. They are, since the rule is for families of propositions.

The exception is about universes. In this book they are cumulative: a type of $\mathcal{U}_0$ is also a type of $\mathcal{U}_1$ (@sec:mltt-universes). In Lean a type `A : Type` is not a type of `Type 1`, and `ULift A` is a new type. So a proof that uses cumulativity, as Chapter 5 does for excluded middle, need not be a proof in Lean as it stands. About such proofs this reading says nothing.

Now take a proof that uses only function extensionality and the rules of Chapters 1, 2, 6 and 7 without cumulativity. Read in Lean, it is a proof there. So it cannot show that some loop is different from $\mathrm{refl}$, by @prop:hlea-own-identity, unless Lean itself has a contradiction.

In this book each theorem that finds such a loop uses univalence. The code of the circle in Chapter 8 is a family of types that turns by $\mathrm{succ}$, and univalence makes the turn a path. This family gives $\pi_1(S^1) \cong \mathbb{Z}$. From this group the Hopf fibration gives $\pi_2(S^2) \cong \mathbb{Z}$, and then the theorem of Freudenthal gives the groups $\pi_n(S^n)$ for $n \ge 3$.

## What you can prove now, and what is open

You can compute $\pi_1$ of the circle and of a bouquet of circles, $\pi_3(S^2)$ and $\pi_n(S^n)$, and each step goes back to rules that you know. You can prove that equivalent types share all their properties, and that isomorphic groups are equal. You can also say what such a proof assumes, and why Lean does not accept it as it stands.

What does such a theorem say about the spaces of topology? The simplicial model turns a proof with one univalent universe into a theorem on Kan complexes [@kapulkin2021]. The types of Chapter 6 and more universes ask for further work, such as [@lumsdaineshulman2020]. All this speaks about one kind of model. A much stronger conjecture says that the type theory is the internal language of all elementary $\infty$-toposes. These are higher categories that behave like the category of spaces. As of December 2026 there are three preprints that claim a proof, and one of them reports a formalization in Lean. None is refereed [@maruyama2026; @petrowitsch2026; @maruyamaseya2026].

A second question is closer to this book. We proved in @thm:scir-bouquet that the bouquet of circles over a set with decidable equality is a $1$-type. For a general set the question was left open in the literature until the preprint named in @sec:scir-classical, which is not refereed. And the groups $\pi_k(S^n)$ above the stable range follow no simple pattern that is known, in type theory or in topology. @fig:freu-table shows the first of them.

::: check chk:hlea-known

1. Why must a library with an identity type in `Type` still check its proofs in Lean 4?
2. Which column of @fig:hlea-volume holds the theorem that $S^1$ is the suspension of $\mathbf{2}$, and which one holds the theorem that $\mathrm{loop}$ is not $\mathrm{refl}$?
3. Is a theorem in the first column true in Lean when its types are read as in @sec:hlea-sets? Test this on Hedberg's theorem.
:::
