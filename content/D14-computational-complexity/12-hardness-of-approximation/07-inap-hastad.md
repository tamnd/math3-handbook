---
title: Three bits
---

The constant $\varepsilon_0$ of Section 12.3 is tiny. Håstad found the exact constants for several problems. He starts from label cover with a large gap and writes the labels in a code with long words. Then a verifier tests the labels with only three bits. We state his theorem without proof and derive three ratios from it.

## Linear equations

An equation $x + y + z = b$ modulo $2$ has three different variables with values in $\{0, 1\}$ and a bit $b$. A random assignment satisfies half of the equations of a list on average, so some assignment always satisfies at least half. The next theorem says that it is hard to be better, even if almost all equations can be satisfied at once.

::: theorem thm:inap-hastad (Håstad's three-bit theorem) {lean="none: a theorem of Håstad that is stated without proof"}
Let $0 < \varepsilon < \frac14$. For lists of $m \geq 1$ equations $x + y + z = b$ modulo $2$ with three different variables in each equation, it is $\mathrm{NP}$-hard to distinguish these two cases:

1. some assignment satisfies at least $(1 - \varepsilon) m$ equations,
2. each assignment satisfies at most $(\frac12 + \varepsilon) m$ equations.
:::

This is [[hastad-three-bit-theorem|**Håstad's three-bit theorem**]] [@hastad2001]. As a statement on verifiers: each language in $\mathrm{NP}$ has a verifier with $O(\log n)$ random bits that reads *three* bits of the proof and compares their sum with a bit $b$. It accepts correct proofs with a probability of at least $1 - \varepsilon$, and it accepts all proofs of wrong statements with a probability of at most $\frac12 + \varepsilon$.

::: remark rem:inap-gauss (Why not probability one)
In case 1 the number $1 - \varepsilon$ cannot be replaced by $1$, if $\mathrm{P} \neq \mathrm{NP}$. If all equations can be satisfied at once, then Gauss elimination modulo $2$ finds this out in polynomial time. This is the price of a test that is linear.
:::

## Three ratios

::: corollary cor:inap-hastad (Ratios from three bits) {lean="none: rests on a theorem of Håstad that is stated without proof"}
By Håstad's theorem (@thm:inap-hastad) the following holds, if $\mathrm{P} \neq \mathrm{NP}$. For no $\varepsilon > 0$ is there an approximation algorithm with

1. the ratio $\frac78 + \varepsilon$ for MAX-3SAT, also if each clause has exactly three literals,
2. the ratio $\frac76 - \varepsilon$ for the smallest vertex cover,
3. the ratio $\frac{16}{17} + \varepsilon$ for MAX-CUT in graphs with parallel edges.
:::

::: proof
Let a list of $m$ equations be given, and let $k$ be the largest number of equations that one assignment satisfies. In each part we build an instance from the list and compute its optimum for $k \geq (1 - \varepsilon) m$ and for $k \leq (\frac12 + \varepsilon) m$. The quotient of the two bounds tends to the ratio of the corollary for $\varepsilon \to 0$. For a given ratio $\rho$ of the corollary use @lem:inap-gap with $s = \rho c$. For small $\varepsilon$ the no instances are strictly on the other side of $s$.

*Part 1.* Of the eight assignments of $x, y, z$ four violate the equation. For each of these four write the clause that is false only for it. If an assignment satisfies the equation, then it satisfies all four clauses, and otherwise exactly three. So the largest number of satisfied clauses is $3m + k$. This is at least $(4 - \varepsilon) m$ or at most $(\frac72 + \varepsilon) m$, and $\frac72 : 4 = \frac78$.

*Part 2.* The graph has four vertices for each equation, namely its four satisfying assignments of the three variables. Join two vertices if they give different values to a common variable. In particular the four vertices of one equation are joined with each other. As in @thm:inap-clique, an independent set comes from one assignment, and the largest one has $k$ vertices. So the smallest vertex cover has $4m - k$ vertices. This is at most $(3 + \varepsilon) m$ or at least $(\frac72 - \varepsilon) m$, and $\frac72 : 3 = \frac76$.

*Part 3.* Replace each variable by its opposite, if this makes more of the bits $b$ equal to $0$. This turns each $b$ into $1 - b$, because an equation has three variables. So we may assume that at least half of the equations have $b = 0$. The graph has a vertex $o$ and a vertex for each variable. A cut gives an assignment: $x = 1$ if $x$ and $o$ are on different sides, and $x = 0$ if not. For each equation we join the four *ends* $o, x, y, z$ with new vertices and edges. Let $j$ be the number of the ends $x, y, z$ with the value $1$.

If $b = 0$, take two new vertices $p_T$, $q_T$ for each end $T$, with the edges $T p_T$, $p_T q_T$ and the three edges from $q_T$ to the other three ends. These are $20$ edges. Let the sides of the ends be fixed. If $q_T$ is on the side of $T$, then the path $T, p_T, q_T$ has at most two cut edges, and otherwise at most one. Look at four bits: the bits of the other three ends and the opposite bit of $T$. The five edges of $T$ contribute at most $1$ plus the number of these four bits that differ from the bit of $q_T$. Let $h$ of the four bits be $1$. The best choice of $q_T$ gives $1 + \max(h, 4 - h)$.

- If $j$ is even, then $h$ is odd for each $T$, and each $T$ contributes $4$. Together these are $16$ edges.
- If $j$ is odd, then one end has a bit that differs from the other three bits. For this end $h$ is $0$ or $4$, and it contributes $5$. For the others $h = 2$, and they contribute $3$. Together these are $14$ edges.

If $b = 1$, take one new vertex $q$ with four parallel edges to each end, and two parallel edges between each pair of ends. The pairs contribute $2 j (4 - j)$, and the best side of $q$ gives $4 \max(j, 4 - j)$. The sum is $16$ for $j = 0$ and $j = 2$, and it is $18$ for $j = 1$ and $j = 3$.

So for $b = 0$ a satisfied equation contributes $16$ and a violated one $14$. For $b = 1$ the numbers are $18$ and $16$. Let $M$ be $16$ times the number of equations with $b = 0$ plus $18$ times the number with $b = 1$. Then the largest cut has $M - 2(m - k)$ edges. This is at least $M - 2\varepsilon m$ or at most $M - (1 - 2\varepsilon) m$. At least half of the equations have $b = 0$, so $M \leq 17m$, and
$$
\frac{M - (1 - 2\varepsilon) m}{M - 2\varepsilon m} \leq \frac{17 - 1 + 2\varepsilon}{17 - 2\varepsilon} \to \frac{16}{17} .
$$
:::

The two small graphs of part 3 are called *gadgets*. Trevisan, Sorkin, Sudan and Williamson showed how to find best gadgets by linear programming, and they obtained the number $\frac{16}{17}$ [@trevisanetal2000]. The tests of this chapter check the numbers $16$, $14$ and $18$ for all sides of the ends.

The table compares the results. The second column is what an algorithm reaches, and the third column is what @cor:inap-hastad excludes.

| Problem | Reached | Excluded |
|---|---|---|
| linear equations, three variables | $\frac12$, random assignment | $\frac12 + \varepsilon$ |
| MAX-3SAT, exactly three literals | $\frac78$, @exr:inap-random-assignment | $\frac78 + \varepsilon$ |
| vertex cover | $2$, @exr:inap-vertex-cover-two | $\frac76 - \varepsilon$ |
| MAX-CUT | $0.878$ on average, with random bits, Section 12.8 | $\frac{16}{17} + \varepsilon$, with $\frac{16}{17} = 0.941\dots$ |

For the first two problems the numbers meet: with the method of conditional probabilities (@def:drnd-conditional-method) the random assignment becomes an algorithm without random bits. For the last two this book leaves a space between them. Sections 12.8 and 12.9 are about the space for MAX-CUT.

::: check chk:inap-hastad
1. Write the four clauses of part 1 for the equation $x + y + z = 1$.
2. In part 3, what ratio would follow if all equations had $b = 1$?
3. A list has only equations $x + y = 1$ with two variables. For which graph is the largest number of satisfied equations equal to the largest cut?
:::
