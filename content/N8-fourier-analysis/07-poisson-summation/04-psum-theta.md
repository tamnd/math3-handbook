---
title: The theta function
---

N5 used the [[theta-function|theta function]] $\theta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t}$ (@def:gz-theta) to continue the zeta function, and took its transformation law @prop:gz-theta from an exercise. In this volume $\theta$ is an angle, so we write the same function with another form of the letter:
$$ \vartheta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t} = 1 + 2 \sum_{n=1}^{\infty} e^{-\pi n^2 t} \qquad (t > 0) . $$ {#eq:psum-theta-def}

::: theorem thm:psum-theta (Transformation law of the theta function)
For every $t > 0$,
$$ \vartheta\Big( \frac1t \Big) = \sqrt t \; \vartheta(t) . $$ {#eq:psum-theta}
:::

::: proof
Let $f(x) = e^{-\pi x^2/t}$, a Schwartz function. By @thm:ftr-gaussian with $\delta = \frac1t$, $\hat f(\xi) = \sqrt t \, e^{-\pi t \xi^2}$. The formula @eq:psum-poisson-zero says that $\sum_n e^{-\pi n^2/t} = \sqrt t \, \sum_k e^{-\pi t k^2}$.
:::

::: lean thm:psum-theta
:::

This proves @prop:gz-theta. The proof in @exr:gz-theta-proof was this argument for one function.

For $t \to \infty$, $\vartheta(t) \to 1$ exponentially fast. For small $t$ the law gives $\vartheta(t) = t^{-1/2} \vartheta(\frac1t)$, so $\vartheta(t) - t^{-1/2}$ is about $2 t^{-1/2} e^{-\pi/t}$. At $t = 0.1$ this difference is $1.4 \cdot 10^{-13}$. @fig:psum-theta shows both ends.

::: figure fig:psum-theta {fig=n8-psum-theta width=0.85}
The theta function $\vartheta(t)$ (solid) and $\vartheta(\frac1t) = \sqrt t \, \vartheta(t)$ (dashed) for $0 < t \le 4$. They meet at the fixed point $t = 1$, at the height $\vartheta(1) = 1.0864$. For $t < \frac12$ the solid curve is close to $t^{-1/2}$, and for $t > 2$ it is close to $1$.
:::

At the fixed point $t = 1$ the law says nothing about the value, but it fixes the slope: $\vartheta'(1) = -\frac14 \vartheta(1)$ (@exr:psum-theta-hermite). The value itself is known in closed form:
$$ \vartheta(1) = \frac{\pi^{1/4}}{\Gamma(3/4)} = 1.0864348\ldots $$ {#eq:psum-theta-one}
We state this without proof. It follows from the formula $\vartheta(1)^2 = \frac{2K}{\pi}$ of Jacobi, where $K = \int_0^{\pi/2} (1 - \frac12 \sin^2 \varphi)^{-1/2} d\varphi$ is an elliptic integral whose value is known through the gamma function [@jacobi1829; @olver2026, Chapters 19 and 20].

## Computing theta

The law reduces every $t > 0$ to a number that is at least $1$. There the terms with $|n| \ge 4$ add less than $3 \cdot 10^{-22}$.

::: algorithm alg:psum-theta (The theta function by the faster sum)
1. input: a number $t > 0$.
2. If $t < 1$, compute $\vartheta(\frac1t)$ by the steps below and return $t^{-1/2} \vartheta(\frac1t)$.
3. Set $s = 0$, and for $n = 1, 2, \dots$ compute $a = e^{-\pi n^2 t}$. Stop when $a < 10^{-17}$; otherwise add $a$ to $s$.
4. output: $1 + 2s$.
:::

```go file=examples/N8/poisson/poisson.go region=theta
if t < 1 {
    return Theta(1/t) / math.Sqrt(t)
}
s := 0.0
for n := 1.0; ; n++ {
    a := math.Exp(-math.Pi * n * n * t)
    if a < 1e-17 {
        return 1 + 2*s
    }
    s += a
}
```

At $t = 0.01$ the program computes $10 \, \vartheta(100)$. Here $e^{-100\pi}$ is below $10^{-136}$, so the answer is $10.0000000$ from the term $n = 0$. The defining series needs $|n| \le 26$, that is $53$ terms, for ten digits (@exr:psum-theta-compute).

## Jacobi's theta function of two variables

The formula @eq:psum-poisson at a general $x$ gives more, and the Gaussian allows complex parameters. For $x \in \mathbb{C}$ and $\operatorname{Re} z > 0$ let
$$ \vartheta(x, z) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 z} e^{2\pi i n x} . $$ {#eq:psum-theta-two}
So $\vartheta(0, t) = \vartheta(t)$, and we also write $\vartheta(z) = \vartheta(0, z)$ for complex $z$. The heat kernel is $H_t(\theta) = \vartheta(\frac{\theta}{2\pi}, \frac t\pi)$. For $|x| \le R$ and $\operatorname{Re} z \ge \sigma > 0$ the terms are at most $e^{-\pi\sigma n^2 + 2\pi R|n|}$, and these have a finite sum. So $\vartheta(x, z)$ is continuous, and holomorphic in each variable. The square root $\sqrt z$ is the one with positive real part, holomorphic on $\operatorname{Re} z > 0$.

::: proposition prop:psum-theta-two (Transformation in two variables)
Let $x \in \mathbb{C}$ and $\operatorname{Re} z > 0$. Then
$$ \sum_{n \in \mathbb{Z}} e^{-\pi z (x + n)^2} = \frac{1}{\sqrt z} \sum_{k \in \mathbb{Z}} e^{-\pi k^2/z} e^{2\pi i k x} , $$ {#eq:psum-theta-shift}
that is, $\vartheta(x, \frac1z) = \sqrt z \; e^{-\pi z x^2} \, \vartheta(izx, z)$. In particular $\vartheta(\frac1z) = \sqrt z \, \vartheta(z)$.
:::

::: proof
For $z > 0$ and real $x$ this is @eq:psum-poisson for the function $e^{-\pi z x^2}$, with the transform $z^{-1/2} e^{-\pi\xi^2/z}$.

Fix a real $x$. Both sides are holomorphic in $z$ on the half-plane $\operatorname{Re} z > 0$: there $\operatorname{Re} \frac1z = \frac{\operatorname{Re} z}{|z|^2} > 0$, and both series converge uniformly on compact sets. They agree on the positive real axis, so by the identity theorem (@thm:cif-identity) they agree on the half-plane.

Now fix $z$. Both sides are entire functions of $x$, and they agree for real $x$. By the identity theorem they agree for all $x \in \mathbb{C}$.

The right side of @eq:psum-theta-shift is $z^{-1/2} \vartheta(x, \frac1z)$. On the left, $(x + n)^2 = x^2 + 2nx + n^2$, and $-2\pi z n x = 2\pi i n (izx)$. So the left side is $e^{-\pi z x^2} \vartheta(izx, z)$.
:::

::: lean prop:psum-theta-two
:::

For real $x$ and $z = \frac{\pi}{t}$, @eq:psum-theta-shift is @eq:psum-heat again. The function has the period $1$ in $x$. A shift by $iz$ gives $\vartheta(x + iz, z) = e^{\pi z - 2\pi i x} \vartheta(x, z)$, since $-\pi n^2 z - 2\pi n z = -\pi (n + 1)^2 z + \pi z$. Jacobi built the elliptic functions of N5 Chapter 13 from such functions.

::: check chk:psum-theta
1. Compute $\vartheta(4)$ to six decimals, and deduce $\vartheta(\frac14)$.
2. Which $f$ and which $x$ in @eq:psum-poisson give $\sum_n (-1)^n e^{-\pi n^2 t} = t^{-1/2} \sum_k e^{-\pi (k + 1/2)^2/t}$?
3. Show that $\vartheta(z + 2i) = \vartheta(z)$ for $\operatorname{Re} z > 0$.
:::
