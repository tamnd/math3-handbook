---
title: Which exponents occur?
---

We say that a graph $H$ has the [exponent]{.idx} $\alpha$ if there are constants $c_1, c_2 > 0$ such that $c_1 n^\alpha \le \operatorname{ex}(n, H) \le c_2 n^\alpha$ for all large $n$. The exponent describes the order of $\operatorname{ex}(n, H)$ up to a constant. Which numbers are exponents?

::: proposition prop:zara-exponents (Three types of graphs)
Let $H$ be a graph with at least two edges.

1. If $H$ is not bipartite, then $H$ has the exponent 2.
2. If $H$ is a forest, then $H$ has the exponent 1.
3. If $H$ is bipartite and contains a cycle, then there are numbers $1 < \alpha \le \beta < 2$ and $c_1, c_2 > 0$, which depend on $H$, with $c_1 n^\alpha \le \operatorname{ex}(n, H) \le c_2 n^\beta$ for all $n \ge 2$. So if $H$ has an exponent, then it is strictly between 1 and 2.
:::

::: proof
1. The complete bipartite graph with classes of sizes $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$ does not contain $H$. So $\lfloor n^2/4 \rfloor \le \operatorname{ex}(n, H) \le \binom{n}{2}$.
2. This is @exr:zara-forest.
3. Let $s \le t$ be the sizes of the classes of $H$. A cycle needs two vertices in each class, so $s \ge 2$. By @thm:tur-kst the upper bound holds with $\beta = 2 - 1/s$ and $c_2 = t$. For the lower bound let $C_{2k}$ be a cycle in $H$. A graph without $C_{2k}$ has no $H$, so @eq:zara-deletion below gives $\alpha = 1 + 1/(2k - 1)$ and $c_1 = \frac{1}{8}$.
:::

The lower bound is an application of the deletion method. For $k \ge 2$ and $n \ge 2$ we claim that
$$ \operatorname{ex}(n, C_{2k}) \ge \frac{1}{8} \, n^{1 + 1/(2k-1)} . $$ {#eq:zara-deletion}
Let $a = n^{1/(2k-1)}$, and take the random graph $G(n, p)$ with $p = a/n \le 1$. The mean number of edges is $p \binom{n}{2} = a(n - 1)/2$. By @prop:altr-short-cycles the mean number of cycles of length $2k$ is at most $(np)^{2k}/(4k)$ if $2k \le n$, and it is 0 otherwise. Here $(np)^{2k}/(4k) = a \cdot a^{2k - 1}/(4k) = an/(4k) \le an/8$. Remove one edge from each such cycle. The mean number of edges that stay is at least $a(n - 1)/2 - an/8 = a(3n - 4)/8 \ge an/8$, since $n \ge 2$. So some graph has as many edges and no $C_{2k}$.

For $C_4$, $C_6$ and $C_{10}$ this gives the exponents $\frac{4}{3}$, $\frac{6}{5}$ and $\frac{10}{9}$, below the true values $\frac{3}{2}$, $\frac{4}{3}$ and $\frac{6}{5}$. @fig:zara-exponents shows ten graphs whose exponents are known.

::: figure fig:zara-exponents {fig=d7-zara-exponents width=1}
The interval from 1 to 2 with the exponents of ten graphs. The exponent is 1 for the path $P_4$, $\frac{6}{5}$ for $C_{10}$, $\frac{4}{3}$ for $C_6$ and $\theta_{3,3}$, and $\frac{3}{2}$ for $C_4$ and $K_{2,3}$. It is $\frac{5}{3}$ for $K_{3,3}$, $\frac{7}{4}$ for $K_{4,7}$, $\frac{9}{5}$ for $K_{5,25}$, and 2 for $K_3$.
:::

The values come from this chapter and the results that it states: $C_{10}$ and $C_6$ from @cor:zara-three-orders, and $\theta_{3,3}$ from @exr:zara-theta and the subgraph $C_6$. The value for $K_{2,3}$ comes from its subgraph $C_4$ and @thm:tur-kst. For $K_{4,7}$ and $K_{5,25}$ it is the stated theorem on norm graphs with $3! + 1 = 7$ and $4! + 1 = 25$.

## Open cases

For most bipartite graphs the exponent is not known, and it is not even known that each bipartite graph has an exponent. Three small examples show the state of knowledge.

| Graph | Lower exponent | Upper exponent | Reason |
| --- | --- | --- | --- |
| $C_8$ | $6/5$ | $5/4$ | @sec:zara-wenger and @thm:zara-bondy-simonovits |
| $K_{4,4}$ | $5/3$ | $7/4$ | @cor:zara-k33 and @thm:tur-kst |
| the cube graph | $3/2$ | $8/5$ | the subgraph $C_4$, and a theorem of Erdős and Simonovits |

The bound for the cube graph is in the survey [@furedisimonovits2013], and it is better than the exponent $\frac{5}{3}$ that @thm:drch-turan-bipartite gives.

## The rational exponents conjecture

P. Erdős and M. Simonovits conjectured that every rational number $r$ with $1 \le r \le 2$ is the exponent of some graph. Apart from 1 and 2, the graphs of this chapter give only numbers of the form $1 + \frac{1}{k}$ and $2 - \frac{1}{s}$. B. Bukh and D. Conlon proved in 2018 that every rational number in $[1, 2]$ is the exponent of a finite *family* of graphs, where a graph must avoid all members of the family [@bukhconlon2018]. Their graphs are defined by random polynomial equations over a finite field. The theorem on norm graphs uses fixed equations. For random equations a system of equations has either few solutions or a large set of them, and the second case is rare enough for the deletion method. We state this without proof.

For single graphs many papers after 2018 found more rational exponents, but not all of them. On 13 October 2026 a preprint appeared with the claim that the conjecture is true for single graphs [@conlon2026]. The authors write that they present a proof claimed by Epoch AI, and they explain how it builds on earlier work. The preprint was not refereed when this chapter was written, so we record it as a claim and use it for nothing.

::: check chk:zara-exponents
1. Find an upper bound and a lower bound for the exponent of the graph that consists of $C_6$ and one more edge between two opposite vertices.
2. Why is the exponent of $K_{4,7}$ also the exponent of $K_{4,t}$ for each $t \ge 7$?
3. A graph $H$ has two components, a triangle and a cycle $C_4$. What is its exponent?
:::
