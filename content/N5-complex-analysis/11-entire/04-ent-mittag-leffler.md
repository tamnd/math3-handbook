---
title: The Mittag-Leffler theorem
---

The Weierstrass theorem prescribes zeros. The same question for poles asks for a meromorphic function with given poles and given principal parts. The answer has the same shape: a sum of the principal parts, each corrected by a polynomial so that the series converges.

## Given principal parts

A [[principal-part]] at a point $b$ is a finite sum $\sum_{k=1}^{m} c_k (z - b)^{-k}$, a polynomial without constant term in $\frac{1}{z - b}$.

::: theorem thm:ent-mittag-leffler (Mittag-Leffler theorem) {lean="none: the theorem of Mittag-Leffler for meromorphic functions is not in Mathlib; the proof is long"}
Let $b_1, b_2, \dots$ be distinct points with $|b_n| \to \infty$, and let $h_n(z)$ be a principal part at $b_n$ for each $n$. Then there are polynomials $q_n$ such that
$$ f(z) = \sum_{n=1}^{\infty} \big( h_n(z) - q_n(z) \big) $$ {#eq:ent-mittag-leffler}
converges locally uniformly on $\mathbb{C}$ minus the points $b_n$. The function $f$ is meromorphic on $\mathbb{C}$, its poles are the points $b_n$, and its principal part at $b_n$ is $h_n$. Every meromorphic function on $\mathbb{C}$ with these poles and principal parts is $f + \varphi$ with $\varphi$ entire.
:::

::: proof
If some $b_n$ is $0$, put $q_n = 0$ for it. For $b_n \ne 0$, the function $h_n$ is holomorphic on the disc $D(0, |b_n|)$, so its Taylor series at $0$ converges uniformly on the smaller disc $|z| \le |b_n|/2$ (@thm:cif-analytic). Let $q_n$ be a partial sum of this series with
$$ |h_n(z) - q_n(z)| \le 2^{-n} \qquad \text{for } |z| \le |b_n|/2 . $$
Fix $r > 0$. Only finitely many $n$ have $|b_n| < 2r$. For the other $n$, the terms of @eq:ent-mittag-leffler are holomorphic on $D(0, 2r)$ and bounded by $2^{-n}$ on $|z| \le r$. By the M-test their sum converges uniformly on $|z| \le r$, and by @thm:cif-weierstrass it is holomorphic on $D(0, r)$. The finitely many terms with $|b_n| < 2r$ are meromorphic, and $h_n - q_n$ has the principal part $h_n$ at $b_n$ and no other pole. So on $D(0, r)$ the function $f$ is meromorphic with the given poles and principal parts. Since $r$ is arbitrary, this holds on $\mathbb{C}$.

If $F$ is a second such function, then $F - f$ has principal part $0$ at each $b_n$. So its singularities are removable, and it extends to an entire function $\varphi$.
:::

The **theorem of Mittag-Leffler** is the additive twin of the Weierstrass theorem. The polynomials $q_n$ play the part of the exponentials in the elementary factors. If $\sum_n \sup_{|z| \le r} |h_n(z)| < \infty$ for each $r$, no correction is needed, and $q_n = 0$ works.

@fig:ent-mittag-leffler shows the simplest case in which corrections are needed: a simple pole with residue $1$ at each positive integer. The sum $\sum_{n \ge 1} \frac{1}{z - n}$ diverges at every $z$, since its terms are close to $-\frac{1}{n}$. The first Taylor term of $\frac{1}{z - n}$ at $0$ is the constant $-\frac{1}{n}$, and with $q_n = -\frac{1}{n}$ the terms become
$$ \frac{1}{z - n} + \frac{1}{n} = \frac{z}{n (z - n)} , $$
which are at most $\frac{2r}{n^2}$ on $|z| \le r$ for $n \ge 2r$.

::: figure fig:ent-mittag-leffler {fig=n5-ent-mittag-leffler width=0.84 panels=2}
(a) The function $f(x) = \sum_{n \ge 1} \big( \frac{1}{x - n} + \frac{1}{n} \big)$ for $-1 < x < 4.6$, with its poles at $1$, $2$, $3$ and $4$ (dashed lines) and $f(0) = 0$. (b) The partial sums at $x = 0.3$ for $N = 1, \dots, 40$ terms, without the terms $\frac{1}{n}$ (open dots) and with them (dots). The first fall like $-\log N$, the second settle at $f(0.3) = -0.643$.
:::

## Two series

The cotangent of @eq:ent-cotangent is of this form, with the poles at all integers and the principal parts $\frac{1}{z - n}$:
$$ \pi \cot \pi z = \frac{1}{z} + \sum_{n \ne 0} \Big( \frac{1}{z - n} + \frac{1}{n} \Big) . $$
Grouping $n$ with $-n$ cancels the corrections, and gives @eq:ent-cotangent again. The squares need no corrections.

::: example ex:ent-sine-squares (The reciprocal square of the sine)
For $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \frac{\pi^2}{\sin^2 \pi z} = \sum_{n \in \mathbb{Z}} \frac{1}{(z - n)^2} . $$ {#eq:ent-sine-squares}
The proof of @prop:ent-cotangent took this from Chapter 6. Here is a second proof, by the method that identifies most series of this kind. Let $g$ be the left side minus the right side. The right side converges locally uniformly off $\mathbb{Z}$, by comparison with $\sum 1/n^2$.

First, $g$ is entire. Both sides have the period $1$. At $0$, the series @eq:res-cot-series gives $\pi \cot \pi z = \frac{1}{z} - \frac{\pi^2}{3} z + \cdots$. Since the derivative of $\pi \cot \pi z$ is $-\pi^2/\sin^2 \pi z$, the left side is $\frac{1}{z^2} + \frac{\pi^2}{3} + \cdots$, with the principal part $\frac{1}{z^2}$. The right side has the same principal part. By the period, the same holds at each integer, so all singularities of $g$ are removable.

Second, $g$ is bounded. Let $z = x + iy$ with $0 \le x \le 1$. Then $|\sin \pi z|^2 = \sin^2 \pi x + \sinh^2 \pi y$, so the left side tends to $0$ as $|y| \to \infty$. For $n \ne 0$ the term of index $n$ on the right side is at most $\frac{1}{(|n| - 1)^2 + y^2}$, and for $n = 0$ it is at most $\frac{1}{y^2}$. So the right side tends to $0$ too. Thus $g$ is bounded on the strip $0 \le x \le 1$ for $|y| \ge 1$, and on the compact part with $|y| \le 1$ by continuity. By the period, $g$ is bounded on $\mathbb{C}$.

By [[liouville-theorem]], $g$ is constant, and the limit as $y \to \infty$ shows that the constant is $0$.
:::

## Quotients of entire functions

A meromorphic function on $\mathbb{C}$ can have infinitely many poles, like $\pi \cot \pi z$. It is still a quotient of two entire functions.

::: theorem thm:ent-quotient (Meromorphic functions are quotients) {lean="none: rests on thm:ent-weierstrass"}
Let $f$ be meromorphic on $\mathbb{C}$. Then $f = g/h$ with $g$ and $h$ entire, and $h$ can be chosen with its zeros exactly at the poles of $f$, of the same orders.
:::

::: proof
The poles of $f$ have no limit point in $\mathbb{C}$, so they are finitely many in each disc, and we can list them as $b_n$ with $|b_n| \to \infty$. By @thm:ent-weierstrass there is an entire $h$ whose zeros are the $b_n$, with the orders of the poles. Then $g = fh$ is holomorphic off the $b_n$. At $b_n$, the pole of order $k$ of $f$ meets the zero of order $k$ of $h$, so the singularity of $g$ is removable. So $g$ is entire and $f = g/h$.
:::

The same holds on any region, with holomorphic functions on the region in place of entire functions (@exr:ent-quotient-region). For $f = \pi \cot \pi z$ we can take $h = \sin \pi z$ and $g = \pi \cos \pi z$.

::: check chk:ent-mittag-leffler
1. Give a meromorphic function on $\mathbb{C}$ with a double pole and principal part $\frac{1}{(z - n)^2}$ at each integer $n \ge 1$, and no other poles.
2. Why do the terms $\frac{1}{z - n}$ for $n \ge 1$ need corrections, but the terms $\frac{1}{(z - n)^2}$ do not?
3. Write $\tan z$ as a quotient of entire functions, and list its poles.
:::
