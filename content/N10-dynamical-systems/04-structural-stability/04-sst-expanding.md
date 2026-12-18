---
title: Expanding maps of the circle
---

The doubling map $E_2(x) = 2x \bmod 1$ of Chapter 1 stretches every arc of the circle by $2$. Its periodic points are dense, and its orbits are described by binary digits (@eq:orb-doubling-binary). A small change of $E_2$ is still a map that stretches every arc. This section shows that such a map is conjugate to $E_2$, by a contraction in the space of periodic functions, and computes the conjugacy from the binary digits.

## Expanding maps

Write $E_d(x) = dx \bmod 1$ for an integer $d$ with $|d| \ge 2$. For a $C^1$ map $f$ of the circle with a lift $F$, the derivative $f'(x) = F'(\tilde x)$ does not depend on the lift $\tilde x$ of $x$ or on the choice of $F$.

::: definition def:sst-expanding (Expanding map)
A $C^1$ map $f$ of the circle is an **expanding map** if $|f'(x)| > 1$ for every $x$.
:::

The circle is compact, so an expanding map has $|f'| \ge \mu$ for some $\mu > 1$. The derivative has no zero, so it has one sign. If $F' \ge \mu$, then $d = F(x + 1) - F(x) \ge \mu > 1$, so the degree of $f$ is at least $2$; if $F' \le -\mu$, the degree is at most $-2$. The map $E_d$ is expanding with $f' = d$. The lift $F(x) = 2x + 0.12 \sin 2\pi x$ of @fig:orb-lift has $F' \ge 2 - 0.24\pi > 1.24$, so it is expanding of degree $2$.

An expanding map is not one to one: each point has $|d|$ preimages. Every $x$ has an orbit that stretches distances. If $x$ and $y$ are close and $f^n$ maps the short arc between them onto a short arc for $n = 0, \ldots, k$, then the arc between $f^k(x)$ and $f^k(y)$ has length at least $\mu^k$ times the first. So nearby points separate exponentially fast, until their distance is of order $1$.

## The conjugacy

::: theorem thm:sst-expanding (Expanding maps are conjugate to $E_d$)
Let $f$ be an expanding map of the circle of degree $d \ge 2$, with $f' > 1$. Then $f$ is conjugate to $E_d$: there is a homeomorphism $h$ of the circle with $h \circ f = E_d \circ h$. Its lift is $H = I + u$ with $u$ continuous and periodic, and
$$ H(x) = \lim_{n \to \infty} \frac{F^n(x)}{d^n} . $$ {#eq:sst-expanding-limit}
In particular every expanding map with $f' > 1$ is structurally stable, and @exr:sst-expanding-reversing gives the same for $f' < -1$.
:::

::: proof
Let $F$ be a lift of $f$, so $F(x + 1) = F(x) + d$ and $F' \ge \mu > 1$. We look for $H = I + u$ with $u$ periodic and
$$ H(F(x)) = d \, H(x) . $$ {#eq:sst-expanding-equation}
Such an $H$ satisfies $H(x + 1) = H(x) + 1$, so it induces a map $h$ of the circle with $h \circ f = E_d \circ h$. Written out, @eq:sst-expanding-equation says $F(x) + u(F(x)) = dx + d\,u(x)$, that is $u = S(u)$ with
$$ S(u)(x) = \frac{F(x) - dx + u(F(x))}{d} . $$
Let $P$ be the Banach space of continuous functions of period $1$ with the supremum norm. If $u \in P$, then $S(u) \in P$, since $F(x) - dx$ has period $1$ and $u(F(x + 1)) = u(F(x) + d) = u(F(x))$. For $u, v \in P$, $\lVert S(u) - S(v) \rVert_\infty \le \lVert u - v \rVert_\infty / d$. So $S$ is a contraction, and by @thm:cmap-banach it has exactly one fixed point $u \in P$.

The iterates $u_n = S^n(0)$ converge to $u$. Let $H_n = I + u_n$. Then $H_0 = I$ and
$$ H_{n+1}(x) = x + \frac{F(x) - dx + u_n(F(x))}{d} = \frac{H_n(F(x))}{d} , $$
so $H_n = F^n / d^n$, which proves @eq:sst-expanding-limit. Each $H_n$ is increasing, so the limit $H$ is non-decreasing.

Suppose $H(x) = H(y)$ for some $x < y$. Then $H$ is constant on $[x, y]$. By @eq:sst-expanding-equation, $H(F^n(z)) = d^n H(z)$ for all $z$, so $H$ is constant on the interval $[F^n(x), F^n(y)]$, whose length is at least $\mu^n (y - x)$. For large $n$ the length exceeds $1$, and then $H(z + 1) = H(z) + 1$ gives a contradiction. So $H$ is strictly increasing. It is continuous with $H(z + 1) = H(z) + 1$, so it is a homeomorphism of $\mathbb{R}$, and $h$ is a homeomorphism of the circle.

For the last claim, let $\mu > 1$ be the minimum of $f'$ and let $g$ be a $C^1$ map with $d_1(f, g) < \mu - 1$. Then $g' > 1$, and $g$ has the same degree as $f$ because $d_1(f, g)$ is finite. By the first part both $f$ and $g$ are conjugate to $E_d$, so they are conjugate to each other.
:::

For a map with $f' < -1$, and so of degree $d \le -2$, the same proof works with $H_n = F^n/d^n$, which is again increasing (@exr:sst-expanding-reversing). The conjugacy is only a homeomorphism. At a fixed point $p$ of $f$ a $C^1$ conjugacy would give $f'(p) = d$, so $h$ is not a $C^1$ diffeomorphism unless every periodic point of $f$ has the multiplier of $E_d$.

## Computing the conjugacy by binary digits

Let $d = 2$ and suppose $F(0) = 0$; a fixed point always exists, since $F(x) - x$ takes every real value, and a rotation moves it to $0$. Then $u(0) = u(0)/2$, so $H(0) = 0$. There is exactly one $c \in (0, 1)$ with $F(c) = 1$, and $H(c) = H(F(c))/2 = H(1)/2 = \frac12$. So $h$ maps $[0, c)$ onto $[0, \frac12)$ and $[c, 1)$ onto $[\frac12, 1)$. The first binary digit of $h(x)$ is $1$ exactly when $x \in [c, 1)$. Since $h(f(x)) = 2h(x) \bmod 1$ shifts the binary digits, the digit number $k$ of $h(x)$ is $1$ exactly when $f^k(x) \in [c, 1)$. So
$$ h(x) = \sum_{k \ge 0} b_k 2^{-k-1} , \qquad b_k = \begin{cases} 1 & f^k(x) \in [c, 1) , \\ 0 & f^k(x) \in [0, c) . \end{cases} $$ {#eq:sst-coding}
The digits $b_k$ record which of the two preimage arcs, $[0, c)$ or $[c, 1)$, the orbit visits at each step. This is the coding of points by their preimages. The points with given first $n$ digits form one arc of length at most $\mu^{-n}$, because $f^n$ maps it onto the circle with a stretch of at least $\mu^n$.

::: algorithm alg:sst-circle-conjugacy (The conjugacy to the doubling map)
1. input: an increasing lift $F$ of an expanding map of degree $2$ with $F(0) = 0$, a point $x \in [0, 1)$, a number $n$ of digits
2. find $c$ with $F(c) = 1$ by bisection on $[0, 1]$
3. let $y = x$, $h = 0$, $w = \frac12$; repeat $n$ times: if $y \ge c$ add $w$ to $h$; replace $y$ by $F(y) \bmod 1$ and $w$ by $w/2$
4. return $h$, which is within $2^{-n}$ of $h(x)$
:::

```go file=examples/N10/torus/torus.go region=conjugacy
lo, hi := 0.0, 1.0
for k := 0; k < 100; k++ {
    m := (lo + hi) / 2
    if F(m) < 1 {
        lo = m
    } else {
        hi = m
    }
}
c := (lo + hi) / 2
y, h, w := x-math.Floor(x), 0.0, 0.5
for k := 0; k < n; k++ {
    if y >= c {
        h += w
    }
    y = F(y)
    y -= math.Floor(y)
    w /= 2
}
```

For $F(x) = 2x + 0.12 \sin 2\pi x$ we have $F(\frac12) = 1$, so $c = \frac12$. @fig:sst-expanding shows the conjugacy computed by @alg:sst-circle-conjugacy, which agrees with the limit @eq:sst-expanding-limit to $10^{-12}$. Since $F(1 - x) = 2 - F(x)$, the conjugacy satisfies $h(1 - x) = 1 - h(x)$. It stays within $0.0635$ of the identity, but the difference $h(x) - x$ is a rough function: a small change of $x$ changes the far digits $b_k$, and each change moves $h$ by a power of $\frac12$.

::: figure fig:sst-expanding {fig=n10-sst-expanding panels=2 width=1.0}
The conjugacy $h$ from the expanding map with the lift $F(x) = 2x + 0.12 \sin 2\pi x$ to the doubling map, computed by @alg:sst-circle-conjugacy with $50$ digits. (a) The graph of $h$ (accent) is close to the diagonal (grey). (b) The difference $h(x) - x$, at most $0.0635$ in size, mostly positive on $(0, \frac12)$ and negative on $(\frac12, 1)$, and rough at every scale.
:::

::: check chk:sst-expanding
1. Is $f(x) = 3x + 0.1 \sin 2\pi x \bmod 1$ expanding? Of which degree?
2. For $F(x) = 2x + 0.12 \sin 2\pi x$, compute the first three digits $b_0, b_1, b_2$ of $h(0.3)$.
3. Why must $H(0) = 0$ when $F(0) = 0$, and why must $H$ map the fixed point $0$ of $f$ to a fixed point of $E_2$?
:::
