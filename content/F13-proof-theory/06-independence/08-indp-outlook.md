---
title: How far does this go?
---

We have seen three statements about finite objects that are true and that $\mathsf{PA}$ does not prove. This section looks at the common pattern, at its limits, and at two theorems that go further. Those two are stated without proof.

## What the examples have in common

All three have the form "for each $x$ there is a $y$ such that $R(x, y)$", where a program can check $R$. The number $y$ is the length of a sequence, the length of a battle or the end of an interval. In each case the smallest $y$ grows, for suitable $x$, faster than each function that $\mathsf{PA}$ proves total. By Chapter 5 this is enough.

The pattern also says where the method does *not* work. Take a sentence of the form "for all $x$, $R(x)$", with a condition $R$ that a program can check. The conjecture of Goldbach has this form: each even number from 4 on is a sum of two primes. Here there is nothing to search for, and so no function that could grow. If such a sentence is true and $\mathsf{PA}$ does not prove it, the reason must be another one, as for the consistency of $\mathsf{PA}$. So the results of this chapter are no hint that an open problem of this form has no proof in $\mathsf{PA}$.

And the pattern tells us how to get beyond $\mathsf{PA}$. For the first two statements we needed only that there is no endless descent below $\varepsilon_0$. A theory that proves this induction up to $\varepsilon_0$ proves them. For the principle of Paris and Harrington we needed the theorem of Ramsey for all $k$ at once. The theory $\mathsf{ATR}_0$ of Chapter 10 has both. @fig:indp-map puts the statements into their places.

::: figure fig:indp-map {fig=f13-indp-map width=0.95}
Three regions for true statements about finite objects. In the first region are statements that $\mathsf{PA}$ proves: the finite theorem of Ramsey, and the end of each single Goodstein sequence and of the battles with each single hydra. In the second region are the three sentences of this chapter, which need more than $\mathsf{PA}$ and which $\mathsf{ATR}_0$ proves. In the third region is the theorem on trees, which $\mathsf{ATR}_0$ does not prove.
:::

## Trees that fit into each other

There are statements of the same kind that much stronger theories do not prove. The best known one is about finite rooted trees. For two nodes $x$ and $y$ of a rooted tree let $x \wedge y$ be the last common node of the paths from the root to $x$ and to $y$. A tree $S$ is *embeddable* in a tree $T$ if there is an injective map $f$ from the nodes of $S$ to the nodes of $T$ with $f(x \wedge y) = f(x) \wedge f(y)$ for all $x$ and $y$. So the branching of $S$ can be found in $T$, but an edge of $S$ may become a longer path.

J. Kruskal proved in 1960 that in each infinite sequence of finite rooted trees some tree is embeddable in a later one [@kruskal1960]. This is a statement about infinite sequences. H. Friedman found a finite form of it.

::: theorem thm:indp-friedman (Friedman's finite form of the tree theorem, stated) {lean="none: Mathlib does not have the theorem of Kruskal"}
For each number $k$ there is a number $n$ with the following property. If $T_1, \dots, T_n$ are finite rooted trees and $T_i$ has at most $k + i$ nodes for each $i$, then there are $i < j$ such that $T_i$ is embeddable in $T_j$.

This statement is true, and the theory $\mathsf{ATR}_0$ of second-order arithmetic does not prove it.
:::

The theorem is due to Friedman. The proof was published by S. Simpson [@simpson1985]. $\mathsf{ATR}_0$ proves everything that $\mathsf{PA}$ proves and much more. So $\mathsf{PA}$ does not prove the statement either.

Why is it true? We take the theorem of Kruskal for granted and argue as in @thm:indp-paris-harrington-true. Suppose that for some $k$ there is no $n$. Then for each $n$ there is a bad sequence with $n$ trees, in which no tree is embeddable in a later one. There are only finitely many trees with at most $k + i$ nodes. So the lemma of Kőnig gives an infinite bad sequence, against the theorem of Kruskal.

The hydra gives an idea of why these numbers $n$ are large. If a tree $S$ is embeddable in $T$, then the ordinal of $S$ is at most the ordinal of $T$ (@exr:indp-embedding). In a battle the ordinals fall. So no hydra of a battle is embeddable in a later one, and a battle is a bad sequence. Its trees can grow faster than $k + i$ allows. But the hydra uses only the ordinals below $\varepsilon_0$, and trees can stand for much larger ones. Section 11.8 proves the theorem of Kruskal and takes this up.

## Where is the border?

A second question goes in the other direction. How much must a sequence be allowed to grow until $\mathsf{PA}$ loses it? Consider descending sequences of ordinals $\alpha_0 > \alpha_1 > \dots > \alpha_n$ below $\varepsilon_0$ with a bound for the norm $N(\alpha_i)$, the number of signs $\omega$. If the norms stay below a fixed number $K$, there are only finitely many codes to use, and the length is bounded for a simple reason. If the norms may grow like $K + i$, the sequences are controlled in the sense of @def:ptot-controlled. Then $\mathsf{PA}$ does not prove that their lengths are bounded. This follows from part 1 of the next theorem with $h = 1$, because $|i| \cdot |i| \le i + 9$ for all $i$. Somewhere in between, the statement changes its character.

A. Weiermann found the place. Let $|i|$ be the length of $i$ in binary. Let $|i|_h$ be the result of taking the binary length $h$ times, so $|i|_1 = |i|$ and $|i|_2 = \bigl| |i| \bigr|$. And let $\operatorname{inv}(i)$ be the least $h$ with $|i|_h \le 2$. This number grows extremely slowly: for $i = 2^{65\,536}$ it is 5.

::: theorem thm:indp-weiermann (A threshold, stated) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For a function $b(i)$ consider the statement: for each $K$ there is an $M$ such that each sequence $\alpha_0 > \alpha_1 > \dots > \alpha_n$ of ordinals below $\varepsilon_0$ with
$$ N(\alpha_i) \le K + b(i) \quad \text{for } i = 0, \dots, n $$
has a length $n \le M$.

1. For each fixed $h \ge 1$ and $b(i) = |i| \cdot |i|_h$, $\mathsf{PA}$ does not prove the statement.
2. For $b(i) = |i| \cdot \operatorname{inv}(i)$, $\mathsf{PRA}$ proves the statement.
:::

This is from [@weiermann2003]. The statement is true in both cases: the ordinals are well-ordered, there are finitely many codes for each bound, and the lemma of Kőnig applies once more. Between the two bounds there is little room. One has $|i|_h$ with any fixed $h$, and the other one has $\operatorname{inv}(i)$, which is smaller than $|i|_h$ for large $i$. A tiny change of the bound leads from a statement that the weak theory $\mathsf{PRA}$ proves to one that $\mathsf{PA}$ does not prove. The proof counts the codes of norm $n$, which are the rooted trees with $n + 1$ nodes (@prop:onot-trees), and uses how fast their number grows.

## What we do not claim

The word "unprovable" needs a theory. Each sentence of this chapter has a proof, and you have read it for three of them. What fails is a proof in $\mathsf{PA}$, that is, with induction on numbers and formulas of arithmetic. These theorems do not say that a statement is doubtful, and they do not say that infinite sets are needed for it. The proofs of @sec:indp-goodstein and @sec:indp-hydra-unprovable use an induction along a definite order of finite codes.

They do give a measure. The end of the Goodstein sequences costs an induction up to $\varepsilon_0$, and nothing less will do. In Chapter 12 this way to measure theories and theorems by ordinals becomes a subject of its own.

::: check chk:indp-outlook

1. Take a path with three nodes and the root at one end. Is it embeddable in a star with the root at the center and three leaves? Is it embeddable in a path with five nodes and the root at one end?
2. Compute $|1000|_h$ for $h = 1, 2, 3$, and $\operatorname{inv}(1000)$.
3. In which of these sentences must a program search for a $y$ without a bound that is known before the search: Goldbach's conjecture, "there are infinitely many twin primes", @eq:indp-goodstein?
:::
