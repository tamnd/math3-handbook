---
title: Seven and one
---

In @sec:har-opening the value $\chi(\mathcal{A}, -1)$ counted the pieces that three lines cut from the plane. The value at $t = 1$ also counts something. Look again at the four positions of three lines, and now ask which pieces are bounded, that is, which pieces fit in a disc.

In case 1 the polynomial is $t^2 - 3t + 3$. Its value at $t = 1$ is $1$, and @fig:zsl-seven shows exactly one bounded piece, the triangle. In case 2 the polynomial is $t^2 - 3t + 2 = (t - 1)(t - 2)$. Its value at $t = 1$ is $0$, and no piece fits in a disc. Case 3 has the same polynomial, and again no piece fits in a disc: each piece contains a half-line that runs parallel to the two parallel lines.

Case 4 seems to break the pattern. The polynomial is $t^2 - 3t$, its value at $t = 1$ is $-2$, and the four pieces are strips, and no strip fits in a disc. But here the three lines are parallel, and the arrangement has the rank $1$. Up to the direction of the lines, the picture is three points on a line, and these cut the line into four intervals. Two of these intervals have a finite length, and $(-1)^1 \cdot (-2) = 2$.

So in all four cases $(-1)^{2} \chi(\mathcal{A}, -1)$ is the number of pieces, and $(-1)^{\operatorname{rank} \mathcal{A}} \chi(\mathcal{A}, 1)$ is the number of pieces that are bounded in the directions that the lines see. Is this chance? This chapter proves that it is not, for every arrangement of hyperplanes in $\mathbb{R}^n$. This is Zaslavsky's theorem.

@sec:zsl-regions makes the pieces precise as regions, and it defines the regions that are bounded "in the directions that the hyperplanes see". @sec:zsl-theorem proves the theorem with the recursion of @sec:har-recursion. Then the theorem counts regions of the arrangements of Chapter 12 (@sec:zsl-counting), orders and acyclic orientations (@sec:zsl-orientations), and faces of all dimensions (@sec:zsl-faces). @sec:zsl-beta reads the bounded regions as an invariant of a matroid, and @sec:zsl-shi counts the regions of the Shi arrangement with parking cars. @sec:zsl-outlook looks beyond the real numbers.

::: check chk:zsl-opening

1. Two lines cross in one point. Find $\chi(\mathcal{A}, t)$, its values at $t = -1$ and $t = 1$, and the pieces.
2. Four lines in general position have $\chi(\mathcal{A}, t) = t^2 - 4t + 6$ by @ex:har-general-lines. Predict the number of pieces and of bounded pieces, and check with a drawing.
:::
