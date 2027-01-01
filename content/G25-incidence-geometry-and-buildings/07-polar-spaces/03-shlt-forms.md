---
title: Forms give polar spaces
---

The grid of @sec:shlt-opening is the set of zeros of a quadratic form. In this section we show that the same holds for three large families of forms, and that each of them gives an axiomatic polar space. The proof of the one-or-all axiom is one line of linear algebra.

## Three kinds of forms

Let $V$ be a vector space of finite dimension $m$ over a field $F$. We use three kinds of forms.

- (a) A nondegenerate [[alternating-form|alternating form]] $B$ on $V$ (@def:form-alternating). Nondegenerate means that no $x \ne 0$ has $B(x, y) = 0$ for all $y \in V$.
- (b) A nondegenerate Hermitian form. Here $\sigma$ is an automorphism of the field $F$ with $\sigma \ne 1$ and $\sigma^2 = 1$. A Hermitian form for $\sigma$ is a map $B : V \times V \to F$ that is linear in the second variable and satisfies $B(y, x) = \sigma(B(x, y))$ for all $x, y$. Then $B(\alpha x, y) = \sigma(\alpha) B(x, y)$, so $B$ is additive in the first variable but not linear. Nondegenerate means the same as in (a).
- (c) A [[quadratic-form-field|quadratic form]] $Q$ on $V$ (@def:form-quadratic-field) with the bilinear form $B(x, y) = Q(x + y) - Q(x) - Q(y)$, such that no $x \ne 0$ has $Q(x) = 0$ and $B(x, y) = 0$ for all $y \in V$.

In characteristic $2$ the form $B$ of case (c) can be degenerate. Then the condition says that $Q$ has no zero other than $0$ on the set of the vectors $x$ with $B(x, V) = 0$. The Hermitian forms of A2 are those over $\mathbb{C}$ with complex conjugation as $\sigma$. Over $\mathbb{F}_{q}$ with $q = s^2$ the map $\sigma(\alpha) = \alpha^s$ is an automorphism of order $2$ (@thm:ffld-galois-cyclic), and $B(x, y) = \sum_i \sigma(x_i) y_i$ is a nondegenerate Hermitian form on $\mathbb{F}_q^m$.

In all three cases $B(x, y) = 0$ holds if and only if $B(y, x) = 0$. In case (a) this is because $B(y, x) = -B(x, y)$, and in case (c) the form $B$ is symmetric. For a subspace $U$ of $V$ we write $U^\perp$ for the set of the vectors $v$ with $B(u, v) = 0$ for all $u \in U$.

A vector $x$ is singular if $B(x, x) = 0$ in the cases (a) and (b), and if $Q(x) = 0$ in case (c). So in case (a) each vector is singular. A subspace $U$ is totally singular if $B(u, u') = 0$ for all $u, u' \in U$ in the cases (a) and (b), and if $Q(u) = 0$ for all $u \in U$ in case (c). In case (c) this implies $B(u, u') = 0$ for all $u, u' \in U$. Each vector of a totally singular subspace is singular. The points of a totally singular subspace are called singular points. Let $r$ be the largest dimension of a totally singular subspace. In this chapter we always assume $r \ge 2$.

For two singular vectors $x$ and $y$ we often use the following fact. The subspace spanned by $x$ and $y$ is totally singular if and only if $B(x, y) = 0$. In case (c) this is the formula
$$ Q(\alpha x + \beta y) = \alpha^2 Q(x) + \beta^2 Q(y) + \alpha \beta B(x, y) = \alpha \beta B(x, y), $$
and in the cases (a) and (b) it follows from $B(y, x) = 0 \iff B(x, y) = 0$. Also $B(x, x) = 0$ for each singular $x$, since in case (c) $B(x, x) = 2 Q(x)$.

::: theorem thm:shlt-forms (Forms give polar spaces) {lean="none: this library has not stated it yet"}
Let $V$, $F$ and the form be as in (a), (b) or (c), with $r \ge 2$. Take as points the totally singular subspaces of dimension $1$, and as lines the totally singular subspaces of dimension $2$, each as the set of its points. Then:

1. this is an axiomatic polar space;
2. two singular points $\langle x \rangle$ and $\langle y \rangle$ are collinear if and only if $B(x, y) = 0$;
3. its singular subspaces are the sets of the points of the totally singular subspaces of $V$, and its rank is $r$.
:::

::: proof
The sets of points of two different subspaces of dimension $2$ are different, and two different points lie in exactly one subspace of dimension $2$. So we have a partial linear space. There is a line, since $r \ge 2$. Each line has $|F| + 1 \ge 3$ points, and this is P1.

Part 2 is the fact above, together with $B(x, x) = 0$ for the case $\langle x \rangle = \langle y \rangle$.

For P2 let $p = \langle x \rangle$ be a point and let $L$ be the line of the totally singular subspace $U$, with $p \notin L$. The map $f : U \to F$ with $f(y) = B(x, y)$ is linear. Its kernel is $U$, or it has dimension $1$, since $\dim U = 2$. By part 2, in the first case $p$ is collinear with all points of $L$, and in the second case with exactly one.

For P3 let $p = \langle x \rangle$ be a point. Then $x \ne 0$ is singular, so there is a vector $w$ with $B(x, w) \ne 0$. In the cases (a) and (b) this is nondegeneracy, and in case (c) it is the condition on $Q$. We scale $w$ so that $B(x, w) = 1$. We look for $\alpha \in F$ such that $y = w + \alpha x$ is singular. Since $B(x, x) = 0$, each such $y$ has $B(x, y) = 1$, so $y \ne 0$, and the point $\langle y \rangle$ is not collinear with $p$.

- In case (a) take $\alpha = 0$.
- In case (c) we have $Q(w + \alpha x) = Q(w) + \alpha^2 Q(x) + \alpha B(w, x) = Q(w) + \alpha$. Take $\alpha = -Q(w)$.
- In case (b) we have $B(w, x) = \sigma(1) = 1$, so $B(y, y) = B(w, w) + \alpha + \sigma(\alpha)$. Let $F_0$ be the subfield of the elements $\beta$ with $\sigma(\beta) = \beta$. The value $B(w, w) = \sigma(B(w, w))$ lies in $F_0$. The trace $\operatorname{Tr}(\alpha) = \alpha + \sigma(\alpha)$ is an $F_0$-linear map from $F$ to $F_0$. It is not $0$: otherwise $\operatorname{Tr}(1) = 2 = 0$, so $F$ has characteristic $2$, and then $\sigma(\alpha) = -\alpha = \alpha$ for all $\alpha$, against $\sigma \ne 1$. A nonzero linear map to the space $F_0$ of dimension $1$ over $F_0$ is onto. So there is an $\alpha$ with $\operatorname{Tr}(\alpha) = -B(w, w)$.

For part 3 let $U$ be a totally singular subspace. The points of $U$ are singular, any two of them are collinear by part 2, and a line with two points in $U$ lies in $U$. So the set of the points of $U$ is a singular subspace. Conversely, let $S$ be a singular subspace, and let $U$ be the span of the vectors of its points. For vectors $x_1, \dots, x_k$ of points of $S$ we have $B(x_i, x_j) = 0$ by part 2. In the cases (a) and (b) this gives $B(U, U) = 0$. In case (c) it gives
$$ Q(x_1 + \dots + x_k) = \textstyle\sum_i Q(x_i) + \sum_{i < j} B(x_i, x_j) = 0, $$
and with the scalars in the $x_i$ this means $Q(U) = 0$. So $U$ is totally singular. We show by induction on $k$ that each point $\langle x_1 + \dots + x_k \rangle$ lies in $S$. Let $z = x_1 + \dots + x_{k - 1}$. If $z = 0$, or if $\langle z \rangle = \langle x_k \rangle$, there is nothing to show. Otherwise $\langle z \rangle$ and $\langle x_k \rangle$ are two different points of $S$, and $\langle z + x_k \rangle$ lies on the line through them. This line lies in $S$. So $S$ is the set of the points of $U$.

A totally singular subspace is spanned by its points, so the correspondence between singular subspaces and totally singular subspaces keeps inclusions in both directions. A chain of $n$ different nonempty singular subspaces gives totally singular subspaces of dimensions $1 \le d_1 < \dots < d_n \le r$, so $n \le r$. A totally singular subspace of dimension $r$ contains a chain of subspaces of the dimensions $1, 2, \dots, r$, and these are totally singular. So the rank is $r$.
:::

The proof of P2 is the fact that a linear form on a plane vanishes on one line of it or on all of it. An exercise asks you to prove this in Lean. The program checks the axioms with the function below. It makes all singular points and lines for each of the six families of @sec:shlt-counts with rank $2$ and $q \le 4$, and for the four families over $\mathbb{F}_2$ with rank $3$. It finds no fault.

```go file=examples/G25/polar/polar.go region=oneorall
// Axioms returns nil if g is a polar space in the sense of the chapter: each line has at least three points, two
// points lie on at most one line, a point p off a line L is collinear with one point or with all points of L, and
// no point is collinear with all points.
func Axioms(g Geometry) error {
    col := make([][]bool, g.Points)
    for p := range col {
        col[p] = make([]bool, g.Points)
        col[p][p] = true
    }
    for _, l := range g.Lines {
        if len(l) < 3 {
            return fmt.Errorf("a line with %d points", len(l))
        }
        for _, a := range l {
            for _, b := range l {
                if a != b && col[a][b] {
                    return fmt.Errorf("the points %d and %d lie on two lines", a, b)
                }
            }
        }
        for _, a := range l {
            for _, b := range l {
                col[a][b] = true
            }
        }
    }
    for i, l := range g.Lines {
        for p := range g.Points {
            if slices.Contains(l, p) {
                continue
            }
            k := 0
            for _, a := range l {
                if col[p][a] {
                    k++
                }
            }
            if k != 1 && k != len(l) {
                return fmt.Errorf("the point %d is collinear with %d points of line %d", p, k, i)
            }
        }
    }
    for p := range g.Points {
        if !slices.Contains(col[p], false) {
            return fmt.Errorf("the point %d is collinear with all points", p)
        }
    }
    return nil
}
```

## Examples

::: example ex:shlt-doily (Fifteen points on six letters)
The sets with an even number of elements of $\{1, 2, 3, 4, 5, 6\}$ form a vector space $E$ of dimension $5$ over $\mathbb{F}_2$, with the symmetric difference as the sum. Let $J = \{1, \dots, 6\}$, and let $V = E / \{\emptyset, J\}$, of dimension $4$. So each vector of $V$ other than $0$ is a pair of two elements $\{a, b\}$ and its complement, and we name it by the pair $ab$. There are $15$ pairs. Let $B(X, Y)$ be the number of elements of $X \cap Y$, modulo $2$. This is bilinear on $E$, and $B(X, J)$ is the number of elements of $X$, which is even. So $B$ is defined on $V$. It is alternating, since $B(X, X) = 0$. It is nondegenerate: if $B(X, Y) = 0$ for all pairs $Y$, then $X$ contains both or none of the elements of each pair, so $X = \emptyset$ or $X = J$.

So we are in case (a), and all $15$ points are singular. Two different pairs meet in one element or in none, so $ab$ and $cd$ are collinear if and only if they are disjoint. The third point of the line is $ab + cd$, which is the complement of $\{a, b, c, d\}$, the pair $ef$ of the two other elements. So the lines are the $15$ ways to split $\{1, \dots, 6\}$ into three pairs, such as $\{12, 34, 56\}$. Each line has three points, and each point is on three lines: $12$ is on the lines with $\{34, 56\}$, $\{35, 46\}$ and $\{36, 45\}$. So $s = t = 2$ in @ex:shlt-small, and there are $15$ points. @fig:shlt-doily shows this polar space. By @thm:form-symplectic-basis each nondegenerate alternating form on $\mathbb{F}_2^4$ has a basis with the same matrix, so this is the polar space of each of them.
:::

::: figure fig:shlt-doily {fig=g25-shlt-doily width=0.62}
The polar space of the alternating form on $\mathbb{F}_2^4$, with its $15$ points and $15$ lines. The point $ab$ is the pair $\{a, b\}$ of @ex:shlt-doily, and each line is drawn as a segment or an arc through its three points. Two points are collinear if and only if the pairs are disjoint.
:::

::: example ex:shlt-hermitian-surface (A Hermitian surface)
Let $q = 4$, so $s = 2$ and $\sigma(\alpha) = \alpha^2$ on $\mathbb{F}_4$. The form $B(x, y) = \sum_{i = 1}^{4} x_i^2 y_i$ on $\mathbb{F}_4^4$ is Hermitian, and $B(x, x) = \sum_i x_i^3$. Each $x_i^3$ is $0$ or $1$, so $x$ is singular if and only if the number of coordinates $x_i \ne 0$ is even. The program finds $45$ singular points and $27$ lines, with $5$ points on each line. So there are $27 \cdot 5 = 135$ pairs of a point and a line through it, and $135 / 45 = 3$ lines through a point on average. @sec:shlt-counts shows that the rank is $2$ and that these numbers follow from a formula.
:::

## What is not in the list

The list leaves out the symmetric bilinear forms in characteristic $2$. Take $B(x, y) = x_1 y_1 + x_2 y_2 + x_3 y_3 + x_4 y_4$ on $\mathbb{F}_2^4$. It is symmetric and nondegenerate. Since $x_i^2 = x_i$, the vector $x$ has $B(x, x) = 0$ if and only if it has an even number of entries $1$. There are $7$ such vectors other than $0$, and the subspace $\langle 1111, 1100 \rangle$ has $B = 0$ on it. But $B(1111, x) = 0$ for each $x$ with $B(x, x) = 0$. So if we take the points $\langle x \rangle$ with $B(x, x) = 0$ and the subspaces of dimension $2$ on which $B$ vanishes, then the point $\langle 1111 \rangle$ is collinear with all points, and P3 fails. In characteristic $2$ the map $x \mapsto B(x, x)$ is additive, so the vectors with $B(x, x) = 0$ always form a subspace, and on it $B$ is alternating. So these forms give nothing new.

The case (c) allows a degenerate $B$ in characteristic $2$. Let $Q(x) = x_0^2 + x_1 y_1 + x_2 y_2$ on $\mathbb{F}_2^5$, with the coordinates $x_0, x_1, y_1, x_2, y_2$. Then $B(x, x') = x_1 y_1' + x_1' y_1 + x_2 y_2' + x_2' y_2$, since $2 x_0 x_0' = 0$. The only vector $x \ne 0$ with $B(x, V) = 0$ is $e_0 = (1, 0, 0, 0, 0)$, and $Q(e_0) = 1$. So the condition of (c) holds. The program finds $15$ singular points and $15$ lines, the numbers of @ex:shlt-doily. An exercise shows that this is no accident.

## Two kinds of statements

From now on we have two kinds of objects. @sec:shlt-singular and @sec:shlt-maximal are about axiomatic polar spaces. Their proofs use only the axioms P1, P2 and P3, the finite rank and the results on synthetic projective spaces of Chapter 3. @sec:shlt-counts and @sec:shlt-klein are about the polar spaces of forms, and their proofs use linear algebra. By part 3 of @thm:shlt-forms the rank of the polar space of a form is $r$, the largest dimension of a totally singular subspace. Some books call $r$ the Witt index of the form.

::: check chk:shlt-forms
1. In case (c) with $Q(x) = x_1 y_1 + x_2 y_2$ on $F^4$, show that $\langle e_1, e_2 \rangle$ and $\langle e_1, f_2 \rangle$ are lines, where $e_i$ and $f_i$ are the unit vectors of $x_i$ and $y_i$. Which point do they share?
2. In @ex:shlt-doily, list the three points on the lines through $14$.
3. In the proof of P3 for $Q(x) = x_1 y_1 + x_2 y_2$, take $x = e_1$. Find a singular $y$ with $B(x, y) = 1$.
:::
