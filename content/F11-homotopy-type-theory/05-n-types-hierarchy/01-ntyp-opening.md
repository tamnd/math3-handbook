---
title: How many ways to be equal
---

In set theory two elements are equal or they are not, and that is all. In type theory the statement $x = y$ is a type, and it can have many elements. Two paths $p, q : x = y$ give a new type $p = q$, and two elements of this type give a third type, and so on. So we can ask, for a type $A$, how many paths there are between two elements, how many paths there are between two such paths, and how far up this goes.

We count "up to paths". For example, a type has one element up to paths when it is contractible, and no element when it has a map to $\mathbf{0}$. Let us count for five types.

1. The unit type $\mathbf{1}$ is contractible (@sec:eqvt-contractible). Between two elements there is one path, and between two paths there is again one path, since the path types of a contractible type are contractible.
2. The type $\mathbf{2}$ has two elements. By @thm:pths-coproduct the type $0_{\mathbf{2}} = 0_{\mathbf{2}}$ is equivalent to $\mathbf{1}$, and $0_{\mathbf{2}} = 1_{\mathbf{2}}$ is equivalent to $\mathbf{0}$. So there is one path from an element to itself and none to the other element. Between two parallel paths there is one path.
3. The type $\mathbb{N}$ behaves like $\mathbf{2}$, with infinitely many elements. By @prop:pths-nat-codes the type $m = n$ is equivalent to $\mathrm{code}(m, n)$, which is $\mathbf{1}$ or $\mathbf{0}$.
4. The universe $\mathcal{U}_0$ at the point $\mathbf{2}$ is different. By @ex:uafe-two-matchings the type $\mathbf{2} = \mathbf{2}$ is equivalent to $\mathbf{2}$, so it has the two elements $\mathrm{refl}_{\mathbf{2}}$ and $\mathrm{ua}(\mathrm{exch})$. Between two of these loops there is one path or none, as between two elements of $\mathbf{2}$. One height further, between two parallel paths of loops, there is one path.
5. A loop around a hole is the circle $S^1$ of Chapter 6, with a point $\mathrm{base}$ and a loop at it. Chapter 8 proves that the loops at $\mathrm{base}$ correspond to the integers. So there are infinitely many loops, and between two loops there is one path or none. We use this example only as a picture until Chapter 8.

The table collects the counts. The column "paths" counts the paths from a point to a point. The column "2-paths" counts the paths between two parallel paths.

| Type | Points | Paths | 2-paths | Level |
| --- | --- | --- | --- | --- |
| $\mathbf{1}$ | one | one | one | $-2$ |
| $\mathbf{2}$ | two | one or none | one | $0$ |
| $\mathbb{N}$ | infinitely many | one or none | one | $0$ |
| $\mathcal{U}_0$ at $\mathbf{2}$ | one type in view | two loops | one or none | not $0$ or less |
| $S^1$ at $\mathrm{base}$ | one point in view | one loop for each integer | one or none | $1$ (Chapter 8) |

@fig:ntyp-table draws the same counts. In each row there is a first column from which all entries are "one". The level of the type is two less than the number of this column, counted from $0$ for the column "points". So $\mathbf{1}$ has level $-2$, and $\mathbf{2}$ and $\mathbb{N}$ have level $0$. For the circle the first such column is the next one, which the table does not show, so the circle has level $1$. For $\mathcal{U}_0$ the row says only what happens at the point $\mathbf{2}$. Other types in $\mathcal{U}_0$ can have more loops, so the last column for $\mathcal{U}_0$ is only a lower bound. @sec:ntyp-loops proves that $\mathcal{U}_0$ is not a set, and the notes say what is known above that.

::: figure fig:ntyp-table {fig=f11-ntyp-table width=0.85}
Points, paths and paths between paths for five types. Each row is a type, drawn near one point. A dot is an element, an arc is a path, and a number counts the elements up to paths. The rows of $\mathbf{2}$ and $\mathbb{N}$ have at most one path between two points. The row of $\mathcal{U}_0$ has two loops at $\mathbf{2}$, and the row of $S^1$ has one loop for each integer.
:::

The negative start of the levels needs a word. The definition in @sec:ntyp-hierarchy goes by recursion on the height: a type has level $n + 1$ when all its path types have level $n$. The bottom level, the contractible types, then gets the number $-2$. The propositions get $-1$ and the sets get $0$. This numbering comes from homotopy theory, where a space of level $n$ is an $n$-type and has no homotopy groups above dimension $n$. F7 counts the same levels from $0$, and @sec:ntyp-hierarchy gives the conversion.

Here is the order of the chapter. @sec:ntyp-propositions and @sec:ntyp-subtypes study propositions and sets, and the maps and subtypes that come with them. @sec:ntyp-hedberg proves that types with decidable equality are sets. @sec:ntyp-hierarchy defines the levels in general and proves the closure rules. @sec:ntyp-universe studies the type of all types of one level and maps with fibers of one level. @sec:ntyp-loops reads the level off loop spaces, and @sec:ntyp-logic turns to logic.

::: check chk:ntyp-opening

1. Why does a loop at $\mathbf{2}$ in $\mathcal{U}_0$ say nothing about loops at the point $\mathbf{2} \times \mathbf{2}$ of $\mathcal{U}_0$?
2. In the row of $\mathbf{2}$, why is the entry for paths "one or none" and not "one"?
3. Count the paths from $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$ and the paths between two such paths.
:::
