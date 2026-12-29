---
title: Low ranks and high ranks
---

In each lattice of this chapter the high ranks have at least as many elements as the low ranks. $M(K_4)$ has 6 points and 7 lines, and $F_7$ has 7 of each. This section proves an inequality of this kind for every geometric lattice. The tool is a permutation that sends each element to a partner high enough to reach $\hat{1}$.

## A permutation

::: lemma lem:glt-permutation (Partners) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice. Then there is a permutation $\tau$ of $L$ with $x \vee \tau(x) = \hat{1}$ for each $x \in L$.
:::

::: proof
Plan: a matrix of zeros and ones records which pairs have the join $\hat{1}$. Its determinant is not zero, and so one term of the determinant gives $\tau$.

Let $Z$ be the matrix with the rows and columns indexed by $L$, with $Z_{xy} = 1$ if $x \vee y = \hat{1}$ and $Z_{xy} = 0$ otherwise. Let $\zeta$ be the matrix with $\zeta_{xz} = 1$ if $x \le z$ and $0$ otherwise, and let $D$ be the diagonal matrix with $D_{zz} = \mu(z, \hat{1})$. Then
$$ (\zeta D \zeta^{T})_{xy} = \sum_{z \ge x, \ z \ge y} \mu(z, \hat{1}) = \sum_{x \vee y \le z \le \hat{1}} \mu(z, \hat{1}) . $$
By the second form of @eq:mob-recursion, this sum is $1$ if $x \vee y = \hat{1}$ and $0$ otherwise. So $Z = \zeta D \zeta^{T}$.

List $L$ in an order in which $x$ comes before $z$ whenever $x < z$. Then $\zeta$ is triangular with ones on the diagonal, and $\det \zeta = 1$. Each interval $[z, \hat{1}]$ is geometric by @prop:glt-intervals, so $\mu(z, \hat{1}) \neq 0$ by @thm:mfl-sign, part 3. Hence
$$ \det Z = \prod_{z \in L} \mu(z, \hat{1}) \neq 0 . $$
The determinant is the sum of $\operatorname{sgn}(\tau) \prod_{x} Z_{x \tau(x)}$ over all permutations $\tau$ of $L$. Some term is not zero. For its permutation $\tau$, each factor $Z_{x \tau(x)}$ is $1$, that is, $x \vee \tau(x) = \hat{1}$.
:::

The proof follows the solution of Exercise 3.96 of [@stanley2012]. It shows that $\tau$ exists, but it does not construct one. To find one, the function `Permutation` of `examples/D13/flats` searches for a perfect matching in the bipartite graph of the pairs $(x, y)$ with $x \vee y = \hat{1}$. @fig:glt-permutation shows one result. The lemma says that the search always succeeds, and the tests confirm this for every matroid on at most six elements.

::: figure fig:glt-permutation {fig=d13-glt-permutation width=0.9}
A permutation $\tau$ of the lattice of flats of $U_{3,4}$ on $\{1, 2, 3, 4\}$, which is isomorphic to the bond lattice of @fig:glt-bond. Both rows list the flats by rank: $\emptyset$, the four points, the six pairs, and $E$. Each flat $x$ of the top row is joined to $\tau(x)$ in the bottom row, and $x \cup \tau(x)$ always spans $E$. The thick segments start at the flats of rank at most 1.
:::

## The inequality

::: theorem thm:glt-levels (Low ranks and high ranks) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice of rank $r$ with the Whitney numbers $W_k$. Then for $1 \le k \le r - 1$,
$$ W_1 + W_2 + \dots + W_k \le W_{r-k} + \dots + W_{r-1} . $$ {#eq:glt-levels}
:::

For $k \le r/2$ the two sides count different ranks, except that both count the rank $r/2$ when $k = r/2$. This is the interesting case. Since $W_0 = W_r = 1$, the theorem is the same as $W_0 + \dots + W_k \le W_{r-k} + \dots + W_r$. Stanley states the theorem for these $k$ and credits it to T. A. Dowling and R. M. Wilson, 1975, and the case $k = 1$ to C. Greene, 1970 [@stanley2012, Exercise 3.96(d) and its solution].

::: proof
Let $\tau$ be a permutation from @lem:glt-permutation. Then $\tau(\hat{0}) = \hat{0} \vee \tau(\hat{0}) = \hat{1}$. Since $\tau$ is a bijection, $\tau(x) \neq \hat{1}$ for $x \neq \hat{0}$. For each $x$, @eq:dml-rank-inequality gives
$$ \rho(x) + \rho(\tau(x)) \ge \rho(x \vee \tau(x)) + \rho(x \wedge \tau(x)) \ge \rho(\hat{1}) = r . $$
So $\tau$ maps the elements of rank $1, \dots, k$ to elements of rank at least $r - k$ and at most $r - 1$. Since $\tau$ is injective, @eq:glt-levels follows.
:::

For $k = 1$ the theorem says $W_1 \le W_{r-1}$: a geometric lattice has at least as many coatoms as atoms. In $L(M(K_6)) \cong \Pi_6$ of @fig:glt-levels, $W_1 = 15$ and $W_4 = 31$, and $W_1 + W_2 = 80 \le 121 = W_3 + W_4$.

::: figure fig:glt-levels {fig=d13-glt-levels width=0.9}
The Whitney numbers of $L(M(K_6)) \cong \Pi_6$. Left: the numbers $W_k$ of elements of rank $k$. Right: the sizes $\lvert w_k \rvert$ of the coefficients of $\chi(\Pi_6, t) = (t - 1)(t - 2)(t - 3)(t - 4)(t - 5)$.
:::

The search for $\tau$ in `Permutation` tries to give each $x$ a partner $y$ with $x \vee y = \hat{1}$. If all such $y$ are taken, it moves their owners along an augmenting path.

```go file=examples/D13/flats/flats.go region=matching
    partner := make([]int, L.N) // partner[y] is the x matched to y, or -1
    for y := range partner {
        partner[y] = -1
    }
    var try func(x int, seen []bool) bool
    try = func(x int, seen []bool) bool { // an augmenting path from x
        for y := range L.N {
            if L.Join[x][y] == L.Top() && !seen[y] {
                seen[y] = true
                if partner[y] < 0 || try(partner[y], seen) {
                    partner[y] = x
                    return true
                }
            }
        }
        return false
    }
    for x := range L.N {
        if !try(x, make([]bool, L.N)) {
            return nil
        }
    }
    p := make([]int, L.N)
    for y, x := range partner {
        p[x] = y
    }
    return p
```

The test `TestLevels` checks $Z = \zeta D \zeta^{T}$, the permutation and @eq:glt-levels for each matroid of the tests.

## Points and lines

A matroid of rank 3 is a plane: its flats of rank 1 are the points and its flats of rank 2 are the lines.

::: corollary cor:glt-lines (Points and lines) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $M$ be a simple matroid of rank 3 with $v$ elements. Then $M$ has at least $v$ lines. In particular, let $v$ points of a projective plane over a field not lie on one line. Then at least $v$ lines contain two or more of the points.
:::

::: proof
Since $M$ is simple, its points are the sets $\{e\}$, so $W_1 = v$. The case $r = 3$, $k = 1$ of @thm:glt-levels gives $W_1 \le W_2$. For the second statement, choose a vector for each point. These vectors give a simple matroid of rank 3, since the points do not lie on one line. Its lines are the sets of the points on a line of the plane that contains two or more of them.
:::

For $M(K_4)$ the program finds $W_1 = 6$ and $W_2 = 7$: the four lines of three points of @fig:glt-modular and three lines of two points. For points of the real plane, the second statement is a theorem of N. G. de Bruijn and P. Erdős from 1948, with a proof by counting [@bradenmatherneproudfoot2024].

::: check chk:glt-levels

1. In @lem:glt-permutation, why does $\tau$ map each point of $L(U_{3,4})$ to a flat of rank 2?
2. Give a permutation $\tau$ as in @lem:glt-permutation for the Boolean lattice $B_n$.
3. Let $L$ be the chain $\hat{0} < a < \hat{1}$. Is there a permutation $\tau$ of $L$ with $x \vee \tau(x) = \hat{1}$ for each $x$?
:::
