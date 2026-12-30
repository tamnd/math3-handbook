---
title: Ten roots and thirty-nine dirhems
---

Muhammad ibn Musa al-Khwarizmi wrote a short book on algebra for the caliph al-Mamun. Frederic Rosen published the Arabic text with an English translation in 1831. In Rosen's English the author says [@rosen1831, p. 3]:

> That fondness for science, by which God has distinguished the Imam al Mamun, the Commander of the Faithful ... has encouraged me to compose a short work on Calculating by (the rules of) Completion and Reduction

Section 1.9 places al-Khwarizmi in the earlier ninth century (@sec:srcm-milestone). The words "Completion and Reduction" translate *al-jabr* and *al-muqabala*, the two operations of the title. Section 6.3 defines them.

## The first problem

The first worked problem of the book reads [@rosen1831, p. 8]:

> one square, and ten roots of the same, amount to thirty-nine dirhems

A dirhem is a coin, and here it names a plain number. The "square" is the unknown square, and a "root" is its side. Al-Khwarizmi then gives the rule in words. Halve the number of the roots, which gives five. Multiply five by itself, which gives twenty-five. Add this to thirty-nine, which gives sixty-four. Take the root of sixty-four, which is eight, and subtract five. The remainder, three, is the root, and the square is nine.

In our notation the problem is the equation
$$ x^2 + 10x = 39, $$ {#eq:arab-first}
and the rule computes
$$ x = \sqrt{5^2 + 39} - 5 = \sqrt{64} - 5 = 3 . $$
The check is $9 + 30 = 39$. This is the second row of the table at the start of this volume.

The book writes no equation and no letter. Each step names an operation on a number that the reader has in hand. Yet the steps do not depend on the numbers 10 and 39. With $b$ roots and $c$ dirhems the same steps give
$$ x = \sqrt{(b/2)^2 + c} - b/2 . $$ {#eq:arab-first-rule}
This is the rule of the [[cut-and-paste-geometry|cut and paste]] of Chapter 2 (@prop:meso-cut-and-paste). A scribe of Old Babylonian times solved such problems one at a time. Al-Khwarizmi states the rule for a whole kind of problem, and he proves it with a figure. @fig:arab-first-figure shows his first figure for @eq:arab-first, with areas in place of his letters.

::: figure fig:arab-first-figure {fig=f12-arab-first-figure width=0.45}
The first figure of al-Khwarizmi for $x^2 + 10x = 39$. The square $x^2$ has a rectangle of breadth $\frac52$ on each side, and four corner squares of area $\frac{25}{4}$ complete a square of side $x + 5$. After [@rosen1831, pp. 13-15].
:::

The tinted part is $x^2 + 10x$, which is 39. The four corners add 25, so the whole square is 64 and its side is 8. Then $x = 8 - 5 = 3$. Section 6.4 turns this figure into a proof.

## The plan of the chapter

The thread of this volume is the solution of polynomial equations. This chapter follows it through four writers in Arabic, and through the Latin translations that brought the work to Europe.

1. Al-Khwarizmi sorts the equations of the second degree into six kinds. He gives a rule for each kind, and he proves the rules with figures (Sections 6.3 and 6.4).
2. Omar Khayyam sorts the equations of degree at most three into twenty-five kinds. He finds a root of each cubic kind as a point where two conic sections meet (Sections 6.5 and 6.6).
3. Sharaf al-Din al-Tusi asks how many positive roots such a cubic has (Section 6.7).
4. Jamshid al-Kashi computes $2\pi$ to nine places in base sixty with polygons of $3 \cdot 2^{28}$ sides (Section 6.8).

The Go program in examples/F12/arabic recomputes every number of the chapter. Section 6.2 says who these writers were, and what the sources that we opened say about them.

::: check chk:arab-opening

1. Use the steps of al-Khwarizmi on $x^2 + 6x = 16$. Check the answer in the equation.
2. The equation $x^2 + 10x = 39$ has a second root. Find it, and say why the rule does not give it.
3. If 39 becomes 56, which numbers in the steps change, and what is the new root?
:::
