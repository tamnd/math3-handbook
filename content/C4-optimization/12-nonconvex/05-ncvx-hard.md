---
title: Hardness and global methods
---

The guarantees so far are local. This section shows why nothing stronger comes cheaply, and then gives two methods that do find global minima, at a price.

## Local minimality is hard to decide

A symmetric matrix $D$ is copositive if $x^{\mathsf T} D x \ge 0$ for every $x \ge 0$. Every positive semidefinite matrix is copositive, and so is every matrix with nonnegative entries.

::: theorem thm:ncvx-local-min-hard (Murty and Kabadi) {lean="none: Mathlib has no theory of NP hardness"}
Let $D$ be a symmetric $n \times n$ matrix with integer entries. The following problems are NP-hard:

1. decide whether $0$ is a local minimizer of $x^{\mathsf T} D x$ subject to $x \ge 0$;
2. decide whether $0$ is a local minimizer of the polynomial $p(y) = \sum_{i, j} d_{ij} y_i^2 y_j^2$ of degree four on $\mathbb{R}^n$.
:::

K. G. Murty and S. N. Kabadi proved this in 1987 [@murty1987]. Both questions ask whether $D$ is copositive. The function $q(x) = x^{\mathsf T} D x$ has $q(sx) = s^2 q(x)$ for $s > 0$. So $q \ge 0$ near $0$ on the set $x \ge 0$ exactly when $q \ge 0$ on the whole set, and $0$ is a local minimizer exactly when $D$ is copositive. For the second question put $x_i = y_i^2$: every $x \ge 0$ arises this way, $p(y) = q(x)$, and $p$ is homogeneous of degree four. The hard part is the reduction. From an instance of the subset sum problem, Murty and Kabadi build a matrix $D$ of polynomial size such that $D$ fails to be copositive exactly when the instance has a solution.

Copositivity is not an eigenvalue test. The matrix with the rows $(0, 1)$ and $(1, 0)$ is copositive, since $x^{\mathsf T} D x = 2 x_1 x_2 \ge 0$ for $x \ge 0$, but its eigenvalues are $\pm 1$.

At $y = 0$ the polynomial $p$ has a zero gradient and a zero Hessian, so $0$ is a second-order stationary point. So unless P = NP, no method that runs in a time polynomial in the size of the data can tell which second-order stationary points of a polynomial are local minimizers.

## A global method in one variable

To certify a global minimum, a method needs a bound on how fast $f$ can change. Let $f \colon [a, b] \to \mathbb{R}$ satisfy the [[lipschitz-condition|Lipschitz condition]] $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert$. Each value $f(x_i)$ then gives the lower bound $f(x) \ge f(x_i) - L \lvert x - x_i \rvert$, a cone with the apex at $(x_i, f(x_i))$.

::: definition def:ncvx-piyavskii (Piyavskii's algorithm)
Let $f$ be L-Lipschitz on $[a, b]$, and let $x_1, \dots, x_k$ be points of $[a, b]$. The sawtooth of these points is
$$ \ell_k(x) = \max_{1 \le i \le k} \big( f(x_i) - L \lvert x - x_i \rvert \big) \le f(x) . $$ {#eq:ncvx-sawtooth}
**Piyavskii's algorithm** evaluates $f$ at $a$ and $b$, and then at a least point of the current sawtooth. It stops when the best value found is within $\varepsilon$ of the least value of the sawtooth.
:::

::: lean def:ncvx-piyavskii
:::

The least value of $\ell_k$ is a lower bound of $\min f$, so at the stop the best value is within $\varepsilon$ of $\min f$, a certificate that no local method can give.

The least point is easy to find. Sort the points, and let $x_i < x_{i+1}$ be neighbours with the values $f_i$ and $f_{i+1}$. On $[x_i, x_{i+1}]$ the cones of the two neighbours dominate the others. For $j < i$, the Lipschitz condition gives $f_j - L(x - x_j) = f_j - L(x_i - x_j) - L(x - x_i) \le f_i - L(x - x_i)$, and points to the right are alike. The two cones cross at the least point of the gap:
$$ x = \frac{x_i + x_{i+1}}{2} + \frac{f_i - f_{i+1}}{2L} , \qquad \ell_k(x) = \frac{f_i + f_{i+1}}{2} - \frac{L (x_{i+1} - x_i)}{2} . $$ {#eq:ncvx-sawtooth-min}
The method compares the gaps by the second formula and splits the gap with the least value.

::: algorithm alg:ncvx-piyavskii (Piyavskii's algorithm) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: $f$ on $[a, b]$, a Lipschitz constant $L$ and a tolerance $\varepsilon > 0$.
1. evaluate $f$ at $a$ and $b$
2. repeat:
3. | let $f_{\mathrm{best}}$ be the least value found, at the point $x_{\mathrm{best}}$
4. | find the gap $[x_i, x_{i+1}]$ of the sorted points with the least value $\ell$ of @eq:ncvx-sawtooth-min
5. | if $f_{\mathrm{best}} - \ell \le \varepsilon$, return $x_{\mathrm{best}}$ and $f_{\mathrm{best}}$
6. | evaluate $f$ at the least point $x$ of that gap, from @eq:ncvx-sawtooth-min
:::

The function `Piyavskii` keeps the points sorted with their values:

```go file=examples/C4/nonconvex/nonconvex.go region=piyavskii
xbest, fbest = nodes[0].x, nodes[0].y
for _, q := range nodes {
    if q.y < fbest {
        xbest, fbest = q.x, q.y
    }
}
lower, s := math.Inf(1), 0
for i := 0; i+1 < len(nodes); i++ {
    l := (nodes[i].y+nodes[i+1].y)/2 - L*(nodes[i+1].x-nodes[i].x)/2
    if l < lower {
        lower, s = l, i
    }
}
if fbest-lower <= eps {
    return xbest, fbest, lower, pts
}
x := (nodes[s].x+nodes[s+1].x)/2 + (nodes[s].y-nodes[s+1].y)/(2*L)
nodes = append(nodes, node{x, f(x)})
sort.Slice(nodes, func(i, j int) bool { return nodes[i].x < nodes[j].x })
pts = append(pts, x)
```

@fig:ncvx-piyavskii shows the sawtooth on a function with three local minima.

::: figure fig:ncvx-piyavskii {fig=c4-ncvx-piyavskii width=1}
Piyavskii's algorithm on $f(x) = \sin x + \sin(10x/3)$ over $[2.7, 7.5]$, with $L = \frac{13}{3}$, after $3$, $6$ and $12$ evaluations. The function has three local minima and the global minimum $-1.8996$ at $x = 5.1457$. Each panel shows $f$, the sawtooth $\ell_k$ below it, and the evaluated points. The new point is always at the lowest tooth. After $12$ evaluations a point lies within $0.03$ of the minimizer.
:::

::: proposition prop:ncvx-piyavskii-count (Evaluations of Piyavskii's algorithm) {lean="none: the count of evaluations and the matching lower bound need a long argument on the runs of the method"}
Let $f$ be L-Lipschitz on $[a, b]$ and let $0 < \varepsilon < L(b - a)$.

1. Piyavskii's algorithm stops after fewer than $L(b - a)/\varepsilon + 1$ evaluations, with a value within $\varepsilon$ of $\min f$.
2. Let a method choose each point of evaluation from the values seen before and return the least value found. If it returns a value within $\varepsilon$ of $\min f$ for every L-Lipschitz $f$, then it needs at least $L(b - a)/(2\varepsilon)$ evaluations on $f = 0$.
:::

The plan of the proof follows, and @exr:ncvx-piyavskii-count-proof asks for the details.

1. Let a new point $x$ split the gap $[x_i, x_{i+1}]$ at the level $\ell$. The method did not stop, so $\ell < f_{\mathrm{best}} - \varepsilon \le f_i - \varepsilon$. By @eq:ncvx-sawtooth-min, $L(x - x_i) = f_i - \ell > \varepsilon$, and in the same way $L(x_{i+1} - x) > \varepsilon$. So neighbours lie more than $\varepsilon/L$ apart once a third point is added, and there are fewer than $L(b - a)/\varepsilon + 1$ points. With two points the bound holds since $\varepsilon < L(b - a)$.
2. On $f = 0$, let the method evaluate at $m$ points. If two neighbours are more than $2\varepsilon/L$ apart, put a cone of depth more than $\varepsilon$ between them, and zero elsewhere. This function is L-Lipschitz and vanishes at every point the method used. So the method uses the same points on it and returns $0$, more than $\varepsilon$ above its minimum. The same holds for an end gap longer than $\varepsilon/L$. So $b - a \le 2m \varepsilon/L$.

So Piyavskii's algorithm is optimal up to the factor $2$ in the worst case. On $f = 0$ with $L = 1$ and $\varepsilon = 10^{-3}$ it bisects every gap and stops after $513$ evaluations, between the bounds $500$ and $1001$ (`TestPiyavskiiConstant`). Most functions are easier. On $f(x) = \cos(20\pi x) + (x - 0.62)^2$ over $[0, 1]$, with ten local minima and $L = 65$, it needs $139$, $251$ and $483$ evaluations for $\varepsilon = 10^{-2}$, $10^{-3}$ and $10^{-4}$ (`TestPiyavskiiTen`). The worst-case bounds $L/(2\varepsilon)$ are $3250$, $32500$ and $325000$, since the method refines only near the low minima.

## The curse of dimension

In $n$ variables the same argument costs a power $n$.

::: proposition prop:ncvx-lower-bound-dimension (Global minimization needs exponentially many evaluations) {lean="none: the adversary argument over all methods needs a long construction that Mathlib does not have"}
Let $L > 0$ and $\varepsilon > 0$, and let $M$ be a positive integer with $M < L/(2\varepsilon)$. Let a method evaluate $f$ at fewer than $M^n$ points of the cube $[0, 1]^n$ and return the best value found. Then there is an L-Lipschitz function $f$ on the cube for which the returned value exceeds $\min f$ by more than $\varepsilon$.
:::

::: proof
Run the method on $f = 0$. Cut the cube into $M^n$ subcubes of side $1/M$. Fewer than $M^n$ points were used, so some subcube contains none of them in its interior. Let $c$ be its center, and put $f(x) = \min \big( 0, L \lVert x - c \rVert - L/(2M) \big)$. This function is L-Lipschitz and vanishes outside the open ball of radius $1/(2M)$ about $c$, which lies in the interior of the subcube. So $f$ vanishes at every point used on $f = 0$. A method that chooses each point from the values seen so far uses the same points on $f$, and returns the value $0$. But $\min f = -L/(2M) < -\varepsilon$.
:::

For $L = 1$, $\varepsilon = 10^{-2}$ and $n = 10$, take $M = 49$: no such method can promise the minimum to within $10^{-2}$ with fewer than $49^{10} \approx 8.0 \times 10^{16}$ evaluations. The same bump defeats multistart, which runs a local method from many random starts: a start lands in a given subcube with probability $M^{-n}$.

## Branch and bound

Some problems have structure that a global method can use: a cheap lower bound on each part of the domain. The method of **branch and bound** splits the domain into parts, branches, and discards each part whose lower bound is not better than the best point found so far. Piyavskii's sawtooth is one such bound, and a convex relaxation is the common bound in many variables. A. H. Land and A. G. Doig proposed the method in 1960 for integer programs, with linear programs as the relaxations [@land1960].

Take the integer program
$$ \text{maximize} \quad 5x_1 + 4x_2 \quad \text{subject to} \quad x_1 + x_2 \le 5 , \quad 10x_1 + 6x_2 \le 45 , \quad x_1, x_2 \ge 0 \text{ integers} . $$ {#eq:ncvx-integer-program}
Its feasible set is a finite set of points, which is not convex. Drop the condition that $x$ be integer, and the result is a [[linear-program|linear program]] (@def:lpsx-linear-program), the relaxation. Its feasible set contains the integer points, so for a maximization its optimal value is an upper bound.

::: algorithm alg:ncvx-branch-bound (Branch and bound for an integer program) {lean="none: the routine solves relaxations in floating point, and Mathlib has no specification for its output"}
Input: an integer program to maximize, with the bounds $\mathrm{lo} \le x \le \mathrm{hi}$ on its variables.
1. set the best value $v^* = -\infty$ and put the root, with no extra bounds, on a stack
2. while the stack is not empty:
3. | take a node from the stack and solve its relaxation, with the value $v$ and the solution $x$
4. | if the relaxation is infeasible, or $v \le v^*$, discard the node
5. | otherwise, if $x$ is integer, set $v^* = v$ and keep $x$
6. | otherwise pick $j$ with $x_j$ not integer, and push the two children $x_j \ge \lceil x_j \rceil$ and $x_j \le \lfloor x_j \rfloor$
7. return the kept $x$ and $v^*$
:::

The function `BranchBound` solves each relaxation exactly in rational numbers, by the two-phase simplex method of Chapter 5 (@alg:lpsx-two-phase):

```go file=examples/C4/nonconvex/nonconvex.go region=branch-bound
it := stack[len(stack)-1]
stack = stack[:len(stack)-1]
x, v, ok := relax(A, b, c, it.lo, it.hi)
nd := Node{Parent: it.parent, Lo: it.lo, Hi: it.hi, Feas: ok, X: x, Value: v}
id := len(tree)
j := -1
switch {
case !ok:
    nd.Fate = "infeasible"
case value != nil && v.Cmp(value) <= 0:
    nd.Fate = "bound"
default:
    for k := 0; k < n && j < 0; k++ {
        if !x[k].IsInt() {
            j = k
        }
    }
    if j < 0 {
        nd.Fate = "integer"
        best, value = x, v
    } else {
        nd.Fate = "branch"
    }
}
tree = append(tree, nd)
if j >= 0 {
    fl := new(big.Int).Quo(x[j].Num(), x[j].Denom()).Int64() // ⌊x_j⌋, as x_j > 0
    down, up := append([]int64(nil), it.hi...), append([]int64(nil), it.lo...)
    down[j], up[j] = fl, fl+1
    stack = append(stack, item{id, up, it.hi}, item{id, it.lo, down}) // x_j ≤ ⌊v⌋ is popped first
}
```

On @eq:ncvx-integer-program the tree has five nodes, which @fig:ncvx-branch-bound draws (`TestBranchBound`). The root relaxation has the solution $(\frac{15}{4}, \frac54)$ with the value $\frac{95}{4}$, so it branches on $x_1$. The child $x_1 \le 3$ gives the integer point $(3, 2)$ with the value $23$. The child $x_1 \ge 4$ gives $(4, \frac56)$ with the value $\frac{70}{3} > 23$, so it branches on $x_2$. Its child $x_2 \le 0$ gives $(\frac92, 0)$ with $\frac{45}{2} \le 23$ and is discarded by the bound, and its child $x_2 \ge 1$ is infeasible. The optimum is $(3, 2)$ with the value $23$. Rounding the root's solution gives $(4, 1)$, which is infeasible, and the nearest feasible integer point below it, $(3, 1)$, has the value $19$.

::: figure fig:ncvx-branch-bound {fig=c4-ncvx-branch-bound width=1}
Branch and bound on @eq:ncvx-integer-program. (a) The polygon of the relaxation, its integer points, the optimum $(\frac{15}{4}, \frac54)$ of the relaxation, and the two parts $x_1 \le 3$ and $x_1 \ge 4$ of the first branching. (b) The tree, explored depth first with the child $x_j \le \lfloor x_j \rfloor$ first. Each node shows the value of its relaxation and its fate: branch, integer, discarded by the bound $23$, or infeasible.
:::

Good bounds and a good order of the nodes decide the size of the tree. In the worst case the tree is exponential.

::: check chk:ncvx-hard
Is the matrix with the rows $(1, -1)$ and $(-1, 1)$ copositive? And the matrix with the rows $(1, -3)$ and $(-3, 1)$? Run Piyavskii's algorithm with $L = 2$ on $f(x) = \lvert x - 0.5 \rvert$ over $[0, 1]$: find the sawtooth after the first two evaluations and the third point.
:::
