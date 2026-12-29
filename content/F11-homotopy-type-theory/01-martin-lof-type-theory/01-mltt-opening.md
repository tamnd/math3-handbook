---
title: Two names for two things
---

The type $\mathbf{2}$ has two elements, $0_{\mathbf{2}}$ and $1_{\mathbf{2}}$. A matching of $\mathbf{2}$ with itself sends each element to one element, and different elements to different elements. There are two matchings. The first keeps each element in its place. The second, the *exchange*, sends $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$ and $1_{\mathbf{2}}$ to $0_{\mathbf{2}}$. @fig:mltt-swap draws both.

In set theory the set $\{0, 1\}$ is equal to itself, and this fact carries no further content. The statement $\{0, 1\} = \{0, 1\}$ is true. A proof of it is a reason to believe it, not an object of the theory, and the theory cannot tell two proofs apart. The two bijections of $\{0, 1\}$ are a separate thing, a set of two functions that the equation does not see.

In the type theory of this volume an equation is a type, and a proof of the equation is an element of this type. So we can ask how many elements the type $\mathbf{2} = \mathbf{2}$ has. The two sides are types, seen as elements of a universe (@sec:mltt-universes). The univalence axiom of Chapter 4 gives the answer: the elements of $\mathbf{2} = \mathbf{2}$ correspond to the two matchings. One proof of $\mathbf{2} = \mathbf{2}$ says "keep each element", and the other says "exchange". The two proofs are different elements of the type.

This chapter does not prove the count. It sets up the language in which the question makes sense. @sec:mltt-judgements to @sec:mltt-universes give the types and their rules. @sec:mltt-identity gives the identity type and its eliminator, path induction. @sec:mltt-axioms lists once for the volume what is a rule, what is an axiom and what is never assumed. @sec:mltt-logic reads logic in types.

One theme runs through the chapter: the theory has two kinds of equality. The exchange shows them already. We define it by its values on the two elements,

$$ \mathrm{exch}(0_{\mathbf{2}}) := 1_{\mathbf{2}}, \qquad \mathrm{exch}(1_{\mathbf{2}}) := 0_{\mathbf{2}}. $$

Then $\mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}}))$ computes to $\mathrm{exch}(1_{\mathbf{2}})$ and then to $0_{\mathbf{2}}$. This is a *judgmental equality*, written $\mathrm{exch}(\mathrm{exch}(0_{\mathbf{2}})) \equiv 0_{\mathbf{2}}$. A program checks it by computation, and no proof is necessary. For a variable $x : \mathbf{2}$ the term $\mathrm{exch}(\mathrm{exch}(x))$ does not compute, since the definition waits for one of the two elements. Here we prove $\mathrm{exch}(\mathrm{exch}(x)) = x$ by cases on $x$, and the proof is an element of an identity type, a *path*. @sec:mltt-data writes out this proof.

::: check chk:mltt-opening

1. Count the matchings of a type with three elements with itself.
2. A function $f : \mathbf{2} \to \mathbf{2}$ is given by the pair of values $(f(0_{\mathbf{2}}), f(1_{\mathbf{2}}))$. List the four functions in this way, and mark the two that are matchings.
3. Compute $\mathrm{exch}(\mathrm{exch}(1_{\mathbf{2}}))$ step by step. Which line of the definition does each step use?
:::
