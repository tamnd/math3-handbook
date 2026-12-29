---
title: "Propositions as types"
---

F4 read a proposition as a type and a proof as an element of it (@sec:typ-propositions). This is the reading of [[propositions-as-types|propositions as types]]. This section gives the dictionary in the theory of the volume and proves two statements with it. Neither proof uses an axiom.

## The dictionary

To prove a statement is to give an element of the type that the dictionary assigns to it. Define the negation of a type by

$$ \neg A := (A \to \mathbf{0}). $$

So a proof of $\neg A$ is a function that turns each element of $A$ into an element of the empty type. The eliminator of $\mathbf{0}$ then gives an element of any type, so from $a : A$ and $u : \neg A$ we get anything.

| Statement | Type |
| --- | --- |
| $A$ and $B$ | $A \times B$ |
| $A$ or $B$ | $A + B$ |
| if $A$, then $B$ | $A \to B$ |
| $A$ if and only if $B$ | $(A \to B) \times (B \to A)$ |
| not $A$ | $\neg A$, that is $A \to \mathbf{0}$ |
| for all $x : A$, $P(x)$ | $\Pi(x : A)\, P(x)$ |
| there is $x : A$ with $P(x)$ | $\Sigma(x : A)\, P(x)$ |
| true | $\mathbf{1}$ |
| false | $\mathbf{0}$ |
| $a$ is equal to $b$ | $a = b$ |

The rules of the types are the rules of the logic. A proof of $A \times B$ is a pair of proofs. A proof of $A + B$ is a proof of one side, with the information of which side. A proof of $A \to B$ turns proofs of $A$ into proofs of $B$. A proof of $\Pi(x : A)\, P(x)$ gives a proof of $P(x)$ for each $x$. A proof of $\Sigma(x : A)\, P(x)$ is a pair $(a, u)$ of a point $a$ and a proof $u : P(a)$.

The last line is the reading of this volume, with the identity type of @sec:mltt-identity. Its elements are the paths of the later chapters.

The line for "there is" deserves a remark. An element of $\Sigma(x : A)\, P(x)$ contains its point: $\mathrm{pr}_1$ takes it out. So "there is" in the dictionary is existence with data. In Lean, the existential quantifier is a proposition, and no function on its proofs gives back the point of each proof (@prop:univ-exists-truncated). The two readings give different theorems, as the next result shows.

::: example ex:mltt-larger-number (A larger number for each number)
The statement "for each $n : \mathbb{N}$ there is a larger $m$" needs an order. Define $(n < m) := \Sigma(k : \mathbb{N})\, (n + \mathrm{succ}(k) = m)$. The statement becomes the type $\Pi(n : \mathbb{N})\, \Sigma(m : \mathbb{N})\, (n < m)$. By @eq:mltt-nat-rules, $n + \mathrm{succ}(0) \equiv \mathrm{succ}(n + 0) \equiv \mathrm{succ}(n)$, so $\mathrm{refl}_{\mathrm{succ}(n)} : n + \mathrm{succ}(0) = \mathrm{succ}(n)$ by the conversion rule. So

$$ \lambda n.\, (\mathrm{succ}(n), (0, \mathrm{refl}_{\mathrm{succ}(n)})) : \Pi(n : \mathbb{N})\, \Sigma(m : \mathbb{N})\, (n < m). $$

The proof contains the function that picks the larger number: at $n$, the first projection of the proof is $\mathrm{succ}(n)$. The theorem below makes this a general fact.
:::

## The choice map

Let $A$ be a type, $B$ a family over $A$, and $R(x, y)$ a family of types for $x : A$ and $y : B(x)$. A proof of "for each $x$ there is a $y$ with $R(x, y)$" gives a function that chooses $y$ from $x$. This is **type-theoretic choice**.

::: theorem thm:mltt-choice-map (Type-theoretic choice) {lean="none: a statement about the Σ-types of the type theory of the volume; the Lean file of the volume is not yet written"}
There are maps

$$ \begin{aligned} \mathrm{ac} &: \textstyle\prod_{x : A} \sum_{y : B(x)} R(x, y) \to \sum_{f : \prod_{x : A} B(x)} \prod_{x : A} R(x, f(x)), \\ \mathrm{back} &: \textstyle\sum_{f : \prod_{x : A} B(x)} \prod_{x : A} R(x, f(x)) \to \prod_{x : A} \sum_{y : B(x)} R(x, y), \end{aligned} $$

with a path $\mathrm{ac}(\mathrm{back}(w)) = w$ for each $w$, and a path $\mathrm{back}(\mathrm{ac}(g))(x) = g(x)$ for each $g$ and each $x : A$. The proof uses no axiom.
:::

The proof plan is short. A function $g$ gives a pair $g(x)$ at each $x$. Its first projections form the choice function, and its second projections form the proof that the choice is good. The other map puts the two parts back together. The two composites compute by β, η and the projections, up to the η-rule of pairs, which is a path.

::: proof
For $g : \Pi(x : A)\, \Sigma(y : B(x))\, R(x, y)$, put $f_g := \lambda x.\, \mathrm{pr}_1(g(x))$ and $\mathrm{ac}(g) := (f_g, \lambda x.\, \mathrm{pr}_2(g(x)))$. Check the type of the second part. By the rule of $\mathrm{pr}_2$, $\mathrm{pr}_2(g(x)) : R(x, \mathrm{pr}_1(g(x)))$. By β, $f_g(x) \equiv \mathrm{pr}_1(g(x))$. So $\mathrm{pr}_2(g(x)) : R(x, f_g(x))$ by the conversion rule, and $\lambda x.\, \mathrm{pr}_2(g(x)) : \Pi(x : A)\, R(x, f_g(x))$.

For $w$ in the Σ-type, put $\mathrm{back}(w) := \lambda x.\, (\mathrm{pr}_1(w)(x), \mathrm{pr}_2(w)(x))$. Here $\mathrm{pr}_2(w)(x) : R(x, \mathrm{pr}_1(w)(x))$, so the pair is an element of $\Sigma(y : B(x))\, R(x, y)$.

First composite. By β and the rules of the projections,

$$ \begin{aligned} \mathrm{ac}(\mathrm{back}(w)) &\equiv (\lambda x.\, \mathrm{pr}_1(w)(x),\ \lambda x.\, \mathrm{pr}_2(w)(x)) \\ &\equiv (\mathrm{pr}_1(w), \mathrm{pr}_2(w)) \quad \text{by } \eta \text{ for } \Pi. \end{aligned} $$

By @prop:mltt-sigma-eta there is a path $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$. Its reverse, by the symmetry of @sec:mltt-identity, is a path $\mathrm{ac}(\mathrm{back}(w)) = w$.

Second composite. Fix $g$ and $x : A$. By β twice and the rules of the projections,

$$ \mathrm{back}(\mathrm{ac}(g))(x) \equiv (\mathrm{pr}_1(g(x)), \mathrm{pr}_2(g(x))). $$

By @prop:mltt-sigma-eta for the element $g(x)$, and symmetry, this is equal to $g(x)$.

Each step is a rule of @sec:mltt-pi-sigma, the proposition of @sec:mltt-identity, or symmetry, which J proves. So no axiom is used.
:::

The second composite agrees with the identity at each point. To turn this into $\mathrm{back}(\mathrm{ac}(g)) = g$ needs function extensionality. Section 4.4 proves function extensionality, and Section 4.6 then makes the two maps an equivalence of types.

The name "choice" can mislead. The axiom of choice of set theory gives a choice function where only the existence of some $y$ is known. Here the hypothesis $g$ already gives a $y$ for each $x$, so nothing is chosen. In Lean the hypothesis would be a proof of a proposition with the existential quantifier, which hides its witness. There the same step needs the axiom of choice of Lean, which F7 studied with the theorem of [[diaconescu-theorem|Diaconescu]] (@thm:lkern-diaconescu).

## Double negation of excluded middle

Excluded middle for a type $A$ is the type $A + \neg A$. The dictionary does not prove it for all types at once, and with univalence this general form is false (Section 5.8). But for each single type $A$, the negation of $A + \neg A$ is false.

::: proposition prop:mltt-double-negation (Excluded middle is not refutable) {lean="none: a statement about the type theory of the volume; the Lean file of the volume is not yet written"}
For every type $A$, the type $\neg \neg (A + \neg A)$ has an element:

$$ \lambda h.\, h(\mathrm{inr}(\lambda a.\, h(\mathrm{inl}(a)))) : ((A + \neg A) \to \mathbf{0}) \to \mathbf{0}. $$

The proof uses no axiom.
:::

::: proof
Let $h : (A + \neg A) \to \mathbf{0}$. For $a : A$, $\mathrm{inl}(a) : A + \neg A$, so $h(\mathrm{inl}(a)) : \mathbf{0}$. Hence $\lambda a.\, h(\mathrm{inl}(a)) : A \to \mathbf{0}$, which is $\neg A$ by the definition of $\neg$. Then $\mathrm{inr}(\lambda a.\, h(\mathrm{inl}(a))) : A + \neg A$, and $h$ applied to it is an element of $\mathbf{0}$. The rule of λ gives the element of $((A + \neg A) \to \mathbf{0}) \to \mathbf{0}$, which is $\neg \neg (A + \neg A)$. The term uses only the rules of $\Pi$ and $+$.
:::

In words: a refutation $h$ of excluded middle refutes $A$, since from $a$ it builds $\mathrm{inl}(a)$. That refutation of $A$ is itself a proof of the right side, $\mathrm{inr}$, which $h$ also refutes.

The step from $\neg\neg B$ to $B$ is not available in general. A function $\Pi(A : \mathcal{U})\, (\neg \neg A \to A)$ contradicts univalence, as Section 5.8 proves with the exchange of $\mathbf{2}$. So $\Pi(A : \mathcal{U})\, (A + \neg A)$ contradicts it too, since from $A + \neg A$ we get $\neg \neg A \to A$ by the eliminator of $+$ and of $\mathbf{0}$.

## What the dictionary loses

The dictionary reads every type as a proposition, and this has two costs.

- **Proofs carry information.** The type $\mathbf{2}$ has two elements, so as a proposition it has two different proofs. The statement "$A$ or $B$" holds by a proof that says which side holds. The statement "there is $x$" holds by a proof that names $x$. A mathematician who says "there is" often means less than this.
- **Some statements become too strong.** Take a function $f : A \to B$ and read "$f$ is onto" as $\Pi(y : B)\, \Sigma(x : A)\, (f(x) = y)$. By @thm:mltt-choice-map, this gives a function $s : B \to A$ with $f(s(y)) = y$ for each $y$, a section of $f$. In set theory, the statement that every onto map has a section is the axiom of choice. The dictionary has made "onto" mean "has a section".

Chapter 5 defines the types that behave like propositions: any two of their elements are equal. Chapter 7 then adds a second word for existence. The propositional truncation $\lVert A \rVert$ forgets which element of $A$ was given. "There is merely an $x$ with $P(x)$" is the type $\lVert \Sigma(x : A)\, P(x) \rVert$, and "merely $A$ or $B$" is $\lVert A + B \rVert$. With these words, the axiom of choice is a hypothesis with real content, and the volume never assumes it silently (@sec:mltt-axioms).

::: check chk:mltt-logic

1. Write the type of "for each $n : \mathbb{N}$ there is $m : \mathbb{N}$ with $m + m = n$ or $m + m + 1 = n$". What does a proof of it give?
2. Give an element of $A \to \neg \neg A$ for every type $A$.
3. In the proof of @thm:mltt-choice-map, which rule makes the second part of $\mathrm{ac}(g)$ well typed, and which part of the proof needs a path and not a judgement?
:::
