---
title: The lantern relation
---

Let $L$ be a disc with three holes. Its boundary consists of the outer circle $d_0$ and the circles $d_1, d_2, d_3$ of the holes. We write $T_{d_j}$ for the twist about a curve parallel to $d_j$. The holes lie at the corners of a triangle, clockwise in the order $1, 2, 3$. Let $x$ be a round curve around the holes $1$ and $2$, let $y$ go around $2$ and $3$, and $z$ around $3$ and $1$ (@fig:mcgs-lantern).

::: figure fig:mcgs-lantern {fig=g17-mcgs-lantern width=1.0}
Left: the disc with three holes and the curves $x, y, z$, each around two holes. Middle: the arcs $e_1, e_2, e_3$ from the point $*$ to the holes. Right: the image of $e_1$ under $T_xT_yT_z$. It goes once around all holes and once around the hole $1$.
:::

::: proposition prop:mcgs-lantern (The lantern relation) {lean="none: Dehn twists are not in Mathlib"}
In $\operatorname{Mod}(L)$, and in $\operatorname{Mod}(S)$ for each surface $S$ that contains $L$,
$$ T_xT_yT_z = T_{d_0}T_{d_1}T_{d_2}T_{d_3} . $$ {#eq:mcgs-lantern}
:::

This is the **lantern relation**. The order matters: $x, y, z$ follow each other clockwise, and $T_z$ comes first.

::: proof
Choose a point $*$ on $d_0$ near the hole $2$, and arcs $e_j$ from $*$ to $d_j$ that start at $*$ in the order $1, 2, 3$ from left to right, as in the figure. They cut $L$ into a disc. By @lem:mcgs-arcs it is enough to compare the images of the $e_j$ up to homotopy with fixed ends.

Let $u_j$ be the loop from $*$ along $e_j$, once around $d_j$ counterclockwise, and back. The loop $u_1u_2u_3$ runs counterclockwise once around all holes. Put
$$ X = u_1u_2, \quad Y = u_2u_3, \quad U = u_1u_2u_3, \quad Z_1 = U u_2^{-1}, \quad Z_3 = u_2^{-1}U . $$
The curve $x$ is the loop $X$, without its base point, and $y$ is $Y$. The curve $z$ passes below the hole $2$. If you go to $z$ along $e_1$ and then once around, you get $Z_1$, and along $e_3$ you get $Z_3$. An arc that enters one of the curves turns left, so it first goes around clockwise. This gives the table. All arcs that are not named stay fixed, and each $u_j$ changes with its arc.

| Map | Images of arcs | Images of loops |
| --- | --- | --- |
| $T_x$ | $e_j \mapsto X^{-1}e_j$ for $j = 1, 2$ | $u_j \mapsto X^{-1}u_jX$ |
| $T_y$ | $e_j \mapsto Y^{-1}e_j$ for $j = 2, 3$ | $u_j \mapsto Y^{-1}u_jY$ |
| $T_z$ | $e_j \mapsto Z_j^{-1}e_j$ for $j = 1, 3$ | $u_j \mapsto Z_j^{-1}u_jZ_j$ |

Now we compute. $T_y$ fixes $Y$ and $u_1$, so it sends $Z_1 = u_1Yu_2^{-1}$ to $u_1u_2^{-1}Y = u_1u_3$. Hence
$$ T_xT_yT_z(e_1) = T_x(u_3^{-1}u_1^{-1}e_1) = u_3^{-1} \cdot X^{-1}u_1^{-1}X \cdot X^{-1}e_1 = U^{-1}u_1^{-1}e_1 . $$
For the second arc $T_xT_yT_z(e_2) = T_x(u_3^{-1}u_2^{-1}e_2) = U^{-1}u_2^{-1}e_2$ in the same way. For the third arc $T_y$ sends $Z_3 = u_2^{-1}u_1Y$ to $Y^{-1}u_2^{-1}Yu_1Y$, so
$$ T_yT_z(e_3) = Y^{-1}u_1^{-1}Y^{-1}u_2 \cdot e_3 = Y^{-1}u_1^{-1}u_3^{-1}e_3 , $$
and $T_x$ sends this to $u_3^{-1}X^{-1}u_2^{-1}X \cdot X^{-1}u_1^{-1}X \cdot u_3^{-1}e_3 = U^{-1}u_3^{-1}e_3$. On the other side of the relation $T_{d_j}(e_j) = u_j^{-1}e_j$ and $T_{d_0}(e_j) = U^{-1}e_j$, since each arc turns left at $d_0$ and at $d_j$. So the right side also sends $e_j$ to $U^{-1}u_j^{-1}e_j$.

The inclusion of $L$ into $S$ extends maps by the identity, so the relation holds in $\operatorname{Mod}(S)$.
:::

Dehn knew this relation. Johnson found it again and gave it its name [@johnson1979]. It has three twists on one side and four on the other. This has a strong consequence.

::: theorem thm:mcgs-perfect (The abelianization) {lean="none: mapping class groups are not in Mathlib"}
1. For $g \geq 3$ each homomorphism from $\operatorname{Mod}(S_g)$ to an abelian group is trivial.
2. The abelianization of $\operatorname{Mod}(S_1) = \mathrm{SL}(2, \mathbb{Z})$ is $\mathbb{Z}/12$.
:::

::: proof
1. Let $C$ be a connected surface of genus $g - 3$ with four boundary circles. Glue $L$ and $C$ along their circles. The result is closed, with the genus $(g - 3) + 3 = g$, so it is $S_g$. None of the seven curves in @eq:mcgs-lantern separates it. For $d_j$ this holds because $C$ and $L$ are still connected by three circles. The curve $x$ cuts $L$ into two pieces, and both touch $C$, one at $d_1$ and the other one at $d_3$. The same argument works for $y$ and $z$. By @prop:mcgs-change and @eq:mcgs-conjugation all twists about nonseparating curves are conjugate. So they have the same image $t$ in an abelian group, written with addition. The lantern relation gives $3t = 4t$, so $t = 0$. By @thm:mcgs-dehn-lickorish these twists generate $\operatorname{Mod}(S_g)$.
2. Let $h$ be a homomorphism to an abelian group. By the braid relation $h(T_a) = h(T_b) = t$, and $t$ generates the image. From $(T_aT_b)^6 = 1$ we get $12t = 0$. So the abelianization is cyclic, and its order divides $12$. By @thm:bsth-sl2 there is a homomorphism to $\mathbb{Z}/12$ with $S \mapsto 3$ and $U \mapsto 2$, since $4 \cdot 3 = 6 \cdot 2 = 0$ and $2 \cdot 3 = 3 \cdot 2$. It is onto, because $3 - 2 = 1$.
:::

For $g = 2$ the abelianization is $\mathbb{Z}/10$. This follows from a presentation of the group, which we do not have; the proof is in the survey of Korkmaz [@korkmaz2002]. Powell proved part 1 for $g \geq 3$ with a longer relation [@powell1978], and the short proof with the lantern is due to Harer [@farbmargalit2012].

::: check chk:mcgs-lantern
1. Why does the proof of part 1 fail for $g = 2$?
2. Glue a disc without marked points to $d_3$. What does @eq:mcgs-lantern say then?
3. Let $g \geq 3$. Show that $\operatorname{Mod}(S_g)$ has no subgroup of index $2$.
:::
