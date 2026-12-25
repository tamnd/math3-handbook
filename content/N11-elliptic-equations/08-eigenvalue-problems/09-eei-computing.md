---
title: Computing eigenvalues
---

## Bounds from both sides

@ex:eei-barta took a positive function, applied the inverse of $L$, and got a better lower bound. We repeat this on a grid. For $-u'' + bu'$ on $(0, 1)$ with zero boundary values, $n$ steps of length $h = \frac1n$ and central differences give the matrix
$$ (Lw)_i = - \frac{w_{i+1} - 2 w_i + w_{i-1}}{h^2} + b \, \frac{w_{i+1} - w_{i-1}}{2h} , \qquad w_0 = w_n = 0 . $$ {#eq:eei-grid}
If $|b| < 2n$, then the factors of $w_{i+1}$ and $w_{i-1}$ are negative, and in each row away from the ends the entries add up to $0$. Let $Lw \ge 0$. At a point where $w$ is smallest the equation says that $w_i$ is at least a mean of its two neighbors. So a smallest value that is $\le 0$ spreads to the boundary values, and $w = 0$. This is the maximum principle on the grid. It says that $L^{-1}$ exists and that all its entries are positive.

By Perron's theorem (@exr:eei-perron) for $L^{-1}$ the matrix $L$ has an eigenvalue $\lambda_1 > 0$ with a positive eigenvector. The same theorem for the transposed matrix gives a vector $\ell$ with positive entries and $\ell^{\mathsf T} L^{-1} = \lambda_1^{-1} \, \ell^{\mathsf T}$. (The eigenvalue is the same: multiply by the positive eigenvector of $L$.) Let $v$ be any vector with positive entries, and $w = L^{-1} v$. Then
$$ \min_i \frac{v_i}{w_i} \le \lambda_1 \le \max_i \frac{v_i}{w_i} . $$ {#eq:eei-bounds}
For the proof let $q$ be the minimum. From $v \ge qw$ we get $\ell \cdot v \ge q \, \ell \cdot w = \frac{q}{\lambda_1} \, \ell \cdot v$, and $\ell \cdot v > 0$. The upper bound is proved in the same way.

Now take $w$ as the new $v$. The bounds cannot get worse: $v \ge qw$ gives $w = L^{-1} v \ge q L^{-1} w$, which says that the next minimum is at least $q$. The factors that divide $v$ by its largest entry change nothing.

::: algorithm alg:eei-principal (Inverse iteration with bounds)
Input: a matrix $L$ whose inverse has positive entries, and a tolerance. Output: numbers $q_- \le \lambda_1 \le q_+$ and a positive vector $v$. Start with $v = (1, \dots, 1)$. Repeat: solve $Lw = v$. Let $q_-$ and $q_+$ be the smallest and the largest of the quotients $v_i / w_i$. Replace $v$ by $w / \max_i w_i$. Stop when $q_+ - q_-$ is at most the tolerance, or after $1000$ steps.
:::

```go file=examples/N11/eigen/eigen.go region=principal
// Principal computes the principal eigenvalue of l by inverse iteration. The
// inverse of l must have positive entries. The eigenvalue lies between low and
// high in each step, and the loop ends when high - low <= tol, or after 1000
// steps.
func Principal(l Tridiagonal, tol float64) (low, high float64, v []float64, steps int) {
    v = make([]float64, len(l.Di))
    for i := range v {
        v[i] = 1
    }
    for {
        w := l.Solve(v)
        low, high = math.Inf(1), 0
        top := 0.0
        for i := range v {
            q := v[i] / w[i] // the quotient Lw / w at the point i
            low, high = math.Min(low, q), math.Max(high, q)
            top = math.Max(top, w[i])
        }
        for i := range v {
            v[i] = w[i] / top
        }
        steps++
        if high-low <= tol || steps == 1000 {
            return low, high, v, steps
        }
    }
}
```

The matrix has three diagonals, so each step costs a fixed multiple of $n$ operations. For $b = 4$ and $n = 800$ the program gives these bounds.

| Step | $q_-$ | $q_+$ | Step | $q_-$ | $q_+$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $9.5817$ | $3458.8$ | $6$ | $13.8403$ | $13.9011$ |
| $2$ | $12.3713$ | $23.9819$ | $8$ | $13.8665$ | $13.8727$ |
| $3$ | $13.2229$ | $15.3181$ | $10$ | $13.8693$ | $13.8699$ |
| $4$ | $13.6164$ | $14.2295$ | $12$ | $13.8695$ | $13.8696$ |

The exact value for the differential operator is $\pi^2 + 4 = 13.86960$. The distance $q_+ - q_-$ shrinks in the end by the factor $\lambda_1 / \lambda_2 = \frac{\pi^2 + 4}{4 \pi^2 + 4} = 0.319$ in each step. No symmetry is needed. For a symmetric matrix the Rayleigh quotient would give the upper bound, but here it means nothing.

::: pitfall pit:eei-grid-bounds (What the bounds enclose)
The bounds @eq:eei-bounds hold for the matrix. With $n = 800$ they close in on $13.86957$ and not on $13.86960$. The difference comes from the grid, and it falls like $h^2$. A smaller tolerance does not remove it. For bounds that hold for the differential operator use @cor:eei-min-max with a function, not with a vector.
:::

## Counting pieces

To count nodal domains we look at the signs on a grid. Two neighbors with the same sign belong to the same domain. We start with one domain for each point, and join domains one pair at a time. Each set of points is a tree, in which each point knows its parent, and the root stands for the set.

::: algorithm alg:eei-nodal (Number of nodal domains)
Input: the values of $u$ at the inner points of a grid, and a number $\varepsilon \ge 0$. Output: the number of nodal domains. Skip the points with $|u| \le \varepsilon$. Visit the other points row by row. Add $1$ to the count for each point, and make it the root of a new tree. Compare it with its neighbor above and its neighbor on the left. If the signs agree and the two roots differ, join the trees and subtract $1$.
:::

```go file=examples/N11/eigen/eigen.go region=nodal
// NodalDomains counts the nodal domains of a function on a grid. Two neighbors
// in a row or a column belong together if their values have the same sign.
// Values of size at most eps count as zero.
func NodalDomains(u [][]float64, eps float64) int {
    m := len(u[0])
    parent := make([]int, len(u)*m)
    var root func(i int) int
    root = func(i int) int {
        if parent[i] != i {
            parent[i] = root(parent[i])
        }
        return parent[i]
    }
    count := 0
    for i, row := range u {
        for j, v := range row {
            k := i*m + j
            parent[k] = k
            if math.Abs(v) <= eps {
                continue
            }
            count++ // a new domain, until it meets an old one
            if i > 0 && v*u[i-1][j] > 0 && math.Abs(u[i-1][j]) > eps {
                if a, b := root(k), root(k-m); a != b {
                    parent[a] = b
                    count--
                }
            }
            if j > 0 && v*row[j-1] > 0 && math.Abs(row[j-1]) > eps {
                if a, b := root(k), root(k-1); a != b {
                    parent[a] = b
                    count--
                }
            }
        }
    }
    return count
}
```

A grid sees only what is wider than its steps. Two domains of one sign that touch at a crossing stay apart, because diagonal neighbors do not count. But a channel that is narrower than $h$ is lost, and then the count is too large. So we change $n$ and see if the count stays.

With $n = 240$ the program finds the numbers below @fig:eei-nodal. They agree with the theory in @ex:eei-square-ten. For the rectangle with the sides $1$ and $\sqrt2$ the eigenfunction $\sin j \pi x \, \sin \frac{k \pi y}{\sqrt2}$ has $jk$ nodal domains and the eigenvalue $\frac{\pi^2}{2} (2 j^2 + k^2)$. The first places are

| Place | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $(j, k)$ | $(1, 1)$ | $(1, 2)$ | $(2, 1)$ | $(1, 3)$ | $(2, 2)$ | $(2, 3)$ | $(1, 4)$ | $(3, 1)$ | $(3, 2)$ | $(2, 4)$ |
| domains | $1$ | $2$ | $2$ | $3$ | $4$ | $6$ | $4$ | $3$ | $6$ | $8$ |

Courant's bound is attained in the places $1$, $2$ and $6$. @exr:eei-compute-nodal goes on to place $50$ and finds no other one. There is a reason, and it uses two theorems that we have only stated. Let $u$ be an eigenfunction for $\lambda_k$ in a plane domain $U$ with $m$ nodal domains $G$. Each has $\lambda_1(G) \le \lambda_k$, so $|G| \ge 18.168 / \lambda_k$ by @eq:eei-faber-krahn. The sum over all $G$ gives $m \le \lambda_k |U| / 18.168$. By Weyl's law $\lambda_k |U| \approx 4 \pi k$ for large $k$, and so
$$ \limsup_{k \to \infty} \frac{m}{k} \le \frac{4 \pi}{18.168} = \frac{4}{j_{0,1}^2} = 0.692 . $$ {#eq:eei-pleijel}
So Courant's bound is attained only a finite number of times. This is a theorem of Pleijel [@pleijel1956].

## Weyl's law with remainder {#sec:eei-n12-link link=N12}

This optional section links the chapter to N12 Spectral Theory. The rest of the book does not depend on it.

Two questions remain, and N12 takes them up.

*How exact is Weyl's law?* Let $N(\lambda)$ be the number of eigenvalues $\lambda_k \le \lambda$ of $-\Delta$ in a plane domain $U$. For the rectangle $(0, a) \times (0, b)$ it is the number of pairs $j, k \ge 1$ with $\frac{j^2}{a^2} + \frac{k^2}{b^2} \le \frac{\lambda}{\pi^2}$. These are the points with integer coordinates in a quarter of an ellipse. Its area is $\frac{ab}{4\pi} \lambda$. The points on the two axes are left out, and this costs half of the lengths $\frac{a \sqrt\lambda}{\pi}$ and $\frac{b \sqrt\lambda}{\pi}$. So one expects
$$ N(\lambda) \approx \frac{|U|}{4 \pi} \, \lambda - \frac{|\partial U|}{4 \pi} \, \sqrt\lambda , $$ {#eq:eei-weyl-two}
where $|\partial U|$ is the length of the boundary. For the unit square and $\lambda = 10000$ the first term is $795.8$, both terms give $763.9$, and the count is $764$. Weyl conjectured in 1913 that a second term is there in general [@weyl1913b]. Ivrii proved in 1980 that it is [@ivrii1980], for smooth domains in which the periodic paths of a billiard ball form a null set. The proof follows waves for a short time, and N12 shows how waves and eigenvalues are connected.

*What if the inverse is not compact?* In all of $\mathbb{R}^n$ the equation $-\Delta u = \lambda u$ has bounded solutions $e^{i \xi \cdot x}$ with $|\xi|^2 = \lambda$ for each $\lambda \ge 0$, and none of them is in $L^2$. The list of eigenvalues becomes a continuous spectrum. To speak about it one treats $-\Delta$ as an unbounded operator, which is defined only on a dense subspace of $L^2$. A potential can bring the list back: $-u'' + x^2 u$ on $\mathbb{R}$ has the eigenvalues $1, 3, 5, \dots$ and a compact inverse.

::: check chk:eei-computing
1. In @eq:eei-grid let $b = 4$ and $n = 2$. Compute the matrix and $\lambda_1$. Why does @eq:eei-bounds give the exact value in the first step?
2. Why can @alg:eei-principal not find $\lambda_2$?
3. @alg:eei-nodal uses the neighbors above and on the left, but not those below and on the right. Why are they not forgotten?
4. Let $b = 9$ and $n = 3$, so that $|b| < 2n$ fails. Compute the $2 \times 2$ matrix of @eq:eei-grid. Are its eigenvalues real?
:::
