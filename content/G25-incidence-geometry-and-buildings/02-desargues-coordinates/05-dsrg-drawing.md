---
title: The same ring by drawing
---

The division ring of the last section is made of maps. We now return to the paper and find the same ring with a ruler. The sum was drawn in @sec:dsrg-opening. A product is drawn in the same way, with a stretching in place of a shift.

Let $m$ and $l$ be two lines of a plane, and $X = m \cap l$. Choose two points $O \ne I$ of $m$ that are not $X$. Let $m^*$ be the set of all points of $m$ except $X$. For $A, B \in m^*$ and a helping point $P$ that is not on $m$ and not on $l$ we draw two points of $m$.

The sum $S$ of $A$ and $B$:
$$ Y = OP \cap l, \quad Q = PX \cap AY, \quad Z = PB \cap l, \quad S = QZ \cap m . $$ {#eq:dsrg-sum}
The product $S$ of $A$ and $B$:
$$ W = IP \cap l, \quad Q = OP \cap BW, \quad Z = PA \cap l, \quad S = QZ \cap m . $$ {#eq:dsrg-product}

With $l$ at infinity the second construction draws a parallel to $IP$ through $B$, and then a parallel to $PA$ through $Q$. On paper the triangles $OIP$ and $OBQ$ are similar, with the ratio $b$. So $Q$ is $P$ stretched by $b$, and $S$ is $A$ stretched by $b$. This is the number $ab$. @fig:dsrg-product shows the steps with the numbers $2$ and $3$.

::: example ex:dsrg-two-times-three (Two times three)
Let $m$ be the $x$-axis with $O = (0, 0)$, $I = (1, 0)$, $A = (2, 0)$ and $B = (3, 0)$, and choose $P = (0, 1)$. The line $IP$ is $x + y = 1$. Its parallel through $B$ is $x + y = 3$, and it meets $OP$ in $Q = (0, 3)$. The line $PA$ is $x + 2y = 2$. Its parallel through $Q$ is $x + 2y = 6$, and it meets $m$ in $S = (6, 0)$. So $2 \cdot 3 = 6$.

For the sum with the same $P$, the line $AY$ is $x = 2$, and $Q = (2, 1)$. The line $PB$ is $x + 3y = 3$. Its parallel through $Q$ is $x + 3y = 5$, so $S = (5, 0)$ and $2 + 3 = 5$.
:::

::: figure fig:dsrg-product {fig=g25-dsrg-product width=0.8}
The product of $A = 2$ and $B = 3$ on the line $m$, with the helping point $P$. The line $BQ$ is parallel to $IP$, and $QS$ is parallel to $PA$. The point $S$ is $6$.
:::

::: proposition prop:dsrg-drawing (Sum and product by drawing) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a Desarguesian plane, with $m$, $l$, $O$ and $I$ as above.

1. The points @eq:dsrg-sum and @eq:dsrg-product do not depend on the helping point $P$. We write them as $A + B$ and $A \cdot B$.
2. With these operations $m^*$ is a division ring. Its zero is $O$ and its one is $I$. It is isomorphic to the division ring $D$ of @thm:dsrg-coordinates.
:::

::: proof
*The sum.* By @lem:dsrg-translations there is one $\tau \in T$ with $\tau(O) = A$. It is $0$ or has the centre $X$. It fixes $Y$ and the line $PX$. So $\tau(P)$ is on $PX$ and on $\tau(OP) = \tau(OY) = AY$. These lines are different, since $Y \ne X$, so $\tau(P) = Q$. The line $PB$ goes through $Z$, so $\tau(PB) = QZ$. The point $\tau(B)$ is on this line and on $m$, so it is $S$. So $S = \tau(B)$, and $P$ plays no role in this.

*The product.* Let first $B \ne O$. By @cor:dsrg-all there is a $\delta \in \Gamma(O, l)$ with $\delta(I) = B$. It is unique. It fixes $W$, so $\delta(IP) = BW$. It fixes the line $OP$, so $\delta(P) = OP \cap BW = Q$. It fixes $Z$, so $\delta(PA) = QZ$. The point $\delta(A)$ is on this line and on $m$, so it is $S$. So $S = \delta(A)$ does not depend on $P$. If $B = O$, then $Q = O$. The line $OZ$ is not $m$, since $Z \ne X$. So $S = O$ for each $P$.

*The ring.* For $A \in m^*$ let $\tau_A \in T_X$ be the element with $\tau_A(O) = A$, and put $e = \tau_I$. By @thm:dsrg-coordinates and its proof, $T_X$ is a right vector space of dimension $1$ over $D$. So for each $A \in m^*$ there is exactly one $a \in D$ with $\tau_A = e a$, and $A \mapsto a$ is a bijection from $m^*$ to $D$. It maps $O$ to $0$ and $I$ to $1$. We have seen that $A + B = \tau_A(B) = \tau_A \tau_B (O)$. So $\tau_{A + B} = \tau_A + \tau_B$, and $A + B$ goes to $a + b$.

Let $B \ne O$ and $\delta$ as above. As in @eq:dsrg-conjugate, $\delta \tau_A \delta^{-1}$ maps $O$ to $\delta(A) = A \cdot B$. So $\tau_{A \cdot B} = \kappa_\delta(\tau_A)$. For $A = I$ this is $\kappa_\delta(e) = \tau_B = e b$, so $\kappa_\delta$ is the element $b$ of $D = K^{\mathrm{op}}$. Then
$$ \tau_{A \cdot B} = \tau_A b = (e a) b = e (ab) . $$ {#eq:dsrg-product-ring}
So $A \cdot B$ goes to $ab$. For $B = O$ both are $0$.
:::

In $\mathbf{P}^2(D)$ take the $x$-axis for $m$, the line $z = 0$ for $l$, and $O = (0, 0)$, $I = (1, 0)$ in the chart $z = 1$. Then $A = (a, 0)$ and $B = (b, 0)$ give $A + B = (a + b, 0)$ and $A \cdot B = (ab, 0)$. To see the product, take $P = (0, 1)$. The points of the line $BW$ are $(b, 0) + (-1, 1) \lambda$, so $Q = (0, b)$. The points of the line $QZ$ are $(0, b) + (a, -1) \lambda$, and $\lambda = b$ gives $(ab, 0)$. Over $\mathbb{H}$ the points $(i, 0)$ and $(j, 0)$ have the product $(k, 0)$ in one order and $(-k, 0)$ in the other.

## The laws as figures

Each law of a division ring is now a statement on points and lines. Some of them hold because a collineation carries one figure to another one.

- *The sum commutes*, since $A + B = \tau_A \tau_B(O)$ and $T$ is abelian. The group $T$ is abelian because it has elations with different centres (@thm:plax-elation-group). In a Pappian plane a figure gives a second proof (@exr:dsrg-commute-figure).
- *The product is associative*, since $A \cdot B = \delta_B(A)$, where $\delta_B \in \Gamma(O, l)$ maps $I$ to $B$. Both $\delta_{B \cdot C}$ and $\delta_C \delta_B$ map $I$ to $B \cdot C$, so they are equal.
- *The first distributive law* is $(A + B) \cdot C = A \cdot C + B \cdot C$. The homology $\delta_C$ fixes $O$ and maps $l$ and $m$ to themselves. So it maps a figure of the sum @eq:dsrg-sum to another one, with $\delta_C(P)$ as the helping point.
- *The second distributive law* is $A \cdot (B + C) = A \cdot B + A \cdot C$. In the chart let $\lambda$ be the map $(x, y) \mapsto (ax, y)$ with $a \ne 0$. It is a homology with the centre $X$, and its axis is the line $x = 0$ through $O$. It maps $l$ and $m$ to themselves and fixes $O$. So it also maps a figure of the sum to another one, and on $m$ it is $B \mapsto A \cdot B$.

So the two distributive laws come from two different homologies: one has the centre $O$, and the other has an axis through $O$. In a plane that is not Desarguesian, one of them can hold and the other can fail. Chapter 6 has examples. The product commutes when these two kinds of homologies agree on $m$. No collineation gives this in general, and the next section finds the figure for it.

::: check chk:dsrg-drawing
1. Draw $3 \cdot 2$ with the points of @ex:dsrg-two-times-three and the same $P$. Which point is $Q$ now?
2. The line $m$ is the $x$-axis over $\mathbb{F}_5$, and $P = (0, 1)$. Find $Q$ and $S$ for the product of $3$ and $4$.
3. Which point $B$ has $A \cdot B = I$? Give a drawing that starts with $P$ and $A$.
:::
