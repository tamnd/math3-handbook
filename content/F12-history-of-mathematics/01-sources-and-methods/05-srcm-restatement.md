---
title: Reading old mathematics today
---

This book often puts an old result into modern words and then proves it. Such a *restatement* helps you check the mathematics, but it is not the source. So each restatement in this book has three parts.

1. What the source says, in a translation, with the place.
2. A modern statement, with a proof.
3. What the modern statement loses or adds.

## An example: Elements II.5

**What the source says.** Book II of the Elements is about rectangles and squares on straight lines. Here is Proposition 5 in Heath's translation [@heath1908, vol. I, p. 382]:

> If a straight line be cut into equal and unequal segments, the rectangle contained by the unequal segments of the whole together with the square on the straight line between the points of section is equal to the square on the half.

Euclid lets $C$ be the midpoint of a line $AB$ and $D$ another point of it, between $C$ and $B$. He builds the square on $CB$ and cuts it into pieces with lines parallel to its sides. Then he compares rectangles of equal area, and he shows that the rectangle with sides $AD$ and $DB$ is equal to an L-shaped figure, a *gnomon*. The gnomon and the small square on $CD$ together make the square on $CB$ (pp. 382-383).

**A modern statement.** Let $a$ be the length of the half $CB$, and let $b$ be the length of $CD$, with $0 < b < a$. Then $AD = a + b$ and $DB = a - b$, and the proposition says
$$ (a + b)(a - b) + b^2 = a^2 . $$
The proof is one line: $(a + b)(a - b) = a^2 - ab + ba - b^2 = a^2 - b^2$. Heath notes that II.5 gives the theorem that the difference of two squares is the rectangle of the sum and the difference of the two lines (p. 383).

**What the restatement loses.**

1. Euclid speaks of lines and figures, not of numbers. A length need not be a whole number or a fraction, and Book II gives no line a number.
2. "The rectangle contained by" two lines is a figure. The product $(a + b)(a - b)$ is a number. The proof of Euclid moves pieces of area, and the algebraic proof moves symbols.
3. The condition $0 < b < a$ is part of Euclid's figure, where $D$ lies between $C$ and $B$. The identity holds for all numbers, so the restatement says more than the source.
4. The restatement hides the use. Heath reads II.5 together with II.6 as a geometric way to solve a quadratic equation, and he cites Proclus for the old origin of such methods (pp. 383-384). That reading is Heath's, not Euclid's.

## Anachronism and the debate on geometric algebra

An *anachronism* is a thing put into a time where it does not belong. In history of mathematics, the danger is to read a later idea into an older text, and then to credit the older author with the later idea.

For Greek geometry this danger led to a famous debate. We tell it as Jens Høyrup tells it in his survey, with his pages [@hoyrup2017aims]; we did not open the four papers. In 1975 Sabetai Unguru wrote on the idea of a Greek geometric algebra, as a reading of propositions such as those of Book II. He argued that this idea is "historically inadmissible" (pp. 150 and 153). Bartel van der Waerden replied in 1976. He said that he and his predecessors had studied the wording of the theorems. They had found no geometric problem that would lead to theorems like II.1 to II.4, and an origin in algebra explained them well (pp. 152-153). Hans Freudenthal replied in 1977. He asked what propositions like II.5 and VI.28 were used for, and he saw them used as algebraic tools inside Greek geometry. He also said that nobody ever claimed II.5 to be the solution of a quadratic equation (pp. 154-155). André Weil replied in 1978 (p. 155).

The two sides still differ. David Rowe wrote in 2012 that most historians of mathematics now accept Unguru's central claim, as Høyrup quotes him (p. 155). Høyrup himself argues that many historians took Unguru's paper as a standard reference without reading it as carefully as they read their sources (p. 155). @sec:eucl-geometric-algebra returns to the debate with the texts.

This book does not settle the debate. It avoids the danger in a practical way. The three parts of a restatement keep the source and the modern statement apart, so that you can see which words are whose.

::: check chk:srcm-restatement

1. Check the identity $(a + b)(a - b) + b^2 = a^2$ for $a = 5$ and $b = 3$, and draw Euclid's figure for these lengths.
2. Which part of a restatement tells you that the identity holds for negative $b$ but Euclid's proposition does not?
3. Give the definition of an anachronism in your own words.
:::
