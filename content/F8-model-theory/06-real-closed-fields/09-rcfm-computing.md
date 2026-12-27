---
title: Computing with signs
---

The proof of @thm:rcfm-tarski shows that a formula without quantifiers exists, but it does not say how to find it. The method of this section goes back to Cohen [@cohen1969], and it uses only the coefficients. It makes a table of the signs of a list of polynomials on the whole line, and it needs no roots in numbers.

## Sign tables

::: definition def:rcfm-sign-table
Let $R$ be real closed, and let $p_1, \dots, p_m \in R[x]$. Let $r_1 < \dots < r_k$ be the roots in $R$ of the $p_i$ that are not constant. The *cells* are the points $r_1, \dots, r_k$ and the open intervals $(-\infty, r_1)$, $(r_1, r_2)$, $\dots$, $(r_k, \infty)$, or the line $R$ if $k = 0$. By @cor:rcfm-intermediate part 3 each $p_i$ has one sign on each cell. The *sign table* of the list is the sequence of the cells from left to right, each with the signs $-1$, $0$ or $1$ of $p_1, \dots, p_m$ on it.
:::

The table does not contain the numbers $r_j$. It is a finite word, so a program can write it, and two real closed fields can have the same table.

::: example ex:rcfm-table (Three polynomials)
For $x$, $x - 1$ and $x^2 - x$ the roots are $0$ and $1$. The table is the following.

| | $(-\infty, 0)$ | $0$ | $(0, 1)$ | $1$ | $(1, \infty)$ |
| --- | --- | --- | --- | --- | --- |
| $x$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| $x - 1$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| $x^2 - x$ | $+$ | $0$ | $-$ | $0$ | $+$ |
:::

@fig:rcfm-table shows the three graphs and the five cells.

::: figure fig:rcfm-table {fig=f8-rcfm-table width=0.85}
The three graphs of @ex:rcfm-table over $[-0.6, 1.6]$, with the five cells marked below the axis and the signs of $x^2 - x$ in each cell.
:::

We need one fact from analysis, in a form for real closed fields. By the mean value theorem of @exr:rcfm-rolle, if $p' > 0$ on $(a, b)$, then $p(u) < p(v)$ for $a \leq u < v \leq b$, since $p(v) - p(u) = p'(t)(v - u)$ for some $t \in (u, v)$. The solution of the exercise proves this from @cor:rcfm-intermediate with no limits.

## The algorithm

Let $\operatorname{sgn} a$ be the sign $-1$, $0$ or $1$ of $a$.

::: algorithm alg:rcfm-cohen-hormander (The sign table of Cohen and Hörmander)
Input: a list $L$ of polynomials in $R[x]$. Output: the sign table of $L$.

1. If each member of $L$ is constant, return one cell, the line, with the signs of the constants.
2. Let $p$ be a member of $L$ of the largest degree $d \geq 1$. Let $L'$ be the list of the other members of $L$ and $p'$. Add to $L'$ the remainder of $p$ after division by each of these polynomials that is not constant.
3. Compute the sign table of $L'$ with this algorithm.
4. Call a point of this table *known* if another member $q$ of $L$, or $q = p'$, that is not constant vanishes there. At a known point, $p = sq + r$ with the remainder $r$ in $L'$, so $\operatorname{sgn} p = \operatorname{sgn} r$ there, and this sign is in the table.
5. At $-\infty$ the sign of $p$ is $(-1)^d \operatorname{sgn} c$, where $c$ is the leading coefficient, and at $\infty$ it is $\operatorname{sgn} c$. Between two neighbors in the list of $-\infty$, the known points and $\infty$, put a new point if the signs of $p$ at the two ends are opposite and not $0$. Then $p$ has the sign of the left end before the new point, $0$ at it, and the sign of the right end after it. If there is no new point, $p$ has on the interval the sign of an end where it is not $0$.
6. Leave out the points of the table of $L'$ that are not roots of a member of $L$ that is not constant, and join the intervals around them. Read the signs of the other members of $L$ from the table of $L'$, and return the result.
:::

::: theorem thm:rcfm-cohen-hormander
The algorithm stops, and it returns the sign table of $L$. Each step uses only field operations on the coefficients and the signs of the results.
:::

::: proof
*It stops.* For a list $L$ let $n_j$ be the number of its members of degree $j$. Fix $D$ at least the largest degree, and compare the words $(n_D, \dots, n_1)$ in the order of a dictionary. In step 2, the member $p$ of degree $d$ is replaced by $p'$ and by remainders. Each remainder has a degree smaller than the degree of its divisor, which is at most $d$. So $n_d$ goes down by $1$, and only the $n_j$ with $j < d$ change. There is no infinite decreasing sequence of such words, since $n_D$ can go down only finitely often, then $n_{D-1}$, and so on.

*It is correct.* We use induction along the same order. All roots of the members of $L'$ that are not constant are points of its table. The known points include all roots of $p'$ and of the other members of $L$ that are not constant. Let $a < b$ be neighboring known points, where $a$ can be $-\infty$ and $b$ can be $\infty$. Then $p'$ has no root in $(a, b)$. So it has one sign there by @cor:rcfm-intermediate, part 3. By the mean value theorem $p$ is strictly monotone on $(a, b)$, and also on $[a, b]$ if $a$ and $b$ are points. So $p$ has at most one root in $(a, b)$, and none if it is $0$ at $a$ or $b$. It cannot be $0$ at both ends at once. At $\infty$ the sign of $p(x)$ is the sign of $c$ for all large $x$, by @lem:rcfm-root-bound, and at $-\infty$ it is $(-1)^d \operatorname{sgn} c$. If the signs at the two ends are opposite and not $0$, then $p$ has a root by @cor:rcfm-intermediate part 2. If they are not, $p$ has no root there. The other members of $L$ have no root in $(a, b)$, so they have the sign that the table of $L'$ gives on the first interval after $a$. So steps 5 and 6 give all roots of the members of $L$ in their order, with all signs. In each step we divide only by leading coefficients, which are not $0$.
:::

The proof gives more. The result depends only on the signs of finitely many rational expressions in the coefficients of $L$. The table that the algorithm returns for a list with coefficients in $\mathbb{Q}$ is the same in each real closed field, as @cor:rcfm-sturm-line says for one polynomial.

The step from $L$ to $L'$ in Go is short.

```go file=examples/F8/rcf/rcfm_cohen.go region=step
// The new list: the other members, p', and the remainders of p after
// division by each of these that is not constant.
var others []int
var list []Poly
for i, q := range ps {
    if i != top {
        others = append(others, i)
        list = append(list, q)
    }
}
list = append(list, p.Deriv())
k := len(list)
rem := make([]int, k)
for j := 0; j < k; j++ {
    rem[j] = -1
    if list[j].Deg() >= 1 {
        rem[j] = len(list)
        list = append(list, p.Rem(list[j]))
    }
}
sub := SignTable(list)
```

The package `rcf` also has the Sturm chain, the number of roots in an interval and isolating intervals. Its tests check the three roots of $x^3 - 3x + 1$, the condition of @ex:rcfm-quartic on a grid of $425$ pairs $(a, b)$, and the number of roots of $x^2 + bx + c$ for $\lvert b \rvert, \lvert c \rvert \leq 6$.

## Parameters

Now let the coefficients be polynomials in $y = (y_1, \dots, y_n)$ over $\mathbb{Q}$. The algorithm needs the degree of each member and the signs of the expressions in steps 4 and 5. Before each division, split into cases by the sign of the leading coefficient, a polynomial in $y$. If it is $0$, remove that term and go on with a smaller degree. The cases form a finite tree: each branch is a run of the algorithm, and it stops. Each expression is a fraction whose denominator is a product of leading coefficients that are not $0$ on the branch. Multiply by the square of the denominator, so each test is the sign of a polynomial in $y$.

So a branch is a conjunction $\beta(y)$ of sign conditions, and on it the table is fixed. Then $\exists x \, \varphi(x, y)$, with $\varphi$ quantifier-free, is equivalent in each real closed field to the disjunction of the $\beta$ whose table has a cell that satisfies $\varphi$. This is a new proof of @thm:rcfm-tarski, and an algorithm. For nested quantifiers, start with the innermost one and write $\forall$ as $\neg \exists \neg$. The package `rcf` has only the case without parameters.

## How long it takes

The tree of cases grows fast. A better method, the cylindrical algebraic decomposition of Collins [@collins1975], is the subject of Chapter 13. Even so, no method can be fast in the worst case.

::: theorem thm:rcfm-doubly-exponential (Davenport and Heintz, stated)
There is a sequence of formulas of $\mathcal{L}_{\mathrm{or}}$ with this property: in each sequence of quantifier-free formulas that are equivalent to them, the size grows doubly exponentially.
:::

This is the result of [@davenportheintz1988] as the survey [@basu2014, Section 2.1.3] describes it. The number of alternations of quantifiers in these formulas is linear in the number of variables. The formulas, the measure of size and the constants are in the paper.

::: check chk:rcfm-computing

1. Make the sign table of $x^2 - 2$ and $x - 1$, by hand or by the algorithm.
2. In step 2, why is it not enough to put only $p'$ into $L'$?
3. What does the table of a list with only constants look like, and which formula with one quantifier does it decide?
:::
