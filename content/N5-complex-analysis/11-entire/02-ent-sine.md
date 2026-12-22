---
title: The sine product
---

The sine has the simple zeros $0, \pm 1, \pm 2, \dots$ (@prop:cps-trig-zeros). The product of Euler pairs the factors for $n$ and $-n$, since $(1 - z/n)(1 + z/n) = 1 - z^2/n^2$. The proof compares logarithmic derivatives, and for that it needs the cotangent as a sum of partial fractions.

## The cotangent

::: proposition prop:ent-cotangent (Partial fractions of the cotangent)
For $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \pi \cot \pi z = \frac{1}{z} + \sum_{n=1}^{\infty} \frac{2z}{z^2 - n^2} = \lim_{N \to \infty} \sum_{n = -N}^{N} \frac{1}{z - n} , $$ {#eq:ent-cotangent}
and the series converges locally uniformly on $\mathbb{C} \setminus \mathbb{Z}$.
:::

::: proof
Let $|z| \le r$ and $n \ge 2r$. Then $|z^2 - n^2| \ge n^2 - r^2 \ge \frac{3}{4} n^2$, so the term of index $n$ is at most $\frac{8r}{3n^2}$ in modulus. By the M-test (@prop:cps-m-test) the series converges uniformly on each compact subset of $\mathbb{C} \setminus \mathbb{Z}$. Call the sum $h(z)$. Since $\frac{2z}{z^2 - n^2} = \frac{1}{z - n} + \frac{1}{z + n}$, the second form in @eq:ent-cotangent is the same sum.

By @cor:cif-series we may differentiate term by term:
$$ h'(z) = -\sum_{n \in \mathbb{Z}} \frac{1}{(z - n)^2} . $$
Chapter 6 proved $\sum_{n \in \mathbb{Z}} (n + a)^{-2} = \pi^2/\sin^2 \pi a$ for real $a$ (@eq:res-shifted-squares). The proof uses only that $a$ is not an integer, so the formula holds for each $a \in \mathbb{C} \setminus \mathbb{Z}$. With $a = -z$ it gives $h'(z) = -\pi^2/\sin^2 \pi z$, which is the derivative of $\pi \cot \pi z$. So $\pi \cot \pi z - h(z)$ is constant on the region $\mathbb{C} \setminus \mathbb{Z}$ (@thm:hol-zero-derivative). Both functions are odd, so the constant $c$ satisfies $c = -c$, and $c = 0$.
:::

::: lean prop:ent-cotangent
:::

@fig:ent-cotangent shows the partial sums. They converge slowly: the tail $\sum_{n > N} \frac{2x}{x^2 - n^2}$ is close to $-\frac{2x}{N}$.

::: figure fig:ent-cotangent {fig=n5-ent-cotangent width=0.56}
The function $\pi \cot \pi x$ (thick) and the partial sums $\frac{1}{x} + \sum_{n=1}^{N} \frac{2x}{x^2 - n^2}$ for $N = 1$ and $4$ (thin), for $0 < x < 2$. All have poles at $0$ and $1$. At $x = 1/2$ the cotangent is $0$, and the partial sums for $N = 1$, $4$ and $20$ are $0.667$, $0.222$ and $0.049$.
:::

## Euler's product

::: theorem thm:ent-sine-product (The sine product)
For all $z \in \mathbb{C}$,
$$ \sin \pi z = \pi z \prod_{n=1}^{\infty} \Big( 1 - \frac{z^2}{n^2} \Big) , $$ {#eq:ent-sine-product}
and the partial products converge locally uniformly on $\mathbb{C}$.
:::

::: proof
Let $S(z)$ be the right side. On $|z| \le r$ the terms $g_n = -z^2/n^2$ have $\sup |g_n| = r^2/n^2$, and $\sum r^2/n^2 < \infty$. By @thm:ent-product-holomorphic the product converges locally uniformly, $S$ is entire, and its zeros are the integers, each simple. On $\mathbb{C} \setminus \mathbb{Z}$, @eq:ent-log-derivative and @eq:ent-cotangent give
$$ \frac{S'(z)}{S(z)} = \frac{1}{z} + \sum_{n=1}^{\infty} \frac{-2z/n^2}{1 - z^2/n^2} = \frac{1}{z} + \sum_{n=1}^{\infty} \frac{2z}{z^2 - n^2} = \pi \cot \pi z . $$
Let $q = S/\sin \pi z$ on $\mathbb{C} \setminus \mathbb{Z}$. Then
$$ q' = q \Big( \frac{S'}{S} - \frac{\pi \cos \pi z}{\sin \pi z} \Big) = 0 , $$
so $q$ is a constant $c$ on this region. As $z \to 0$, both $S(z)/(\pi z)$ and $\sin(\pi z)/(\pi z)$ tend to $1$, so $c = 1$. Thus $S = \sin \pi z$ off the integers, and at the integers both sides are $0$.
:::

::: lean thm:ent-sine-product
:::

## Wallis and Euler

Put $z = \frac{1}{2}$ in @eq:ent-sine-product. Since $1 - \frac{1}{4n^2} = \frac{(2n - 1)(2n + 1)}{(2n)^2}$,
$$ 1 = \frac{\pi}{2} \prod_{n=1}^{\infty} \frac{(2n - 1)(2n + 1)}{2n \cdot 2n} , \qquad \frac{\pi}{2} = \frac{2}{1} \cdot \frac{2}{3} \cdot \frac{4}{3} \cdot \frac{4}{5} \cdot \frac{6}{5} \cdot \frac{6}{7} \cdots . $$
This is Wallis's product, which N1 found from the integrals of $\sin^n x$ (@thm:wallis-product).

Euler also read off the sum of $1/n^2$. The partial product $P_N(z) = \pi z \prod_{n \le N} (1 - z^2/n^2)$ is a polynomial, and its coefficient of $z^3$ is $-\pi \sum_{n \le N} 1/n^2$. The coefficients of $P_N$ are integrals over the circle $|z| = 1$ (@eq:cif-coefficients), and $P_N \to \sin \pi z$ uniformly there. So the coefficients converge to the Taylor coefficients of $\sin \pi z = \pi z - \frac{\pi^3 z^3}{6} + \cdots$. Thus
$$ \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} , $$
the value that @prop:res-basel found by residues. The coefficient of $z^5$ gives $\sum 1/n^4 = \pi^4/90$ in the same way.

## Computing the product

The product converges, but slowly. For real $x$ that is not an integer, the factors after $N$ give
$$ \frac{\sin \pi x}{P_N(x)} = \prod_{n > N} \Big( 1 - \frac{x^2}{n^2} \Big) \approx 1 - x^2 \sum_{n > N} \frac{1}{n^2} \approx 1 - \frac{x^2}{N} . $$
So the relative error of $P_N$ is close to $x^2/N$.

::: algorithm alg:ent-sine-product (Partial products of the sine)
Input: a point $z$ and a number $N$ of factors.

1. Put $p = \pi z$.
2. For $n = 1, \dots, N$ multiply $p$ by $1 - z^2/n^2$.
3. Return $p$, and the error $|p - \sin \pi z|$.
:::

The Go function below does steps 1 and 2.

```go file=examples/N5/products/products.go region=sine
p := complex(math.Pi, 0) * z
for k := 1; k <= n; k++ {
    kk := complex(float64(k)*float64(k), 0)
    p *= 1 - z*z/kk
}
return p
```

At $z = \frac{1}{2}$ the errors for $N = 1$, $10$, $100$ and $1000$ are $0.178$, $0.0241$, $0.00249$ and $0.000250$. Each factor $10$ in $N$ gains one digit. At $z = 2.5$ and $z = 0.5 + i$, $N$ times the relative error is $6.27$ and $1.249$ for $N = 1000$, close to $|z|^2 = 6.25$ and $1.25$. The product is a tool for proofs, not for computing the sine.

::: check chk:ent-sine
1. Put $z = i$ in @eq:ent-sine-product. What is $\prod_{n \ge 1} (1 + \frac{1}{n^2})$?
2. Write $\sin z$ as a product. Which factor of the product vanishes at $z = 3\pi$?
3. How many factors does @alg:ent-sine-product need for the relative error $10^{-3}$ at $z = 3.5$?
:::
