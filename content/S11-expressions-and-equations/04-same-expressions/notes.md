---
title: Notes
---

## History

The rule for the square of a sum is older than letters for numbers. Book II of Euclid's *Elements*, a Greek book that people have studied for about 24 centuries, states it as a fact about squares and rectangles. Proposition 4 cuts a straight line into two parts. It says that the square on the whole line equals the squares on the two parts plus twice the rectangle on the two parts [@joyce1996]. That is @fig:sam-area-letters in words.

Leonhard Euler wrote his *Elements of Algebra* in German, and the book was printed in 1770. In the chapter on the squares of compound quantities he multiplies $a + b$ by $a + b$, line by line, and gets $a^2 + 2ab + b^2$ [@euler1984, Part I, Section II, Chapter VI]. That is the proof of @prop:sam-square-of-sum.

::: note {for=history}
Did you know? Euler used the rule to square numbers in his head. He wrote 13 as $10 + 3$, so $13^2 = 100 + 60 + 9 = 169$ [@euler1984, Part I, Section II, Chapter VI]. Try it for $21^2$ and for $32^2$.
:::

## Where this leads

In Chapter 5 the sign "$=$" stands between two expressions that are not equivalent, and we look for the numbers that make them equal. Those sentences are equations. To solve an equation, you change it step by step into a simpler one, and each step uses the laws of this chapter. Later chapters prove more rules like @prop:sam-square-of-sum, for $(a - b)^2$ and for $(a + b)(a - b)$. Later volumes show that the two-value test of @prop:sam-two-values grows into a rule for expressions with $x^2$, $x^3$ and higher powers. In the proof assistant Lean, the command `ring` of the library Mathlib checks such equivalences from the laws of numbers [@mathlib2026].

## Other books

Gelfand and Shen [@gelfand1993] prove many rules like the square of a sum with short chains of steps, and they ask the reader to find counterexamples. Wu [@wu2020] writes for teachers. He explains why each step of a chain must come from a law of operations, and why a table of values is not a proof.
