---
title: Distance from a point to a line
---

A swimmer at a point $P$ in a lake wants to reach a straight shore as fast as possible. Which point of the shore is nearest? You know the answer from geometry: swim along the perpendicular to the shore. In this section we find that point with vectors and give a formula for the distance. Then we answer the questions about the ship of the opening.

## The closest point of a line

The [distance from a point to a line]{.idx sub="from a point to a line"} is the smallest distance from the point to a point of the line. The next proposition finds the point of the line where this smallest distance is reached.

::: proposition prop:line-foot (Foot of the perpendicular)
Let $\ell$ be the line $\mathbf{r} = \mathbf{a} + t\mathbf{d}$, and let $P$ be a point with position vector $\mathbf{p}$. Let $F$ be the point of $\ell$ with the parameter
$$ t_0 = \frac{\mathbf{d} \cdot (\mathbf{p} - \mathbf{a})}{\mathbf{d} \cdot \mathbf{d}}. $$ {#eq:line-foot}
Then $\overrightarrow{FP}$ is perpendicular to $\mathbf{d}$, and $F$ is the point of $\ell$ closest to $P$. Every other point $Q$ of $\ell$ has $PQ > PF$.
:::

::: proof
The point $F$ has $\mathbf{f} = \mathbf{a} + t_0\mathbf{d}$. Then
$$ \mathbf{d} \cdot (\mathbf{p} - \mathbf{f}) = \mathbf{d} \cdot (\mathbf{p} - \mathbf{a}) - t_0\,\mathbf{d} \cdot \mathbf{d} = 0 $$
by the choice of $t_0$. So $\overrightarrow{FP}$ is perpendicular to $\mathbf{d}$. Let $Q$ be another point of $\ell$, with $\mathbf{q} = \mathbf{a} + t\mathbf{d}$. Then $\overrightarrow{FQ} = (t - t_0)\mathbf{d}$ is perpendicular to $\overrightarrow{FP}$, and the triangle $PFQ$ has a right angle at $F$. By Pythagoras, $PQ^2 = PF^2 + FQ^2 > PF^2$, since $FQ > 0$.
:::

::: lean prop:line-foot
:::

The point $F$ is the [foot of the perpendicular]{.idx} from $P$ to $\ell$ (@fig:line-foot). If $P$ lies on $\ell$, then $F = P$. The vector $t_0\mathbf{d}$ is the [[vector-projection]] of $\mathbf{p} - \mathbf{a}$ on $\mathbf{d}$ from Chapter 3. So the foot is $A$ plus the projection of $\overrightarrow{AP}$ on the line.

::: figure fig:line-foot {fig=s23-line-foot width=0.55}
The foot $F$ of the perpendicular from $P$ to the line $\mathbf{r} = \mathbf{a} + t\mathbf{d}$. Here $\mathbf{a} = (1, 1)$, $\mathbf{d} = (3, 1)$ and $\mathbf{p} = (3, 4)$, so $t_0 = \tfrac{9}{10}$ and $F = (3.7, 1.9)$.
:::

In @fig:line-foot, $\mathbf{p} - \mathbf{a} = (2, 3)$, so $\mathbf{d} \cdot (\mathbf{p} - \mathbf{a}) = 6 + 3 = 9$ and $\mathbf{d} \cdot \mathbf{d} = 10$. Then $t_0 = \tfrac{9}{10}$, $F = (1 + 2.7, \; 1 + 0.9) = (3.7, 1.9)$, and $\overrightarrow{FP} = (-0.7, 2.1)$. The distance is $\lVert \overrightarrow{FP} \rVert = \sqrt{0.49 + 4.41} = \sqrt{4.9} = 7 / \sqrt{10} \approx 2.21$.

## A formula for the distance

When the line has an equation $n_1 x + n_2 y = c$, the distance has a short formula.

::: theorem thm:distance-point-line (Distance from a point to a line)
Let $\ell$ be the line $n_1 x + n_2 y = c$ with $\mathbf{n} = (n_1, n_2) \ne \mathbf{0}$, and let $P = (x_0, y_0)$. The distance from $P$ to $\ell$ is
$$ \frac{|n_1 x_0 + n_2 y_0 - c|}{\sqrt{n_1^2 + n_2^2}} = \frac{|\mathbf{n} \cdot \mathbf{p} - c|}{\lVert \mathbf{n} \rVert}. $$ {#eq:distance-point-line}
:::

::: proof
The plan: we walk from $P$ along the normal until we reach $\ell$, and show that the point we reach is the foot of the perpendicular.

Put $k = (\mathbf{n} \cdot \mathbf{p} - c) / (\mathbf{n} \cdot \mathbf{n})$, and let $F$ be the point with $\mathbf{f} = \mathbf{p} - k\mathbf{n}$. Then $\mathbf{n} \cdot \mathbf{f} = \mathbf{n} \cdot \mathbf{p} - k\,\mathbf{n} \cdot \mathbf{n} = c$, so $F$ lies on $\ell$. For each point $Q$ of $\ell$ we have $\mathbf{n} \cdot \mathbf{q} = c$, so
$$ \overrightarrow{FP} \cdot \overrightarrow{FQ} = k\mathbf{n} \cdot (\mathbf{q} - \mathbf{f}) = k(c - c) = 0. $$
So the triangle $PFQ$ has a right angle at $F$, and $PQ^2 = PF^2 + FQ^2 \ge PF^2$. The distance from $P$ to $\ell$ is therefore $PF = \lVert k\mathbf{n} \rVert = |k| \, \lVert \mathbf{n} \rVert$. Since $\mathbf{n} \cdot \mathbf{n} = \lVert \mathbf{n} \rVert^2$, this is $|\mathbf{n} \cdot \mathbf{p} - c| / \lVert \mathbf{n} \rVert$.
:::

::: lean thm:distance-point-line
:::

The box above shows the theorem as the proof assistant Lean states it.

@fig:line-distance gives a second view of the formula. Take any point $A$ of the line. The distance is the length of the shadow of $\overrightarrow{AP}$ on the normal, and $\mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = \mathbf{n} \cdot \mathbf{p} - c$.

::: example ex:line-distance
The distance from $P = (5, 4)$ to the line $3x + 4y = 12$ is
$$ \frac{|3 \cdot 5 + 4 \cdot 4 - 12|}{\sqrt{3^2 + 4^2}} = \frac{19}{5} = 3.8. $$
The point $(1, 1)$ gives $|3 + 4 - 12| / 5 = 1$. The number $3x_0 + 4y_0 - 12$ is positive for $P$ and negative for $(1, 1)$, so the two points lie on different sides of the line.
:::

::: figure fig:line-distance {fig=s23-line-distance width=0.55}
The distance from $P = (5, 4)$ to the line $3x + 4y = 12$. The tinted rectangle shows that $PF$ is as long as the shadow $AN$ of $\overrightarrow{AP}$ on the normal $\mathbf{n} = (3, 4)$ through $A = (4, 0)$. Both are $3.8$.
:::

::: pitfall pit:line-distance-absolute (Keep the absolute value, and divide by the length)
Without the absolute value, @eq:distance-point-line can give a negative number, and a distance is never negative. The sign tells only on which side of the line $P$ lies. A second mistake is to forget to divide by $\lVert \mathbf{n} \rVert$. Write the line first in the form $n_1 x + n_2 y = c$, with only $c$ on the right side.
:::

## The ship and the lighthouse

Now we can answer the questions of the opening.

::: example ex:line-lighthouse
The ship is at $\mathbf{r} = (1, 1) + t(2, 1)$, with $t$ in steps of 10 minutes after 12:00, and the lighthouse is at $L = (6, 6)$. By @eq:line-foot, with $\mathbf{l} - \mathbf{a} = (5, 5)$,
$$ t_0 = \frac{(2, 1) \cdot (5, 5)}{(2, 1) \cdot (2, 1)} = \frac{15}{5} = 3. $$
So the ship is closest to the lighthouse at $t = 3$, which is 12:30, at the point $C = (7, 4)$ (@fig:line-lighthouse). The distance is $\lVert (6, 6) - (7, 4) \rVert = \sqrt{1 + 4} = \sqrt{5} \approx 2.24$ km. The formula of @thm:distance-point-line agrees: the path is $x - 2y = -1$, and $|6 - 12 + 1| / \sqrt{5} = 5 / \sqrt{5} = \sqrt{5}$.
:::

::: figure fig:line-lighthouse {fig=s23-line-lighthouse width=0.7}
The ship passes closest to the lighthouse $L$ at 12:30, at the point $C = (7, 4)$. There the line from $L$ is perpendicular to the path, and $LC = \sqrt{5} \approx 2.24$ km.
:::

The first method gives the time and the place. The formula gives only the distance, but it is faster. Use the method that answers the question you have.

::: check chk:distance
1. Find the distance from $(2, 3)$ to the line $4x - 3y = 5$.
2. Find the foot of the perpendicular from $(0, 5)$ to the line $\mathbf{r} = t(1, 2)$.
3. A point $P$ has the distance 0 from a line. What does this say about $P$?
:::
