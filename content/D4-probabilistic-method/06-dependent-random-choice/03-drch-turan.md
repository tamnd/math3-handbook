---
title: Turán numbers of bipartite graphs
---

The [[extremal-number|extremal number]] $\operatorname{ex}(n, H)$ is the largest number of edges of a graph with $n$ vertices and no [[subgraph|subgraph]] isomorphic to $H$ (@def:tur-extremal-number). For a bipartite $H$ it is $o(n^2)$. The bound of Kővári, Sós and Turán (@thm:tur-kst) gives
$$ \operatorname{ex}(n, K_{s,t}) \le \frac{1}{2} (t - 1)^{1/s} \, n^{2 - 1/s} + \frac{(s - 1) \, n}{2} , $$
and for the 4-cycle, $\operatorname{ex}(n, C_4) = (\frac{1}{2} + o(1)) \, n^{3/2}$ (@thm:tur-c4). Dependent random choice gives the exponent $2 - 1/r$ for every bipartite graph in which the vertices of one part have degree at most $r$.

::: theorem thm:drch-turan-bipartite (Bipartite graphs with bounded degree on one side) {lean="none: rests on lem:drch-embedding and subgraph containment; the proof is long"}
Let $H$ be a bipartite graph with parts $A$ and $B$, where $a = \lvert A \rvert \ge 1$ and $b = \lvert B \rvert$, and let $h = a + b$. Let $r \ge 1$, and suppose that each vertex of $B$ has at most $r$ neighbors. Then each graph with $n$ vertices and at least $h \, n^{2 - 1/r}$ edges contains $H$. So
$$ \operatorname{ex}(n, H) < h \, n^{2 - 1/r} . $$
:::

The proof uses @lem:drch-embedding: if every $r$ vertices of a set $U$ with $\lvert U \rvert \ge \max(a, r)$ have at least $a + b$ common neighbors, then $G$ contains $H$. Its greedy proof in @sec:drch-embedding does not use the theorem.

::: proof
Suppose first that $r > a$. Each vertex of $B$ has at most $a$ neighbors, and $h \, n^{2 - 1/r} \ge h \, n^{2 - 1/a}$. So the case with $a$ in place of $r$ gives the claim. From now on $r \le a$.

Let $G$ have $n$ vertices and at least $h \, n^{2 - 1/r}$ edges. Its average degree is $d \ge 2h \, n^{1 - 1/r}$. Apply @thm:drch-lemma with $t = r$ and $m = h$. Then $d^r / n^{r - 1} \ge (2h)^r$, and $\binom{n}{r} \le n^r / r!$ gives
$$ \frac{d^r}{n^{r-1}} - \binom{n}{r} \left( \frac{h}{n} \right)^r \ge (2h)^r - \frac{h^r}{r!} = h^r \left( 2^r - \frac{1}{r!} \right) \ge h^r \ge h . $$
So $G$ has a set $U$ with $\lvert U \rvert \ge h \ge a \ge r$ in which every $r$ vertices have at least $h = a + b$ common neighbors. By @lem:drch-embedding, $G$ contains $H$.
:::

The theorem also follows from an earlier result of Füredi [@furedi1991]. The proof above, by dependent random choice, is due to Alon, Krivelevich and Sudakov [@alonkrivelevichsudakov2003]. The exponent is best possible for each $r$. For $H = K_{r, r! + 1}$, every vertex of $B$ has degree $r$, and the norm graphs of Kollár, Rónyai and Szabó show that $\operatorname{ex}(n, H)$ is of the order $n^{2 - 1/r}$ [@foxsudakov2011, Section 3.1].

::: example ex:drch-turan-small (Three small graphs)
The 4-cycle is $K_{2,2}$, with $a = b = 2$ and $r = 2$. The theorem gives $\operatorname{ex}(n, C_4) < 4 n^{3/2}$, which is 8 times the truth. The cube $Q_3$ has parts of 4 vertices, each of degree 3, so $\operatorname{ex}(n, Q_3) < 8 n^{5/3}$. The 6-cycle has parts of 3 vertices, each of degree 2, so $\operatorname{ex}(n, C_6) < 6 n^{3/2}$.
:::

@fig:drch-turan shows how far the theorem is from the bound of Kővári, Sós and Turán. The exponent is the same, and the factor tends to a constant.

::: figure fig:drch-turan {fig=d4-drch-turan width=1}
The ratio of the bound of @thm:drch-turan-bipartite to the bound of @thm:tur-kst, against $\log_{10} n$. For $K_{2,2}$ the ratio is $4 n^{3/2} / (\frac{1}{2} n^{3/2} + \frac{1}{2} n)$, and it rises from $6.08$ at $n = 10$ toward 8. For $K_{3,3}$ the ratio is $6 n^{5/3} / (\frac{1}{2} 2^{1/3} n^{5/3} + n)$, and it rises from $7.10$ toward $9.52$.
:::

## The bound of Kővári, Sós and Turán again

For $K_{s,t}$ the lemma gives the bound directly, with no embedding step, and with a constant close to that of @thm:tur-kst.

::: proposition prop:drch-kst-again (Complete bipartite graphs by dependent random choice) {lean="none: rests on thm:drch-lemma with real estimates; the proof is long"}
Let $1 \le s \le t$. Each graph with $n$ vertices and at least
$$ \frac{1}{2} \left( \frac{t^s}{s!} + s \right)^{1/s} n^{2 - 1/s} $$
edges contains $K_{s,t}$.
:::

::: proof
Let $c = (t^s / s! + s)^{1/s}$. The average degree is $d \ge c \, n^{1 - 1/s}$, so $d^s / n^{s - 1} \ge c^s = t^s / s! + s$. Apply @thm:drch-lemma with $s$ random vertices, $r = s$, $m = t$ and $a = s$. Since $\binom{n}{s} (t/n)^s \le t^s / s!$, the condition @eq:drch-condition holds. So $G$ has a set $U$ of at least $s$ vertices in which every $s$ vertices have at least $t$ common neighbors. Take $s$ vertices of $U$, and $t$ of their common neighbors. No vertex is adjacent to itself, so the common neighbors lie outside the $s$ vertices. The $s + t$ vertices and the edges between the two groups form a $K_{s,t}$.
:::

For $s = t = 2$ the constant is $1$, against $\frac{1}{2}$ in @thm:tur-kst, and for $s = t = 3$ it is $0.979$, against $0.630$. So the proposition loses a factor of about 2, while @thm:drch-turan-bipartite has $s + t$ in place of the constant.

::: check chk:drch-turan
1. Why does the proof of @thm:drch-turan-bipartite take $m = a + b$ and not $m = a$?
2. Where does the proof of @prop:drch-kst-again use that $a = s$, and not $a = 1$?
3. Apply @thm:drch-turan-bipartite to the path with 3 vertices, with the middle vertex in $A$. Which bound does it give, and what is the truth?
:::
