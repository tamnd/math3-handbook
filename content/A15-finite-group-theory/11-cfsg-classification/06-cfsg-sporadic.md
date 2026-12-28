---
title: The sporadic groups
---

In 1965 Janko announced a simple group of order 175560, and the full paper followed in 1966 [@janko1966; @hiss2003]. It was the first new sporadic group after about a century. By 1976 twenty more had been found, and since then none.

## The table

::: theorem thm:cfsg-sporadic-table (The sporadic groups) {lean="none: the groups are not in Mathlib"}
By the classification, for each row of the table there is exactly one simple group of this order, up to isomorphism. No two rows have the same order, and none of the 26 groups is alternating or of Lie type.

| group | order | found by | built by |
| --- | --- | --- | --- |
| $M_{11}$ | $2^4 \cdot 3^2 \cdot 5 \cdot 11$ | Mathieu 1861 | |
| $M_{12}$ | $2^6 \cdot 3^3 \cdot 5 \cdot 11$ | Mathieu 1861 | |
| $M_{22}$ | $2^7 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11$ | Mathieu 1861 | Mathieu 1873 |
| $M_{23}$ | $2^7 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 23$ | Mathieu 1861 | Mathieu 1873 |
| $M_{24}$ | $2^{10} \cdot 3^3 \cdot 5 \cdot 7 \cdot 11 \cdot 23$ | Mathieu 1861 | Mathieu 1873 |
| $J_1$ | $2^3 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$ | Janko 1965 | |
| $J_2$ | $2^7 \cdot 3^3 \cdot 5^2 \cdot 7$ | Janko 1968 | Hall, Wales 1968 |
| $J_3$ | $2^7 \cdot 3^5 \cdot 5 \cdot 17 \cdot 19$ | Janko 1968 | G. Higman, McKay 1969 |
| $J_4$ | $2^{21} \cdot 3^3 \cdot 5 \cdot 7 \cdot 11^3 \cdot 23 \cdot 29 \cdot 31 \cdot 37 \cdot 43$ | Janko 1976 | a group in Cambridge 1980 |
| $\mathrm{HS}$ | $2^9 \cdot 3^2 \cdot 5^3 \cdot 7 \cdot 11$ | D. Higman, Sims 1967 | |
| $\mathrm{McL}$ | $2^7 \cdot 3^6 \cdot 5^3 \cdot 7 \cdot 11$ | McLaughlin 1969 | |
| $\mathrm{He}$ | $2^{10} \cdot 3^3 \cdot 5^2 \cdot 7^3 \cdot 17$ | Held 1969 | G. Higman, McKay 1969 |
| $\mathrm{Suz}$ | $2^{13} \cdot 3^7 \cdot 5^2 \cdot 7 \cdot 11 \cdot 13$ | Suzuki 1969 | |
| $\mathrm{Co}_3$ | $2^{10} \cdot 3^7 \cdot 5^3 \cdot 7 \cdot 11 \cdot 23$ | Conway 1969 | |
| $\mathrm{Co}_2$ | $2^{18} \cdot 3^6 \cdot 5^3 \cdot 7 \cdot 11 \cdot 23$ | Conway 1969 | |
| $\mathrm{Co}_1$ | $2^{21} \cdot 3^9 \cdot 5^4 \cdot 7^2 \cdot 11 \cdot 13 \cdot 23$ | Conway 1969 | |
| $\mathrm{Fi}_{22}$ | $2^{17} \cdot 3^9 \cdot 5^2 \cdot 7 \cdot 11 \cdot 13$ | Fischer 1971 | |
| $\mathrm{Fi}_{23}$ | $2^{18} \cdot 3^{13} \cdot 5^2 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 23$ | Fischer 1971 | |
| $\mathrm{Fi}_{24}'$ | $2^{21} \cdot 3^{16} \cdot 5^2 \cdot 7^3 \cdot 11 \cdot 13 \cdot 17 \cdot 23 \cdot 29$ | Fischer 1971 | |
| $\mathrm{Ly}$ | $2^8 \cdot 3^7 \cdot 5^6 \cdot 7 \cdot 11 \cdot 31 \cdot 37 \cdot 67$ | Lyons 1972 | Sims 1973 |
| $\mathrm{Ru}$ | $2^{14} \cdot 3^3 \cdot 5^3 \cdot 7 \cdot 13 \cdot 29$ | Rudvalis 1972 | Conway, Wales 1973 |
| $\mathrm{O'N}$ | $2^9 \cdot 3^4 \cdot 5 \cdot 7^3 \cdot 11 \cdot 19 \cdot 31$ | O'Nan 1976 | Sims 1973 |
| $\mathrm{HN}$ | $2^{14} \cdot 3^6 \cdot 5^6 \cdot 7 \cdot 11 \cdot 19$ | Thompson 1973 | Norton 1976 |
| $\mathrm{Th}$ | $2^{15} \cdot 3^{10} \cdot 5^3 \cdot 7^2 \cdot 13 \cdot 19 \cdot 31$ | Thompson 1973 | P. Smith, by 1976 |
| $B$ | $2^{41} \cdot 3^{13} \cdot 5^6 \cdot 7^2 \cdot 11 \cdot 13 \cdot 17 \cdot 19 \cdot 23 \cdot 31 \cdot 47$ | Fischer 1973 | Leon, Sims 1977 |
| $M$ | $2^{46} \cdot 3^{20} \cdot 5^9 \cdot 7^6 \cdot 11^2 \cdot 13^3 \cdot 17 \cdot 19 \cdot 23 \cdot 29 \cdot 31 \cdot 41 \cdot 47 \cdot 59 \cdot 71$ | Fischer, Griess 1973 | Griess 1981 |

Twenty of the groups are isomorphic to quotients $H/K$ with $K$ normal in $H$ and $H$ a subgroup of $M$. For the other six groups $J_1$, $J_3$, $J_4$, $\mathrm{Ly}$, $\mathrm{Ru}$ and $\mathrm{O'N}$ this is false.
:::

*This theorem is not proved here*, except that Section 11.3 constructed the five Mathieu groups and proved that they are simple. The orders are in the ATLAS [@conway1985] and in an open table [@oeisa001228]. We compared both the product and the decimal number with that table. The names and the years follow a survey by Hiss [@hiss2003]. An empty cell in the last column means that the same people built the group in the same work.

There are two columns, because a group was often found before anybody knew that it exists. Somebody supposed that a simple group with a certain subgroup exists, and computed its order and a part of its characters. This was good evidence, and it was no proof. Then somebody else built the group, many times with a computer. Most of the years are years of print, and so they can be later than the discovery. Fischer described his groups at Oberwolfach in 1969 [@hiss2003], and Janko found $J_4$ early in 1974 [@solomon2001]. The orders of $\mathrm{HN}$, $\mathrm{Th}$ and $M$ were found by Conway, Harada and Thompson [@hiss2003]. For $\mathrm{O'N}$ the construction even has the earlier year.

## Four ways to find a group

*Permutations.* The Mathieu groups are the oldest ones, and Section 11.3 has built them.

*The centralizer of an involution.* This is the plan of Section 11.4, and Janko followed it. He looked for simple groups with an involution $z$ such that $C_G(z) = \langle z \rangle \times L$ with $L \cong \mathrm{PSL}_2(q)$. Such groups were known for some $q$. For $q = 5$ he did not find a contradiction. He found $J_1$, which has $175560/120 = 1463$ involutions, all conjugate. Then he took another centralizer, a group of order 1920, and there are two simple groups with it. They are $J_2$ and $J_3$ [@solomon2001]. The groups $\mathrm{He}$, $\mathrm{Ly}$, $\mathrm{O'N}$ and $J_4$ were found in a similar way.

*A lattice.* In 24 dimensions Leech had found a dense packing of equal balls, whose centers form a lattice. Conway studied its group of symmetries in 1968 and found $\mathrm{Co}_1$ as a quotient by the group $\{1, -1\}$ [@conway1969]. The stabilizers of certain vectors, and of certain pairs of vectors, give $\mathrm{Co}_2$, $\mathrm{Co}_3$, $\mathrm{McL}$ and $\mathrm{HS}$. In all, twelve sporadic groups are quotients of subgroups of $\mathrm{Co}_1$: the five Mathieu groups and $J_2$, $\mathrm{Suz}$, $\mathrm{HS}$, $\mathrm{McL}$, $\mathrm{Co}_1$, $\mathrm{Co}_2$, $\mathrm{Co}_3$.

*Transpositions.* In $S_n$ the product of two transpositions has order 1, 2 or 3. Fischer asked which other groups are generated by a class of involutions with this property. This gave $\mathrm{Fi}_{22}$, $\mathrm{Fi}_{23}$ and a group with the subgroup $\mathrm{Fi}_{24}'$ of index 2. A weaker condition on the products led him to $B$, the baby Monster.

## The Monster and the pariahs

Late in 1973 Fischer and Griess predicted the group $M$. Conway gave it the name *Monster* [@hiss2003]. Its order is
$$
808017424794512875886459904961710757005754368000000000 .
$$ {#eq:cfsg-monster}
Griess announced a construction in January 1980, made without a computer. He defined a multiplication on a space of dimension 196884, and $M$ is its group of automorphisms [@griess1982; @solomon2001]. The space has an invariant vector, and what is left is the smallest nontrivial irreducible character, of degree $196883 = 47 \cdot 59 \cdot 71$. This number led to a connection with modular functions, which is a subject of X15.

@fig:cfsg-sporadic shows which of the 26 groups occur in which others.

::: figure fig:cfsg-sporadic {fig=a15-cfsg-sporadic width=0.98}
The 26 sporadic groups. A line goes down from a group to a smaller one that is a quotient of one of its subgroups. Lines that follow from others are left out. The boxes of the six pariahs have a dashed border. The colours show the five Mathieu groups, the seven groups that belong to the Leech lattice, the eight other groups in the Monster, and the pariahs. The relation is after the ATLAS.
:::

Griess called the twenty groups in $M$, with $M$ itself, the *happy family*, and the other six the *pariahs* [@griess1982]. For two of the pariahs the order is enough to see that they are not in $M$.

::: example ex:cfsg-pariahs (Two pariahs by their orders)
If a group is a quotient of a subgroup of $M$, its order divides $|M|$. The primes 37 and 43 do not divide $|M|$. So $J_4$, whose order contains 37 and 43, and $\mathrm{Ly}$, whose order contains 37 and 67, are pariahs. The orders of $J_1$, $J_3$, $\mathrm{Ru}$ and $\mathrm{O'N}$ divide $|M|$. For these four the proof needs more knowledge of the subgroups of $M$.
:::

The pariahs are not separated from the other groups. The figure shows $M_{24}$ below $J_4$ and $\mathrm{McL}$ below $\mathrm{Ly}$. They are only not inside $M$.

::: check chk:cfsg-sporadic
1. Which sporadic groups have an order that is divisible by 37?
2. Show by the orders that $J_1$ is not a quotient of a subgroup of $M_{24}$.
3. The order of $\mathrm{HS}$ divides $|M|$. Does this show that $\mathrm{HS}$ is a quotient of a subgroup of $M$?
:::
