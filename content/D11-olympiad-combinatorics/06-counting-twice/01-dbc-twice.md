---
title: Count it twice
---

D1 Chapter 1 proved the double counting theorem (@thm:double-counting). Let $R$ be a set of pairs $(a, b)$ with $a$ in a finite set $A$ and $b$ in a finite set $B$. Count the pairs of $R$ by their first entries and by their second entries, and you get the same number:
$$ \sum_{a \in A} r(a) = \lvert R \rvert = \sum_{b \in B} c(b) . $$
Here $r(a)$ is the number of pairs that start with $a$, and $c(b)$ is the number of pairs that end with $b$. The theorem is a single line, and all the work of a proof lies in the choice of $R$. The pitfall of D1 (@pit:cnt-name-the-set) says it in three words: name the set.

## Points and sets

Most problems of this chapter have the same shape. There is a finite set of points, and a list of subsets of it. A list of subsets of a finite set is a set system, and its subsets are often called blocks. The list may hold a subset twice.

Write the set system as a table. The table has a row for each set and a column for each point, and the entry in row $S$ and column $p$ is 1 when $p \in S$ and 0 otherwise. This table is the incidence matrix of the set system. The right side of @fig:dbc-opening is the incidence matrix of the Fano plane.

The 1s of the incidence matrix are the pairs $(S, p)$ with $p \in S$. Count them by rows and you get the sizes of the sets. Count them by columns and you get, for each point, the number of sets that hold it. So
$$ \sum_{S} \lvert S \rvert = \sum_{p} r(p) , $$ {#eq:dbc-rows-columns}
where $r(p)$ is the number of sets that hold $p$. This is @thm:double-counting for the relation "lies in". The handshake lemma of D1 Chapter 9 (@thm:handshake) is the case where the sets are the edges of a graph: each edge has two points, and $r(v)$ is the degree of $v$.

A table can also count pairs of 1s. Two 1s in one row, in the columns $p$ and $q$, say that the set of that row holds both $p$ and $q$. A row with $k$ ones holds $\binom{k}{2}$ such pairs. A pair of columns $p, q$ holds as many such pairs as there are sets that hold both points. So
$$ \sum_{S} \binom{\lvert S \rvert}{2} = \sum_{\{p, q\}} \lambda(p, q) , $$ {#eq:dbc-pairs}
where the sum on the right runs over the pairs of different points, and $\lambda(p, q)$ is the number of sets that hold both $p$ and $q$. The set that we count twice is the set of triples $(S, p, q)$ with $p \ne q$ both in $S$, where the order of $p$ and $q$ does not matter.

## Regular set systems

The counts become equations when the system is regular. In the Fano plane of @fig:dbc-opening each line has 3 points, each point lies on 3 lines, and each pair of points lies on 1 line. Then @eq:dbc-rows-columns says $7 \cdot 3 = 7 \cdot 3$, which is no news, and @eq:dbc-pairs says $7 \binom{3}{2} = \binom{7}{2}$, which is $21 = 21$. The two counts agree, as they must. The interest is in systems where they do not agree, because then the system cannot exist.

::: proposition prop:dbc-design (The counts of a regular system)
Let $m$ sets of $k$ points each lie in a set of $n$ points, with $k \ge 2$. Suppose that each point lies in exactly $r$ of the sets, and that each pair of different points lies in exactly $\lambda$ of them. Then
$$ n r = m k , \qquad \lambda \binom{n}{2} = m \binom{k}{2} , \qquad \lambda (n - 1) = r (k - 1) . $$
:::

::: proof
The first equation is @eq:dbc-rows-columns: each of the $m$ rows has $k$ ones, and each of the $n$ columns has $r$ ones. The second is @eq:dbc-pairs: each row gives $\binom{k}{2}$ pairs, and each of the $\binom{n}{2}$ pairs of points lies in $\lambda$ sets. For the third, fix a point $p$, and count the pairs $(q, S)$ with $q \ne p$ and both $p$ and $q$ in $S$. Each of the $n - 1$ points $q$ gives $\lambda$ sets. Each of the $r$ sets $S$ that hold $p$ gives $k - 1$ points $q$.
:::

::: lean prop:dbc-design
:::

So $r$ and $m$ are fixed by $n$, $k$ and $\lambda$, and both must be integers. This test rules out many systems at once.

::: example ex:dbc-committees (Committees that cannot exist)
Ten people want to form committees of four, so that each two people sit together on exactly one committee. By @prop:dbc-design with $n = 10$, $k = 4$ and $\lambda = 1$, each person sits on $r = 9/3 = 3$ committees. Then the number of committees is $m = nr/k = 30/4$, which is not an integer. So no such committees exist. The second equation says the same thing: $m \binom{4}{2} = 6m$ would have to equal $\binom{10}{2} = 45$.
:::

The test is necessary, but it is not enough. Take $n = 43$ points, sets of $k = 7$ points and $\lambda = 1$. The counts give $r = 42/6 = 7$ and $m = 43 \cdot 7/7 = 43$, both integers. Yet no such system exists: this follows from a theorem of R. H. Bruck and H. J. Ryser of 1949, which needs more than counting. The cases where the counts work and a system exists are the theme of design theory.

::: example ex:dbc-grid (The grid modulo 3)
Take the nine points $(x, y)$ with $x$ and $y$ in $\{0, 1, 2\}$. A line is the set of points with $ax + by \equiv c \pmod 3$, for $(a, b) \ne (0, 0)$. There are four directions: the three rows, the three columns, and two families of three diagonals, so there are 12 lines of 3 points. Two different points lie on exactly one line, because the difference of the points fixes the direction. The counts of @prop:dbc-design are $9r = 12 \cdot 3$, so $r = 4$, and $\binom{9}{2} = 36 = 12 \binom{3}{2}$. Here the counts work, and the system exists.
:::

## The count as a program

The program examples/D11/doublecount builds the incidence matrix of a set system and counts both sides of @eq:dbc-pairs. The points are $0, 1, \dots, n - 1$, and `m[r][p]` is the entry of the table. The first loop counts by the sets, the second by the pairs of points. The product `m[r][p] * m[r][q]` is 1 exactly when the set $r$ holds both points.

```go file=examples/D11/doublecount/doublecount.go region=pairs
for _, s := range sets {
    k := len(s)
    bySets += k * (k - 1) / 2
}
least, most = len(sets), 0
for p := 0; p < n; p++ {
    for q := p + 1; q < n; q++ {
        both := 0
        for r := range sets {
            both += m[r][p] * m[r][q]
        }
        byPairs += both
        least, most = min(least, both), max(most, both)
    }
}
```

The program also keeps the least and the largest value of $\lambda(p, q)$. For the Fano plane the tests find 21 and 21, with every $\lambda$ equal to 1. For the 12 lines of @ex:dbc-grid they find 36 and 36, again with every $\lambda$ equal to 1, and each point on 4 lines. On 500 random set systems the two counts always agree, as @eq:dbc-pairs says they must.

The second loop takes about $n^2 m / 2$ steps, and the first takes $m$. This is a common pattern. One side of a double count is easy to compute and the other is easy to bound, and a proof needs both.

::: check chk:dbc-twice
1. Each of 30 students belongs to exactly 4 clubs, and each club has 8 members. How many clubs are there? Could each club have 7 members instead?
2. For $n = 7$, $k = 3$ and $\lambda = 1$, compute $r$ and $m$ by @prop:dbc-design, and compare them with the Fano plane.
3. List the two lines of @ex:dbc-grid that pass through the point $(0, 0)$ and are not the row or the column of that point. How many lines pass through $(0, 0)$ in all?
:::
