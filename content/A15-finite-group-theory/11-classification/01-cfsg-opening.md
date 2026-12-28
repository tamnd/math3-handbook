---
title: Five orders that fit nowhere
---

Which numbers are the order of a nonabelian simple group? In this section we compare two lists. The first one contains the groups that we know how to build. The second one contains all groups.

## The groups that we know

We know the groups $A_n$ with $n \ge 5$, and @thm:liet-table has the formulas for the orders of the matrix groups and their relatives. So we can list all orders below a bound. For 1000000 the result is short.

| groups | below 1000000 | number |
| --- | --- | --- |
| $A_n$ | $n = 5, 6, 7, 8, 9$ | 5 |
| $\mathrm{PSL}_2(q)$ | the 37 prime powers $q \ne 9$ with $7 \le q \le 125$ | 37 |
| $\mathrm{PSL}_3(q)$ | $q = 3, 4, 5$ | 3 |
| $\mathrm{PSU}_3(q)$ | $q = 3, 4, 5$ | 3 |
| $\mathrm{PSp}_4(q)$ | $q = 3, 4$ | 2 |
| $\mathrm{Sz}(q)$ | $q = 8$ | 1 |

This gives 51 groups. We left out $\mathrm{PSL}_2(4)$, $\mathrm{PSL}_2(5)$, $\mathrm{PSL}_2(9)$ and $\mathrm{PSL}_3(2)$, because they are isomorphic to groups that the table has already. Two of the 51 groups have the same order. The groups $A_8$ and $\mathrm{PSL}_3(4)$ both have 20160 elements, and they are not isomorphic by @prop:pslq-20160.

## The groups that are left

There are five more nonabelian simple groups of order below 1000000.

| order | factors | name | found by |
| --- | --- | --- | --- |
| 7920 | $2^4 \cdot 3^2 \cdot 5 \cdot 11$ | $M_{11}$ | Mathieu, 1861 |
| 95040 | $2^6 \cdot 3^3 \cdot 5 \cdot 11$ | $M_{12}$ | Mathieu, 1861 |
| 175560 | $2^3 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$ | $J_1$ | Janko, 1965 |
| 443520 | $2^7 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11$ | $M_{22}$ | Mathieu, 1861 |
| 604800 | $2^7 \cdot 3^3 \cdot 5^2 \cdot 7$ | $J_2$ | Janko, 1968 |

The years are those of the discovery [@hiss2003]. The second group is an old friend. The two shuffles of twelve cards in Section 1.1 generate a group of order 95040, and Section 11.3 shows that it is $M_{12}$.

How can we be sure that a number like 7920 does not hide in one of the infinite families? Each family has infinitely many members, but the order itself excludes almost all of them.

::: example ex:cfsg-7920 (No family has a group of order 7920)
The alternating groups have the orders 60, 360, 2520, 20160 and larger ones, so 7920 is not among them. Now look at @thm:liet-table. Each order there is $q^N$ times a product of factors $q^d \pm 1$ and possibly $q^8 + q^4 + 1$, divided by a number $c$. If $q$ is a power of the prime $p$, then $p$ divides none of these factors, and it does not divide $c$. So $q^N$ is the full power of $p$ in the order.

For $7920 = 2^4 \cdot 3^2 \cdot 5 \cdot 11$ this leaves $q^N = 16, 9, 5$ or $11$. So $N \le 4$. By the table, the types with $N \le 4$ are $A_1$ with $N = 1$, ${}^2B_2$ with $N = 2$, the types $A_2$, ${}^2A_2$ and ${}^2G_2$ with $N = 3$, and $C_2$ with $N = 4$.

- For $N = 1$ the groups are $\mathrm{PSL}_2(q)$ with $q = 16, 9, 5, 11$. Their orders are 4080, 360, 60 and 660.
- For $N = 2$ we would need $\mathrm{Sz}(4)$ or $\mathrm{Sz}(3)$. But $q$ is an odd power of 2 in this type.
- For $N = 3$ no power fits, since 16, 9, 5 and 11 are not cubes.
- For $N = 4$ the group is $\mathrm{PSp}_4(2)$ of order 720. It is not simple.

The derived groups of the exceptions in the theorem have the orders 360, 6048, 504 and 17971200. So 7920 is the order of no group in a family.
:::

The program of Section 11.9 does the same for all five orders and finds no group in a family.

## Is the second list complete?

The other direction is much harder. To say that there are 56 groups, we must know that no simple group is missing. For small orders this can be done with Sylow's theorems and with counts like those of Section 4.7. Hölder treated the orders up to 200 in 1892. Cole reached 660, and Miller and Ling reached 2001 in 1900 [@solomon2001]. With more theory and a computer, Marshall Hall searched the range up to one million. His report appeared in 1972 [@hall1972].

For all orders together such a search is hopeless. There is no last number to test. What one can hope for is a theorem that says: *the families and finitely many others, and nothing else*. That theorem exists. Our count of 56 uses it, and we have compared the orders with a published list [@oeisa001034].

::: check chk:cfsg-opening
1. Why does the table of 51 groups not contain $\mathrm{PSL}_2(127)$?
2. Show that 175560 is not the order of a group in a family.
3. Between which two neighbours of the list of all simple groups by order does 7920 stand, if the neighbours have the orders 7800 and 9828? Name both groups as $\mathrm{PSL}_2(q)$.
:::
