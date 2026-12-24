---
title: Pentagons without triangles
---

## The question of Erdős

A bipartite graph has no triangle and no pentagon. So the number of pentagons in a triangle-free graph measures how far the graph is from a bipartite one. How large can it be? The blow-up $C_5(t)$ of the pentagon has $n = 5t$ vertices and no triangle (@prop:tur-blowup). If we choose one vertex in each part, we get a pentagon, and this gives $t^5 = (n/5)^5$ pentagons. In 1984 Erdős conjectured that no triangle-free graph has more.

::: theorem thm:flga-pentagons (Grzesik; Hatami, Hladký, Král, Norine and Razborov)
Let $n \ge 1$. Every triangle-free graph with $n$ vertices has at most $(n/5)^5$ pentagons. If $n$ is divisible by 5, then this number is attained by the blow-up $C_5(n/5)$.
:::

The two proofs of 2012 and 2013 are independent [@grzesik2012; @hatami2013]. Both use flags with $m = 5$. The certificate below is a different one. We made it for this book with the plan of @sec:flga-semidefinite, so that it has few squares and small integers.

A subgraph isomorphic to $C_5$ in a triangle-free graph is always an induced subgraph, because a chord of a pentagon makes a triangle. So the number of pentagons in $G$ is $p(C_5; G) \binom n5$. By @eq:flga-pentagon-density the blow-ups have the limit density $\frac{24}{625}$, and our first aim is the upper bound $\frac{24}{625}$ for limits. After that we remove the error term.

## The list and the flags

From now on $\mathcal{G}$ is the class of the triangle-free graphs. There are 14 triangle-free graphs on five vertices. We number them $L_1, \dots, L_{14}$ as in @fig:flga-pentagon. Ten of them are induced subgraphs of a blow-up of the pentagon, and four are not (@exr:flga-ten-of-fourteen).

::: figure fig:flga-pentagon {fig=d7-flga-pentagon width=1}
Left: the blow-up of the pentagon with parts of size 3. Two parts that are joined by a band have all 9 edges between them. Right: the 14 triangle-free graphs on five vertices, with their numbers. The ten filled ones occur in blow-ups of the pentagon. The four with empty circles, $L_4$, $L_6$, $L_7$ and $L_{11}$, do not occur.
:::

We use three types.

- The type $1$ with one root $r$, and flags of size 3. Without triangles these are $\alpha_0, \dots, \alpha_4$ of @ex:flga-one-root.
- The type $E$ with three roots and no edge, and flags of size 4. For $N \subseteq \{1, 2, 3\}$ let $E_N$ be the flag in which the new vertex is adjacent to the roots in $N$. There are 8 such flags.
- The type $A$ with three roots and the edge $12$, and flags of size 4. The flag $A_N$ is defined in the same way. The new vertex cannot be adjacent to both 1 and 2, so $N$ is one of $\emptyset, 1, 2, 3, 13, 23$. (We write $13$ for $\{1, 3\}$.)

In all three cases $2 \ell - k = 5$. The seven combinations are

$$ \begin{aligned} f_1 &= 5 \alpha_4 - 7 \alpha_1 - 20 \alpha_2 + 4 \alpha_0 , \\ f_2 &= \alpha_4 - 3 \alpha_1 + 2 \alpha_2 , \\ f_3 &= \alpha_1 - 2 \alpha_2 , \\ g &= E_1 + E_2 + E_3 - E_{12} - E_{13} - E_{23} , \\ h_1 &= A_1 - A_2 + 3 A_{13} - 3 A_{23} , \\ h_2 &= A_{13} - A_{23} , \\ h_3 &= A_{13} + A_{23} - 2 A_\emptyset + 4 A_3 . \end{aligned} $$ {#eq:flga-seven}

These combinations come from the equations of @prop:flga-sharp. Take a root in a blow-up of $C_5$, in the limit. Two random vertices fall into two random parts, and a count of the 25 pairs of parts gives the values $\frac{7}{25}, \frac{4}{25}, \frac{2}{25}, \frac{4}{25}, \frac{8}{25}$ for $\alpha_0, \dots, \alpha_4$. The value of $f_1$ is $\frac{1}{25}(40 - 28 - 40 + 28) = 0$. In the same way $f_2$ gives $8 - 12 + 4 = 0$ and $f_3$ gives $4 - 4 = 0$. Of course the proof does not need this. It needs only the next lemma.

::: lemma lem:flga-pentagon-certificate (The certificate)
In the flag algebra $\mathcal{A}^\emptyset$ of the triangle-free graphs
$$ 625\, C_5 + \tfrac32 [\![ f_1^2 ]\!]_1 + \tfrac{45}{2} [\![ f_2^2 ]\!]_1 + 27 [\![ f_3^2 ]\!]_1 + 196 [\![ g^2 ]\!]_E + 444 [\![ h_1^2 ]\!]_A + 474 [\![ h_2^2 ]\!]_A + 138 [\![ h_3^2 ]\!]_A + s = 24 , $$ {#eq:flga-pentagon-identity}
where $s = \frac{82}{5} L_4 + \frac{22}{5} L_6 + 48 L_7 + \frac{123}{5} L_{11}$.
:::

::: proof
We write all terms with the 14 graphs, and we compare the coefficients. The right side is $24\, (L_1 + \dots + L_{14})$ by @eq:flga-unit-sum. The averages of the seven squares are in the table. To avoid fractions, each entry is 30 times the coefficient. The vertices are $0, \dots, 4$, and the second column gives the edges.

| | Edges | $f_1^2$ | $f_2^2$ | $f_3^2$ | $g^2$ | $h_1^2$ | $h_2^2$ | $h_3^2$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| $L_1$ | none | 480 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $L_2$ | 01 | $-624$ | 0 | 0 | 0 | 0 | 0 | 12 | 0 |
| $L_3$ | 01, 02 | $-524$ | 36 | 4 | 3 | 0 | 0 | 0 | 0 |
| $L_4$ | 01, 23 | 1536 | $-40$ | $-8$ | 12 | 0 | 0 | $-24$ | 492 |
| $L_5$ | 01, 02, 03 | $-408$ | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| $L_6$ | 01, 02, 13 | 1256 | 8 | 4 | $-3$ | $-1$ | 0 | $-4$ | 132 |
| $L_7$ | 01, 02, 34 | 580 | $-4$ | $-12$ | $-6$ | 0 | 0 | 0 | 1440 |
| $L_8$ | 01, 02, 03, 04 | 480 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $L_9$ | 01, 02, 03, 14 | 28 | $-28$ | $-8$ | $-3$ | 6 | 0 | $-4$ | 0 |
| $L_{10}$ | 01, 02, 13, 23 | 1072 | $-32$ | 16 | 6 | $-4$ | 0 | 0 | 0 |
| $L_{11}$ | 01, 02, 13, 24 | 252 | 28 | $-2$ | 3 | $-6$ | 0 | 8 | 738 |
| $L_{12}$ | 01, 02, 03, 14, 24 | $-636$ | $-12$ | 0 | 0 | 3 | 1 | 1 | 0 |
| $L_{13}$ | 01, 02, 13, 24, 34 | 740 | 100 | 10 | 0 | $-45$ | $-5$ | 5 | 0 |
| $L_{14}$ | 01, 02, 03, 14, 24, 34 | 300 | 12 | 0 | 0 | 0 | 0 | 0 | 0 |

Multiply @eq:flga-pentagon-identity by 60. Let $a_1, a_2, a_3, b, c_1, c_2, c_3, S$ be the entries of a row in this order. The claim for this row is
$$ 3 a_1 + 45 a_2 + 54 a_3 + 392\, b + 888\, c_1 + 948\, c_2 + 276\, c_3 + 2 S = 1440 , $$ {#eq:flga-row}
and for $L_{13} = C_5$ the term $60 \cdot 625 = 37\,500$ is added on the left. For the row $L_9$ we get $84 - 1260 - 432 - 1176 + 5328 - 1104 = 1440$. For the row $L_{13}$ we get $37\,500 + 2220 + 4500 + 540 - 39\,960 - 4740 + 1380 = 1440$. The other twelve rows are twelve sums of the same kind.

It remains to say how to find the entries. Let $L$ have the vertices $0, \dots, 4$, and let $f = \sum_F a_F F$ be one of the combinations. By @def:flga-average and @eq:flga-product the coefficient of $L$ in $[\![ f^2 ]\!]$ is the following mean. Choose random roots, and split the other vertices into two sets $S_1, S_2$ of equal size at random. If the roots do not span the type, the value is 0. If they do, then $S_1$ and $S_2$ give two flags $F$ and $F'$, and the value is $a_F a_{F'}$.

For the type $1$ there are 5 roots and 3 splits of the other four vertices into two pairs, since the order of the pairs does not change the value. So the entry in the table is 2 times the sum of 15 values. For $E$ and $A$ there are 60 ordered choices of the roots, and one split into two single vertices. The entry is $\frac12$ times the sum of 60 values. The next example does this for the pentagon, and @sec:flga-computing gives a program for all rows.
:::

::: example ex:flga-row-pentagon (The row of the pentagon)
Let $L = L_{13}$ be the pentagon, and let the root be $r$. In cyclic order the vertices are $r, u, x, y, w$, so $u$ and $w$ are the neighbors of $r$. The three splits are these.

- $\{u, w\}$ and $\{x, y\}$: the flags are $\alpha_3$ and $\alpha_2$.
- $\{u, x\}$ and $\{w, y\}$: both flags are $\alpha_4$.
- $\{u, y\}$ and $\{w, x\}$: both flags are $\alpha_1$.

For $f_1$ the coefficients of $\alpha_1, \alpha_2, \alpha_3, \alpha_4$ are $-7, -20, 0, 5$. So the values are $0, 25, 49$. All five roots look the same, and the entry is $2 \cdot 5 \cdot 74 = 740$. For $f_2$ the values are $0, 1, 9$, and for $f_3$ they are $0, 0, 1$. The entries are 100 and 10.

Three vertices of a pentagon with no edge between them do not exist, so the entry for $g$ is 0. For the type $A$ the roots 1 and 2 are the ends of an edge, and the root 3 is the vertex opposite to this edge. There are $5 \cdot 2 = 10$ good choices among 60. The other two vertices are one neighbor of each end, and both are adjacent to the root 3. So the flags are $A_{13}$ and $A_{23}$. The values for $h_1, h_2, h_3$ are $3 \cdot (-3) = -9$, $-1$ and $1$, and the entries are $\frac12 \cdot 10$ times these numbers: $-45, -5, 5$.
:::

## The proof for every $n$

::: proof {of=thm:flga-pentagons}
Plan: the lemma gives the bound $\frac{24}{625}$ for all limits. If one graph had more than $(n/5)^5$ pentagons, then its blow-ups would keep too many pentagons in the limit.

*Step 1: limits.* Let $\varphi$ be the limit of a sequence of triangle-free graphs. By @thm:flga-cauchy-schwarz the averages of the seven squares in @eq:flga-pentagon-identity have values that are at least 0. Also $\varphi(s) \ge 0$, since all coefficients of $s$ are positive. So $625\, \varphi(C_5) \le 24$.

*Step 2: blow-ups.* Let $G$ be a triangle-free graph with $n \ge 1$ vertices and with $c$ pentagons. For $t \ge 1$ the blow-up $G(t)$ has $nt$ vertices. It has no triangle, because three pairwise adjacent vertices would lie in three pairwise adjacent parts. Each pentagon of $G$ gives $t^5$ pentagons of $G(t)$, one vertex from each of the five parts. Different pentagons of $G$ give different ones. So
$$ p(C_5; G(t)) \ge \frac{c\, t^5}{\binom{nt}{5}} \ge \frac{120\, c\, t^5}{(nt)^5} = \frac{120\, c}{n^5} \qquad \text{for } nt \ge 5 . $$
By @prop:flga-limit-homomorphism a subsequence of $G(1), G(2), \dots$ has a limit $\varphi$. Step 1 gives $\frac{120 c}{n^5} \le \varphi(C_5) \le \frac{24}{625}$. So
$$ c \le \frac{24}{625} \cdot \frac{n^5}{120} = \frac{n^5}{5^5} . $$

*Equality.* For $n = 5t$ the graph $C_5(t)$ is triangle-free by @prop:tur-blowup, and it has at least $t^5 = (n/5)^5$ pentagons, one for each choice of a vertex in every part. By the bound it has no others.
:::

Step 2 is short, but it does much. The certificate says nothing about a graph with 7 vertices, since the error in @eq:flga-certificate-bound is far larger than 1 there. The blow-up turns a small graph into a sequence of large graphs with the same structure, and the error disappears. This works because a blow-up of a triangle-free graph is triangle-free. @exr:flga-blowup-trick shows when it works and when it does not.

If $n$ is not divisible by 5, the bound is not a whole number, so it is not attained. For $n = 7$ it is $5.37\dots$, and for $n = 8$ it is $10.48\dots$. The natural candidate is a blow-up of the pentagon with parts as equal as possible. For $n = 7$ it has $2 \cdot 2 = 4$ pentagons, and for $n = 8$ it has $2^3 = 8$. The cycle of length 8 with its four longest diagonals also has 8 pentagons and no triangle. A search through all triangle-free graphs with 8 vertices shows that none has more. So the best graph need not be a blow-up of the pentagon.

::: example ex:flga-moebius (The second graph with 8 vertices)
Let $W$ have the vertices $0, \dots, 7$, with edges between $i$ and $i + 1$ and between $i$ and $i + 4$, modulo 8. A pentagon cannot use only edges $i, i + 1$, and it cannot use two diagonals next to each other. If it uses one diagonal $i, i + 4$, the other four edges form a path of steps $\pm 1$ from $i + 4$ to $i$. All steps have the same sign, so there are 2 such pentagons for each of the 4 diagonals. If it uses two diagonals, they contribute 0 modulo 8, and three steps $\pm 1$ never add up to 0 modulo 8. So $W$ has exactly 8 pentagons. The three neighbors $i - 1, i + 1, i + 4$ of $i$ are pairwise not adjacent, so $W$ has no triangle. All its degrees are 3. In a blow-up of the pentagon with part sizes $s_1, \dots, s_5$ and all degrees 3 we would have $s_{i-1} + s_{i+1} = 3$ for each $i$, modulo 5. The sum over $i$ is $2(s_1 + \dots + s_5) = 16$, and not 15. So $W$ is not such a blow-up.
:::

For $n$ divisible by 5 only $C_5(n/5)$ attains the bound [@hatami2013]. For every $n \ge 9$ the only graphs with the largest number of pentagons are the blow-ups of the pentagon with parts as equal as possible [@lidickypfender2018]. We state both results without proof.

::: check chk:flga-pentagons
1. Check the row $L_{12}$ of the table with @eq:flga-row.
2. Only four of the 14 graphs occur in $s$. Why must the coefficients of the other ten be 0 in a certificate with the bound $\frac{24}{625}$?
3. Why does the proof of Step 2 need $nt \ge 5$?
:::
