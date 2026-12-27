---
title: Exercises
---

::: exercise exr:hygf-arctan {level=1}
1. Let $|z| < 1$. Show from the quotient of the terms that $\frac12 \operatorname{Log} \frac{1 + z}{1 - z} = z \, F(\frac12, 1; \frac32; z^2)$. Deduce the formula for $\arctan z$ in @ex:hygf-arctan.
2. Compute $\ln 2$ from the first formula with $z = \frac13$ and four terms.
3. Use Pfaff's transformation to show, for real $x$,
$$ \arctan x = \frac{x}{1 + x^2} \sum_{n=0}^{\infty} \frac{2^{2n} (n!)^2}{(2n + 1)!} \Big( \frac{x^2}{1 + x^2} \Big)^n , $$
and compute $\arctan \frac12$ with four terms.
:::

::: exercise exr:hygf-derivative {level=1}
1. Show that $\frac{d}{dz} F(a, b; c; z) = \frac{ab}{c} F(a + 1, b + 1; c + 1; z)$ on $\mathbb{C} \setminus [1, \infty)$, and find the derivative of order $n$.
2. Write $\frac{dK}{dk}$ for the elliptic integral $K(k)$ as a value of $F$.
:::

::: exercise exr:hygf-erf {level=1}
1. Show that $\operatorname{erf} x = \frac{2x}{\sqrt\pi} \, M(\frac12, \frac32, -x^2)$ for all $x \in \mathbb{R}$.
2. Write $\int_0^x e^{t^2} \, dt$ with $M$. How does this integral behave as $x \to \infty$?
:::

::: exercise exr:hygf-incomplete {level=1}
Let $\operatorname{Re} a > 0$ and $x > 0$, and let $\gamma(a, x)$ and $\Gamma(a, x)$ be the incomplete gamma functions of @def:gmfn-incomplete.

1. Show that $\gamma(a, x) = \frac{x^a}{a} M(a, a + 1, -x) = \frac{x^a}{a} \, e^{-x} M(1, a + 1, x)$.
2. Show that $\Gamma(a, x) = x^a e^{-x} \, U(1, a + 1, x)$, and find the expansion of $\Gamma(a, x)$ as $x \to \infty$.
:::

::: exercise exr:hygf-legendre-poly {level=2}
Let $P_n$ be the Legendre polynomial of @def:frob-legendre-poly.

1. Show with the differential equation that $P_n(x) = F(-n, n + 1; 1; \frac{1 - x}{2})$.
2. Find $P_n(-1)$ with Vandermonde's sum.
3. Show that $P_n(x) = 2^{-n} \sum_{k=0}^{n} \binom nk^2 (x - 1)^k (x + 1)^{n-k}$.
:::

::: exercise exr:hygf-hermite {level=2}
Let $H_n(x) = (-1)^n e^{x^2} \frac{d^n}{dx^n} e^{-x^2}$ be the Hermite polynomials of @exr:frob-hermite-recurrence. For $n \ge 0$, show that
$$ H_{2n}(x) = (-1)^n \, \frac{(2n)!}{n!} \, M \big( -n, \tfrac12, x^2 \big) , \qquad H_{2n+1}(x) = (-1)^n \, \frac{(2n + 1)!}{n!} \, 2x \, M \big( -n, \tfrac32, x^2 \big) . $$
:::

::: exercise exr:hygf-powers {level=2}
Let $a \in \mathbb{C}$.

1. Show for all real $z$ that
$$ F \big( a, -a; \tfrac12; -z^2 \big) = \frac12 \Big( \big( \sqrt{1 + z^2} + z \big)^{2a} + \big( \sqrt{1 + z^2} - z \big)^{2a} \Big) . $$
2. Show that $F(a, -a; \frac12; \sin^2 \varphi) = \cos 2a \varphi$ for $|\varphi| < \frac\pi2$.
3. Deduce that $\cos n\varphi = F(-n, n; \frac12; \frac{1 - \cos \varphi}{2})$ for each integer $n \ge 0$ and each real $\varphi$. Which polynomial is this for $n = 3$?
:::

::: exercise exr:hygf-ellipse {level=2}
An ellipse has the semi-axes $\alpha \ge \beta > 0$ and the length $4 \alpha E(e)$, where $E(k) = \int_0^{\pi/2} \sqrt{1 - k^2 \sin^2 \varphi} \, d\varphi$ and $e^2 = 1 - \frac{\beta^2}{\alpha^2}$ (@eq:ell-legendre-k). Let $h = \frac{\alpha - \beta}{\alpha + \beta}$.

1. Show that the length is $2 \pi \alpha \, F(-\frac12, \frac12; 1; e^2)$.
2. Show that it is also $\pi (\alpha + \beta) \, F(-\frac12, -\frac12; 1; h^2)$.
3. Compute the length for $\alpha = 2$, $\beta = 1$ with four terms of the second series. What does the second formula say for $\beta \to 0$?
:::

::: exercise exr:hygf-kummer-sum {level=2}
Let $a - b + 1 \notin \{0, -1, -2, \dots\}$. The value $F(a, b; a - b + 1; -1)$ is the value of the continuation at $-1$.

1. For $\operatorname{Re} a > 0$ and $\operatorname{Re} b < 1$ show with Euler's integral that
$$ F(a, b; a - b + 1; -1) = \frac{\Gamma(a - b + 1) \, \Gamma(\frac a2 + 1)}{\Gamma(a + 1) \, \Gamma(\frac a2 - b + 1)} . $$
2. Show that for all $a$ and $b$ with $a - b + 1 \notin \{0, -1, -2, \dots\}$ the value is
$$ \frac{\sqrt\pi \; \Gamma(a - b + 1)}{2^a \, \Gamma(\frac{a + 1}{2}) \, \Gamma(\frac a2 - b + 1)} . $$ {#eq:hygf-kummer-sum}
3. Find $\sum_{k=0}^{n} (-1)^k \binom nk^2$.
:::

::: exercise exr:hygf-gauss-second {level=2}
Let $\frac{a + b + 1}{2} \notin \{0, -1, -2, \dots\}$.

1. Use Pfaff's transformation and @eq:hygf-kummer-sum to show
$$ F \Big( a, b; \frac{a + b + 1}{2}; \frac12 \Big) = \frac{\sqrt\pi \; \Gamma(\frac{a + b + 1}{2})}{\Gamma(\frac{a + 1}{2}) \, \Gamma(\frac{b + 1}{2})} . $$
2. Find $K(\frac{1}{\sqrt2})$ in this way.
:::

::: exercise exr:hygf-binomial {level=2}
Let $m, n, r \ge 0$ be integers. Show that
$$ \sum_{k=0}^{n} (-1)^k \binom nk \binom{m + k}{r} = (-1)^n \binom{m}{r - n} , $$
where $\binom{m}{j} = 0$ for $j < 0$. Take care of the case $m < r$, in which the first term is 0.
:::

::: exercise exr:hygf-wronskian {level=2}
Let $\operatorname{Re} a > 0$ and $c \notin \{0, -1, -2, \dots\}$. We write $M = M(a, c, z)$ and $U = U(a, c, z)$ for $\operatorname{Re} z > 0$.

1. Show that $U'(a, c, z) = -a \, U(a + 1, c + 1, z)$, and find $M'$.
2. Show that $M U' - M' U = -\frac{\Gamma(c)}{\Gamma(a)} \, z^{-c} e^z$.
3. Let $w$ be a solution of @eq:hygf-kummer-equation on $(0, \infty)$ with $e^{-x} x^{c-a} w(x) \to 0$ as $x \to \infty$. Show that $w$ is a multiple of $U$.
:::

::: exercise exr:hygf-legendre-relation {level=3}
For $0 < k < 1$ let $k' = \sqrt{1 - k^2}$, and let $E(k)$ be the integral of @exr:hygf-ellipse. Prove Legendre's relation
$$ E(k) \, K(k') + E(k') \, K(k) - K(k) \, K(k') = \frac\pi2 . $$

1. Show that $\frac{dE}{dk} = \frac{E - K}{k}$ and $\frac{dK}{dk} = \frac{E - k'^2 K}{k k'^2}$.
2. Show that the derivative of the left side is 0.
3. Find the constant from the limit $k \to 0$.
4. Compute $E(\frac{1}{\sqrt2})$ from $K(\frac{1}{\sqrt2}) = 1.8540746773$.

@exr:ell-legendre has another form of this relation, with a proof by a contour integral.
:::

::: exercise exr:hygf-cubes {level=3}
For integers $a, b, c \ge 0$ and $k \in \mathbb{Z}$ let
$$ T_c(k) = \frac{(-1)^k}{(a + k)! \, (a - k)! \, (b + k)! \, (b - k)! \, (c + k)! \, (c - k)!} , $$
where $\frac{1}{m!} = 0$ for each integer $m < 0$. Only finitely many $T_c(k)$ are not 0.

1. Let $C = c + 1$ and $G(k) = -\frac12 (a + k)(b + k)(C + k) \, T_C(k)$. Show that
$$ C (a + C)(b + C) \, T_C(k) - (a + b + C) \, T_c(k) = G(k + 1) - G(k) . $$
2. Deduce that $\sum_k T_c(k) = \frac{(a + b + c)!}{a! \, b! \, c! \, (a + b)! \, (b + c)! \, (c + a)!}$.
3. Deduce that $\sum_{k=0}^{2n} (-1)^k \binom{2n}{k}^3 = (-1)^n \, \frac{(3n)!}{(n!)^3}$ for $n \ge 0$.
:::

::: exercise exr:hygf-triangle {level=3}
Let $\lambda, \mu, \nu > 0$ with $\lambda + \mu + \nu < 1$. Put $b = \frac12 (1 - \lambda - \mu - \nu)$, $a = b + \nu$ and $c = 1 - \lambda$. Let $\mathbb{H}$ be the open upper half-plane, and let
$$ f(z) = F(a, b; c; z) , \qquad g(z) = z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z) , \qquad s(z) = \frac{g(z)}{f(z)} . $$
Show that $s$ maps $\mathbb{H}$ one to one onto the interior of a triangle. Its sides are two segments and an arc of a circle, and its angles are $\pi \lambda$, $\pi \mu$ and $\pi \nu$ at the points $s(0)$, $s(1)$ and $s(\infty)$.

1. Show that $c - a - b = \mu$, that $f$ has no zero in $\mathbb{H}$, and that $f$ and $g$ have continuous limits at each real point. The limits of $f$ are not 0. Show that $s$ has a limit at infinity.
2. Show that $f g' - f' g = (1 - c) \, z^{-c} (1 - z)^{c - a - b - 1}$. What are the images of $(-\infty, 0)$ and $(0, 1)$?
3. Show that the image of $(1, \infty)$ is an arc of a circle. By which angle does its tangent turn?
4. Complete the proof with the argument principle.
:::

::: exercise exr:hygf-apery {level=4 source=apery1979}
Apéry's proof that $\zeta(3)$ is irrational uses the integers $u_n = \sum_{k=0}^{n} \binom nk^2 \binom{n + k}{k}^2$.

1. Write $u_n$ as a value of a ${}_4F_3$ at 1.
2. Let $\lambda(n, k) = \binom nk^2 \binom{n + k}{k}^2$, with $\lambda(n, k) = 0$ for $k < 0$ and for $k > n$. Let $B(n, k) = 4 (2n + 1) \big( k (2k + 1) - (2n + 1)^2 \big) \lambda(n, k)$. For $n \ge 1$ and $0 \le k \le n + 1$ prove
$$ (n + 1)^3 \lambda(n + 1, k) - (34 n^3 + 51 n^2 + 27 n + 5) \, \lambda(n, k) + n^3 \lambda(n - 1, k) = B(n, k) - B(n, k - 1) . $$
3. Deduce the recurrence $(n + 1)^3 u_{n+1} - (34 n^3 + 51 n^2 + 27 n + 5) \, u_n + n^3 u_{n-1} = 0$ for $n \ge 1$, and compute $u_4$ from $u_0 = 1$ and $u_1 = 5$.
4. Show that $\frac{u_{n+1}}{u_n} \to (1 + \sqrt2)^4$ as $n \to \infty$.
:::

::: exercise exr:hygf-circle {level=2 compute=true}
Let $a = \frac12$, $b = \frac13$, $c = \frac54$ and $z = e^{i \varphi}$ with $0 < \varphi \le \pi$.

1. What are the absolute values of the six arguments of @sec:hygf-saalschutz? For which $\varphi$ is one of them less than 1?
2. Write a program that computes $F(a, b; c; e^{i \varphi})$ for $\varphi = 15^\circ, 60^\circ, 90^\circ, 120^\circ, 180^\circ$, and compare it with Euler's integral.
3. The series converges on the circle $|z| = 1$ too. How many terms does it need for an error of $10^{-10}$, roughly?
:::

::: exercise exr:hygf-lean {level=2 lean=true}
If $a = -n$ with an integer $n \ge 0$, then $F$ is a polynomial, and one can differentiate it term by term in any field of characteristic 0. Define the coefficient $u_k(a, b, c) = \frac{(a)_k (b)_k}{(c)_k \, k!}$ in Lean with `ascPochhammer`, and prove
$$ \frac{d}{dX} \sum_{k=0}^{n} u_k(a, b, c) \, X^k = \frac{ab}{c} \sum_{k=0}^{n-1} u_k(a + 1, b + 1, c + 1) \, X^k . $$
Then show that $u_k(-n, b, c) = 0$ for $k > n$.
:::

## Talk about it

- Two programs print different values for "K(0.5)". Neither of them has a bug. What is the reason, and how do you find out which convention a program uses?
- A friend asks why anybody needs a function with three parameters if a computer can integrate everything. Which three facts of this chapter would you show?
- The theorem of Pfaff and Saalschütz came from comparing coefficients in one line. Which other identity of this chapter gives a new sum in this way?
