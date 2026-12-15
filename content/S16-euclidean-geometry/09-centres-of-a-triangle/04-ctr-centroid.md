---
title: The centroid
---

Cut a triangle out of stiff card and try to balance it on the tip of a pencil. There is one point where it balances. This section finds the point with geometry.

::: definition def:ctr-median (Median of a triangle)
A **median of a triangle** is the segment from a vertex to the midpoint of the opposite side.
:::

A triangle $ABC$ has three medians. In this section $D$, $E$ and $F$ are the midpoints of $BC$, $CA$ and $AB$, so the medians are $AD$, $BE$ and $CF$ (@fig:ctr-centroid). In statistics, the median of a list of numbers is a different idea with the same name.

::: theorem thm:ctr-centroid (The medians are concurrent)
The three medians of a triangle $ABC$ meet at one point $G$. This point divides each median in the ratio $2 : 1$ from the vertex:
$$ AG = 2\,GD , \qquad BG = 2\,GE , \qquad CG = 2\,GF . $$
:::

::: figure fig:ctr-centroid {fig=s16-ctr-centroid width=0.57}
The medians $AD$, $BE$ and $CF$ meet at $G$. The midsegment $FE$ is parallel to $BC$ and half as long, and the shaded triangles $GFE$ and $GCB$ are similar with the ratio $1 : 2$.
:::

::: proof
The point $E$ is between $A$ and $C$, and $F$ is between $A$ and $B$. By @lem:ctr-cevians-cross, the medians $BE$ and $CF$ meet at a point $G$ that is between $B$ and $E$ and between $C$ and $F$.

By the midpoint theorem (@thm:pgm-midpoint), $FE \parallel BC$ and $FE = \tfrac{1}{2} BC$. Compare the triangles $GFE$ and $GCB$. The angles $\angle FGE$ and $\angle CGB$ are vertically opposite angles, so they are equal (@thm:prf-vertical-angles). The angles $\angle GFE$ and $\angle GCB$ are alternate angles at the parallels $FE$ and $BC$ cut by the line $CF$. The points $E$ and $B$ are on opposite sides of $CF$, because the segment $BE$ meets $CF$ at $G$. So these angles are equal (@thm:pll-parallel-alternate). By the test AA (@thm:smr-aa), $\triangle GFE \sim \triangle GCB$, and the ratio is
$$ \frac{GE}{GB} = \frac{GF}{GC} = \frac{FE}{CB} = \frac{1}{2} . $$
So $BG = 2\,GE$ and $CG = 2\,GF$. In particular, $G$ is the point of the segment $BE$ with $BG = \tfrac{2}{3} BE$.

Now do the same with the medians $BE$ and $AD$. They meet at a point $G'$ of the segment $BE$ with $BG' = 2\,G'E$, so $BG' = \tfrac{2}{3} BE$. By the ruler axiom (@def:prf-axiom-ruler) there is only one point of the segment $BE$ at the distance $\tfrac{2}{3} BE$ from $B$. So $G' = G$, the median $AD$ passes through $G$, and the same argument gives $AG = 2\,GD$.
:::

::: definition def:ctr-centroid (Centroid)
The point $G$ where the three medians meet is the centroid of the triangle.
:::

The proof found $G$ as the point two thirds of the way from each vertex to the midpoint of the opposite side. Once one median is known, this fact locates $G$ on it without the other two medians.

::: remark rem:ctr-balance (Why the card balances at the centroid)
Cut the card triangle into thin strips parallel to $BC$. The median $AD$ cuts each strip at its midpoint, by the intercept theorem of Chapter 6 (@exr:ctr-median-strips). So each strip balances on the median, and the whole triangle balances on the line $AD$. In the same way it balances on $BE$ and on $CF$, so it balances at the point $G$ that lies on all three lines. Archimedes gave this argument in his book on the balance of plane figures [@heath1897]. In N2 the same point appears as the centre of mass, computed with integrals.
:::

::: example ex:ctr-median-numbers (Lengths on a median)
In a triangle $ABC$ the median $AD$ is 12 cm long. Then $AG = 8$ cm and $GD = 4$ cm. If $BG = 7$ cm, the median $BE$ is $7 + 3.5 = 10.5$ cm long.
:::

::: example ex:ctr-centroid-coordinates (The centroid in coordinates)
Let $A = (0, 0)$, $B = (6, 0)$ and $C = (0, 9)$. The midpoint of $BC$ is $D = (3, 4.5)$. The point two thirds of the way from $A$ to $D$ is $G = (2, 3)$. Its coordinates are the means of the coordinates of the vertices: $\tfrac{1}{3}(0 + 6 + 0) = 2$ and $\tfrac{1}{3}(0 + 0 + 9) = 3$. @exr:ctr-centroid-mean shows that this holds for every triangle.
:::

::: check chk:ctr-centroid
1. The median $CF$ of a triangle is 9 cm. Find $CG$ and $GF$.
2. In the proof of @thm:ctr-centroid, which theorem gives $FE \parallel BC$?
3. Why do the medians $BE$ and $CF$ meet at all?
4. The vertices of a triangle are $(1, 2)$, $(5, 2)$ and $(3, 8)$. Find its centroid.
:::
