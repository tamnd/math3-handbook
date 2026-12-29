---
title: Dependent functions and pairs
---

Two type formers carry most of the weight of the theory. A dependent function gives, for each $x : A$, an element of a type $B(x)$ that may change with $x$. A dependent pair is an element $a : A$ together with an element of $B(a)$. F7 gave both (@def:dept-pi, @def:dept-sigma). This section fixes the forms that the volume uses, and it adds one rule to those of F7: the η-rule for functions.

## Dependent functions

Let $A$ be a type and $B(x)$ a family of types over $A$. The type of *dependent functions* is $\prod_{x : A} B(x)$, in running text $\Pi(x : A)\, B(x)$. An element is made by λ-abstraction, and it is used by application:

$$ \dfrac{\Gamma, x : A \vdash b : B(x)}{\Gamma \vdash \lambda x.\, b : \prod_{x : A} B(x)} \qquad \dfrac{\Gamma \vdash f : \prod_{x : A} B(x) \quad \Gamma \vdash a : A}{\Gamma \vdash f(a) : B(a)} $$

The two computation rules are the β-rule and the η-rule:

$$ (\lambda x.\, b)(a) \equiv b[x := a], \qquad f \equiv \lambda x.\, f(x). $$ {#eq:mltt-beta-eta}

The β-rule says how a function made by λ computes. The η-rule says that each function is made by λ, up to judgmental equality. F7 has the β-rule but not the η-rule (@def:dept-conversion). Here both are judgements, as in the 2013 book [@hottbook2013, Section 1.4]. When $B$ does not depend on $x$, we write $A \to B := \Pi(x : A)\, B$, the *function type*. A function of two arguments is a function that returns a function, and we write $f(a, b)$ for $f(a)(b)$.

## Dependent pairs

The type of *dependent pairs* is $\sum_{x : A} B(x)$, in running text $\Sigma(x : A)\, B(x)$. Its elements are made by pairing: from $a : A$ and $b : B(a)$ we get $(a, b) : \Sigma(x : A)\, B(x)$. The type of the second component depends on the first one. @fig:mltt-sigma draws the idea. The base type $A$ is a line, the family puts a fiber $B(x)$ above each point, and a pair is a point of one fiber.

::: figure fig:mltt-sigma {fig=f11-mltt-sigma width=1.0}
Two pictures of a Σ-type. On the left the base $A$ is a line, the family $B$ puts a vertical fiber $B(x)$ above each point $x$, and the pair $(a, b)$ is a point in the fiber above $a$. The first projection sends it down to $a$. On the right the base is $\mathrm{Fin}(4)$ and the fiber above $x$ is $\mathrm{Fin}(x)$, so the fibers have $0$, $1$, $2$ and $3$ points. The Σ-type has $0 + 1 + 2 + 3 = 6$ elements, and the pair $(3, 1)$ is marked.
:::

A pair is used by its eliminator, which says: to prove a statement about each element of a Σ-type, it is enough to prove it for each pair. Let $C(w)$ be a family over $\Sigma(x : A)\, B(x)$, and let

$$ g : \prod_{x : A} \prod_{y : B(x)} C((x, y)). $$

Then $\mathrm{ind}_{\Sigma}(C, g) : \Pi(w : \Sigma(x : A)\, B(x))\, C(w)$, with the computation rule

$$ \mathrm{ind}_{\Sigma}(C, g, (a, b)) \equiv g(a, b). $$ {#eq:mltt-sigma-rule}

This is the dependent eliminator of F7, with the case written as a function. The two projections are special cases of it, as in @prop:dept-projections:

$$ \begin{aligned} \mathrm{pr}_1(w) &:= \mathrm{ind}_{\Sigma}(\lambda w.\, A,\ \lambda x\, y.\, x,\ w) : A, \\ \mathrm{pr}_2(w) &:= \mathrm{ind}_{\Sigma}(\lambda w.\, B(\mathrm{pr}_1(w)),\ \lambda x\, y.\, y,\ w) : B(\mathrm{pr}_1(w)). \end{aligned} $$

The second definition is well typed because $\mathrm{pr}_1((x, y)) \equiv x$ by @eq:mltt-sigma-rule. So the case $\lambda x\, y.\, y$ has the type $\Pi(x : A)\, \Pi(y : B(x))\, B(\mathrm{pr}_1((x, y)))$ by the conversion rule. On a pair the projections compute: $\mathrm{pr}_1((a, b)) \equiv a$ and $\mathrm{pr}_2((a, b)) \equiv b$.

When $B$ does not depend on $x$, we write $A \times B := \Sigma(x : A)\, B$, the *product*. Its elements are the pairs $(a, b)$ with $a : A$ and $b : B$.

## The eliminator and the projections

Why does the theory take the eliminator as its rule, and not the two projections? Try to define the eliminator from the projections. The natural attempt is $\lambda w.\, g(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$. Its type is $\Pi(w)\, C((\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$, not $\Pi(w)\, C(w)$. The two types agree only if $w \equiv (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ for a variable $w$. This judgement is the η-rule of Σ-types, and our theory does not have it.

In its place, @sec:mltt-identity proves a path $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ by the eliminator (@prop:mltt-sigma-eta). So the eliminator gives both the projections and the η-rule up to a path. The projections give the eliminator only together with some form of the η-rule. The 2013 book calls a judgmental η-rule for Σ-types a reasonable choice that it does not make [@hottbook2013, Chapter 1, Notes]. We follow the book.

## Currying

A function on pairs is the same thing as a function of two arguments. We check this with the rules above. Let $C(w)$ be a family over $\Sigma(x : A)\, B(x)$, and write $\Sigma := \Sigma(x : A)\, B(x)$. Define

$$ \begin{aligned} \mathrm{cur}(f) &:= \lambda x\, y.\, f((x, y)) \quad \text{for } f : \Pi(w : \Sigma)\, C(w), \\ \mathrm{unc}(g) &:= \mathrm{ind}_{\Sigma}(C, g) \quad \text{for } g : \Pi(x : A)\, \Pi(y : B(x))\, C((x, y)). \end{aligned} $$

The function $\mathrm{unc}$ is the eliminator itself. One composite is the identity by computation. For $g$ as above,

$$ \mathrm{cur}(\mathrm{unc}(g)) \equiv \lambda x\, y.\, \mathrm{ind}_{\Sigma}(C, g, (x, y)) \equiv \lambda x\, y.\, g(x, y) \equiv g. $$

The first step is the definition and the β-rule, the second is @eq:mltt-sigma-rule, and the last is the η-rule twice. The other composite gives $\mathrm{unc}(\mathrm{cur}(f))((a, b)) \equiv f((a, b))$ on each pair. For a variable $w$ we only get a path $\mathrm{unc}(\mathrm{cur}(f))(w) = f(w)$, by the eliminator of Σ with the case $\lambda x\, y.\, \mathrm{refl}_{f((x, y))}$. A path between the two functions themselves needs function extensionality, a theorem of Chapter 4. This pattern comes back often: one direction by computation, the other by a path at each point.

::: check chk:mltt-pi-sigma

1. Give the type of $\lambda x.\, (x, x)$ for $x : A$, and compute $\mathrm{pr}_2((\lambda x.\, (x, x))(a))$ step by step.
2. Let $f : A \to B$. Which rule gives $\lambda x.\, f(x) \equiv f$? Is it a rule of F7?
3. Define $\mathrm{swap} : A \times B \to B \times A$ by the eliminator of Σ, and state its computation rule on a pair.
:::
