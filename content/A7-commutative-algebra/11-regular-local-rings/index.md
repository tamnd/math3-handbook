---
title: Regular local rings
---

The cusp $y^2 = x^3$ has a corner at the origin and none at $(1, 1)$, as @fig:rlr-opening shows over $\mathbb{R}$. Over a field such as $\mathbb{F}_5$ there is no picture and no limit, but the equation is the same. Each point still has its local ring. How can this ring tell a corner from a smooth point?

::: figure fig:rlr-opening {fig=a7-rlr-opening width=0.5}
The real points of $y^2 = x^3$. At the smooth point $(1, 1)$ the curve has the tangent line $2(y - 1) = 3(x - 1)$. At the origin it has a corner, and no single linear term describes it.
:::

The answer compares two numbers. One is the Krull dimension of the local ring. The other is the least number of generators of its maximal ideal, which can be larger. A local ring is regular when the two agree. The regular local rings are domains, and their associated graded rings are polynomial rings. Matrices of derivatives detect them.

## Goals

After this chapter you can:

- compute the cotangent space and the embedding dimension of a local ring from the linear parts of equations;
- decide whether a local ring is regular, and prove that localizations of $k[x_1, \dots, x_n]$ at maximal ideals are;
- prove that a regular local ring is a domain, and that its associated graded ring is a polynomial ring;
- use regular systems of parameters to pass to quotients and to the completion;
- find the singular points of a variety from the rank of the Jacobian matrix, and say which equations the criterion needs;
- state what a regular ring is, and which facts about it rest on Serre's theorem.

## Prerequisites

From A6 you need Nakayama's lemma with [[minimal-generating-set|minimal generating sets]] over a local ring (Chapter 12). From A5 you need the [[formal-derivative|formal derivative]] and [[perfect-field|perfect fields]] (Chapter 4). From this book you need [[localization-of-ring|localizations]] (Chapter 2) and the Nullstellensatz with the dimension of affine domains (Chapter 6). You also need prime avoidance and Krull's theorems on heights (Chapter 7), and the [[adic-completion|completion]] of a local ring (Chapter 8). Chapter 9 supplies the dimension theorem, [[system-of-parameters|systems of parameters]] and the [[associated-graded-ring|associated graded ring]]. [[discrete-valuation-ring|Discrete valuation rings]] come from Chapter 10.
