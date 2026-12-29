---
title: Recognize a topos
---

Chapter 3 built a Grothendieck topos from a site. Often a category comes without a site, and we want to know whether it is a topos. This section tries two tests on five categories: sets, graphs, abelian groups, spaces, and sheaves on the line.

## Two tests

*Sums.* A map $f \colon X \to A \sqcup B$ into a sum should split $X$ into two parts, the points that go to $A$ and the points that go to $B$. In $\mathsf{Set}$ these parts are $f^{-1}(A)$ and $f^{-1}(B)$. They are disjoint, and $X$ is their sum. The same holds for graphs at each stage, and for sheaves on $\mathbb{R}$ on each open set.

In $\mathsf{Ab}$ the test fails. The sum of $\mathbb{Z}$ and $\mathbb{Z}$ is $\mathbb{Z} \oplus \mathbb{Z}$, and the diagonal $n \mapsto (n, n)$ maps into it. The part of $\mathbb{Z}$ that goes into the first summand $\mathbb{Z} \oplus 0$ is $0$, and so is the part that goes into the second summand. The sum of the two parts is $0$, not $\mathbb{Z}$. In $\mathsf{Top}$ the test passes, since sums are disjoint unions.

*Quotients.* A quotient map should be fixed by the pairs that it identifies. For a surjection $q \colon A \to B$ of sets, let $K$ be the set of the pairs $(a, a')$ with $q(a) = q(a')$. Then $B$ is $A$ modulo the equivalence relation $K$, and each equivalence relation on $A$ is the $K$ of its quotient map. Graphs and sheaves on $\mathbb{R}$ pass this test too, by the same argument at each stage, followed by sheafification for sheaves.

In $\mathsf{Top}$ the test fails. The identity map from $\{0, 1\}$ with the discrete topology to $\{0, 1\}$ with the indiscrete topology is continuous and onto. It identifies no two points. The quotient of the discrete space by the equality relation is the discrete space, so this map is not the quotient by its pairs. Section 4.3 gives a worse fault of $\mathsf{Top}$: an equivalence relation that is the $K$ of no map. In $\mathsf{Ab}$ the test passes. Each surjection of abelian groups is the quotient by its kernel, and each subgroup of $A \oplus A$ that is an equivalence relation comes from a subgroup of $A$.

## Are the tests enough?

The two tests, in the precise forms of Sections 4.2 and 4.3, hold in each Grothendieck topos. Giraud's theorem says that they suffice, with two more conditions: finite limits exist, and a set of objects detects each map. The second condition is a size condition. A site must be small, and the set of generators gives its objects.

The proof finds a site inside the category. Its objects are the members of the generating set, and its covers are the families that are jointly epic. Section 4.5 shows that the category embeds into the sheaves on this site, and Section 4.6 glues each sheaf back from generators, using the two tests.

The theorem has three kinds of use. It shows that a category is a topos without a site in hand, as for slices in Section 4.7 and for frames in Section 4.8. It gives adjoints by the special adjoint functor theorem. And its conditions show quickly that a category is not a topos, as Section 4.9 does for six categories.
