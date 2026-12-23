---
title: The theorem
---

## Three and three times eight

Now the number $27$ is a short count. It is enough to look at one plane (@fig:cubs-count).

::: theorem thm:cubs-27 (The 27 lines) {lean="none: Mathlib has no lines on smooth cubic surfaces with their count; the Lean files only check the configuration of the 27 lines"}
Every smooth cubic surface in $\mathbb{P}^3$ over an algebraically closed field contains exactly $27$ lines. This holds in every characteristic.
:::

::: proof
Let $S$ be a smooth cubic surface. By @thm:grsm-lines-surfaces it contains a line. By @thm:cubs-five-planes this line lies in a tritangent plane $H$. Let $l_1, l_2, l_3$ be the three lines in $S \cap H$.

Let $m$ be another line of $S$. By part 2 of @prop:cubs-plane-sections, $m \not\subset H$. So $m$ meets $H$ in one point $p$. This point is in $S \cap H$, so it is on one of the lines $l_1, l_2, l_3$. It is not on two of them. Otherwise these two and $m$ are three lines of $S$ through $p$. By @prop:cubs-three-lines they lie in one plane, and this plane is $H$. But $m \not\subset H$.

So each line of $S$ outside $H$ meets exactly one of $l_1$, $l_2$, $l_3$. By @thm:cubs-five-planes the line $l_i$ meets exactly ten others. Two of them lie in $H$, and the other $8$ do not. The number of all lines is therefore
$$ 3 + 8 + 8 + 8 = 27 . $$ {#eq:cubs-count}
:::

::: figure fig:cubs-count {fig=g7-cubs-count width=0.72}
The count of @thm:cubs-27. The triangle is a tritangent plane with its three lines. Each other line of the surface meets exactly one side, and each side meets eight of them.
:::

The proof did not find the equations of the lines, but it gives a way to compute them. From one line the zeros of a form of degree $5$ give ten others, and three such steps give all. These lines are the **twenty-seven lines on a cubic surface**.

The surface must be smooth. The surface $xyz = w^3$ has three lines (@ex:grsm-three-lines), and the surface of Cayley in @sec:cubs-real has nine. A cone over a cubic curve contains infinitely many. The field must be algebraically closed: over $\mathbb{R}$ the Fermat surface has three lines.

::: corollary cor:cubs-skew (Skew lines) {lean="none: the Lean files state the configuration of the 27 lines, but its identification with the lines of a smooth cubic surface needs the 27 lines theorem, which is not there"}
Let $l$ be a line on a smooth cubic surface $S$. Exactly $16$ lines of $S$ do not meet $l$. In particular $S$ contains two skew lines.
:::

::: proof
There are $27$ lines. One is $l$, and ten others meet $l$. So $27 - 1 - 10 = 16$ do not.
:::

::: example ex:cubs-fermat-ten (Counting on the Fermat surface)
The line $x + y = z + w = 0$ meets the line $x + \omega y = z + \omega'w = 0$ exactly when $\omega = 1$ or $\omega' = 1$. This gives $4$ lines of the same pairing. Consider now the line $x + \omega z = y + \omega'w = 0$. A common point $[s : -s : t : -t]$ satisfies $s = -\omega t$ and $s = -\omega't$. So the lines meet exactly when $\omega = \omega'$, and this gives $3$ lines. The third pairing gives $3$ lines in the same way. The sum is $4 + 3 + 3 = 10$, as the theorem says.
:::

::: check chk:cubs-theorem
1. Where does the proof use that $S$ is smooth?
2. Let $k = \mathbb{C}$, and let $F$ have real coefficients. Show that the number of the real lines of $S$ is odd.
3. How many of the $27$ lines meet neither of two given lines $l_1$ and $l_2$ that meet each other?
:::
