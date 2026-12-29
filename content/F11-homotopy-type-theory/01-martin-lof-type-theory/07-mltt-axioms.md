---
title: "Axioms and schemes of this volume"
---

This section states the type theory of the volume, once. The later chapters cite this place and do not state it again.

The basis is Martin-Löf type theory with the parts of the sections before: dependent functions and pairs, the finite types, $\mathbb{N}$, $\mathbb{Z}$, identity types and universes. To these, the volume adds one axiom and three schemes of higher inductive types. The proposition universe of F7 and of Lean, with its definitional proof irrelevance, is not a part of the theory (@sec:mltt-judgements).

## The table of the theory

The table gives, for each part of the theory, what holds by a judgement and what holds only up to a path. A judgement holds by computation, and a checker finds it. A statement in the right column needs a proof, which is an element of an identity type.

| Part | What holds judgmentally | What holds only up to a path |
| --- | --- | --- |
| $\Pi$ | $\beta$ and $\eta$ | equality of functions from a homotopy (Chapter 4) |
| $\Sigma$ | the projections of a pair | $\eta$, that is $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, by @prop:mltt-sigma-eta |
| $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $+$, $\mathbb{N}$, $\mathbb{Z}$ | the rules of the eliminator on each constructor | uniqueness of the eliminator |
| $\mathbb{Z}$ | constructors $\mathrm{zero}$, $\mathrm{pos}(n)$ for $n + 1$ and $\mathrm{neg}(n)$ for $-(n + 1)$ | $\mathrm{succ}(\mathrm{pred}(z)) = z$ and $\mathrm{pred}(\mathrm{succ}(z)) = z$ for a variable $z$ |
| Identity types | J on $\mathrm{refl}$ | the groupoid laws that are not on $\mathrm{refl}$ |
| Universes $\mathcal{U}_0 : \mathcal{U}_1 : \cdots$ | written without a decoding map, cumulative | $\mathrm{ua}$, by the axiom |
| Circle | the eliminator on $\mathrm{base}$ | the eliminator on $\mathrm{loop}$ |
| Pushout | the eliminator on $\mathrm{inl}$ and $\mathrm{inr}$ | the eliminator on $\mathrm{glue}$ |
| $n$-truncation, $n \ge -1$ | the eliminator on $\lvert a \rvert_n$ | the term that says that $\lVert A \rVert_n$ is an $n$-type |

We read the table line by line.

**Dependent functions.** The rules $\beta$ and $\eta$ of @eq:mltt-beta-eta are judgements. Let $f, g : \Pi(x : A)\, B(x)$ with a path $f(x) = g(x)$ for each $x : A$. Chapter 2 calls such a family of paths a homotopy. No rule of this section turns a homotopy into a path $f = g$. The principle that does so is function extensionality, which F7 discussed in its Section 11.5. In this volume it is a theorem of Chapter 4, proved from the axiom.

**Dependent pairs.** The rules $\mathrm{pr}_1((a, b)) \equiv a$ and $\mathrm{pr}_2((a, b)) \equiv b$ are judgements, and so is the rule @eq:mltt-sigma-rule of the eliminator. For a variable $w$, the equation $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ is a path, given by @prop:mltt-sigma-eta. The 2013 book makes the same choice [@hottbook2013, Chapter 1, Notes].

**Inductive types.** For $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $A + B$, $\mathbb{N}$ and $\mathbb{Z}$, the eliminator computes on each constructor by a judgement, as in @eq:mltt-nat-rules. Its uniqueness is a path, at each point: two functions with the same equations agree at each $n$, by @prop:mltt-nat-unique. That the two functions are equal as functions needs function extensionality in addition. So $n + 0 \equiv n$ is a judgement, while $0 + n = n$ is a path (@ex:mltt-zero-plus).

**The integers.** The integers have the three constructors of @def:mltt-integers. The functions $\mathrm{succ}$ and $\mathrm{pred}$ compute on each closed integer, such as $\mathrm{neg}(3)$. For a variable $z$, the term $\mathrm{succ}(\mathrm{pred}(z))$ is stuck, since the case of $z$ is not known. The path to $z$ comes from @prop:mltt-int-successor.

**Identity types.** The rule @eq:mltt-j-rule of J on $\mathrm{refl}$ is a judgement. F7 built the groupoid operations by J and proved their laws (@thm:idty-groupoid). A law holds by a judgement only where J meets $\mathrm{refl}$. For example, F7 chose the concatenation $\mathrm{trans}$ with $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ (@prop:idty-trans). The law $\mathrm{trans}(\mathrm{refl}_x, q) = q$ for a variable $q$ is a path. Chapter 2 writes these operations in the notation of the volume.

**Universes.** An element $A : \mathcal{U}_i$ is itself a type, with no decoding map between the two (@sec:mltt-universes). Each universe is in the next one, and each type of $\mathcal{U}_i$ is a type of $\mathcal{U}_{i+1}$. The axiom gives, for each equivalence $e$ between types of $\mathcal{U}_i$, a path $\mathrm{ua}(e)$ in $\mathcal{U}_i$. No rule computes with $\mathrm{ua}$.

**The circle.** Chapter 6 defines the circle, with a point $\mathrm{base}$ and a path $\mathrm{loop} : \mathrm{base} = \mathrm{base}$. A map out of the circle is given by a point $b$ and a loop $\ell$ at $b$. It sends $\mathrm{base}$ to $b$ by a judgement, and it sends $\mathrm{loop}$ to $\ell$ only up to a path.

**Pushouts.** The pushout of a span $A \leftarrow C \to B$, with maps $f : C \to A$ and $g : C \to B$, has two point constructors $\mathrm{inl}$ and $\mathrm{inr}$, and a path $\mathrm{glue}(c) : \mathrm{inl}(f(c)) = \mathrm{inr}(g(c))$ for each $c : C$. The eliminator computes on $\mathrm{inl}(a)$ and $\mathrm{inr}(b)$ by a judgement, and on $\mathrm{glue}(c)$ only up to a path.

**Truncations.** For $n \ge -1$, the $n$-truncation $\lVert A \rVert_n$ has a point $\lvert a \rvert_n$ for each $a : A$, and a constructor that says that $\lVert A \rVert_n$ is an $n$-type. Chapter 5 defines the $n$-types: a $(-1)$-type is a proposition, and a $0$-type is a set. The eliminator computes on $\lvert a \rvert_n$ by a judgement. The constructor of the second kind gives paths, and on them the eliminator computes only up to a path, as for $\mathrm{loop}$ and $\mathrm{glue}$.

## The axiom, the schemes, and what is not assumed

The table is the whole of the rules. Five more facts complete the statement of the theory.

- **Axioms.** There is one axiom: univalence, for each universe $\mathcal{U}_i$. It states that the map from paths $A = B$ in $\mathcal{U}_i$ to equivalences between $A$ and $B$ is an equivalence (@def:idty-univalence). Its inverse is $\mathrm{ua}$. The volume uses the axiom from Chapter 4 on.
- **Function extensionality is a theorem.** Section 4.4 proves it from univalence, for functions between types of any universes. F7 stated this implication without proof (@thm:idty-ua-funext). Chapters 1 to 3 use function extensionality only as a named hypothesis.
- **Schemes.** Three schemes of higher inductive types are used from Chapter 6 on: the circle, the pushout of a span, and the $n$-truncation. Each scheme gives a type in the same universe as its data. Suspensions, spheres, joins, wedges, cofibres and coequalizers are pushouts, and the set quotient is the $0$-truncation of a coequalizer. So the volume needs no general theory of higher inductive types. The point constructors compute by a judgement and the path constructors compute up to a path, as in the 2013 book [@hottbook2013, Chapter 6].
- **Not assumed.** Excluded middle, the axiom of choice and propositional resizing are never used silently. Where one of them matters, it is a hypothesis in the statement. The unrestricted forms of double negation and of choice for all types contradict univalence. Sections 5.8 and 7.2 prove this.
- **Consistency.** The theory has a model in Kan complexes, which are simplicial sets of a special kind. Kapulkin and Lumsdaine wrote out the model of Voevodsky, with univalent universes [@kapulkin2021]. Lumsdaine and Shulman built models of higher inductive types, among them spheres, pushouts and truncations, in suitable model categories, simplicial sets among them [@lumsdaineshulman2020]. We cite these results. No proof of the volume uses them.

A theorem of a later chapter may need more than this. Then its statement names the hypothesis, as the item "Not assumed" requires. Each proof of the volume says which of the axiom and the schemes it uses. Up to Chapter 3, no proof uses either of them.

## A proof without axioms is a program

An axiom is a constant of a type, with no rule of computation. A scheme of a higher inductive type adds path constructors, which also do not compute. Rules without them have a property of computation that F7 called [[canonicity|canonicity]] (@def:tstr-canonicity). Each closed term of $\mathbb{N}$ computes to a numeral $\mathrm{succ}(\cdots \mathrm{succ}(0))$. The 2013 book proves this for its rules without univalence and without higher inductive types [@hottbook2013, Section A.4]. F7 proved it for the calculus of its Chapter 9 (@thm:tstr-canonicity).

So a proof that uses no axiom and no scheme is a program that runs. A closed term $f : \mathbb{N} \to \mathbb{N}$ of this kind computes its values, and a closed proof of $\Sigma(n : \mathbb{N})\, P(n)$ computes a numeral $n$ with a proof of $P(n)$. All the proofs of this chapter are of this kind.

An axiom stops this. Let $X$ be a variable of the universe. The family $\lambda X.\, X$ over $\mathcal{U}_0$ gives a transport along $\mathrm{ua}(e)$, for the exchange $e$ of $\mathbf{2}$. The term $\mathrm{transport}^{\lambda X.\, X}(\mathrm{ua}(e), 0_{\mathbf{2}})$ is a closed term of $\mathbf{2}$. J computes only on $\mathrm{refl}$, and $\mathrm{ua}(e)$ is not $\mathrm{refl}$, so no rule applies. The term is neither $0_{\mathbf{2}}$ nor $1_{\mathbf{2}}$. Chapter 4 proves that it is equal to $1_{\mathbf{2}}$ up to a path. The 2013 book left it open whether such constants can be made to compute and so give back canonicity [@hottbook2013, Section A.4].

Cubical type theory gives an answer of one kind. In it, a path is a map from an abstract interval, univalence and function extensionality are theorems, and transport computes [@cohen2018]. Section 4.9 describes it in words. This volume keeps the rules of the 2013 book.

::: check chk:mltt-axioms

1. For each equation, say whether it holds by a judgement or only up to a path: $\mathrm{pr}_1((a, b))$ and $a$; $w$ and $(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ for a variable $w$; $\mathrm{succ}(\mathrm{pred}(\mathrm{neg}(3)))$ and $\mathrm{neg}(3)$; $\lambda x.\, f(x)$ and $f$.
2. A proof in Chapter 2 needs $f = g$ from a path $f(x) = g(x)$ for each $x$. What must its statement contain?
3. Why is the closed term $\mathrm{transport}^{\lambda X.\, X}(\mathrm{ua}(e), 0_{\mathbf{2}})$ not a counterexample to the consistency of the theory, although it computes to no constructor?
:::
