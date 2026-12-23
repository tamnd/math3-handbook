---
title: Blaschke products
---

On the unit disc $\mathbb{D}$ the [[disc-automorphism]] $\varphi_a(z) = \frac{z - a}{1 - \bar a z}$ plays the part of the factor $z - a$. It has one zero, at $a$, and it has modulus $1$ on the circle. Products of such factors give functions on the disc with given zeros and modulus $1$ on the circle.

## Finite products

::: definition def:ent-blaschke (Blaschke product)
A **finite Blaschke product** of degree $n \ge 1$ is a function
$$ B(z) = e^{i\theta} \prod_{k=1}^{n} \frac{z - a_k}{1 - \bar a_k z} , \qquad a_1, \dots, a_n \in \mathbb{D}, \quad \theta \in \mathbb{R} . $$ {#eq:ent-blaschke}
For a sequence $a_1, a_2, \dots$ in $\mathbb{D} \setminus \{0\}$ and $m \ge 0$, the infinite **Blaschke product** is
$$ B(z) = z^m \prod_{n=1}^{\infty} \frac{|a_n|}{a_n} \, \frac{a_n - z}{1 - \bar a_n z} , $$ {#eq:ent-blaschke-infinite}
when the product converges.
:::

::: lean def:ent-blaschke
:::

A finite Blaschke product is holomorphic on a disc $D(0, R)$ with $R > 1$, it has the zeros $a_k$, and $|B| = 1$ on the circle by @prop:conf-phi. By the maximum modulus principle $|B| < 1$ on $\mathbb{D}$. For $n = 1$ the finite Blaschke products are the automorphisms of the disc (@thm:conf-disc-automorphisms). @fig:ent-blaschke shows one of degree $3$.

::: figure fig:ent-blaschke {fig=n5-ent-blaschke width=0.42}
The level curves $|B| = 0.05$, $0.15$, $0.4$ and $0.8$ of the Blaschke product $B$ of degree $3$ with the zeros $0.5$, $-0.4 + 0.4i$ and $-0.2 - 0.6i$ (dots). For the two smaller levels the curve has three closed parts, one around each zero. The curves $|B| = 0.4$ and $0.8$ are single closed curves around all three zeros, and the second is close to the unit circle, where $|B| = 1$.
:::

The finite Blaschke products are the only functions of this kind.

::: corollary cor:ent-finite-blaschke (Maps of the disc with modulus 1 on the circle) {lean="none: needs a product over the zeros in the disc and a count of the solutions; the proof is long"}
Let $f$ be continuous on $\bar{\mathbb{D}}$, holomorphic on $\mathbb{D}$, and $|f(z)| = 1$ for $|z| = 1$. Then $f$ is a constant of modulus $1$ or a finite Blaschke product. A finite Blaschke product of degree $n$ takes each value $w \in \mathbb{D}$ exactly $n$ times in $\mathbb{D}$, counted with order.
:::

::: proof
By continuity, $|f| > \frac{1}{2}$ on an annulus $1 - \delta \le |z| \le 1$. So the zeros of $f$ lie in the compact disc $|z| \le 1 - \delta$. They are isolated (@prop:cif-zeros-isolated), since $f$ is not $0$ everywhere, so there are finitely many. If there are none, let $B = 1$. Otherwise let $B$ be the finite Blaschke product with the zeros of $f$, repeated by their orders, and $\theta = 0$.

The quotients $f/B$ and $B/f$ have removable singularities at the zeros, by @prop:cif-factor, and no zeros in $\mathbb{D}$. They are continuous on $\bar{\mathbb{D}}$ and have modulus $1$ on the circle. By the maximum modulus principle (@cor:cif-maximum-boundary), $|f/B| \le 1$ and $|B/f| \le 1$ on $\mathbb{D}$. So $|f/B| = 1$, and $f/B$ is a constant $e^{i\theta}$ by @prop:hol-modulus-constant.

Let $B$ have degree $n$ and let $|w| < 1$. On the circle $|z| = r$ close to $1$, $|B| > |w|$, since $|B| \to 1$. By [[rouche-theorem]] (@thm:argp-rouche), $B - w$ and $B$ have the same number of zeros in $D(0, r)$, which is $n$ for $r$ close to $1$.
:::

So the finite Blaschke products are the maps of $\mathbb{D}$ onto $\mathbb{D}$ that are continuous up to the circle and send it to itself. A polynomial of degree $n$ maps $\mathbb{C}$ onto $\mathbb{C}$ $n$ times; a finite Blaschke product of degree $n$ does the same for $\mathbb{D}$.

## Zeros of bounded functions

A bounded holomorphic function on $\mathbb{D}$ can have infinitely many zeros, but they cannot approach the circle too slowly. Jensen's formula gives the exact condition.

::: theorem thm:ent-blaschke-condition (The Blaschke condition) {lean="none: infinite Blaschke products are not in Mathlib; the proof is long"}
1. Let $f$ be holomorphic and bounded on $\mathbb{D}$, not $0$ everywhere, and let $a_1, a_2, \dots$ be its zeros, repeated by their orders. Then $\sum_n (1 - |a_n|) < \infty$.
2. Let $a_n \in \mathbb{D} \setminus \{0\}$ with $\sum_n (1 - |a_n|) < \infty$. Then the product @eq:ent-blaschke-infinite converges locally uniformly on $\mathbb{D}$. Its zeros are $0$, of order $m$, and the $a_n$, and $|B| < 1$ on $\mathbb{D}$.
:::

We outline the proof. For part 1, divide $f$ by $z^k$ and by a bound, so that $|f| \le 1$ and $f(0) \ne 0$. Then @eq:ent-jensen gives $\sum_{|a_n| < r} \log \frac{r}{|a_n|} \le -\log |f(0)|$ for each $r < 1$, and $\log \frac{1}{x} \ge 1 - x$ gives the condition. For part 2, on $|z| \le r$ the factor of $a$ differs from $1$ by at most $\frac{1 + r}{1 - r} (1 - |a|)$, and @thm:ent-product-holomorphic applies.

The factor $\frac{|a_n|}{a_n}$ makes each factor positive at $0$; without it the product can diverge. The zeros $1 - \frac{1}{n^2}$ satisfy the condition, and the zeros $1 - \frac{1}{n}$ do not. So no bounded holomorphic function on $\mathbb{D}$ other than $0$ vanishes at all the points $1 - \frac{1}{n}$, although an entire function can have any zeros without a limit point. In N7, the Blaschke products split each bounded holomorphic function into its zeros and a factor without zeros.

::: check chk:ent-blaschke
1. Find the finite Blaschke product of degree $2$ with the zeros $0$ and $\frac{1}{2}$ and $B'(0) > 0$.
2. Show that $|B(z)| \to 1$ as $|z| \to 1$ for a finite Blaschke product $B$.
3. Can a bounded holomorphic function on $\mathbb{D}$ have the zeros $1 - 2^{-n}$ for all $n \ge 1$?
:::
