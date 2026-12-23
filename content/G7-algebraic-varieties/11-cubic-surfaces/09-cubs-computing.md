---
title: Finding the lines
---

## Lines over a finite field

Let $S = V(F)$ be a smooth cubic surface whose equation has coefficients in $\mathbb{F}_q$. A line that is spanned by two points over $\mathbb{F}_q$ is a *line over $\mathbb{F}_q$*. By @thm:grsm-cells there are $(q^2 + 1)(q^2 + q + 1)$ such lines in space, so for small $q$ a program can test them all.

::: algorithm alg:cubs-lines (Lines of a cubic surface over $\mathbb{F}_q$)
*Input:* a form $F$ of degree $3$ in four variables over $\mathbb{F}_q$, with $q \ge 3$. *Output:* all lines over $\mathbb{F}_q$ on which $F$ is $0$.

1. For each choice of two pivot columns run through the reduced echelon matrices with the rows $u$ and $v$.
2. Compute $F(u)$ and $F(su + v)$ for all $s \in \mathbb{F}_q$. Keep the line if all these $q + 1$ values are $0$.
:::

The test is correct: on the line $F$ is $0$ or a form of degree $3$ in two variables, and such a form has at most $3 < q + 1$ zeros.

```go file=examples/G7/cubic/cubic.go region=lines
// Contains tells whether F is 0 on L. It looks at the points sU + V and U.
// These are at least four points if the field has three or more elements.
func (F Cubic) Contains(f Field, L Line) bool {
    if F.At(f, L.U) != 0 {
        return false
    }
    for s := range f.Q {
        v := L.V
        for i := range v {
            v[i] = f.Add[f.Mul[s][L.U[i]]][v[i]]
        }
        if F.At(f, v) != 0 {
            return false
        }
    }
    return true
}
```

| Surface | Field | Lines | Points | Points on three lines over $\mathbb{F}_q$ |
| --- | --- | --- | --- | --- |
| Fermat | $\mathbb{F}_4$ | $27$ | $45$ | $45$ |
| Fermat | $\mathbb{F}_5$ | $3$ | $31$ | $0$ |
| Fermat | $\mathbb{F}_7$ | $27$ | $99$ | $18$ |
| Clebsch | $\mathbb{F}_7$ | $15$ | $85$ | $10$ |
| Clebsch | $\mathbb{F}_{11}$ | $27$ | $199$ | $10$ |
| Cayley | $\mathbb{F}_5$ | $9$ | $41$ | $4$ |
| Cayley | $\mathbb{F}_7$ | $9$ | $71$ | $4$ |

The table shows how the lines depend on the field. The Fermat surface needs the cube roots of $1$. They are in $\mathbb{F}_4$ and $\mathbb{F}_7$, but $\mathbb{F}_5$ contains only the root $1$. The Clebsch surface needs a root of $\rho^2 + \rho = 1$. It is in $\mathbb{F}_{11}$, where $\rho = 3$, but not in $\mathbb{F}_7$. In the rows with $27$ lines the number of points follows a rule.

::: proposition prop:cubs-points (Points of a surface with 27 lines over the field) {lean="none: Mathlib has no lines over F_q on cubic surfaces and no count of the points of a blown-up plane, so this count has no statement there"}
If all $27$ lines of $S$ are lines over $\mathbb{F}_q$, then $S$ has exactly $q^2 + 7q + 1$ points over $\mathbb{F}_q$.
:::

::: proof
Let $l$ be one of the lines. There are $q + 1$ planes over $\mathbb{F}_q$ through $l$, and each point outside $l$ lies in exactly one of them. A point $p$ of $l$ is on the residual conic of the plane $H$ exactly when $p$ is singular on the section by $H$, that is, for $H = \mathbb{T}_pS$. So each point of $S$ over $\mathbb{F}_q$ lies on exactly one of the $q + 1$ residual conics, and we count the points of the conics.

By assumption the five tritangent planes through $l$ and their lines are defined over $\mathbb{F}_q$. Each of them gives $2q + 1$ points on two lines. The other $q - 4$ conics are irreducible. Such a conic has $q + 1$ points. For odd $q$ this is @prop:pvar-count-conic. For even $q$ we use the point $N = [e : d : b]$ from the proof of @lem:cubs-conic, where the three derivatives are $0$. It is not on the conic. On a line through $N$ and another point $[v]$ the form $q_0$ of the conic has the values $q_0(sN + tv) = s^2q_0(N) + t^2q_0(v)$. Each element of $\mathbb{F}_q$ has exactly one square root in $\mathbb{F}_q$, so there is exactly one zero on each of the $q + 1$ lines through $N$. The sum is
$$ 5(2q + 1) + (q - 4)(q + 1) = q^2 + 7q + 1 . $$ {#eq:cubs-points}
:::

The proof shows also that $q \ge 4$. For $q = 4$ all $45$ points are on the lines.

## Counting in the configuration

::: algorithm alg:cubs-config (Numbers of the configuration)
*Input:* the $27$ classes @eq:cubs-classes and numbers $n$ and $d$. *Output:* the number of the sets of $n$ lines such that the product of each two is $d$.

1. If $n = 0$, return $1$.
2. For each line $x$ in the list, collect the later lines $y$ with $x \cdot y = d$. Count the sets of $n - 1$ lines in this shorter list in the same way.
3. Return the sum of these numbers.
:::

```go file=examples/G7/cubic/config.go region=config
// Families counts the sets of n lines in which each two have the product d:
// triangles for n = 3 and d = 1, sixes for n = 6 and d = 0.
func Families(lines []Class, n, d int) int {
    if n == 0 {
        return 1
    }
    count := 0
    for i, x := range lines {
        var rest []Class
        for _, y := range lines[i+1:] {
            if Dot(x, y) == d {
                rest = append(rest, y)
            }
        }
        count += Families(rest, n-1, d)
    }
    return count
}
```

For $n = 3$ and $d = 1$ the result is $45$, the number of the tritangent planes. For $d = 0$ we get $216$ skew pairs for $n = 2$ and $72$ sixes for $n = 6$. For $n = 7$ the result is $0$, so no seven lines are skew to each other. The program also generates the group of @thm:cubs-group from three permutations and finds $51840$ elements.

::: check chk:cubs-computing
1. Why does the test with $q + 1$ points fail for $q = 2$? Give a form.
2. The Fermat surface has $27$ lines over $\mathbb{F}_{13}$. How many points over $\mathbb{F}_{13}$ does it have?
3. The Clebsch surface has $85$ points over $\mathbb{F}_7$, but the formula of @prop:cubs-points gives $99$. Why is this no contradiction?
:::
