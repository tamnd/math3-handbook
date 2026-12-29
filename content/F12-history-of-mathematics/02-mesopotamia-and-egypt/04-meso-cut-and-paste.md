---
title: Cut and paste
---

Chapter 1 quoted the five steps of BM 13901 #1 in Høyrup's translation (@sec:srcm-editions). Høyrup reads the steps as moves on a figure [@hoyrup2017, pp. 40-41]. A side and an area cannot be added as they are, so the scribe "posits" the projection 1: a strip of width 1 stands on the side of the square. Square and strip form a rectangle with sides $x$ and $x + 1$ and area 45′. The scribe breaks the strip into halves and moves the outer half below the square. The rectangle becomes a gnomon, in Høyrup's words "a square from which a smaller square is lacking in a corner" (p. 41). The scribe joins the missing square of area 15′, finds the side 1 of the completed square, and tears out 30′ again. @fig:meso-gnomon shows these moves for a strip of any width $b$.

::: figure fig:meso-gnomon {fig=f12-meso-gnomon width=0.85}
The moves of BM 13901 #1 for a strip of width $b$. Left: the square $x^2$ and the strip, cut into halves. Right: the outer half (tinted) lies below the square, and the rectangle becomes a gnomon of the same area $c$. The dashed corner $(b/2)^2$ completes a square of side $x + b/2$. After Høyrup's figure 3.1, not to scale.
:::

**Cut-and-paste geometry** is the method of these moves. Numbers stand for lengths and areas. The solver cuts figures into pieces and moves the pieces, which keeps the areas, until a square of known area appears.

## The general rule

The moves do not depend on the numbers 1 and 45′. With a strip of width $b$ the rectangle has area $x(x + b) = c$. The gnomon has the same area, and the corner has area $(b/2)^2$. So the completed square has area $(b/2)^2 + c$ and side $x + b/2$.

::: proposition prop:meso-cut-and-paste (The cut-and-paste rule) {lean="none: a short fact of school algebra"}
Let $b > 0$ and $c > 0$. The equation $x^2 + bx = c$ has exactly one positive root,
$$ x = \sqrt{(b/2)^2 + c} - b/2. $$ {#eq:meso-cut-and-paste}
:::

::: proof
For every real $x$ we have $x^2 + bx + (b/2)^2 = (x + b/2)^2$. So $x^2 + bx = c$ holds if and only if $(x + b/2)^2 = (b/2)^2 + c$. Let $s = \sqrt{(b/2)^2 + c}$. Since $c > 0$, we have $s^2 > (b/2)^2$, so $s > b/2 > 0$. Now $(x + b/2)^2 = s^2$ holds if and only if $x + b/2 = s$ or $x + b/2 = -s$. So the roots are $s - b/2$ and $-s - b/2$. The first is positive because $s > b/2$, and the second is negative. So exactly one root is positive, and it is the number in @eq:meso-cut-and-paste.
:::

With $b = 1$ and $c = 3/4$, @eq:meso-cut-and-paste gives $\sqrt{1/4 + 3/4} - 1/2 = 1/2$, the 30′ of the tablet. Each step of the scribe is one operation of the formula: "break" gives $b/2$, "make hold" gives $(b/2)^2$, "join" adds $c$, "is equal" takes the side $s$, and "tear out" subtracts $b/2$. The table of @sec:srcm-editions sets these steps beside our algebra.

## What the proof adds

Høyrup notes that the text gives "no explicit argument" that the procedure is correct, and adds: "On the other hand it is intuitively clear that it must be so" (p. 41). He calls the approach "naive", and says that our step-by-step work with equations is no less naive (pp. 41-42). The proof adds three things to the text. It holds for all $b, c > 0$, not for one pair of numbers. It shows that no other positive number solves the problem, which the figure does not show. And it finds a second root, which the figure cannot hold.

The second root is negative, and a side cannot be negative. Høyrup puts it so: "It is obvious that a negative solution would make no sense in this concrete interpretation" (p. 42). He also corrects a common story: "Certain general expositions of the history of mathematics claim that the Babylonians did know of negative numbers. This is a legend based on sloppy reading." (p. 42). Some texts say that $B$ falls short of $A$ by $d$, where others say that $A$ exceeds $B$ by $d$. Neugebauer wrote the first form as $B - A = -d$, and readers of his formulas found negative numbers that the texts do not have (pp. 42-43). The quotations are from Høyrup's book under the licence CC BY-NC-SA.

The next problem of the tablet tears the side out of the area, $x^2 - x = 14,30$, and uses the same moves (@exr:meso-bm13901-two). Its numbers are not in the table of squares, so Høyrup concludes that the scribe built the problem backwards from a known answer (p. 45).

@prop:meso-cut-and-paste completes step 1 of the milestone thread (@sec:srcm-milestone). The tablet gives a procedure for one problem. The proposition gives the rule for all problems of this form, and a proof that the rule finds the only positive root.

::: check chk:meso-cut-and-paste

1. Solve $x^2 + 2x = 3$ by the steps of the scribe, and check the answer.
2. The roots of $x^2 + bx - c$ have the product $-c$. Use this to show again that $x^2 + bx = c$ with $b, c > 0$ has one positive root.
3. The equation $x^2 + 2 = 3x$ has two positive roots. Find them. Why does @prop:meso-cut-and-paste not apply to it?
:::
