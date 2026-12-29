---
title: The side and the diagonal
---

Take a square with side $s$ and diagonal $d$. By the Pythagorean theorem, $d^2 = 2s^2$. A Greek geometer asked whether some small length $u$ fits a whole number of times into $s$ and also into $d$. Such a $u$ is a *common measure* of $s$ and $d$. If $s = 5u$, then $d$ is close to $7u$, since $7^2 = 49$ and $2 \cdot 5^2 = 50$. Heath reports that Plato's Republic calls 7 the rational diameter of 5 [@heath1921v1, p. 93]. The pairs $(12, 17)$ and $(29, 41)$ come closer still, but no pair fits exactly. The Greeks proved that no pair can.

## The proof by odd and even

Heath dates the discovery to the school of Pythagoras. He gives the proof that Aristotle points to in the Prior Analytics, I.23, 41a26-27: if the diagonal were commensurable with the side, one number would be both odd and even. The same proof stands at the end of Book X of the Elements as X.117, a later addition to the text [@heath1921v1, p. 91]. Here is the proof in modern words.

Suppose that $u$ measures both, with $d = mu$ and $s = nu$ for whole numbers $m$ and $n$. Then $m^2u^2 = 2n^2u^2$, so $m^2 = 2n^2$. If $m$ and $n$ are both even, then $2u$ is also a common measure, with the numbers $m/2$ and $n/2$. The number $n$ cannot be halved forever, so we can choose $u$ with $m$ and $n$ not both even. Now $m^2 = 2n^2$ is even, so $m$ is even, and $n$ is odd. Write $m = 2k$. Then $4k^2 = 2n^2$, so $n^2 = 2k^2$, and $n$ is even. So $n$ is both odd and even, which is impossible.

This is the proof of @thm:no-rational-square-two in F1, with lengths in place of fractions. No source tells us how the fact was first found, and we do not know whether this proof is the oldest. @sec:eucl-incommensurable gives a second proof, which works with the figure and uses no numbers at all.

## What "measure" meant

The modern statement "$\sqrt 2$ is irrational" speaks of one number. The Greek statement speaks of two lines and of a third line that would measure both. For Euclid a line is a *magnitude*. A number is a "multitude made up of units", as Heath sums up the definition of Book VII [@heath1908, vol. II, p. 112]. A ratio of two lines is not a number, and two lines make a rectangle, not a product. This chapter keeps the two languages apart. @sec:eucl-elements describes the book and its text, and @sec:eucl-incommensurable to @sec:eucl-eudoxus build the theory of ratios that the discovery forced. @sec:eucl-geometric-algebra and @sec:eucl-exhaustion read Euclid on areas, @sec:eucl-numbers reads his number theory, and @sec:eucl-problems turns to three problems that the Greeks could not solve with ruler and compass.

::: check chk:eucl-opening

1. Show that $41^2 - 2 \cdot 29^2 = -1$. Why does this not make 29 and 41 a side and a diagonal?
2. In the proof, why can we choose $u$ so that $m$ and $n$ are not both even?
3. Which step of the proof uses the Pythagorean theorem?
:::
