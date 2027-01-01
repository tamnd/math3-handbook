---
title: Proofs by figures
---

Al-Khwarizmi states the six rules first and proves them afterwards. Three kinds need no halving of the roots, and for the other three he gives separate chapters, "in which a figure will be given for each case, to point out the reasons for halving" [@rosen1831, p. 13]. This section follows the figures of the first two compound kinds.

## The first kind with two figures

The first figure is @fig:arab-first-figure of Section 6.1. Rosen's text puts four rectangles of breadth $2\frac12$, a quarter of the ten roots, on the four sides of the square [@rosen1831, p. 14]. Four corner squares of $2\frac12$ by $2\frac12$ are missing, and they add 25 [@rosen1831, pp. 14-15]. The book then explains why it squares the half and not the quarter. Four times the square of a quarter of a number equals the square of its half [@rosen1831, p. 15].

The second figure needs only two rectangles. Each has length five, half the roots, and its breadth is the side of the square. They stand on two sides of the square, and one corner square of five by five completes the great square [@rosen1831, pp. 15-16]. @fig:arab-second-figure draws it with areas in place of the letters.

::: figure fig:arab-second-figure {fig=f12-arab-second-figure width=0.4}
The second figure of al-Khwarizmi for $x^2 + 10x = 39$. The square $x^2$ and the two rectangles $5x$ make 39. The corner square 25 completes a square of side $x + 5$, which is 64. After [@rosen1831, pp. 15-16].
:::

::: proposition prop:arab-gnomon (The second figure) {lean="none: an identity of polynomials read off a figure, which the text proves in one line"}
Let $b, c > 0$, and let $x > 0$ satisfy $x^2 + bx = c$. Then
$$ \left(x + \frac b2\right)^2 = c + \left(\frac b2\right)^2 , $$
so $x = \sqrt{c + (b/2)^2} - b/2$.
:::

::: proof
The square of side $x + b/2$ is the square $x^2$, two rectangles $\frac b2 x$ and the corner square $(b/2)^2$. The square and the two rectangles make $x^2 + bx = c$. Take the positive root of both sides and subtract $b/2$.
:::

For $b = 10$ and $c = 39$ this is the computation of the book: $39 + 25 = 64$, the side is 8, and $8 - 5 = 3$ [@rosen1831, p. 16]. The shaded part of the figure is the gnomon of the [[cut-and-paste-geometry|cut and paste]] of Chapter 2 (@fig:meso-gnomon).

## The second kind with Rosen's letters

The figure for $x^2 + 21 = 10x$ is harder, because the number stands on the side of the square. Rosen gives it with letters, on pages 16 to 18. @fig:arab-two-roots copies his letters and draws the lengths of the example.

::: figure fig:arab-two-roots {fig=f12-arab-two-roots width=0.75}
The figure of al-Khwarizmi for $x^2 + 21 = 10x$, with Rosen's letters. The square $AD$ has side $x = 3$ and the rectangle $HB$ has area 21, so $HC = 10$. The square $MT$ on $TK = 5$ has area 25, and the strip $MR$ equals the strip $TA$. So the small square $KR$ is $25 - 21 = 4$. After [@rosen1831, pp. 16-18].
:::

::: theorem thm:arab-two-roots (The figure of the second kind) {lean="none: the proof compares areas of a figure, and its modern content is the identity of Elements II.5, which the text checks"}
Let $b, c > 0$, and let $x$ be a root of $x^2 + c = bx$ with $0 < x < b/2$. Then
$$ \left(\frac b2 - x\right)^2 = \left(\frac b2\right)^2 - c , $$ {#eq:arab-two-roots}
so $x = b/2 - \sqrt{(b/2)^2 - c}$. The number $b/2 + \sqrt{(b/2)^2 - c} = b - x$ is a second root.
:::

::: proof
We follow the steps of the book [@rosen1831, pp. 16-18]. Let $AD$ be a square of side $x$, with the upper side $AC$ and the right side $CD$. Join to it the rectangle $HB$, with breadth $HN = x$ and area $c$. The whole rectangle $HD$ has area $x^2 + c = bx$ and breadth $x$, so its length $HC$ is $b$.

Let $G$ be the middle of $HC$, so $GC = HG = b/2$, and let $GT$ be parallel to $CD$, with $GT = x$. Extend $TG$ beyond $G$ to $K$ with $TK = b/2$, and complete the square $MT$ with corners $M$, $K$, $T$ and $N$. Its area is $(b/2)^2$. On $KM$ take $KL = KG$, and let $LR$ meet $HC$ at $R$. Then $KR$ is a square with side $KG = b/2 - x$.

The rectangle $MR$ has sides $ML = b/2 - KG = x$ and $MH = KG$. The rectangle $TA$ has sides $TG = x$ and $GA = HA - HG = (b - x) - b/2 = b/2 - x$. So the two rectangles are equal. The square $MT$ is the rectangle $HT$, the rectangle $MR$ and the square $KR$. Put $TA$ in place of $MR$. The rectangles $HT$ and $TA$ make $HB$, whose area is $c$. So
$$ \left(\frac b2\right)^2 = c + KR , $$
and the square $KR$ is $(b/2)^2 - c$. This is @eq:arab-two-roots. Its side is $RG = GA = \sqrt{(b/2)^2 - c}$, and the root is $AC = GC - GA$.

For the second root, put $y = b - x$. Then $y^2 + c = b^2 - 2bx + (x^2 + c) = b^2 - bx = by$. In the figure, $y = CG + GR = CR$.
:::

For $b = 10$ and $c = 21$, the square $KR$ is 4 and $RG = 2$. So $AC = 5 - 2 = 3$. The book adds that $CG + GR = 7$ is "the root to a larger square" [@rosen1831, p. 18]. This is the second root of Section 6.3.

## What the figure proves

The figure assumes $x < b/2$, since the point $A$ lies between $G$ and $C$. If $x = b/2$, the square $KR$ shrinks to the point $G$, and @eq:arab-two-roots says $(b/2)^2 = c$. This is the equal case of the book. If $x > b/2$, then $b - x < b/2$, and the figure draws the other root. So one figure covers every case with roots.

In letters, the proof is the identity
$$ x(b - x) + \left(\frac b2 - x\right)^2 = \left(\frac b2\right)^2 , $$
with $x(b - x) = c$. This is @eq:eucl-ii5, the identity of Elements II.5 in @ex:eucl-ii5. Euclid's figure has lines and areas but no numbers. Al-Khwarizmi's figure has numbers: the rectangle $HB$ is 21, and the square $MT$ is 25. Each step of the rule in Section 6.3 becomes a step of the figure. Halving the roots is the point $G$, squaring the half is the square $MT$, and taking away the number leaves $KR$.

The book promises a figure for each of the three kinds that need halving [@rosen1831, p. 13]. Rosen's translation gives the one for the third kind, $x^2 = 3x + 4$, on pp. 19-20. @exr:arab-third-figure asks for such a figure with letters. Chapter 7 takes the thread of figures and rules to the cubic.

::: check chk:arab-proofs

1. In the second figure for $x^2 + 6x = 16$, what are the areas of the two rectangles and of the corner square? What is $x$?
2. Draw the figure of @thm:arab-two-roots for $x^2 + 16 = 10x$. Find $GC$, the square $KR$, $RG$, $AC$ and $CR$.
3. In the proof of @thm:arab-two-roots, why is the length $HC$ equal to $b$?
:::
