---
title: The problem
---

A positive integer $n$ is a [[congruent-number|congruent number]] if it is the area of a right triangle whose three sides are rational (T1, Chapter 9). The triangle with sides 3, 4 and 5 has area 6, so 6 is congruent. The question of this chapter is which integers are congruent.

We write $a$ and $b$ for the legs and $c$ for the hypotenuse. So a triangle of area $n$ is a triple of positive rationals with
$$ a^2 + b^2 = c^2 , \qquad \frac{ab}{2} = n . $$ {#eq:cnum-triangle}

## Squarefree numbers suffice

Scaling the sides by a rational $k > 0$ multiplies the area by $k^2$. So $n$ and $nk^2$ are both congruent or both not (@exr:dio-congruent). Every positive integer is $n = mk^2$ with $m$ squarefree, so it is enough to decide the squarefree $m$. For example 24 is congruent, since $24 = 6 \cdot 2^2$ and the triangle 6, 8, 10 has area 24. And 45 is congruent, since $45 = 5 \cdot 3^2$.

## The first examples

::: proposition prop:cnum-five-six-seven (The numbers 5, 6 and 7)
The right triangles with sides
$$ \left( \frac32, \frac{20}{3}, \frac{41}{6} \right) , \qquad (3, 4, 5) , \qquad \left( \frac{24}{5}, \frac{35}{12}, \frac{337}{60} \right) $$
have areas 5, 6 and 7. So 5, 6 and 7 are congruent numbers.
:::

::: proof
For the first, $(3/2)^2 + (20/3)^2 = 9/4 + 400/9 = (81 + 1600)/36 = 1681/36 = (41/6)^2$, and $\frac12 \cdot \frac32 \cdot \frac{20}{3} = 5$. For the second, $9 + 16 = 25$ and $3 \cdot 4/2 = 6$. For the third, $(24/5)^2 + (35/12)^2 = (82944 + 30625)/3600 = 113569/3600 = (337/60)^2$, and $\frac12 \cdot \frac{24}{5} \cdot \frac{35}{12} = 7$.
:::

@fig:cnum-opening draws the three triangles. Where do such triangles come from? Every rational right triangle is a multiple $q(A, B, C)$ of a primitive Pythagorean triple. The primitive triples are $A = u^2 - v^2$, $B = 2uv$, $C = u^2 + v^2$ with $u > v \geq 1$ coprime and of opposite parity (@thm:dio-pythagorean). The area of $(A, B, C)$ is
$$ \frac{AB}{2} = uv(u - v)(u + v) . $$
Then $n$ is congruent exactly when some value of this product is $n$ times a square. The pair $(u, v) = (5, 4)$ gives the triple $(9, 40, 41)$ of area $180 = 5 \cdot 6^2$, and dividing by 6 gives the triangle of area 5. The pair $(16, 9)$ gives $(175, 288, 337)$ of area $25200 = 7 \cdot 60^2$, and dividing by 60 gives the triangle of area 7.

The table lists the pairs with $u \leq 8$, with the squarefree part $m$ of the area, so that the area is $m$ times a square.

| $(u, v)$ | Triple | Area | $m$ | $(u, v)$ | Triple | Area | $m$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $(2, 1)$ | 3, 4, 5 | 6 | 6 | $(7, 2)$ | 45, 28, 53 | 630 | 70 |
| $(3, 2)$ | 5, 12, 13 | 30 | 30 | $(7, 4)$ | 33, 56, 65 | 924 | 231 |
| $(4, 1)$ | 15, 8, 17 | 60 | 15 | $(7, 6)$ | 13, 84, 85 | 546 | 546 |
| $(4, 3)$ | 7, 24, 25 | 84 | 21 | $(8, 1)$ | 63, 16, 65 | 504 | 14 |
| $(5, 2)$ | 21, 20, 29 | 210 | 210 | $(8, 3)$ | 55, 48, 73 | 1320 | 330 |
| $(5, 4)$ | 9, 40, 41 | 180 | 5 | $(8, 5)$ | 39, 80, 89 | 1560 | 390 |
| $(6, 1)$ | 35, 12, 37 | 210 | 210 | $(8, 7)$ | 15, 112, 113 | 840 | 210 |
| $(6, 5)$ | 11, 60, 61 | 330 | 330 | | | | |

So 5, 6, 14, 15 and 21 appear among the first fifteen pairs, but 7 does not, and the values of $m$ are scattered. The search finds a triangle whenever one exists, but it may run long, and it can never show that a number is not congruent. Section 11.3 shows a triangle of area 157 that no search of this kind would reach.

## Three squares in arithmetic progression

The name comes from an older form of the problem. If $(a, b, c)$ satisfies @eq:cnum-triangle, then
$$ \left( \frac{a + b}{2} \right)^2 - \left( \frac{c}{2} \right)^2 = \frac{2ab}{4} = n , \qquad \left( \frac{c}{2} \right)^2 - \left( \frac{a - b}{2} \right)^2 = n . $$ {#eq:cnum-progression}
So the three rational squares $((a - b)/2)^2$, $(c/2)^2$ and $((a + b)/2)^2$ form an arithmetic progression with common difference $n$. For $n = 5$ they are
$$ \left( \frac{31}{12} \right)^2 , \quad \left( \frac{41}{12} \right)^2 , \quad \left( \frac{49}{12} \right)^2 , $$
since $1681 - 961 = 2401 - 1681 = 720 = 5 \cdot 144$. Fibonacci found these three squares in 1225. The common difference of such a progression was called a *congruum*, and that is the origin of the name. Conversely, three rational squares in progression with difference $n$ give a triangle of area $n$ (@exr:cnum-progression).

## Numbers that are not congruent

::: proposition prop:cnum-one-two-three (The numbers 1, 2 and 3)
The numbers 1, 2 and 3 are not congruent. No square is congruent.
:::

::: proof
No square is congruent by Fermat's right triangle theorem (@thm:dio-right-triangle). For 1, 2 and 3, Chapter 5 showed by 2-descent that $y^2 = x^3 - n^2x$ has only the points $O$, $(0, 0)$, $(\pm n, 0)$ (@prop:tdsc-x3-minus-x, @prop:tdsc-n2-n3). A triangle of area $n$ would give a point with $y \neq 0$ on that curve, by the map of @sec:tdsc-examples.
:::

Fermat's proof for 1 is a descent on $x^4 - y^4 = z^2$ (@lem:dio-four-minus). Section 11.2 turns the problem for every $n$ into a question about the rational points of one elliptic curve, the curve of the last proof. Then 1, 2 and 3 are the first cases of a general method.

## A short history

Problems on right triangles with rational sides go back to Diophantus. Two Arabic manuscripts of the tenth century already ask which numbers are the areas of such triangles, as Dickson's history records [@dickson1920, Chapter XVI]. Fibonacci's *Liber quadratorum* of 1225 found that $(41/12)^2 - 5$ and $(41/12)^2 + 5$ are squares, and it stated that no square is a congruent number, without a complete proof. Fermat proved that statement in a note in his copy of Diophantus, printed in 1670 [@fermat1670].

The modern story begins with the elliptic curve of Section 11.2. Heegner proved in 1952 that many primes are congruent [@heegner1952]. Tunnell in 1983 gave a criterion that decides the question for each $n$ if the conjecture of Birch and Swinnerton-Dyer holds [@tunnell1983]. Section 11.6 shows the whole story in @fig:cnum-history.

::: check chk:cnum-problem
1. Is 54 congruent? Use the triangle of area 6.
2. Which pair $(u, v)$ gives the triangle 3, 4, 5, and what is $uv(u - v)(u + v)$ for it?
3. Find the three squares of @eq:cnum-progression for the triangle 3, 4, 5.
:::
