---
title: How many lines do v points need?
---

Mark five points on paper, not all on one line, and draw each line that joins two of them. If four of the points are on one line, you draw five lines. If exactly three are on a line, and only once, you draw eight. Can you place the points so that you need only four lines? The answer is no, and the reason is not about paper. It holds for each finite geometry in which two points have a line.

::: definition def:plax-linear-space (Linear space, near-pencil) {lean="none: Mathlib has the class Configuration.HasLines for the axiom on joining; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
A **linear space of points and lines** is a partial linear space in which any two different points lie on a common line. In this volume we say linear space for short.

A **near-pencil** is a linear space with at least three points in which some line $L$ contains all points but one. If $Q$ is the other point, then the lines are $L$ and the lines $\{P, Q\}$ with $P$ on $L$.
:::

::: lean def:plax-linear-space
:::

A linear space in this sense is not a vector space. It has no sum and no scalars. The points and lines of an affine or a projective plane form a linear space. So do the points of any set $S$ of at least two points in a plane, with the sets $L \cap S$ that have at least two points as lines. A near-pencil with $v$ points has $v$ lines. For $v = 3$ it is a triangle.

The five points above show how two lines of a linear space can miss each other. If they never do, then the geometry is already known.

::: lemma lem:plax-no-quadrangle (Sets without a quadrangle) {lean="none: this library has not stated it yet"}
Let $S$ be a set of points of a linear space with at least one line, and suppose that among any four points of $S$ there are three on one line. Then all points of $S$ lie on one line, or all points of $S$ but one lie on one line.
:::

::: proof
Suppose that $S$ does not lie on one line. Then $S$ contains three points $a, b, c$ that are not on one line. Let $d$ be another point of $S$. Three of the points $a, b, c, d$ lie on a line, and $a, b, c$ do not, so $d$ lies on one of the lines $ab$, $bc$, $ca$. It lies on only one of them, since two of them meet only in $a$, $b$ or $c$.

If all points of $S$ other than $a, b, c$ lie on the same one of these lines, then all points of $S$ but one lie on this line. Suppose that this is not so. After a change of names there are points $d$ and $e$ of $S$ with $d$ on $ab$ and $e$ on $bc$, both different from $a, b, c$. The line through $a$ and $d$ is $ab$. It does not contain $c$, and it does not contain $e$, since $ab$ and $bc$ meet only in $b$. The line through $c$ and $e$ is $bc$, and in the same way it contains neither $a$ nor $d$. Three of the points $a, d, c, e$ always contain $a, d$ or $c, e$. So no three of them lie on one line. This is a contradiction.
:::

::: proposition prop:plax-meeting (If all lines meet) {lean="none: this library has not stated it yet"}
Let a linear space have at least one line, let any two of its lines have a common point, and let not all of its points lie on one line. Then it is a projective plane or a near-pencil.
:::

::: proof
P1 and P2 hold. If P3 holds too, then the space is a projective plane. If P3 fails, then @lem:plax-no-quadrangle applies to the set of all points. They do not all lie on one line, so all but one lie on a line $L$. The line $L$ has at least two points, so there are at least three points. This is a near-pencil.
:::

## The theorem of de Bruijn and Erdős

For a point $p$ let $r_p$ be the number of lines through $p$. For a line $L$ let $k_L$ be the number of points on $L$. If $p$ is not on $L$, then the lines that join $p$ to the points of $L$ are all different: a line that contains two points of $L$ is $L$, and $p$ is not on it. So
$$ r_p \ge k_L \qquad \text{if } p \text{ is not on } L, $$ {#eq:plax-degree}
and equality holds exactly when each line through $p$ meets $L$. The next theorem of de Bruijn and Erdős [@debruijnerdos1948] is called the **de Bruijn-Erdős theorem**.

::: theorem thm:plax-de-bruijn-erdos (De Bruijn and Erdős) {lean="none: Mathlib has the inequality as Configuration.HasLines.card_le; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Let a finite linear space have $v$ points and $b \ge 2$ lines. Then $b \ge v$. Moreover, $b = v$ if and only if any two lines have a common point, and then the space is a projective plane or a near-pencil.
:::

::: proof
The plan: we assume $b \le v$ and compare two sums of fractions over all pairs of a point and a line that miss each other. Both sums are $1$, and @eq:plax-degree compares them term by term.

*No point is on all lines, and no line has all points.* Let $L$ be a line and $M$ another one. The line $M$ has two points, and they are not both on $L$. So $L$ does not contain all points. Suppose that all lines go through a point $p$. Take $x \ne p$ on $L$ and $y \ne p$ on $M$. The line $xy$ contains $p$, so it contains $p$ and $x$ and is $L$. It also contains $p$ and $y$, so it is $M$. This is a contradiction. So $v - k_L > 0$ and $b - r_p > 0$ for all $L$ and $p$.

*The sums.* Suppose that $b \le v$. Let $p$ be a point that is not on the line $L$. By @eq:plax-degree, $v \, r_p \ge b \, k_L$. So $v (b - r_p) \le b (v - k_L)$, and
$$ \frac{1}{v (b - r_p)} \ge \frac{1}{b (v - k_L)} . $$ {#eq:plax-conway}
We add this over all pairs $(p, L)$ with $p$ not on $L$. A point $p$ is in $b - r_p$ such pairs, so the left sides add up to $\sum_p \frac1v = 1$. A line $L$ is in $v - k_L$ such pairs, so the right sides add up to $\sum_L \frac1b = 1$. The sums are equal, so @eq:plax-conway is an equality for each pair, and $v \, r_p = b \, k_L$. There is such a pair, and $r_p \ge k_L \ge 2$ and $v \ge b$. So $v = b$, and $r_p = k_L$ for each pair.

This shows that $b < v$ is impossible, so $b \ge v$. It also shows that $b = v$ gives $r_p = k_L$ if $p$ is not on $L$. Let $L \ne M$ be two lines, and take a point $p$ on $M$ that is not on $L$. By the equality case of @eq:plax-degree, each line through $p$ meets $L$, so $M$ meets $L$.

*The converse.* Let any two lines meet. No line contains all points, so @prop:plax-meeting applies. A near-pencil has as many lines as points, and so has a finite projective plane.
:::

This proof with sums of fractions is ascribed to Motzkin or Conway [@aigner2018, Chapter 11]. The two sums are $1$ in each finite linear space with $b \ge 2$. Only the comparison needs $b \le v$.

::: example ex:plax-conway-sum (The two sums for five points)
Take the points $1, \dots, 5$ and the lines $\{1, 2, 3\}$, $\{1, 4, 5\}$, $\{2, 4\}$, $\{2, 5\}$, $\{3, 4\}$, $\{3, 5\}$. This is a linear space with $v = 5$ and $b = 6$. The point $1$ is on two lines, and each other point is on three. So the pairs with $p = 1$ have $\frac{1}{v(b - r_p)} = \frac{1}{5 \cdot 4} = \frac{1}{20}$, and there are four of them. The other points give twelve pairs with $\frac{1}{5 \cdot 3} = \frac{1}{15}$. The sum is $\frac{4}{20} + \frac{12}{15} = 1$.

Each of the two long lines misses two points, which gives four pairs with $\frac{1}{b(v - k_L)} = \frac{1}{6 \cdot 2} = \frac{1}{12}$. Each of the four short lines misses three points, which gives twelve pairs with $\frac{1}{6 \cdot 3} = \frac{1}{18}$. The sum is $\frac{4}{12} + \frac{12}{18} = 1$. For the pair of $4$ and $\{1, 2, 3\}$ the terms are $\frac{1}{15} < \frac{1}{12}$. For the pair of $4$ and $\{2, 5\}$ they are $\frac{1}{15} > \frac{1}{18}$. Here $b > v$, and neither sum wins term by term.
:::

The theorem also says something about decks. Read the cards of a deck as points, and the pictures as lines: a card lies on the lines that are its pictures. Two different cards lie on exactly one common line. If each picture is on at least two cards, then this is a linear space. If no picture is on all cards, then it has at least two lines. So such a deck has at least as many pictures as cards.

::: check chk:plax-linear
1. A linear space has $13$ points, and it has a line with $12$ points. How many lines does it have?
2. A linear space has seven points and seven lines, and no line has six points. What is it?
3. Where does the proof of @thm:plax-de-bruijn-erdos use $b \ge 2$? What happens for $b = 1$?
:::
