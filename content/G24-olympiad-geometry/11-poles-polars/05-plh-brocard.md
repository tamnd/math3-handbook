---
title: Brocard's theorem
---

Four points of a circle give six lines, in three pairs of opposite lines. Each pair has a meeting point, and @lem:plh-diagonal-polar says that the line through two of them is the polar of the third. So the three points and the centre form a figure with three right angles.

::: theorem thm:plh-brocard (Brocard's theorem) {lean="none: G24 writes no Lean; the proof applies the lemma on the diagonal points three times"}
Let $A$, $B$, $C$, $D$ be four different points of a circle $\omega$ with the centre $O$. Let the lines $AB$ and $CD$ meet at $P$, the lines $AD$ and $BC$ at $Q$, and the lines $AC$ and $BD$ at $R$.

(a) The polars of $P$, $Q$, $R$ are the lines $QR$, $RP$, $PQ$.

(b) The points $P$, $Q$, $R$ form a triangle, and $O$ is its orthocentre.
:::

If a pair of opposite lines is parallel, its meeting point is missing, and the theorem does not apply. Let $AB \parallel CD$, and let the other two pairs meet. Then @exr:plh-brocard-parallel shows that $Q$ and $R$ lie on the line through $O$ perpendicular to $AB$, and that $R$ lies on the polar of $Q$. @fig:plh-brocard shows the theorem.

::: figure fig:plh-brocard {fig=g24-plh-brocard width=0.75}
The lines of four points of a circle meet at $P$, $Q$, $R$. Each side of the triangle $PQR$ lies on the polar of the opposite vertex, and the centre $O$ is the orthocentre (grey altitudes).
:::

::: proof
(a) @lem:plh-diagonal-polar gives that $P \ne O$ and that the polar of $P$ is $QR$. Apply the lemma to the points $A$, $D$, $B$, $C$ in this order. Then the lines $AD$ and $BC$ meet at $Q$, the lines $AC$ and $DB$ at $R$, and the lines $AB$ and $DC$ at $P$. So $Q \ne O$, and the polar of $Q$ is $RP$. The points $A$, $C$, $B$, $D$ give in the same way that $R \ne O$ and that the polar of $R$ is $QP$.

(b) The points $Q$ and $R$ are different. Otherwise the lines $AD$ and $AC$ meet at $Q = R$, so $Q = A$, and $A$ lies on the line $BC$. In the same way $P \ne Q$ and $P \ne R$. By La Hire's theorem (a), a point lies on its own polar only if it lies on $\omega$, and $P$ does not (@lem:plh-diagonal-polar). So $P$ is not on the line $QR$, and $PQR$ is a triangle.

The polar $QR$ of $P$ is perpendicular to $OP$, so the line $OP$ is the altitude from $P$. In the same way $OQ$ is the altitude from $Q$. So $O$ lies on two altitudes, and it is the orthocentre.
:::

A triangle in which each side line is the polar of the opposite vertex is *self-polar*. So $PQR$ is self-polar.

::: example ex:plh-brocard-orthogonal (A circle on a side of Brocard's triangle)
With the points of @thm:plh-brocard, prove that the circle with the diameter $PQ$ is orthogonal to $\omega$.
:::

*How the figure leads to the idea.* The point $Q$ lies on the polar of $P$. The test for orthogonal circles asks for the power of $O$, and La Hire's theorem gives the dot product $P \cdot Q$. With $O$ as the origin these two numbers are equal.

::: proof
Take $O$ as the origin, and let $r$ be the radius of $\omega$. By @thm:plh-brocard (a), $Q$ lies on the polar of $P$, so $P \cdot Q = r^2$ by La Hire's theorem (a). The circle $\sigma$ with the diameter $PQ$ has the centre $(P + Q)/2$ and the radius $\lvert P - Q \rvert / 2$. So, by @prop:dot-rules,
$$ \operatorname{pow}(O, \sigma) = \frac{\lvert P + Q \rvert^2 - \lvert P - Q \rvert^2}{4} = P \cdot Q = r^2 . $$
By @prop:rax-orthogonal, $\sigma$ and $\omega$ are orthogonal.
:::

::: check chk:plh-brocard

1. Let $A$, $B$, $C$, $D$ lie on $\omega$ in this order. Which of $P$, $Q$, $R$ lie inside $\omega$?
2. Why does $O$ never lie on a side of the triangle $PQR$?
3. The tangents from $P$ touch $\omega$ at $U$ and $V$. On which line do $U$ and $V$ lie?
:::
