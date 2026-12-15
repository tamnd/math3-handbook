---
title: "Complementary angles, and how the ratios grow"
---

Look again at the table of Section 2. The row of the cosine is the row of the sine read from right to left: $\cos 20^\circ = \sin 70^\circ$ and $\cos 40^\circ = \sin 50^\circ$. Also, the sine grows from left to right and the cosine falls. In this section we prove both facts. The second one tells us that an acute angle is fixed by its sine, and this is what we need to find angles in Section 4.

## Complementary angles

The two acute angles of a right triangle add up to $90^\circ$, since all three angles add up to $180^\circ$ (@thm:pll-angle-sum). So they are [[complementary-angles|complementary angles]].

::: proposition prop:rtt-complement (The ratios of complementary angles)
For every acute angle $A$,
$$ \sin(90^\circ - A) = \cos A, \qquad \cos(90^\circ - A) = \sin A, \qquad \tan(90^\circ - A) = \frac{1}{\tan A} . $$
:::

::: proof
Take a triangle $ABC$ with the right angle at $C$ and the angle $A$ at the vertex $A$. Its angle at $B$ is $90^\circ - A$. By @eq:rtt-abc,
$$ \sin B = \frac{b}{c} = \cos A, \qquad \cos B = \frac{a}{c} = \sin A, \qquad \tan B = \frac{b}{a} = \frac{1}{a/b} = \frac{1}{\tan A} . $$
The side opposite $B$ is the side adjacent to $A$, and this is the whole proof.
:::

The name "cosine" comes from this fact: the cosine of $A$ is the sine of the complement of $A$. The notes at the end of the chapter give the history.

::: example ex:rtt-forty-five (The sine of $45^\circ$)
The complement of $45^\circ$ is $45^\circ$, so @prop:rtt-complement gives $\sin 45^\circ = \cos 45^\circ$. Put $s = \sin 45^\circ$. By @prop:rtt-basic, $s^2 + s^2 = 1$, so $s^2 = \frac12$. Since $s > 0$,
$$ \sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt 2} = \frac{\sqrt 2}{2} \approx 0.7071, \qquad \tan 45^\circ = 1 . $$
We found an exact value with no calculator and no drawing. Chapter 2 finds more values of this kind.
:::

## The ratios grow or fall with the angle

::: proposition prop:rtt-increasing (Larger angle, larger sine)
Let $A$ and $B$ be acute angles with $A < B$. Then
$$ \tan A < \tan B, \qquad \sin A < \sin B, \qquad \cos A > \cos B . $$
:::

::: proof
Draw a segment $OX$ of length 1, and the line $\ell$ through $X$ perpendicular to $OX$. On one side of $OX$, draw the rays from $O$ at the angles $A$ and $B$ to $OX$. They meet $\ell$ at the points $P$ and $Q$, as in @fig:rtt-growth (a). The triangles $OXP$ and $OXQ$ have the right angle at $X$ and the adjacent side 1, so $XP = \tan A$ and $XQ = \tan B$.

Suppose that $XQ \le XP$. Then $Q$ lies on the segment $XP$, so the ray $OQ$ lies inside the angle $XOP$ or on its side $OP$. Then $\angle XOQ \le \angle XOP$, that is, $B \le A$. This is false, so $XQ > XP$ and $\tan A < \tan B$.

For the cosine, divide the equation $\sin^2 A + \cos^2 A = 1$ of @prop:rtt-basic by $\cos^2 A$. By (b) of the same proposition this gives
$$ \tan^2 A + 1 = \frac{1}{\cos^2 A} , $$
and the same holds for $B$. Now $0 < \tan A < \tan B$ gives $\tan^2 A + 1 < \tan^2 B + 1$, so $\frac{1}{\cos^2 A} < \frac{1}{\cos^2 B}$ and $\cos^2 A > \cos^2 B$. Both cosines are positive, so $\cos A > \cos B$. Last, $\sin^2 A = 1 - \cos^2 A < 1 - \cos^2 B = \sin^2 B$, and both sines are positive, so $\sin A < \sin B$.
:::

::: figure fig:rtt-growth {fig=s19-rtt-growth width=1}
(a) The rays at the angles $A < B$ meet the line $\ell$ at $P$ and $Q$, with $XP = \tan A < XQ = \tan B$. (b) The sine (solid) grows and the cosine (dashed) falls as the angle goes from $0^\circ$ to $90^\circ$. The two curves cross at $45^\circ$, at the height $\frac{\sqrt2}{2} \approx 0.71$.
:::

::: corollary cor:rtt-one-angle (One ratio fixes the angle)
Two acute angles with the same sine are equal. The same holds for two acute angles with the same cosine, or with the same tangent.
:::

::: proof
Let $\sin A = \sin B$. If $A < B$, then $\sin A < \sin B$ by @prop:rtt-increasing, and if $B < A$, then $\sin B < \sin A$. Both are false, so $A = B$. The proof for the cosine and the tangent is the same.
:::

So for a number $s$ with $0 < s < 1$ there is at most one acute angle with the sine $s$. There is also at least one: draw a right triangle with the hypotenuse 1 and a leg $s$, and look at the angle opposite the leg. The calculator finds this angle for us, as Section 4 shows.

::: pitfall pit:rtt-not-proportional (The sine is not proportional to the angle)
The sine grows with the angle, but not at a fixed rate. Doubling the angle does not double the sine: $\sin 30^\circ = 0.5$, but $\sin 60^\circ \approx 0.866$, not 1. In @fig:rtt-growth (b) the curve of the sine bends, and it is not a line through the origin.
:::

::: example ex:rtt-compare (Comparing without a calculator)
Which is larger, $\sin 35^\circ$ or $\cos 35^\circ$? By @prop:rtt-complement, $\cos 35^\circ = \sin 55^\circ$. Since $35^\circ < 55^\circ$, @prop:rtt-increasing gives $\sin 35^\circ < \sin 55^\circ = \cos 35^\circ$. In the same way $\sin A < \cos A$ for every acute $A < 45^\circ$, and $\sin A > \cos A$ for every acute $A > 45^\circ$.
:::

::: check chk:rtt-complement
1. Write $\cos 72^\circ$ as the sine of an angle, and $\tan 25^\circ$ with the tangent of another angle.
2. Without a calculator, put in order: $\sin 20^\circ$, $\cos 20^\circ$, $\sin 50^\circ$.
3. Compute $\tan A \cdot \tan(90^\circ - A)$ for every acute angle $A$.
:::
