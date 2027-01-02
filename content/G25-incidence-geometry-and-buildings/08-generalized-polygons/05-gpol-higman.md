---
title: An inequality and an unusual family
---

The orders in @prop:gpol-classical have $t \le s^2$ and $s \le t^2$. In this section we prove that each finite generalized quadrangle satisfies these two inequalities. The proof counts points around two points that are not collinear, and then it uses a sum of squares. After that we build quadrangles of the order $(q - 1, q + 1)$ from the hyperovals of @sec:fnpl-ovals. For $q \ge 4$ the two numbers $s$ and $t$ are not powers of one prime, so these quadrangles are not classical.

## Notation for this section

Let $\mathcal{G}$ be a weak generalized quadrangle with a finite order $(s, t)$. We write $x \sim y$ if $x$ and $y$ are different collinear points. For two points $x \ne y$ that are not collinear, let $\{x, y\}^\perp$ be the set of the points $z$ with $z \sim x$ and $z \sim y$. We use three facts.

1. A point off a line is collinear with exactly one point of the line. This is the remark after @cor:gpol-rank-two, and its argument does not need three points on each line.
2. Three points that are collinear in pairs lie on one line, since there is no triangle.
3. If $x$ and $y$ are not collinear, then $|\{x, y\}^\perp| = t + 1$. Indeed each of the $t + 1$ lines through $x$ does not contain $y$, so it has exactly one point collinear with $y$, by fact 1. This point is not $x$. Two lines through $x$ meet only in $x$, so these $t + 1$ points are different. Each point of $\{x, y\}^\perp$ lies on a line through $x$, so there are no others.

Each point $x$ is collinear with $(t + 1) s$ other points, and it is not collinear with $s^2 t$ points. The second number is the size of the last layer $D_4$ in the proof of @prop:gpol-counts. @exr:gpol-far-points asks you to find it in a second way.

## Higman's inequality

The plan:

1. Fix two points $p_1$ and $p_2$ that are not collinear. Let $Z$ be the set of the points that are collinear with neither of them, and for $z \in Z$ let $n(z)$ be the number of the points collinear with $p_1$, $p_2$ and $z$.
2. Count the elements of $Z$.
3. Count the pairs $(z, u)$ and the triples $(z, u, u')$ with $z \in Z$ and $u, u'$ collinear with $p_1$, $p_2$ and $z$. This gives the sums of $n(z)$ and of $n(z)(n(z) - 1)$ over $Z$.
4. A sum of squares is not negative: $\big( \sum n(z) \big)^2 \le |Z| \sum n(z)^2$. Put in the three counts.

::: theorem thm:gpol-higman (Higman's inequality) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a weak generalized quadrangle with a finite order $(s, t)$.

1. If $s > 1$, then $t \le s^2$.
2. If $t > 1$, then $s \le t^2$.
:::

::: proof
1. If $t = 1$, then $t \le s^2$. So let $t \ge 2$. By @lem:gpol-far a point $p_1$ has an element at distance $4$, and this is a point $p_2$ that is not collinear with $p_1$. Let $T = \{p_1, p_2\}^\perp$, so $|T| = t + 1$ by fact 3. Two points of $T$ are not collinear. Indeed, if $u \sim u'$ in $T$, then $p_1$, $u$, $u'$ are collinear in pairs, so they lie on one line by fact 2. Then $p_2$ is off this line and collinear with two of its points, against fact 1. Let $Z$ and $n(z)$ be as in the plan. Let $N = |Z|$, $S_1 = \sum_{z \in Z} n(z)$ and $S_2 = \sum_{z \in Z} n(z)(n(z) - 1)$.

    The number $N$. There are $s^2 t$ points not collinear with $p_1$, and $p_2$ is one of them. The points collinear with $p_2$ are $(t + 1) s$, and $t + 1$ of them, the points of $T$, are collinear with $p_1$. So
    $$ N = s^2 t - 1 - \big( (t + 1) s - (t + 1) \big) = s^2 t - st - s + t. $$

    The sum $S_1$. It is the number of the pairs $(z, u)$ with $z \in Z$, $u \in T$ and $z \sim u$. Fix $u \in T$. The lines $u p_1$ and $u p_2$ are two of the $t + 1$ lines through $u$. They are different, since $p_1$ and $p_2$ are not collinear. The points of these two lines other than $u$ are collinear with $p_1$ or with $p_2$, or equal to them, so they are not in $Z$. Let $M$ be one of the other $t - 1$ lines through $u$, and let $w \ne u$ be a point of $M$. The point $p_1$ is not on $M$, since $M \ne u p_1$. By fact 1 the point $u$ is the only point of $M$ collinear with $p_1$, so $w$ is not collinear with $p_1$, and $w \ne p_1$. In the same way for $p_2$. So $w \in Z$. So $u$ is collinear with exactly $(t - 1) s$ points of $Z$, and
    $$ S_1 = (t + 1)(t - 1) s. $$

    The sum $S_2$. It is the number of the triples $(z, u, u')$ with $z \in Z$, with $u \ne u'$ in $T$, and with $z \sim u$ and $z \sim u'$. Fix $u \ne u'$ in $T$. They are not collinear, so $\{u, u'\}^\perp$ has $t + 1$ points by fact 3. Two of them are $p_1$ and $p_2$. Let $w$ be one of the other $t - 1$ points. If $w \sim p_1$, then $w$, $u$, $p_1$ are collinear in pairs, so $w$ lies on the line $u p_1$. In the same way $w$ lies on the line $u' p_1$. These two lines are different and meet only in $p_1$, so $w = p_1$. This is false. So $w$ is not collinear with $p_1$, and in the same way not with $p_2$, so $w \in Z$. Conversely, each $z \in Z$ with $z \sim u$ and $z \sim u'$ lies in $\{u, u'\}^\perp$ and is not $p_1$ or $p_2$. There are $(t + 1) t$ ordered pairs $(u, u')$, so
    $$ S_2 = (t + 1) t (t - 1). $$

    The inequality. For real numbers $a_1, \dots, a_N$ we have
    $$ N \sum_{i} a_i^2 - \Big( \sum_i a_i \Big)^2 = \sum_{i < j} (a_i - a_j)^2 \ge 0, $$ {#eq:gpol-squares}
    since each $a_i^2$ occurs $N - 1$ times on both sides, and each product $a_i a_j$ with $i < j$ occurs with the factor $-2$ on both sides. We use the numbers $n(z)$ for $z \in Z$. Then $\sum n(z)^2 = S_2 + S_1 = (t + 1)(t - 1)(t + s)$. So
    $$ s^2 (t + 1)^2 (t - 1)^2 = S_1^2 \le N (S_1 + S_2) = (s^2 t - st - s + t) (t + 1)(t - 1)(t + s). $$
    We divide by $(t + 1)(t - 1) > 0$ and multiply out:
    $$ s^2 t^2 - s^2 \le s^2 t^2 + s^3 t - s t^2 - s^2 t - s^2 + t^2. $$
    So $0 \le s^3 t - s t^2 - s^2 t + t^2 = t (s - 1)(s^2 - t)$. Since $t > 0$ and $s > 1$, we get $t \le s^2$.
2. The dual of $\mathcal{G}$ is a weak generalized quadrangle of order $(t, s)$, by @exr:gpol-dual. If $t > 1$, part 1 for the dual gives $s \le t^2$.
:::

The condition $s > 1$ is needed. The dual of the grid with $m$ rows and $m$ columns has the order $(1, m - 1)$, and $m - 1 > 1 = s^2$ for $m \ge 3$. Cameron states the theorem and gives this proof as an exercise [@cameronpps, Theorem 7.2 and §7.1, Exercise 3]. The pair of inequalities $t \le s^2$ and $s \le t^2$ is **Higman's inequality**. It carries the name of D. G. Higman, and the notes say more about its history.

The bound is sharp. The quadrangle $Q^{-}(5, q)$ has $t = q^2 = s^2$, and its dual $H(3, q^2)$ has $s = t^2$. In the case $t = s^2$ the proof has equality in @eq:gpol-squares, so all numbers $n(z)$ are equal. For $Q^{-}(5, 2)$ the program takes all sets of three points that are not collinear in pairs. It finds $720$ of them, and each has exactly $3$ common neighbours. @exr:gpol-triads asks you to explain the number $3$ and to prove a converse.

Higman's inequality has a companion. If a finite generalized quadrangle of order $(s, t)$ exists, then $s + t$ divides $st(s + 1)(t + 1)$ [@cameronpps, Theorem 7.2]. The proof uses the eigenvalues of a matrix, and we do not give it. For $s = 2$ Higman's inequality leaves $t \le 4$, and the divisibility excludes $t = 3$: $5$ does not divide $2 \cdot 3 \cdot 3 \cdot 4 = 72$. @exr:gpol-no-23 excludes $t = 3$ by a count instead.

## Quadrangles from a hyperoval

Let $q$ be even, and let $F = \mathbb{F}_q$. A hyperoval of $\mathbf{P}^2(F)$ (@def:fnpl-arc) is a set $\mathcal{O}$ of $q + 2$ points, no three on a line. By @prop:fnpl-arc-bound each line of $\mathbf{P}^2(F)$ meets $\mathcal{O}$ in $0$ or $2$ points. A hyperoval exists for each even $q$: by @prop:fnpl-conic-oval and @thm:fnpl-nucleus, the conic $C_0$ with its nucleus $[0 : 1 : 0]$ is one.

We view the points of $\mathbf{P}^2(F)$ as directions in the space $F^3$. A vector $d \ne 0$ has the direction $\langle d \rangle$. An affine line of $F^3$ is a set $a + F d = \{ a + \lambda d : \lambda \in F \}$ with $d \ne 0$. It has $q$ points, and its direction $\langle d \rangle$ is the set of the differences of its points, together with $0$. So the line determines its direction. Each point $b$ of the line gives the same set: $b + F d = a + F d$.

::: proposition prop:gpol-hyperoval (Quadrangles from a hyperoval) {lean="none: this library has not stated it yet"}
Let $q$ be even, and let $\mathcal{O}$ be a hyperoval of $\mathbf{P}^2(\mathbb{F}_q)$. Take as points the $q^3$ vectors of $\mathbb{F}_q^3$, and as lines the affine lines whose direction lies in $\mathcal{O}$. This is a weak generalized quadrangle of order $(q - 1, q + 1)$, with $q^3$ points and $q^2 (q + 2)$ lines. It is thick if and only if $q \ge 4$.
:::

::: proof
We check the three properties of @prop:gpol-four.

Property 1. Each line has $q \ge 2$ points. A point $a$ lies on the $q + 2$ lines $a + F d$ with $\langle d \rangle \in \mathcal{O}$. These lines are different, since their directions are different. Each line through $a$ has this form. So each point lies on $q + 2 \ge 2$ lines.

Property 2. Take $\langle d \rangle \in \mathcal{O}$ and a vector $a \notin \langle d \rangle$. Then $0$ is not on the line $a + F d$, since $0 = a + \lambda d$ gives $a = -\lambda d$.

Property 3. Let $p$ be a point and $L = a + F d$ a line with $p \notin L$. Then $p - a$ and $d$ are independent, since $p - a \in \langle d \rangle$ means $p \in L$. Let $\ell$ be the line of $\mathbf{P}^2(F)$ spanned by $\langle p - a \rangle$ and $\langle d \rangle$, that is, the set of the directions of the nonzero vectors in $U = \langle p - a, d \rangle$. It contains the point $\langle d \rangle$ of $\mathcal{O}$, so it meets $\mathcal{O}$ in exactly one more point $\langle d' \rangle$. Then $d, d'$ is a basis of $U$.

First we find a way. Let $M = p + F d'$. It is a line of the geometry through $p$. Since $p - a \in U$, there are unique $\mu, \lambda \in F$ with $p - a = \mu d - \lambda d'$. So $x = p + \lambda d' = a + \mu d$ lies on $M$ and on $L$, and $(x, M)$ is a way from $p$ to $L$.

Now let $(x', M')$ be any way from $p$ to $L$. Then $M' = p + F d''$ with $\langle d'' \rangle \in \mathcal{O}$, and $x' = a + \mu' d$ lies on $M'$. So $x' - p$ is a nonzero vector of $\langle d'' \rangle$. But $x' - p = \mu' d - (p - a)$ lies in $U$, so $\langle d'' \rangle \in \ell \cap \mathcal{O} = \{ \langle d \rangle, \langle d' \rangle \}$. If $\langle d'' \rangle = \langle d \rangle$, then $p \in x' + F d = L$, which is false. So $\langle d'' \rangle = \langle d' \rangle$ and $M' = M$. The lines $M$ and $L$ have different directions, so they have at most one common point, since two common points would give the same direction. So $x' = x$.

By @prop:gpol-four the geometry is a weak generalized quadrangle. Each line has $q = s + 1$ points, and each point lies on $q + 2 = t + 1$ lines. So the order is $(q - 1, q + 1)$. Each direction gives $q^3 / q = q^2$ parallel lines, so there are $q^2 (q + 2)$ lines. The number $t = q + 1$ is at least $3$, and $s = q - 1$ is at least $2$ if and only if $q \ge 3$, that is, $q \ge 4$ for even $q$.
:::

The counts agree with @prop:gpol-counts: $(1 + s)(1 + st) = q \cdot q^2$ and $(1 + t)(1 + st) = (q + 2) q^2$. For $q = 2$ the hyperoval is a set of four points of the Fano plane, no three on a line, and we get $8$ points and $16$ lines of two points each. This is the order $(1, 3)$. By @exr:gpol-thin it is the dual of the grid with $4$ rows and $4$ columns.

For $q \ge 4$ the numbers $q - 1$ and $q + 1$ are odd, and a common divisor of them divides their difference $2$. So they have no common prime factor, and both are greater than $1$. Each classical quadrangle of @prop:gpol-classical has $t = 1$, or $s$ and $t$ powers of the same prime. So for $q \ge 4$ the quadrangle of @prop:gpol-hyperoval is not isomorphic to a classical quadrangle or to a dual of one. Cameron gives this construction as an exercise [@cameronpps, §7.1, Exercise 5]. Moorhouse calls it a quadrangle of Ahrens and Szekeres, and he states that for $q = 4$ it is the only generalized quadrangle of order $(3, 5)$ [@moorhouse2007, §28.7].

@fig:gpol-hyperoval shows the six lines through one point for $q = 4$.

::: figure fig:gpol-hyperoval {fig=g25-gpol-hyperoval width=0.8}
The six lines through the point $0$ of the quadrangle of order $(3, 5)$ over $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$. Each line $\mathbb{F}_4 d$ has four points, and its direction $\langle d \rangle$ is one of the six points of the hyperoval $C_0 \cup \{[0 : 1 : 0]\}$ of $\mathbf{P}^2(\mathbb{F}_4)$, drawn on the right.
:::

::: example ex:gpol-three-five (The quadrangle of order three and five)
Let $q = 4$ and $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ with $\alpha^2 = \alpha + 1$, as in @ex:fnpl-conic-four. The hyperoval $C_0 \cup \{[0 : 1 : 0]\}$ has the six points
$$ [0 : 0 : 1], \ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : \alpha : \alpha + 1], \ [1 : \alpha + 1 : \alpha], \ [0 : 1 : 0]. $$
So the quadrangle has $64$ points, and $16$ lines in each of the six directions, $96$ lines in all. Its order is $(3, 5)$. By @eq:gpol-layers the layers from a point are
$$ 1, \quad t + 1 = 6, \quad (t + 1) s = 18, \quad (t + 1) st = 90, \quad s^2 t = 45, $$
and $1 + 18 + 45 = 64$ and $6 + 90 = 96$. We check the first layers from the point $0$. The six lines through $0$ are the sets $\mathbb{F}_4 d$ for the six directions, and each has three points other than $0$. Two of these lines meet only in $0$, so $0$ is collinear with $6 \cdot 3 = 18$ points.

From a line the layers are those of the dual order $(5, 3)$:
$$ 1, \quad 4, \quad 4 \cdot 5 = 20, \quad 4 \cdot 15 = 60, \quad 5^2 \cdot 3 = 75, $$
and $4 + 60 = 64$ and $1 + 20 + 75 = 96$. The program builds the quadrangle with the functions below, and it finds these layers. @exr:gpol-compute-35 asks you to study it with a program of your own.
:::

```go file=examples/G25/polygon/polygon.go region=hyperoval
```

::: check chk:gpol-higman
1. Which of the orders $(2, 5)$, $(3, 9)$, $(4, 16)$ and $(4, 17)$ are excluded by @thm:gpol-higman?
2. In the proof of @thm:gpol-higman, compute $N$, $S_1$ and $S_2$ for the quadrangle of @sec:gpol-opening.
3. For which even $q$ is the quadrangle of @prop:gpol-hyperoval thick, and what are $s$ and $t$ for $q = 8$?
:::
