---
title: Euclidean domains
---

F1 proved unique factorization in $\mathbb{Z}$ from division with remainder: division gives the Euclidean algorithm, the algorithm gives Bézout's identity, and Bézout gives Euclid's lemma. A2 ran the same chain in $F[x]$, with the degree in place of the absolute value. This section names the property that both proofs use.

## The definition

::: definition def:ufd-euclidean (Euclidean domain)
A **Euclidean domain** is a domain $R$ with a function $\delta : R \setminus \{0\} \to \{0, 1, 2, \dots\}$, a **Euclidean function**, with the following property. For all $a$ and $b$ in $R$ with $b \neq 0$, there are $q$ and $r$ in $R$ with
$$ a = qb + r , \qquad r = 0 \text{ or } \delta(r) < \delta(b) . $$
:::

::: lean def:ufd-euclidean
:::

The element $q$ is a quotient and $r$ is a remainder. They need not be unique, and the proofs below never ask for uniqueness.

::: example ex:ufd-euclidean (Three Euclidean domains)
1. $\mathbb{Z}$ with $\delta(n) = \lvert n \rvert$, by @thm:division-algorithm.
2. $F[x]$ over a field $F$ with $\delta(f) = \deg f$, by division with remainder (@prop:minp-division).
3. Every field $F$ with $\delta(a) = 0$: divide exactly, with $q = ab^{-1}$ and $r = 0$.
:::

The new example is the ring of Gaussian integers, with the norm $N(a + bi) = a^2 + b^2$ as $\delta$. The norm is $\lvert z \rvert^2$, the square of the distance from $0$ to $z$ in the plane.

::: proposition prop:ufd-gaussian-euclidean (The Gaussian integers are Euclidean)
For $a$ and $b$ in $\mathbb{Z}[i]$ with $b \neq 0$, there are $q$ and $r$ in $\mathbb{Z}[i]$ with $a = qb + r$ and $N(r) \leq \tfrac12 N(b)$. So $\mathbb{Z}[i]$ is a Euclidean domain with the norm as its Euclidean function.
:::

::: proof
Compute the quotient $a/b = x + yi$ in $\mathbb{C}$. Its parts $x$ and $y$ are rational numbers. Choose integers $m$ and $n$ with $\lvert x - m \rvert \leq \tfrac12$ and $\lvert y - n \rvert \leq \tfrac12$, and put $q = m + ni$. Then $r = a - qb$ lies in $\mathbb{Z}[i]$, and
$$ N(r) = \lvert b \rvert^2 \, \Bigl\lvert \frac ab - q \Bigr\rvert^2 \leq N(b) \Bigl( \frac14 + \frac14 \Bigr) = \frac12 N(b) . $$
:::

::: lean prop:ufd-gaussian-euclidean
:::

In words: $q$ is the lattice point nearest to $a/b$, and the remainder is $b$ times the error. The error lies in a square of side 1 around $q$, so its length is at most $\sqrt 2 / 2$ (@fig:ufd-division-gaussian).

::: figure fig:ufd-division-gaussian {fig=a4-ufd-division-gaussian width=0.9}
Division of $a = 11 + 3i$ by $b = 1 + 8i$. Left: the quotient $a/b \approx 0.54 - 1.31i$ in the plane, and the nearest lattice point $q = 1 - i$. Every point of the shaded square has distance at most $\sqrt 2/2$ from $q$. Right: the remainder $r = a - qb = 2 - 4i$ inside the disc of radius $\lvert b \rvert / \sqrt 2$, with $N(r) = 20 \leq 65/2$.
:::

## Division in code

The Go package `examples/A4/gaussint` stores a Gaussian integer as a pair of `int64` coordinates. To compute $a/b$ exactly, it multiplies by the conjugate: $a/b = a\bar b / N(b)$, and $a\bar b$ is a Gaussian integer $x + yi$. The rounding of $x/N(b)$ and $y/N(b)$ uses integer arithmetic only.

::: algorithm alg:ufd-gaussian-divmod (Division with remainder in Z[i])
1. let $n = N(b)$ and $x + yi = a \bar b$
2. let $m$ be the integer nearest to $x/n$, and $k$ the integer nearest to $y/n$
3. set $q = m + ki$ and $r = a - qb$
4. return $q$ and $r$
:::

```go file=examples/A4/gaussint/gaussint.go region=divmod
n := b.Norm()
x := a.Mul(b.Conj())                        // a/b = x/n
q = Int{nearest(x.Re, n), nearest(x.Im, n)} // round each coordinate
r = a.Sub(q.Mul(b))                         // N(r) <= N(b)/2
```

The helper `nearest(x, n)` returns $\lfloor (2x + n)/(2n) \rfloor$, the integer nearest to $x/n$. The tests of the package check that $a = qb + r$ and $2N(r) \leq N(b)$ for twenty thousand random pairs.

## The Euclidean algorithm

The Euclidean algorithm of F1 works in every Euclidean domain. Divide $a$ by $b$, then $b$ by the remainder, and so on. The values of $\delta$ on the remainders form a strictly decreasing sequence of natural numbers, so some remainder is $0$.

::: proposition prop:ufd-euclid-gcd (The Euclidean algorithm in a Euclidean domain)
Let $R$ be a Euclidean domain, and let $a$ and $b$ be elements of $R$, not both zero. Then the last nonzero remainder $d$ of the Euclidean algorithm is a gcd of $a$ and $b$, and there are $s$ and $t$ in $R$ with $sa + tb = d$.
:::

::: proof
The proof of @thm:euclid-algorithm applies word for word. If $a = qb + r$, then the common divisors of $a$ and $b$ are the common divisors of $b$ and $r$. So all the pairs of the algorithm have the same common divisors, and the last pair is $(d, 0)$, whose common divisors are the divisors of $d$. So $d$ is a common divisor, and every common divisor divides $d$. For $s$ and $t$, each remainder is $a$ times an element plus $b$ times an element, by induction along the algorithm, as in @thm:bezout.
:::

::: lean prop:ufd-euclid-gcd
:::

::: example ex:ufd-euclid-gaussian (A gcd in Z[i])
We find $\gcd(11 + 3i, 1 + 8i)$. The norms are 130 and 65.
$$ \begin{aligned} 11 + 3i &= (1 - i)(1 + 8i) + (2 - 4i), & N(2 - 4i) &= 20, \\ 1 + 8i &= (-1 + i)(2 - 4i) + (-1 + 2i), & N(-1 + 2i) &= 5, \\ 2 - 4i &= (-2)(-1 + 2i) + 0 . \end{aligned} $$
The last nonzero remainder is $-1 + 2i$, and its associate in the first quadrant is $-i(-1 + 2i) = 2 + i$. Back substitution gives
$$ (1 - i)(11 + 3i) + (1 + 2i)(1 + 8i) = -1 + 2i . $$
So $\gcd(11 + 3i, 1 + 8i) = 2 + i$, and multiplying by $-i$ gives Bézout's identity for $2 + i$. @fig:ufd-euclid-gaussian shows the steps.
:::

::: figure fig:ufd-euclid-gaussian {fig=a4-ufd-euclid-gaussian width=0.9}
The Euclidean algorithm for $11 + 3i$ and $1 + 8i$ in the plane. The points are the remainders $11 + 3i$, $1 + 8i$, $2 - 4i$ and $-1 + 2i$, each joined to the next. The circles through them have the radii $\sqrt{130}$, $\sqrt{65}$, $\sqrt{20}$ and $\sqrt 5$, so the norms drop at each step.
:::

::: algorithm alg:ufd-gaussian-gcd (The extended Euclidean algorithm in Z[i])
1. set $(r_0, s_0, t_0) = (a, 1, 0)$ and $(r_1, s_1, t_1) = (b, 0, 1)$
2. while $r_1 \neq 0$
3. | divide $r_0$ by $r_1$ with @alg:ufd-gaussian-divmod, to get $q$ and $r$
4. | replace $(r_0, r_1)$ by $(r_1, r)$, $(s_0, s_1)$ by $(s_1, s_0 - qs_1)$ and $(t_0, t_1)$ by $(t_1, t_0 - qt_1)$
5. multiply $r_0$, $s_0$ and $t_0$ by the unit that moves $r_0$ to the first quadrant
6. return $d = r_0$, $s = s_0$ and $t = t_0$
:::

```go file=examples/A4/gaussint/gaussint.go region=extgcd
r0, s0, t0 := a, One, Int{}
r1, s1, t1 := b, Int{}, One
for !r1.IsZero() {
    q, r := DivMod(r0, r1) // N(r) < N(r1), so the loop ends
    r0, r1 = r1, r
    s0, s1 = s1, s0.Sub(q.Mul(s1))
    t0, t1 = t1, t0.Sub(q.Mul(t1))
}
```

At each pass $r_0 = s_0 a + t_0 b$ and $r_1 = s_1 a + t_1 b$, so at the end $sa + tb = d$. By @prop:ufd-gaussian-euclidean the norm of the remainder is at most half the norm of the divisor. So the loop runs at most about $\log_2 N(b) + 1$ times, as the Euclidean algorithm of F1 runs at most about $2\log_2 b$ times (@prop:div-euclid-halving).

::: check chk:ufd-euclidean
1. Divide $7 + 5i$ by $2 + 3i$ with remainder, and check that the remainder has norm at most $13/2$.
2. Find $\gcd(5, 3 + i)$ in $\mathbb{Z}[i]$.
3. Is the remainder of a division in $\mathbb{Z}[i]$ unique? Try $a = 1$ and $b = 2$.
4. Show that in a Euclidean domain the elements $b \neq 0$ with the least value of $\delta$ are units.
:::
