---
title: Counting points over the integers modulo m
---

## All points of projective space

By @thm:schm-local-points and the Chinese remainder theorem, the points of $\mathbb{P}^n$ over $\mathbb{Z}/m$ are the unimodular vectors up to units. A vector of remainders is unimodular exactly when the greatest common divisor of its entries and $m$ is $1$. So a program can list the points without a factorization of $m$.

::: algorithm alg:schm-points (The points of projective space over Z/m)
*Input:* $n \ge 0$ and $m \ge 1$. *Output:* one vector for each point of $\mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}/m)$.

1. Visit all vectors $v \in (\mathbb{Z}/m)^{n+1}$ in lexicographic order.
2. If $v$ is marked or $\gcd(v_0, \dots, v_n, m) \ne 1$, go to the next vector.
3. If not, write $v$ to the output, and mark $uv$ for all units $u$ of $\mathbb{Z}/m$.
:::

Each class of vectors is written once, at its first vector. A unit $u$ with $uv = v$ is $1$, since $v$ is unimodular. So the marks need one step for each unimodular vector, and the running time is $O(m^{n+1})$ visits, apart from the greatest common divisors. In the program the number `code` is the vector $v$ read in base $m$, and `unitsOf` lists the units.

```go file=examples/G13/gluing/gluing.go region=points
units := unitsOf(m)
seen := make([]bool, total)
var points [][]int
for code := range total {
    if seen[code] {
        continue
    }
    v, g := digits(code, n+1, m)
    if g != 1 {
        continue
    }
    points = append(points, v)
    for _, u := range units {
        seen[multiple(u, v, m)] = true
    }
}
return points
```

The program and @eq:schm-count agree for $n = 1, 2$ and all $m \le 100$:

| $m$ | $4$ | $6$ | $9$ | $12$ | $60$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- |
| points of $\mathbb{P}^1$ | $6$ | $12$ | $12$ | $24$ | $144$ | $180$ |
| points of $\mathbb{P}^2$ | $28$ | $91$ | $117$ | $364$ | $11284$ | $21700$ |

## Where two sections meet

A rational number is a section of $\mathbb{P}^1_{\mathbb{Z}}$, and two sections $(a : b)$ and $(c : d)$ meet over the primes that divide $\delta = ad - bc$ (@eq:schm-meet). The exponent of $p$ in $\delta$ says how close they are: it is the largest $r$ for which the two sections agree over $\mathbb{Z}/p^r$. We see this by @lem:schm-vector-map, since two unimodular vectors over the local ring $\mathbb{Z}/p^r$ are proportional exactly when their determinant is $0$.

::: algorithm alg:schm-sections (The meetings of two sections)
*Input:* unimodular vectors $(a, b)$ and $(c, d)$ in $\mathbb{Z}^2$ with $\delta = ad - bc \ne 0$. *Output:* the primes over which the sections meet, with the order $r$ and the common point.

1. Compute $\delta$ and factor $|\delta|$ by trial division.
2. For each prime power $p^r$ in $\delta$, write $p$, $r$ and the point $(a : b)$ over $\mathbb{F}_p$.
:::

```go file=examples/G13/gluing/gluing.go region=sections
det := a*d - b*c
det = max(det, -det)
var meetings []Meeting
for p := 2; det > 1; p++ {
    order := 0
    for det%p == 0 {
        det /= p
        order++
    }
    if order > 0 {
        meetings = append(meetings, Meeting{p, order, normal(a, b, p)})
    }
}
return meetings
```

::: example ex:schm-meetings (Some meetings)
1. $3/5$ and $2$ meet over $7$, at the point $2$.
2. $1/2$ and $5/3$ have $\delta = 2 \cdot 5 - 1 \cdot 3 = 7$. They meet over $7$, at the point $4$.
3. $0$ and $24/7$ meet over $2$ with the order $3$, and over $3$ with the order $1$.
4. $5$ and $\infty$ have $\delta = 1$, and they never meet.
:::

These paths lie on the surface $\mathbb{P}^1_{\mathbb{Z}}$. Finitely many different sections have only finitely many primes with a meeting. In @exr:schm-sections-meet you show that no section of $\mathbb{P}^1_{\mathbb{Z}}$ avoids all three of $0$, $1$ and $\infty$.

::: check chk:schm-computing
1. Run @alg:schm-points by hand for $n = 1$ and $m = 3$. Which vectors are written?
2. Which condition replaces $\gcd(v_0, \dots, v_n, m) = 1$ if $m$ is a prime number?
3. Where do the sections $1/3$ and $3$ meet, and with which orders?
4. Two sections agree over $\mathbb{Z}/8$ and over $\mathbb{Z}/9$. What can you say about $\delta$?
:::
