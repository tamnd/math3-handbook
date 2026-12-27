---
title: One Sylow subgroup, three patterns
---

Let $r = (1\ 2\ 3\ 4)$ and $s = (1\ 3)$. They generate a group $P$ of order 8, a copy of $D_4$. Its elements of order 2 are
$$
r^2 = (1\ 3)(2\ 4), \quad s = (1\ 3), \quad r^2s = (2\ 4), \quad rs = (1\ 4)(2\ 3), \quad r^3s = (1\ 2)(3\ 4) .
$$ {#eq:fusn-involutions}
In $P$ the element $r^2$ is central, $s$ is conjugate to $r^2s$, and $rs$ is conjugate to $r^3s$. So the five elements form classes of sizes 1, 2 and 2.

## Five groups

The order of $S_4$ is $24 = 8 \cdot 3$, so $P$ is a Sylow 2-subgroup of $S_4$. Two permutations are conjugate in $S_4$ if they have the same cycle type. So $s$ and $r^2s$ stay in one class, and $r^2$ joins $rs$ and $r^3s$. The order of $S_5$ is $120 = 8 \cdot 15$. Here $P$ is again a Sylow 2-subgroup, and the classes in $P$ are the same as for $S_4$.

The other two groups have different elements, but the same group $D_4$ inside.

::: example ex:fusn-a6 (The groups $A_6$ and $\mathrm{GL}_3(2)$)
The order of $A_6$ is $360 = 8 \cdot 45$. Take $r = (1\ 2\ 3\ 4)(5\ 6)$ and $s = (1\ 3)(5\ 6)$. These permutations are even, and they generate a group of order 8. The points 5 and 6 only correct the sign. Now $s$ and $r^2s = (2\ 4)(5\ 6)$ have the cycle type of $r^2$. In $A_6$ all 45 elements of this type are conjugate. Indeed, they are conjugate in $S_6$, and $(1\ 3)$ commutes with $r^2$ and is odd. So the five elements of order 2 form one class.

The order of $\mathrm{GL}_3(2)$ is $168 = 8 \cdot 21$. A Sylow 2-subgroup consists of the upper triangular matrices with ones on the diagonal. Let $E_{ij}$ be the matrix with a single 1 in row $i$ and column $j$, and put
$$
x = I + E_{12}, \qquad y = I + E_{23}, \qquad z = I + E_{13} .
$$ {#eq:fusn-matrices}
Then $xy$ has order 4 and $(xy)^2 = z$. The elements of order 2 are $z$, $x$, $xz$, $y$, $yz$. Section 2.6 showed that $\mathrm{GL}_3(2)$ has 21 elements of order 2, all conjugate. So we get one class of five elements again.
:::

In all five groups the elements $r$ and $r^{-1}$ of order 4 are conjugate already in $P$. So only the elements of order 2 distinguish the groups.

## Which subgroups cause it?

The group $P = D_4$ has two subgroups that are isomorphic to $V_4$:
$$
V = \{1, r^2, rs, r^3s\}, \qquad U = \{1, r^2, s, r^2s\} .
$$ {#eq:fusn-two-four-groups}
Every element of order 2 lies in one of them, and $r^2$ lies in both. In $P$ an element outside $V$ exchanges $rs$ and $r^3s$ and fixes $r^2$. If a group $G$ contains an element $g$ of order 3 that normalizes $V$ and does not centralize it, then $g$ permutes the three elements $r^2, rs, r^3s$ in a cycle.

The quotient $N_G(V)/C_G(V)$ measures this. It is isomorphic to a group of permutations of the three elements of order 2, so its order divides 6. It contains the exchange that comes from $P$. Hence it has order 2 or 6, and the same is true for $U$. The next table gives the values.

| Group | Order | Parts of the five elements | Order of $N_G(V)/C_G(V)$ | Order of $N_G(U)/C_G(U)$ |
| --- | --- | --- | --- | --- |
| $D_4$ | 8 | 1, 2, 2 | 2 | 2 |
| $S_4$ | 24 | 3, 2 | 6 | 2 |
| $S_5$ | 120 | 3, 2 | 6 | 2 |
| $\mathrm{GL}_3(2)$ | 168 | 5 | 6 | 6 |
| $A_6$ | 360 | 5 | 6 | 6 |

In $S_4$ the group $V$ is normal, and $S_4$ acts on it with all six permutations. The group $U$ contains the transpositions $s$ and $r^2s$ and the element $r^2$ of another cycle type. So no element of $S_4$ or $S_5$ moves $r^2$ within $U$. In $\mathrm{GL}_3(2)$ and $A_6$ both groups have an action of order 6. We verify this for $\mathrm{GL}_3(2)$ in Section 5.5.

The table suggests a rule: the two numbers for $V$ and $U$ determine the parts. Four pairs of numbers are possible. The pairs $(6, 2)$ and $(2, 6)$ differ only by the names of $V$ and $U$, because $D_4$ has an automorphism that exchanges them. So there should be three patterns, and the five groups show all of them.

But is the rule true? An element $g$ of a large group can send $s$ to $rs$ without normalizing $U$ or $V$. Such elements could create fusion that the two numbers do not see. The theorem of Alperin in Section 5.4 excludes this. Section 5.5 then shows that among all subgroups of $D_4$ only $V$ and $U$ can contribute more than $P$ itself.

A last remark on the table: $S_5$ is five times as large as $S_4$, but it has no new fusion. The fusion describes only a part of the group, the part that one sees at the prime 2.

::: check chk:fusn-opening
1. The group $S_4 \times \mathbb{Z}/3$ also has $D_4$ as a Sylow 2-subgroup. What are the last three entries of its row?
2. Find all pairs of elements in @eq:fusn-involutions that are conjugate in $S_4$ but not in $P$.
3. Let $g \in S_4$ have order 3. Why does $g$ not commute with $r^2$?
:::
