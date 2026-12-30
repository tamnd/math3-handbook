---
title: What the figures say about the ring
---

We now have a dictionary. On one side are figures of points and lines, on the other side are laws for a division ring $D$. We add two entries. The first one is about finite planes.

::: corollary cor:dsrg-finite (Finite Desarguesian planes) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a finite Desarguesian plane of order $n$. Then $\Pi$ is Pappian, $n$ is a prime power, and $\Pi$ is isomorphic to $\mathbf{P}^2(\mathbb{F}_n)$.
:::

::: proof
By @thm:dsrg-coordinates $\Pi \cong \mathbf{P}^2(D)$ for a division ring $D$. A line of $\mathbf{P}^2(D)$ has one point more than $D$ has elements. So $D$ has $n$ elements. By @thm:csa-little-wedderburn a finite division ring is a field. So $n$ is a prime power and $D \cong \mathbb{F}_n$. The plane is Pappian by @cor:dsrg-pappian.
:::

The corollary speaks only about points and lines: in a finite plane, if all figures of Desargues close, then all figures of Pappus close. But the proof goes through the ring, and it uses Wedderburn's theorem. In an infinite plane the claim is false. The plane $\mathbf{P}^2(\mathbb{H})$ is Desarguesian by @thm:dsrg-desargues, and it is not Pappian by @thm:rpp-pappus-commutative.

::: example ex:dsrg-open-pappus (An open figure over the quaternions)
We follow the proof of @thm:rpp-pappus-commutative with $a = i$ and $c = j$. In the chart $z = 1$ take the points $(1, 0)$, $(i, 0)$, $(j, 0)$ on the $x$-axis and $(0, 1)$, $(0, -i)$, $(0, -j)$ on the $y$-axis. The line through $(p, 0)$ and $(0, q)$ is $y = -q p^{-1} x + q$, with the slope on the left of $x$.

| Cross point | First line | Slope | Second line | Slope |
| --- | --- | --- | --- | --- |
| $C_{12}$ | $(1, 0)$, $(0, -i)$ | $i$ | $(i, 0)$, $(0, 1)$ | $i$ |
| $C_{13}$ | $(1, 0)$, $(0, -j)$ | $j$ | $(j, 0)$, $(0, 1)$ | $j$ |
| $C_{23}$ | $(i, 0)$, $(0, -j)$ | $k$ | $(j, 0)$, $(0, -i)$ | $-k$ |

In the first two rows the slopes are equal, so the cross points are on the line $z = 0$. In the third row they are not equal. The lines are $y = kx - j$ and $y = -kx - i$. They meet where $2kx = j - i$, so $x = -\frac{1}{2} k (j - i) = \frac{1}{2} (i + j)$, and then $y = kx - j = -\frac{1}{2}(i + j)$. So $C_{23}$ is in the chart, and the figure does not close.
:::

## Three diagonal points

Four points of which no three are on a line have six joining lines. These meet in three more points, the diagonal points $AB \cap CD$, $AC \cap BD$ and $AD \cap BC$. In a drawing they are never on one line. In the Fano plane they always are.

::: proposition prop:dsrg-fano (The diagonal points) {lean="none: this library has not stated it yet"}
Let $D$ be a division ring. If $2 = 0$ in $D$, then the three diagonal points of each quadrangle of $\mathbf{P}^2(D)$ lie on one line. If $2 \ne 0$ in $D$, then they do so for no quadrangle.
:::

::: proof
Let $[p], [q], [r], [o]$ be the four points. The vectors $p, q, r$ are a basis. So $o = p \alpha + q \beta + r \gamma$, and none of the scalars is $0$, since no three of the points are on a line. We replace $p$ by $p \alpha$, $q$ by $q \beta$ and $r$ by $r \gamma$. Then $o = p + q + r$. So $q + r = o - p$ is in the span of $q$ and $r$ and in the span of $o$ and $p$. So the diagonal points are
$$ [q + r], \qquad [p + r], \qquad [p + q] . $$ {#eq:dsrg-diagonal}
They lie on one line if and only if there are $\lambda, \mu, \nu$, not all $0$, with
$$ (q + r) \lambda + (p + r) \mu + (p + q) \nu = 0 . $$
This means $\mu + \nu = 0$, $\lambda + \nu = 0$ and $\lambda + \mu = 0$. The first two give $\lambda = \mu = -\nu$, and the third one becomes $2 \nu = 0$. If $2 = 0$, then $\lambda = \mu = \nu = 1$ is a solution. If $2 \ne 0$, then $\nu = 0$, and all three are $0$.
:::

The statement that the diagonal points of a quadrangle are never on one line is called **Fano's axiom**. The plane with seven points shows that it does not follow from P1, P2 and P3. In a Desarguesian plane one quadrangle decides about all others. In a plane that is not Desarguesian both kinds can occur together (@exr:dsrg-both-kinds).

::: example ex:dsrg-fano-small (Characteristic two and three)
Take the quadrangle $[1:0:0]$, $[0:1:0]$, $[0:0:1]$, $[1:1:1]$. The diagonal points are $[0:1:1]$, $[1:0:1]$ and $[1:1:0]$. The line through the first two is $x + y = z$. The third point is on it if and only if $1 + 1 = 0$. Over $\mathbb{F}_2$ and $\mathbb{F}_4$ this is so. Over $\mathbb{F}_3$ it is not, since $1 + 1 = 2$. There the line $x + y = z$ contains the point $[1:-1:0]$ of the line $z = 0$, which is neither a vertex of the quadrangle nor a diagonal point.
:::

## The dictionary

| In the plane | In the ring | Where |
| --- | --- | --- |
| all elations with one axis $l$ exist | a translation group $T$ with a division ring $K$ | @lem:dsrg-kernel |
| also all homologies with axis $l$ and one centre $O$ | $T$ has dimension $2$, and the plane is $\mathbf{P}^2(D)$ | @thm:dsrg-coordinates |
| each figure of Desargues closes | coordinates in a division ring $D$ | @thm:dsrg-coordinates |
| each figure of Pappus closes | $ab = ba$ for all $a, b \in D$ | @cor:dsrg-pappian |
| Fano's axiom | $2 \ne 0$ in $D$ | @prop:dsrg-fano |
| the plane is isomorphic to its dual | $D \cong D^{\mathrm{op}}$ | @thm:dsrg-plane, @thm:dsrg-coordinates |

The table has a gap. It says nothing on planes in which only some figures close. For those there are weaker number systems, and Chapter 6 treats them. The next chapter goes the other way and adds a dimension. Then the figure of Desargues closes for free.

::: check chk:dsrg-dictionary
1. Is there a finite plane that is Desarguesian and not Pappian? Is there an infinite one?
2. Find the three diagonal points of the quadrangle $[1:0:0]$, $[0:1:0]$, $[0:0:1]$, $[1:i:j]$ of $\mathbf{P}^2(\mathbb{H})$.
3. Does Fano's axiom hold in $\mathbf{P}^2(\mathbb{F}_9)$? And in $\mathbf{P}^2(\mathbb{F}_8)$?
:::
