---
title: What is typical?
---

Which of the properties does a map have if you choose it without a plan? This section states what is known, without proofs.

Let $G$ be the set of the invertible maps of $[0, 1)$ that keep $m$, where maps that agree almost everywhere are the same. We say that $T_j \to T$ in the weak topology of $G$ if $m(T_jA \mathbin{\triangle} TA) \to 0$ for each Borel set $A$. This is the convergence for a complete metric on $G$, so by the theorem of Baire a countable intersection of dense open sets is dense (@thm:baire-category). It is a [[g-delta-set|$G_\delta$ set]]. A set is of [[meagre-set|first category]] if its complement contains such an intersection.

::: theorem thm:wmx-generic (Halmos, Rokhlin)
In $G$ with the weak topology the weakly mixing maps are a dense $G_\delta$ set [@halmos1944], and the mixing maps are a set of first category [@rokhlin1948].
:::

So in this sense most maps are like Chacon's map: weakly mixing and not mixing. @exr:wmx-halmos proves the first half. Many of the usual examples are mixing, so they are not typical.

Two billiards are such examples. In the first a ball moves on a flat torus with round obstacles. Sinai studied such tables, whose edge bends towards the ball at each point. He proved that they are ergodic and have a property that implies mixing [@sinai1970]. The second is the stadium of @fig:apm-stadium, two half circles joined by two segments. Its edge bends the other way. Bunimovich proved that it is ergodic and mixing too [@bunimovich1979].

Is each mixing system mixing of order $3$? No refereed answer is known as of December 2026 (@sec:wmx-orders). For the examples of this chapter the answer is yes.

::: check chk:wmx-generic
1. Let $R_\alpha$ be a rotation of $[0, 1)$ and $\alpha_j \to \alpha$. Does $R_{\alpha_j} \to R_\alpha$ in the weak topology?
2. Can a set and its complement both be dense $G_\delta$ sets in $G$?
:::
