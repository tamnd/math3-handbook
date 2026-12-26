---
title: Bounds on e and pi, and their irrationality
---

We now have exact definitions of $e$ and $\pi$. This section gives bounds that trap each of them in a short interval, and then proves that neither is a quotient of two integers.

## Bounds on e

By @prop:elem-exp-one, $e = \sum_{k \ge 0} 1/k!$. The tail after the term $1/n!$ is smaller than a geometric series:
$$ 0 < \sum_{k=n+1}^\infty \frac{1}{k!} = \frac{1}{(n+1)!} \Bigl(1 + \frac{1}{n+2} + \frac{1}{(n+2)(n+3)} + \cdots\Bigr) < \frac{1}{(n+1)!} \sum_{j=0}^\infty \frac{1}{(n+1)^j} = \frac{1}{n! \, n} . $$ {#eq:elem-e-tail}
So $s_n < e < s_n + 1/(n!\,n)$ with $s_n = \sum_{k=0}^n 1/k!$. For $n = 6$ this gives $2.7180556 < e < 2.7182870$, and $e = 2.7182818$. The bound is good: for $n = 2$ it is $0.25$, while the true tail is $0.218$.

::: proposition prop:e-irrational (e is irrational)
The number $e$ is irrational.
:::

::: proof
Suppose $e = p/q$ with positive integers $p$ and $q$. Multiply @eq:elem-e-tail, with $n = q$, by $q!$:
$$ 0 < q!\,e - q!\,s_q < \frac{1}{q} \le 1 . $$
Here $q!\,e = (q - 1)!\,p$ is an integer, and $q!\,s_q = \sum_{k=0}^q q!/k!$ is an integer, since $k!$ divides $q!$ for $k \le q$. So their difference is an integer strictly between 0 and 1. No such integer exists.
:::

::: lean prop:e-irrational
:::

The proof works because the series of $e$ converges so fast that $q!$ times the tail is still less than 1. Most series converge too slowly for this trick.

## Bounds on pi

The bounds on $\pi$ come from one inequality.

::: proposition prop:elem-sin-x-tan
For $0 < x < \pi/2$, $\sin x < x < \tan x$.
:::

::: proof
Let $g(x) = x - \sin x$ and $h(x) = \tan x - x$. Then $g(0) = h(0) = 0$, $g'(x) = 1 - \cos x > 0$ and $h'(x) = \tan^2 x > 0$ on $(0, \pi/2)$, by @eq:elem-tan-derivative. The cosine is strictly decreasing on $[0, \pi]$, so $\cos x < 1$ there, and $\tan x > 0$. By @prop:derivative-sign-monotone, $g$ and $h$ are strictly increasing on $[0, \pi/2)$, so they are positive on $(0, \pi/2)$.
:::

::: lean prop:elem-sin-x-tan
:::

Put $x = \pi/n$ with $n \ge 3$ and multiply by $n$:
$$ n \sin\frac\pi n < \pi < n \tan\frac\pi n . $$ {#eq:elem-pi-bounds}
@fig:elem-pi-bounds gives the meaning. The regular $n$-gon with its vertices on the unit circle has $2n$ half sides of length $\sin(\pi/n)$, so half its perimeter is $n \sin(\pi/n)$. The regular $n$-gon whose sides touch the circle has half perimeter $n \tan(\pi/n)$. The circle has half perimeter $\pi$, and lies between the two; but we cannot use the length of a curve before N2, and the proposition replaces that step.

::: figure fig:elem-pi-bounds {fig=n1-pi-bounds width=1}
The regular polygons inside and outside the unit circle, for (a) $n = 6$ and (b) $n = 12$. Half the perimeter of the inner polygon is $n \sin(\pi/n)$, half that of the outer polygon is $n \tan(\pi/n)$, and $\pi$ lies between them.
:::

To use @eq:elem-pi-bounds we need $\sin(\pi/n)$ without knowing $\pi$. Start at $n = 6$. From @eq:elem-addition, $\sin 3x = 3 \sin x - 4 \sin^3 x$. With $x = \pi/6$ and $\sin(\pi/2) = 1$, the number $s = \sin(\pi/6)$ is a root of $4s^3 - 3s + 1 = (2s - 1)^2 (s + 1)$, and $s > 0$, so $s = 1/2$. Then $\cos(\pi/6) = \sqrt3/2$ and $\tan(\pi/6) = 1/\sqrt3$. From $n$ to $2n$, the formulas for half angles
$$ \cos\frac x2 = \sqrt{\frac{1 + \cos x}{2}} , \qquad \sin\frac x2 = \frac{\sin x}{2 \cos(x/2)} , $$ {#eq:elem-half-angle}
valid for $0 < x < \pi$, give the next row. They follow from $\cos x = 2\cos^2(x/2) - 1$ and $\sin x = 2 \sin(x/2) \cos(x/2)$, the addition formulas with $y = x$. Archimedes did this computation by hand, with square roots, up to $n = 96$:

| $n$ | 6 | 12 | 24 | 48 | 96 |
| --- | --- | --- | --- | --- | --- |
| $n \sin(\pi/n)$ | 3.0000000 | 3.1058285 | 3.1326286 | 3.1393502 | 3.1410320 |
| $n \tan(\pi/n)$ | 3.4641016 | 3.2153903 | 3.1596599 | 3.1460862 | 3.1427146 |

At $n = 96$ the interval is $3.14103 < \pi < 3.14271$. Archimedes stated it with simple fractions: $3\tfrac{10}{71} = 3.1408451 < \pi < 3\tfrac17 = 3.1428571$. Each doubling of $n$ divides the gap by about 4, so this method gains about 0.6 digits per step. Machin's formula in @alg:machin is much faster.

## Pi is irrational

The proof that $\pi$ is irrational is harder than the proof for $e$, because no series for $\pi$ converges fast enough. The proof below is due to Niven [@niven1947]. It uses an integral of a polynomial times $\sin$, which is a positive number less than 1 and also an integer.

::: theorem thm:pi-irrational (pi is irrational)
The number $\pi$ is irrational.
:::

::: proof
Suppose $\pi = a/b$ with positive integers $a$ and $b$. For each $n \ge 1$ let
$$ f(x) = \frac{x^n (a - bx)^n}{n!} , \qquad F(x) = f(x) - f''(x) + f^{(4)}(x) - \cdots + (-1)^n f^{(2n)}(x) . $$
We prove four facts.

1. *The derivatives of $f$ at 0 and at $\pi$ are integers.* Expand: $f(x) = \frac{1}{n!} \sum_{k=n}^{2n} c_k x^k$ with integers $c_k$. So $f^{(k)}(0) = 0$ for $k < n$ and for $k > 2n$, and $f^{(k)}(0) = k!\,c_k / n!$ for $n \le k \le 2n$, an integer since $n!$ divides $k!$. Also $a - b(\pi - x) = bx$, so $f(\pi - x) = (\pi - x)^n (bx)^n / n! = x^n (a - bx)^n / n! = f(x)$. By the chain rule $f^{(k)}(\pi - x) (-1)^k = f^{(k)}(x)$, and at $x = 0$ this gives $f^{(k)}(\pi) = (-1)^k f^{(k)}(0)$, an integer. So $F(0)$ and $F(\pi)$ are integers.
2. *$F'' + F = f$.* The sum $F'' + F$ telescopes to $f + (-1)^n f^{(2n+2)}$, and $f^{(2n+2)} = 0$ since $f$ is a polynomial of degree $2n$.
3. *$\int_0^\pi f(x) \sin x \, dx = F(\pi) + F(0)$.* By part 2 and @thm:sin-cos-derivatives, $(F' \sin - F \cos)' = F'' \sin + F' \cos - F' \cos + F \sin = f \sin$. So by @thm:ftc-second the integral is $\big[F'(x)\sin x - F(x)\cos x\big]_0^\pi = F(\pi) + F(0)$.
4. *$0 < \int_0^\pi f(x) \sin x \, dx < 1$ for large $n$.* On $(0, \pi)$, $x > 0$ and $a - bx = b(\pi - x) > 0$, so the integrand is continuous and positive, and the integral is positive. Also $x(a - bx) = b\,x(\pi - x) \le b\pi^2/4 = a\pi/4$, so $0 \le f(x)\sin x \le (a\pi/4)^n / n!$, and by @thm:integral-properties the integral is at most $\pi (a\pi/4)^n / n!$. This tends to 0 as $n \to \infty$, since $c^n/n! \to 0$ for each $c$, as in @ex:ser-ratio.

Take $n$ so large that the bound in part 4 is less than 1. By parts 1 and 3 the integral is an integer, and by part 4 it lies strictly between 0 and 1. This is a contradiction.
:::

::: lean thm:pi-irrational
:::

@fig:elem-niven-integrand shows the integrand of part 4, with $a = \pi$ and $b = 1$ (no integers $a$ and $b$ exist, but the shape is the same). The peak is at $\pi/2$, and has height $(\pi^2/4)^n/n!$: 2.467, 3.044, 1.544 and 0.313 for $n = 1, 2, 4, 6$. The factorial wins in the end, as in @prop:exp-dominates-polynomials.

::: figure fig:elem-niven-integrand {fig=n1-niven-integrand width=0.8}
The integrand $f(x) \sin x$ of Niven's proof, drawn with $a = \pi$ and $b = 1$, for $n = 1, 2, 4, 6$. It is positive on $(0, \pi)$ and symmetric about $\pi/2$. Its height grows at first and then falls to 0 like $(\pi^2/4)^n / n!$.
:::

The positivity in part 4 uses this fact: a continuous function that is at least 0 on $[c, d]$ and positive at one point has a positive integral. The function is greater than half its value at that point on a short interval, by continuity, and @thm:integral-properties bounds the integral from below by the integral over that interval.

::: check chk:elem-irrational
1. How many terms of the series of $e$ does @eq:elem-e-tail need for an error below $10^{-10}$?
2. Compute $\cos(\pi/12)$ and $\sin(\pi/12)$ with @eq:elem-half-angle, and check $12 \sin(\pi/12) = 3.1058285$.
3. In Niven's proof with $n = 1$, find $f$, $F$, and check that $F(0) + F(\pi) = \int_0^\pi f(x) \sin x \, dx$ for $a = \pi$, $b = 1$.
:::
