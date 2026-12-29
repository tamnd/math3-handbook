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

We read the table line by line. For each part we give the formation rule, the constructors, the data of the eliminator, the families into which it goes, and its computation rules. The universe of each type of @sec:mltt-pi-sigma to @sec:mltt-identity is given by the list in @sec:mltt-universes.

**Dependent functions.** For $A : \mathcal{U}_i$ and $B : A \to \mathcal{U}_i$, the type $\Pi(x : A)\, B(x)$ is in $\mathcal{U}_i$. Its elements are made by $\lambda$ and used by application. The rules $\beta$ and $\eta$ of @eq:mltt-beta-eta are judgements. Let $f, g : \Pi(x : A)\, B(x)$ with a path $f(x) = g(x)$ for each $x : A$. Chapter 2 calls such a family of paths a homotopy. No rule of this section turns a homotopy into a path $f = g$. The principle that does so is function extensionality, which F7 discussed in its Section 11.5. In this volume it is a theorem of Chapter 4, proved from the axiom.

**Dependent pairs.** For the same $A$ and $B$, the type $\Sigma(x : A)\, B(x)$ is in $\mathcal{U}_i$, and its constructor makes the pairs $(a, b)$. The eliminator goes into each family $C$ over the Σ-type, with values in any universe. Its data are an element $g(a, b) : C((a, b))$ for each pair. The rules $\mathrm{pr}_1((a, b)) \equiv a$ and $\mathrm{pr}_2((a, b)) \equiv b$ are judgements, and so is the rule @eq:mltt-sigma-rule of the eliminator. For a variable $w$, the equation $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ is a path, given by @prop:mltt-sigma-eta. The 2013 book makes the same choice [@hottbook2013, Chapter 1, Notes].

**Inductive types.** The types $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $\mathbb{N}$ and $\mathbb{Z}$ are in $\mathcal{U}_0$, and $A + B$ is in $\mathcal{U}_i$ when $A$ and $B$ are. Their constructors are those of @sec:mltt-data. Each eliminator goes into each family $C$ over its type, with values in any universe, and its data are one case for each constructor. It computes on each constructor by a judgement, as in @eq:mltt-nat-rules. Its uniqueness is a path, at each point: two functions with the same equations agree at each $n$, by @prop:mltt-nat-unique. That the two functions are equal as functions needs function extensionality in addition. So $n + 0 \equiv n$ is a judgement, while $0 + n = n$ is a path (@ex:mltt-zero-plus).

**The integers.** The integers have the three constructors of @def:mltt-integers. The functions $\mathrm{succ}$ and $\mathrm{pred}$ compute on each closed integer, such as $\mathrm{neg}(3)$. For a variable $z$, the term $\mathrm{succ}(\mathrm{pred}(z))$ is stuck, since the case of $z$ is not known. The path to $z$ comes from @prop:mltt-int-successor.

**Identity types.** For $A : \mathcal{U}_i$ and $a, b : A$, the type $a =_A b$ is in $\mathcal{U}_i$, and its constructor gives $\mathrm{refl}_a : a = a$. The motive $C$ of J is a family over all $x, y : A$ and $p : x = y$, with values in any universe. The data of J are an element $c(x) : C(x, x, \mathrm{refl}_x)$ for each $x : A$. Based path induction is a theorem, not a rule (@thm:mltt-based-induction). The rule @eq:mltt-j-rule of J on $\mathrm{refl}$ is a judgement. F7 built the groupoid operations by J and proved their laws (@thm:idty-groupoid). A law holds by a judgement only where J meets $\mathrm{refl}$. For example, F7 chose the concatenation $\mathrm{trans}$ with $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ (@prop:idty-trans). The law $\mathrm{trans}(\mathrm{refl}_x, q) = q$ for a variable $q$ is a path. Chapter 2 writes these operations in the notation of the volume.

**Universes.** An element $A : \mathcal{U}_i$ is itself a type, with no decoding map between the two (@sec:mltt-universes). Each universe is in the next one, and each type of $\mathcal{U}_i$ is a type of $\mathcal{U}_{i+1}$. The axiom gives, for each equivalence $e$ between types of $\mathcal{U}_i$, a path $\mathrm{ua}(e)$ in $\mathcal{U}_i$. No rule computes with $\mathrm{ua}$. A universe has no eliminator: no rule defines a function on $\mathcal{U}_i$ by cases on its types.

**The circle.** The circle $S^1$ is a type of $\mathcal{U}_0$, with the point constructor $\mathrm{base} : S^1$ and the path constructor $\mathrm{loop} : \mathrm{base} = \mathrm{base}$. Chapter 6 studies it. Let $P$ be a family over the circle, with values in any universe. The eliminator takes a point $b : P(\mathrm{base})$ and a path $\ell : \mathrm{transport}^P(\mathrm{loop}, b) = b$, and gives a function $\Pi(x : S^1)\, P(x)$. It sends $\mathrm{base}$ to $b$ by a judgement, and it sends $\mathrm{loop}$ to $\ell$ only up to a path. For a constant family, the data are a point and a loop at this point.

**Pushouts.** Let $A, B, C : \mathcal{U}_i$, with maps $f : C \to A$ and $g : C \to B$. The pushout of the span $A \leftarrow C \to B$ is a type of $\mathcal{U}_i$. It has two point constructors $\mathrm{inl}$ and $\mathrm{inr}$, and a path $\mathrm{glue}(c) : \mathrm{inl}(f(c)) = \mathrm{inr}(g(c))$ for each $c : C$. Let $P$ be a family over the pushout, with values in any universe. The eliminator takes $h : \Pi(a : A)\, P(\mathrm{inl}(a))$, $k : \Pi(b : B)\, P(\mathrm{inr}(b))$ and, for each $c : C$, a path $\mathrm{transport}^P(\mathrm{glue}(c), h(f(c))) = k(g(c))$. It gives an element of $P(x)$ for each $x$ in the pushout. The eliminator computes on $\mathrm{inl}(a)$ and $\mathrm{inr}(b)$ by a judgement, and on $\mathrm{glue}(c)$ only up to a path.

**Truncations.** The constant $n$ of a truncation is a number with $n \ge -1$, and Chapter 5 defines the $n$-types: a $(-1)$-type is a proposition, and a $0$-type is a set. For $A : \mathcal{U}_i$, the $n$-truncation $\lVert A \rVert_n$ is a type of $\mathcal{U}_i$. It has a point $\lvert a \rvert_n$ for each $a : A$, and a constructor that says that $\lVert A \rVert_n$ is an $n$-type. The eliminator goes only into families $P$ whose types $P(x)$ are all $n$-types, with values in any universe. A proof that each $P(x)$ is an $n$-type is a part of its data. It takes an element of $P(\lvert a \rvert_n)$ for each $a : A$. The restriction is necessary. For $n = -1$, an eliminator into the constant family $\mathbf{2}$ would send $\lvert b \rvert_{-1}$ to $b$, and the two points $\lvert 0_{\mathbf{2}} \rvert_{-1}$ and $\lvert 1_{\mathbf{2}} \rvert_{-1}$ of a proposition are equal. So it would give $0_{\mathbf{2}} = 1_{\mathbf{2}}$, against @prop:mltt-true-false. The eliminator computes on $\lvert a \rvert_n$ by a judgement. The constructor of the second kind gives paths, and on them the eliminator computes only up to a path, as for $\mathrm{loop}$ and $\mathrm{glue}$.

## The axiom, the schemes, and what is not assumed

The rules of @sec:mltt-judgements to @sec:mltt-identity and the table, read as above, are the whole of the rules. Five more facts complete the statement of the theory.

- **Axioms.** There is one axiom: univalence, for each universe $\mathcal{U}_i$. It states that the map from paths $A = B$ in $\mathcal{U}_i$ to equivalences between $A$ and $B$ is an equivalence (@def:idty-univalence). Its inverse is $\mathrm{ua}$. The volume uses the axiom from Chapter 4 on.
- **Function extensionality is a theorem.** Section 4.4 proves it from univalence, for functions between types of any universes. F7 stated this implication without proof (@thm:idty-ua-funext). Chapters 1 to 3 use function extensionality only as a named hypothesis.
- **Schemes.** Three schemes of higher inductive types are used from Chapter 6 on: the circle, the pushout of a span, and the $n$-truncation. Each scheme gives a type in the same universe as its data. Suspensions, spheres, joins, wedges, cofibres and coequalizers are pushouts, and the set quotient is the $0$-truncation of a coequalizer. So the volume needs no general theory of higher inductive types. The point constructors compute by a judgement and the path constructors compute up to a path, as in the 2013 book [@hottbook2013, Chapter 6].
- **Not assumed.** Excluded middle, the axiom of choice and propositional resizing are never used silently. Where one of them matters, it is a hypothesis in the statement. The unrestricted forms of double negation and of choice for all types contradict univalence. Sections 5.8 and 7.2 prove this.
- **Consistency.** The published models cover parts of the theory. Kapulkin and Lumsdaine wrote out the model of Voevodsky in Kan complexes, which are simplicial sets of a special kind. It has one univalent universe, and they expect that the method also gives a tower of universes [@kapulkin2021]. Lumsdaine and Shulman built models of higher inductive types, among them spheres, pushouts and truncations, in suitable model categories, simplicial sets among them [@lumsdaineshulman2020]. Their type theory has no universes, and their method does not show that a universe is closed under these types. This volume assumes this closure in its schemes. We cite these results. No proof of the volume uses them.

A theorem of a later chapter may need more than this. Then its statement names the hypothesis, as the item "Not assumed" requires. Each proof of the volume says which of the axiom and the schemes it uses. Up to Chapter 3, no proof uses either of them.

## A proof without axioms is a program

An axiom is a constant of a type, with no rule of computation. A scheme of a higher inductive type adds path constructors, which also do not compute. Rules without them have a property of computation that F7 called [[canonicity|canonicity]] (@def:tstr-canonicity). Each closed term of $\mathbb{N}$ computes to a numeral $\mathrm{succ}(\cdots \mathrm{succ}(0))$. The 2013 book proves this for its rules without univalence and without higher inductive types [@hottbook2013, Section A.4]. F7 proved it for the calculus of its Chapter 9 (@thm:tstr-canonicity).

So a proof that uses no axiom and no scheme is a program that runs. A closed term $f : \mathbb{N} \to \mathbb{N}$ of this kind computes its values, and a closed proof of $\Sigma(n : \mathbb{N})\, P(n)$ computes a numeral $n$ with a proof of $P(n)$. All the proofs of this chapter are of this kind.

An axiom stops this. Let $X$ be a variable of the universe. The family $\lambda X.\, X$ over $\mathcal{U}_0$ gives a transport along $\mathrm{ua}(e)$, for the exchange $e$ of $\mathbf{2}$. The term $\mathrm{transport}^{\lambda X.\, X}(\mathrm{ua}(e), 0_{\mathbf{2}})$ is a closed term of $\mathbf{2}$. J computes only on $\mathrm{refl}$, and $\mathrm{ua}(e)$ is not $\mathrm{refl}$, so no rule applies. The term is judgmentally equal to neither $0_{\mathbf{2}}$ nor $1_{\mathbf{2}}$. Chapter 4 proves that it is equal to $1_{\mathbf{2}}$ up to a path. The 2013 book left it open whether such constants can be made to compute and so give back canonicity [@hottbook2013, Section A.4].

Cubical type theory gives an answer of one kind. In it, a path is a map from an abstract interval, univalence and function extensionality are theorems, and transport computes [@cohen2018]. Section 4.9 describes it in words. This volume keeps the rules of the 2013 book.

::: check chk:mltt-axioms

1. For each equation, say whether it holds by a judgement or only up to a path: $\mathrm{pr}_1((a, b))$ and $a$; $w$ and $(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ for a variable $w$; $\mathrm{succ}(\mathrm{pred}(\mathrm{neg}(3)))$ and $\mathrm{neg}(3)$; $\lambda x.\, f(x)$ and $f$.
2. A proof in Chapter 2 needs $f = g$ from a path $f(x) = g(x)$ for each $x$. What must its statement contain?
3. Why is the closed term $\mathrm{transport}^{\lambda X.\, X}(\mathrm{ua}(e), 0_{\mathbf{2}})$ not a counterexample to the consistency of the theory, although it computes to no constructor?
:::
