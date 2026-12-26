---
title: Products and the reflection formula
---

Euler's integral is one description of $\Gamma$. This section gives a second one, as a limit of rational functions, which is valid on the whole domain. From it follow the main identities of $\Gamma$.

## Gauss's limit and the Weierstrass product

::: theorem thm:gz-gamma-product (Gauss's limit and the Weierstrass product) {lean="none: this library has the limit of Gauss, but not the Weierstrass product"}
For every $z \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$,
$$ \Gamma(z) = \lim_{n \to \infty} \frac{n! \, n^z}{z (z + 1) \cdots (z + n)} . $$ {#eq:gz-gauss}
The function $\frac{1}{\Gamma}$ extends to an entire function, and with Euler's constant $\gamma$,
$$ \frac{1}{\Gamma(z)} = z e^{\gamma z} \prod_{k = 1}^{\infty} \Big( 1 + \frac{z}{k} \Big) e^{-z/k} , $$ {#eq:gz-weierstrass}
where the partial products converge locally uniformly on $\mathbb{C}$.
:::

::: proof
Let $G_n(z)$ be the fraction in @eq:gz-gauss. First let $\operatorname{Re} z = x > 0$. The substitution $t = nu$ and $n$ integrations by parts give
$$ \int_0^n t^{z - 1} \Big( 1 - \frac{t}{n} \Big)^n \, dt = n^z \int_0^1 u^{z - 1} (1 - u)^n \, du = G_n(z) . $$
For $0 \le t \le n$, $0 \le e^{-t} - (1 - \frac{t}{n})^n \le \frac{t^2}{n} e^{-t}$. So $|\Gamma(z) - G_n(z)|$ is at most $\frac{\Gamma(x + 2)}{n} + \int_n^\infty t^{x - 1} e^{-t} \, dt$, which tends to $0$. This proves @eq:gz-gauss for $\operatorname{Re} z > 0$.

Now write $n^{-z} = e^{-z \ln n}$ and $H_n = \sum_{k \le n} \frac1k$. Then
$$ \frac{1}{G_n(z)} = z \, e^{z (H_n - \ln n)} \prod_{k = 1}^{n} \Big( 1 + \frac{z}{k} \Big) e^{-z/k} . $$
Fix $R > 0$. For $k \ge 2R$ and $|z| \le R$, the factor $(1 + \frac{z}{k}) e^{-z/k}$ is $e^{h_k(z)}$ with the principal logarithm $h_k(z) = \operatorname{Log}(1 + \frac zk) - \frac zk$, and $|h_k(z)| \le \frac{|z|^2}{k^2}$. By the M-test (@prop:nsp-m-test) the sum of the $h_k$ converges uniformly on $|z| \le R$, so the product of the factors with $k \ge 2R$ converges uniformly. The finitely many other factors are polynomials times exponentials. With $H_n - \ln n \to \gamma$ (@cor:euler-constant), $\frac{1}{G_n}$ converges locally uniformly on $\mathbb{C}$ to the right side $E(z)$ of @eq:gz-weierstrass. By @thm:cif-weierstrass, $E$ is entire. On $\operatorname{Re} z > 0$ we have $E \Gamma = 1$, so $E \Gamma = 1$ on the whole domain of $\Gamma$ by the identity theorem. This gives @eq:gz-weierstrass, and @eq:gz-gauss follows for all $z$.
:::

::: corollary cor:gz-gamma-no-zeros (The gamma function has no zeros)
$\Gamma(z) \ne 0$ for every $z \in \mathbb{C} \setminus \{0, -1, -2, \dots\}$. So $\frac{1}{\Gamma}$ is an [[entire-function]] whose zeros are the simple zeros $0, -1, -2, \dots$.
:::

::: proof
$E \Gamma = 1$ on the domain of $\Gamma$, so $\Gamma$ has no zeros there. The zeros of $E$ are the zeros $-k$ of the factors, and each is simple.
:::

::: lean cor:gz-gamma-no-zeros
:::

## The reflection formula

::: theorem thm:gz-reflection (Reflection formula)
For every $z \in \mathbb{C} \setminus \mathbb{Z}$,
$$ \Gamma(z) \, \Gamma(1 - z) = \frac{\pi}{\sin \pi z} . $$ {#eq:gz-reflection}
:::

::: proof
Both sides are holomorphic on the region $\mathbb{C} \setminus \mathbb{Z}$, so by the identity theorem it is enough to prove @eq:gz-reflection for $0 < z = a < 1$. By Fubini's theorem and the substitution $s = tx$ in the inner integral,
$$ \Gamma(a) \Gamma(1 - a) = \int_0^\infty \int_0^\infty t^{-a} s^{a - 1} e^{-s - t} \, ds \, dt = \int_0^\infty x^{a - 1} \int_0^\infty e^{-t(1 + x)} \, dt \, dx = \int_0^\infty \frac{x^{a - 1}}{1 + x} \, dx . $$
The last integral is $\frac{\pi}{\sin \pi a}$, by the keyhole contour of @prop:res-keyhole.
:::

::: lean thm:gz-reflection
:::

@fig:gz-reflection compares the two sides on the real line. For $z = \frac12$ the formula gives $\Gamma(\frac12)^2 = \pi$ again. With the reflection formula, $\Gamma$ on $\operatorname{Re} z < \frac12$ is known from its values on $\operatorname{Re} z > \frac12$. The program below uses this.

::: figure fig:gz-reflection {fig=n5-gz-reflection width=0.5}
The function $\frac{\pi}{\sin \pi x}$ on $-1.5 < x < 2.5$ (accent), cut at $|y| = 8$, and the products $\Gamma(x) \Gamma(1 - x)$ at the points $x = \frac{k}{10}$ that are not integers (dots). The dots lie on the curve. At $x = \frac12$ both are $\pi$.
:::

In Mathlib, @eq:gz-reflection is `Complex.Gamma_mul_Gamma_one_sub`, and @exr:gz-lean uses it.

## The duplication formula

::: theorem thm:gz-duplication (Legendre's duplication formula)
For every $z$ with $2z \notin \{0, -1, -2, \dots\}$,
$$ \Gamma(z) \, \Gamma\big( z + \tfrac12 \big) = 2^{1 - 2z} \sqrt\pi \, \Gamma(2z) . $$
:::

::: proof
Apply @eq:gz-gauss to $z$ and to $z + \frac12$ with the index $n$, and to $2z$ with the index $2n + 1$. The denominators are related by
$$ \prod_{k = 0}^{n} (z + k) \prod_{k = 0}^{n} \big( z + \tfrac12 + k \big) = 2^{-2n - 2} \prod_{k = 0}^{2n + 1} (2z + k) . $$
So the denominators cancel in the quotient, and
$$ \frac{\Gamma(z) \Gamma(z + \frac12)}{\Gamma(2z)} = \lim_{n \to \infty} \frac{(n!)^2 \, 2^{2n + 2} \, n^{1/2}}{(2n + 1)!} \Big( \frac{n}{2n + 1} \Big)^{2z} = 2^{-2z} C , $$
where $C$ is the limit of the first fraction, which does not depend on $z$. At $z = \frac12$ the left side is $\Gamma(\frac12) = \sqrt\pi$, so $C = 2\sqrt\pi$.
:::

::: lean thm:gz-duplication
:::

## The beta function

::: definition def:gz-beta (Beta function)
For $\operatorname{Re} a > 0$ and $\operatorname{Re} b > 0$ the **beta function** is
$$ B(a, b) = \int_0^1 t^{a - 1} (1 - t)^{b - 1} \, dt . $$
:::

::: lean def:gz-beta
:::

::: proposition prop:gz-beta-gamma (Beta and gamma)
For $\operatorname{Re} a > 0$ and $\operatorname{Re} b > 0$,
$$ B(a, b) = \frac{\Gamma(a) \, \Gamma(b)}{\Gamma(a + b)} . $$
:::

::: proof
Write $\Gamma(a) \Gamma(b)$ as a double integral over $(0, \infty)^2$ and substitute $s = uv$, $t = u(1 - v)$, with $u > 0$, $0 < v < 1$ and the Jacobian $u$. The integral splits into $\int_0^\infty u^{a + b - 1} e^{-u} \, du = \Gamma(a + b)$ times $B(a, b)$. @exr:gz-beta asks for the details.
:::

::: lean prop:gz-beta-gamma
:::

For $a = b = \frac12$ the proposition gives $\int_0^1 \frac{dt}{\sqrt{t(1 - t)}} = \Gamma(\frac12)^2 = \pi$.

## Stirling's formula and the computation of the gamma function

Stirling's formula of N1 (@thm:stirling) extends to complex arguments. For each $\delta > 0$, uniformly for $|\arg z| \le \pi - \delta$,
$$ \operatorname{Log} \Gamma(z) = \Big( z - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln(2\pi) + O\Big( \frac{1}{|z|} \Big) , $$
where $\operatorname{Log} \Gamma$ is the logarithm of $\Gamma$ on $\mathbb{C} \setminus (-\infty, 0]$ that is real on the positive axis. We state this without proof. It shows that $|\Gamma(x + iy)|$ falls like $\sqrt{2\pi} \, |y|^{x - 1/2} e^{-\pi |y|/2}$ as $|y| \to \infty$.

Lanczos found a series that computes $\Gamma$ to the full precision of floating point in the whole half plane $\operatorname{Re} z \ge \frac12$ [@lanczos1964]. With $g = 7$ and nine numbers $p_0, \dots, p_8$, it is
$$ \Gamma(z + 1) \approx \sqrt{2\pi} \, (z + g + \tfrac12)^{z + 1/2} e^{-(z + g + 1/2)} \Big( p_0 + \sum_{k = 1}^{8} \frac{p_k}{z + k} \Big) . $$

::: algorithm alg:gz-lanczos (The gamma function by Lanczos and reflection)
1. given $z$, not an integer $n \le 0$
2. if $\operatorname{Re} z < \frac12$
3. | return $\pi / (\sin(\pi z) \, \Gamma(1 - z))$, with step 5 for $\Gamma(1 - z)$
4. set $w = z - 1$, $x = p_0 + \sum_{k = 1}^{8} p_k / (w + k)$ and $t = w + g + \frac12$
5. return $\sqrt{2\pi} \, t^{w + 1/2} e^{-t} x$
:::

Steps 4 and 5 are the series.

```go file=examples/N5/zeta/zeta.go region=lanczos
z -= 1
x := complex(lanczos[0], 0)
for i := 1; i < len(lanczos); i++ {
    x += complex(lanczos[i], 0) / (z + complex(float64(i), 0))
}
t := z + complex(lanczosG+0.5, 0)
return complex(math.Sqrt(2*math.Pi), 0) * cmplx.Pow(t, z+0.5) * cmplx.Exp(-t) * x
```

The tests of the package check $\Gamma(n) = (n - 1)!$ for $n \le 15$ and $\Gamma(\frac12) = \sqrt\pi$ to a relative error of $10^{-13}$, the reflection formula at several points, $\Gamma(z + 1) = z \Gamma(z)$ off the real axis, and the identity $|\Gamma(\frac12 + it)|^2 = \frac{\pi}{\cosh \pi t}$ of @exr:gz-gamma-critical.

::: check chk:gz-gamma-product
1. Use @eq:gz-gauss at $z = 1$ to check that the limit is $\Gamma(1) = 1$.
2. Use the reflection formula to compute $\Gamma(\frac14) \Gamma(\frac34)$.
3. Use @prop:gz-beta-gamma to compute $\int_0^1 t^2 (1 - t)^3 \, dt$.
:::
