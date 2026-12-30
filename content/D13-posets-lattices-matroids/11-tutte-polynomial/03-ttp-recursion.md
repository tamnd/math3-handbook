---
title: Deletion and contraction
---

This section proves that the polynomial of @def:ttp-tutte obeys the rule of the walk in @sec:ttp-opening. Each element is a loop, a coloop or neither, and each case has its own rule.

::: theorem thm:ttp-recursion (Deletion and contraction) {lean="none: Mathlib has `Matroid.delete` and `Matroid.contract` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Let $M$ be a matroid on $E$ and let $e \in E$.

1. If $e$ is a loop, then $T(M; x, y) = y \, T(M \setminus e; x, y)$.
2. If $e$ is a coloop, then $M \setminus e = M / e$ and $T(M; x, y) = x \, T(M / e; x, y)$.
3. If $e$ is neither a loop nor a coloop, then $T(M; x, y) = T(M \setminus e; x, y) + T(M / e; x, y)$.
:::

::: proof
Plan: split the sum @eq:ttp-tutte into the sets $A \subseteq E \setminus \{e\}$ and the sets $A \cup \{e\}$, and compare each part with the sum for a minor. Let $r$ be the rank function of $M$ and put $E' = E \setminus \{e\}$. By @def:mdm-minor, the deletion $M \setminus e$ has the rank $r(A)$ for $A \subseteq E'$, and the contraction $M / e$ has the rank $r(A \cup \{e\}) - r(\{e\})$. The sets $A$ and $A \cup \{e\}$ give the terms
$$ \begin{aligned} t_0(A) &= (x - 1)^{r(E) - r(A)} \, (y - 1)^{\lvert A \rvert - r(A)} , \\ t_1(A) &= (x - 1)^{r(E) - r(A \cup \{e\})} \, (y - 1)^{\lvert A \rvert + 1 - r(A \cup \{e\})} , \end{aligned} $$
and $T(M) = \sum_{A \subseteq E'} \bigl( t_0(A) + t_1(A) \bigr)$.

Part 1. Let $e$ be a loop, so $r(\{e\}) = 0$. For $A \subseteq E'$ we have $r(A) \le r(A \cup \{e\}) \le r(A) + r(\{e\}) = r(A)$, by (R2) and (R3) of @thm:mtd-rank. So $r(A \cup \{e\}) = r(A)$, also for $A = E'$, and $r(E') = r(E)$. Then $t_0(A)$ is the term of $A$ in $T(M \setminus e)$, and $t_1(A) = (y - 1) \, t_0(A)$. So $T(M) = (1 + (y - 1)) \, T(M \setminus e) = y \, T(M \setminus e)$.

Part 2. Let $e$ be a coloop. Then $e$ lies in every base, so $E'$ contains no base, and $r(E') < r(E)$. For a base $B$, the set $B \setminus \{e\}$ lies in $E'$ and has rank $r(E) - 1$. So $r(E') = r(E) - 1$. Let $A \subseteq E'$. If $r(A \cup \{e\}) = r(A)$, then $e \in \operatorname{cl}(A) \subseteq \operatorname{cl}(E')$ by @def:mtd-closure and @thm:mtd-closure, and $r(E) = r(E' \cup \{e\}) = r(E')$, which is false. So $r(A \cup \{e\}) = r(A) + 1$. Since $r(\{e\}) = 1$, the contraction has the rank $r(A \cup \{e\}) - 1 = r(A)$, the rank of the deletion. So $M / e = M \setminus e$. In $T(M \setminus e)$ the set $A$ has the term $(x - 1)^{r(E') - r(A)} (y - 1)^{\lvert A \rvert - r(A)}$. Call it $s(A)$. Then $t_0(A) = (x - 1) \, s(A)$ and $t_1(A) = s(A)$. So $T(M) = ((x - 1) + 1) \, T(M \setminus e) = x \, T(M / e)$.

Part 3. Now $e$ is not a loop, so $r(\{e\}) = 1$. It is not a coloop, so some base avoids $e$, and $r(E') = r(E)$. Then $t_0(A)$ is the term of $A$ in $T(M \setminus e)$, whose rank is $r(E') = r(E)$. The contraction has the rank function $r''(A) = r(A \cup \{e\}) - 1$, with $r''(E') = r(E) - 1$. So
$$ r(E) - r(A \cup \{e\}) = r''(E') - r''(A) , \qquad \lvert A \rvert + 1 - r(A \cup \{e\}) = \lvert A \rvert - r''(A) , $$
and $t_1(A)$ is the term of $A$ in $T(M / e)$. Summing over $A \subseteq E'$ gives $T(M) = T(M \setminus e) + T(M / e)$.
:::

A loop $e$ also has $M / e = M \setminus e$, since $r(A \cup \{e\}) - r(\{e\}) = r(A)$. So for a loop or a coloop the two minors agree, and the theorem multiplies by $y$ or by $x$ instead of adding.

## The order does not matter

The theorem gives a way to compute $T(M)$: pick an element, apply the right case, and go on with the minors until no element is left. The empty matroid has $T = 1$. Different orders of the elements give different trees of minors. They all give the same polynomial, because each step is an identity between the values of one polynomial, defined by the sum @eq:ttp-tutte with no order at all. This is the point of starting from the sum.

Two facts follow at once by induction on $\lvert E \rvert$. First, $T(M)$ has integer coefficients that are all $\ge 0$, since each step multiplies by $x$ or $y$ or adds. Second, if $M$ consists of $i$ coloops and $j$ loops, then $T(M) = x^i y^j$, since no step adds.

For a multigraph $G$, the loops of $M(G)$ are the loops of $G$. The coloops are the [[bridge|bridges]]: by @eq:mtd-graph-rank, $r(E \setminus \{e\}) < r(E)$ exactly when the removal of $e$ raises the number of components. Deletion and contraction of matroids follow the graphs, $M(G) \setminus e = M(G \setminus e)$ and $M(G) / e = M(G / e)$, as @sec:mdm-minors shows. So @fig:ttp-tree computes $T(G)$: its four leaves have
$$ T = x^3, \quad x^2 + x + y, \quad x(x + y), \quad y(x + y) , $$
and their sum is @eq:ttp-diamond. The program below computes $T$ in this way, with a choice of the next element as a parameter.

```go file=examples/D13/tutte/tutte.go region=recursion
// ByRecursion returns T(M; x, y) by the recursion of Section 11.3. The function
// pick chooses the element to remove from the set of the elements that are left;
// nil means the least element. A loop gives the factor y, a coloop the factor x,
// and any other element e gives T(M \ e) + T(M / e). The empty matroid gives 1.
func ByRecursion(m *matroid.Matroid, pick func(rest Set) int) Poly {
    if pick == nil {
        pick = func(rest Set) int { return least(rest) }
    }
    return recurse(minor{m, 0, 0}, pick)
}

func recurse(q minor, pick func(Set) int) Poly {
    s := q.rest()
    if s == 0 {
        return Poly{{1}}
    }
    e := pick(s)
    bit := Set(1) << uint(e)
    switch {
    case q.isLoop(e):
        return shift(recurse(minor{q.m, q.c, q.d | bit}, pick), 0, 1)
    case q.isColoop(e):
        return shift(recurse(minor{q.m, q.c | bit, q.d}, pick), 1, 0)
    }
    del := recurse(minor{q.m, q.c, q.d | bit}, pick)
    con := recurse(minor{q.m, q.c | bit, q.d}, pick)
    return add(del, con)
}
```

The tests of `examples/D13/tutte` compare this with the sum over subsets, also with a random choice of the next element. They use all matroids with at most five elements, $K_4$, $K_5$, the Fano and non-Fano matroids, the Vámos matroid and 200 random multigraphs with loops and parallel edges.

## Tables

The uniform matroids with at most four elements have these polynomials. The column $r = 0$ is $y^n$ and the diagonal $r = n$ is $x^n$, as the loops and coloops predict.

| $n$ | $r = 0$ | $r = 1$ | $r = 2$ | $r = 3$ | $r = 4$ |
|---|---|---|---|---|---|
| $1$ | $y$ | $x$ | | | |
| $2$ | $y^2$ | $x + y$ | $x^2$ | | |
| $3$ | $y^3$ | $x + y + y^2$ | $x^2 + x + y$ | $x^3$ | |
| $4$ | $y^4$ | $x + y + y^2 + y^3$ | $x^2 + 2x + 2y + y^2$ | $x^3 + x^2 + x + y$ | $x^4$ |

The row $n = 4$ is symmetric under $r \mapsto 4 - r$ with $x$ and $y$ exchanged, as @prop:ttp-duality predicts for $U_{r,n}^{*} = U_{n-r,n}$. The cycle $C_n$ with $n$ edges has the matroid $U_{n-1,n}$, so the diagonal next to $r = n$ gives $T(C_2) = x + y$, $T(C_3) = x^2 + x + y$ and $T(C_4) = x^3 + x^2 + x + y$.

For $K_4$, delete and contract the edge $12$. The deletion is the graph $G$ of @eq:ttp-diamond. The contraction $K_4 / 12$ is a triangle in which two sides are doubled. Delete and contract one edge of a double side in it, and so on. The table shows the steps, with the polynomials from the program and from the hand computation.

| graph | $T$ |
|---|---|
| triangle with one double side | $x^2 + x + y + xy + y^2$ |
| $K_4 / 12$, a triangle with two double sides | $x^2 + x + y + 2xy + 2y^2 + y^3$ |
| $K_4 \setminus 12 = G$ | $x^3 + 2x^2 + x + 2xy + y + y^2$ |
| $K_4$ | $x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3$ |

The last row is the sum of the two rows above it. @fig:ttp-grid shows its coefficients.

::: check chk:ttp-recursion

1. Compute $T(U_{1,3})$ by @thm:ttp-recursion, with each step named as loop, coloop or neither.
2. Let $M$ have a coloop $e$. Show from @thm:ttp-recursion that $T(M; x, y)$ is divisible by $x$.
3. Check the first row of the $K_4$ table: delete and contract the single side of the triangle with one double side.
:::
