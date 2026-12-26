---
title: Best approximations
---

How well can fractions with small denominators approximate an irrational number $x$? Each $x$ lies within $1/(2q)$ of some fraction $p/q$, for each $q$. The convergents do far better, since $|x - p_n/q_n| < 1/q_n^2$. This section shows that they are the best fractions of all.

## Convergents are best

The measure of quality is $|qx - p|$, the error times the denominator.

::: definition def:cfr-best-approximation (Best approximation)
Let $x$ be real. A fraction $p/q$ with $q \geq 1$ is a **best approximation** of $x$ if $|q' x - p'| > |qx - p|$ for every fraction $p'/q' \neq p/q$ with $1 \leq q' \leq q$.
:::

::: lean def:cfr-best-approximation
:::

::: theorem thm:cfr-best-approximation (Convergents are best approximations)
Let $x$ be irrational with convergents $p_n/q_n$, and let $n \geq 0$. If $1 \leq q < q_{n+1}$ and $p/q \neq p_n/q_n$, then $|qx - p| > |q_n x - p_n|$. So each convergent $p_n/q_n$ with $n \geq 1$ is a best approximation of $x$, and also $|x - p/q| > |x - p_n/q_n|$ for each other fraction with $q \leq q_n$.
:::

::: proof
The matrix with columns $(p_n, q_n)$ and $(p_{n+1}, q_{n+1})$ has determinant $\pm 1$, so there are integers $u$ and $v$ with $p = u p_n + v p_{n+1}$ and $q = u q_n + v q_{n+1}$. If $v = 0$, then $p/q = p_n/q_n$, which is excluded. If $u = 0$, then $q = v q_{n+1} \geq q_{n+1}$, which is excluded. Otherwise $u$ and $v$ have opposite signs, since $0 < q < q_{n+1}$. By @thm:cfr-error, $q_n x - p_n$ and $q_{n+1} x - p_{n+1}$ also have opposite signs. So the two terms of
$$
qx - p = u (q_n x - p_n) + v (q_{n+1} x - p_{n+1})
$$
have the same sign, and $|qx - p| \geq |q_n x - p_n| + |q_{n+1} x - p_{n+1}| > |q_n x - p_n|$. For the last claims, let $n \geq 1$, so that $q_n < q_{n+1}$, and divide by $q \leq q_n$.
:::

The converse also holds: every best approximation of $x$ is a convergent (@exr:cfr-best-converse). @fig:cfr-lattice-sail gives the geometric meaning. The number $|qx - p|/\sqrt{1 + x^2}$ is the distance from the lattice point $(q, p)$ to the line $p = xq$. So the best approximations are the lattice points that come closer to the line than all points before them.

::: figure fig:cfr-lattice-sail {fig=t1-cfr-lattice-sail width=0.6}
The lattice points $(q, p)$ and the line $p = \sqrt 2\, q$. The convex hull of the points below the line (blue) has its corners at $(1, 1)$, $(5, 7)$, $(29, 41), \dots$, the even convergents; the hull of the points above (teal) has corners at $(2, 3)$, $(12, 17), \dots$, the odd ones.
:::

## Dirichlet and Legendre

The pigeonhole principle gives good fractions for every irrational number, without continued fractions.

::: proposition prop:cfr-dirichlet (Dirichlet's approximation theorem)
Let $x$ be irrational and let $N \geq 1$. There are integers $p$ and $q$ with $1 \leq q \leq N$ and $|qx - p| < 1/N$. So there are infinitely many fractions $p/q$ with $|x - p/q| < 1/q^2$.
:::

::: proof
The $N + 1$ numbers $kx - \lfloor kx \rfloor$ for $k = 0, \dots, N$ lie in $[0, 1)$. Cut $[0, 1)$ into the $N$ intervals $[j/N, (j + 1)/N)$. By the pigeonhole principle (@cor:card-pigeonhole), two of the numbers, for $k < l$, lie in the same interval. Then $q = l - k$ and $p = \lfloor lx \rfloor - \lfloor kx \rfloor$ give $|qx - p| < 1/N$, and $|x - p/q| < 1/(qN) \leq 1/q^2$. Since $x$ is irrational, $|qx - p| > 0$. Taking $N > 1/|qx - p|$ gives a new fraction, and so on.
:::

::: lean prop:cfr-dirichlet
:::

Convergents give the same bound by @thm:cfr-error. A partial converse decides whether a given fraction is a convergent.

::: theorem thm:cfr-legendre-criterion (Legendre's criterion)
Let $x$ be irrational. If $q \geq 1$ and $|x - p/q| < 1/(2q^2)$, then $p/q$ is a convergent of $x$.
:::

::: proof
We may take $p/q$ in lowest terms, since a smaller $q$ keeps the inequality. Suppose $p/q$ is not a convergent. Since $q_0 = 1 \leq q$ and $q_n \to \infty$, there is an $n \geq 0$ with $q_n \leq q < q_{n+1}$. By @thm:cfr-best-approximation, $|q_n x - p_n| < |qx - p| < 1/(2q)$, so $|x - p_n/q_n| < 1/(2 q q_n)$. Since $p/q \neq p_n/q_n$, the integer $p q_n - p_n q$ is not 0, so
$$
\frac{1}{q q_n} \leq \left| \frac{p}{q} - \frac{p_n}{q_n} \right| \leq \left| x - \frac{p}{q} \right| + \left| x - \frac{p_n}{q_n} \right| < \frac{1}{2q^2} + \frac{1}{2 q q_n} .
$$
This gives $1/(2 q q_n) < 1/(2q^2)$, so $q < q_n$, a contradiction.
:::

::: lean thm:cfr-legendre-criterion
:::

Of two consecutive convergents, at least one satisfies $|x - p/q| < 1/(2q^2)$ (@exr:cfr-two-consecutive). So the criterion catches infinitely many convergents. Hurwitz found the best constant.

::: proposition prop:cfr-hurwitz (Hurwitz's theorem)
Every irrational $x$ has infinitely many fractions $p/q$ with $|x - p/q| < 1/(\sqrt 5\, q^2)$. For $x = \varphi$, the constant $\sqrt 5$ cannot be replaced by a larger one.
:::

::: lean prop:cfr-hurwitz
:::

This is **Hurwitz's theorem**, proved by Hurwitz in 1891 with Farey fractions [@hurwitz1891]. One proof shows that one of each three consecutive convergents satisfies the bound (@exr:cfr-hurwitz-proof). For $\varphi$ the convergents are $F_{n+2}/F_{n+1}$, and $F_{n+1}^2 |\varphi - F_{n+2}/F_{n+1}| \to 1/\sqrt 5$, so no larger constant works.

## The number $\pi$ and the calendar

The expansion $\pi = [3; 7, 15, 1, 292, 1, 1, 1, 2, \dots]$ has the convergents $3$, $\frac{22}{7}$, $\frac{333}{106}$, $\frac{355}{113}$, $\frac{103993}{33102}$, $\dots$. The large partial quotient 292 makes $355/113$ extremely good: $|\pi - 355/113| < 2.7 \cdot 10^{-7}$, while $1/113^2 \approx 7.8 \cdot 10^{-5}$. Zu Chongzhi, in fifth-century China, gave $22/7$ as an approximate value of $\pi$ and $355/113$ as an accurate one, and showed $3.1415926 < \pi < 3.1415927$ [@oconnor2003zc]. @fig:cfr-best-pi shows how the fractions near $\pi$ compare.

::: figure fig:cfr-best-pi {fig=t1-cfr-best-pi width=0.95}
For each $q \leq 120$, the distance from $\pi$ to the nearest fraction $p/q$, on a log scale. The teal dots are records, closer than all fractions with smaller denominators. The four orange dots are the convergents $3$, $\frac{22}{7}$, $\frac{333}{106}$ and $\frac{355}{113}$.
:::

The records in @fig:cfr-best-pi measure $|x - p/q|$, not $|qx - p|$, and some of them are not convergents. They are intermediate fractions $(p_{n-1} + t p_n)/(q_{n-1} + t q_n)$ with $1 \leq t < a_{n+1}$, such as $311/99$. The nearest fraction with $q \leq N$ is always the last convergent with $q_n \leq N$ or one such intermediate fraction, and the algorithm tries both.

::: algorithm alg:cfr-best (The nearest fraction with a bounded denominator)
1. given $x$ and a bound $N \geq 1$
2. compute convergents $p_n/q_n$ of $x$ until $q_{n+1} > N$
3. let $t = \lfloor (N - q_{n-1})/q_n \rfloor$
4. return the nearer to $x$ of $p_n/q_n$ and $(p_{n-1} + t p_n)/(q_{n-1} + t q_n)$
:::

```go file=examples/T1/contfrac/contfrac.go region=best
// Best returns the fraction p/q nearest to x among those with 1 <= q <= n.
// It walks the convergents until the next denominator exceeds n, then
// compares the last convergent with the best intermediate fraction
// (p_{k-1} + t p_k)/(q_{k-1} + t q_k).
func Best(x *big.Rat, n int64) *big.Rat {
    a := ExpandRat(x)
    N := big.NewInt(n)
    p0, q0 := big.NewInt(1), big.NewInt(0)
    p1, q1 := new(big.Int).Set(a[0]), big.NewInt(1)
    for _, an := range a[1:] {
        q2 := new(big.Int).Add(new(big.Int).Mul(an, q1), q0)
        if q2.Cmp(N) > 0 {
            break
        }
        p2 := new(big.Int).Add(new(big.Int).Mul(an, p1), p0)
        p0, q0, p1, q1 = p1, q1, p2, q2
    }
    best := new(big.Rat).SetFrac(p1, q1)
    t := new(big.Int).Quo(new(big.Int).Sub(N, q0), q1)
    if t.Sign() > 0 {
        pt := new(big.Int).Add(p0, new(big.Int).Mul(t, p1))
        qt := new(big.Int).Add(q0, new(big.Int).Mul(t, q1))
        cand := new(big.Rat).SetFrac(pt, qt)
        if dist(x, cand).Cmp(dist(x, best)) < 0 {
            best = cand
        }
    }
    return best
}
```

The tests check `Best` against a search over all denominators up to 300, for $\pi$, $\sqrt 2$, $e$ and two rationals. For $\pi$ the answer is $311/99$ for $N = 100$, and $355/113$ for $113 \leq N \leq 16603$. The first better fraction is $52163/16604$.

A calendar faces the same problem. A year has about $365.2422$ days, so it needs about $0.2422$ leap days per year. The expansion $0.2422 = [0; 4, 7, 1, 3, 4, 1, 1, 1, 2]$ has the convergents $\frac14, \frac{7}{29}, \frac{8}{33}, \frac{31}{128}, \dots$. The Julian calendar adds a leap day every 4 years. The Gregorian calendar drops 3 of these in 400 years, for $97/400$, which is not a convergent. @fig:cfr-calendar compares the rules.

::: figure fig:cfr-calendar {fig=t1-cfr-calendar width=0.95}
Five leap-year rules with $p$ leap years in $q$ years, and the number of years $1/|p/q - 0.2422|$ until each is one day off. The convergents $\frac14$, $\frac{7}{29}$, $\frac{8}{33}$ and $\frac{31}{128}$ are blue; the Gregorian rule $\frac{97}{400}$ is orange.
:::

::: check chk:cfr-best
1. Is $\frac{7}{5}$ a best approximation of $\sqrt 2$? Is $\frac{4}{3}$?
2. Check Legendre's criterion for $p/q = 22/7$ and $x = \pi$.
3. Run @alg:cfr-best for $x = \sqrt 2$ and $N = 10$.
:::
