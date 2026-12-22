---
title: Exercises
---

::: exercise exr:ent-products-converge {level=1}
Decide which products converge, and find the value when you can.

1. $\prod_{n \ge 2} \frac{n^3 - 1}{n^3 + 1}$. Hint: factor $n^3 \pm 1$ and look for telescoping.
2. $\prod_{n \ge 1} \big( 1 + \frac{i}{n} \big)$. Hint: look at the moduli and at the arguments of the partial products.
3. $\prod_{n \ge 2} \big( 1 + \frac{(-1)^n}{\sqrt{n}} \big)$, although $\sum (-1)^n/\sqrt{n}$ converges. Hint: pair the factors for $n = 2k$ and $n = 2k + 1$.
:::

::: exercise exr:ent-zeros-order {level=1}
Find the zeros with their orders, the order of the function, and the exponent of convergence of the zeros.

1. $e^{z} - 1$.
2. $\sin(z^2)$.
3. $\cosh \sqrt{z} = \sum_{n \ge 0} \frac{z^n}{(2n)!}$.
4. $\prod_{n \ge 1} (1 - z/2^n)$. Show that $\log M(r) \le C (\log r)^2$ for large $r$.
:::

::: exercise exr:ent-jensen-polynomial {level=1}
Let $p(z) = z^2 - 3z + 2$. Compute both sides of @eq:ent-jensen for $r = \frac{3}{2}$ and for $r = 3$. Use the fact that the mean of $\log |z - a|$ over $|z| = r$ is $\log \max(r, |a|)$, and prove this fact from @eq:ent-jensen with one zero.
:::

::: exercise exr:ent-dyadic {level=2}
Show that for $|z| < 1$
$$ \prod_{n = 0}^{\infty} \big( 1 + z^{2^n} \big) = \frac{1}{1 - z} . $$
Hint: multiply the partial product by $1 - z$. Which fact on the binary digits of integers does the formula express?
:::

::: exercise exr:ent-cos-product {level=2}
1. Use $\sin 2\pi z = 2 \sin \pi z \cos \pi z$ and @eq:ent-sine-product to show that
$$ \cos \pi z = \prod_{k=1}^{\infty} \Big( 1 - \frac{4z^2}{(2k - 1)^2} \Big) . $$
2. Deduce $\sum_{k \ge 1} \frac{1}{(2k - 1)^2} = \frac{\pi^2}{8}$ from the coefficient of $z^2$.
3. Take the logarithmic derivative to find the partial fractions of $\pi \tan \pi z$.
:::

::: exercise exr:ent-order-sum-product {level=2}
Let $f$ and $g$ be entire of the orders $\rho_f$ and $\rho_g$.

1. Show that $fg$ and $f + g$ have the order at most $\max(\rho_f, \rho_g)$.
2. Show that $f + g$ has the order $\max(\rho_f, \rho_g)$ when $\rho_f \ne \rho_g$.
3. Show that the order of $f'$ is the order of $f$. Hint: use Cauchy's estimates on a circle of radius $r + 1$, and $f(z) = f(0) + \int_0^z f'$.
4. Give $f$ and $g$ of order $1$ with $f + g$ of order $0$.
:::

::: exercise exr:ent-blaschke-two {level=2}
1. Find the Blaschke product $B$ of degree $2$ with the zeros $\frac{1}{2}$ and $-\frac{1}{2}$ and $B(0) > 0$.
2. Show that $B(z) = \varphi(z^2)$ for an automorphism $\varphi$ of the disc, and find $\varphi$.
3. Find the points of $\mathbb{D}$ where $B$ takes a value only once, counted without order. Check @cor:ent-finite-blaschke there.
:::

::: exercise exr:ent-sinh-product {level=2}
1. Put $z = i$ in @eq:ent-sine-product to find $\prod_{n \ge 1} (1 + \frac{1}{n^2})$.
2. Put $z = ix$ with $x$ real, take logarithms, and differentiate to find $\sum_{n \ge 1} \frac{1}{n^2 + x^2}$.
3. Find the limit of this sum as $x \to 0$, and compare it with $\sum 1/n^2$.
:::

::: exercise exr:ent-gamma-preview {level=2}
Let $G(z) = z \prod_{n \ge 1} (1 + \frac{z}{n}) e^{-z/n}$.

1. Show that $G$ is entire of genus $1$, with simple zeros at $0, -1, -2, \dots$.
2. Show that $G(z) G(-z) = -\frac{z \sin \pi z}{\pi}$.
3. Show that $\frac{G(z - 1)}{(z - 1) G(z)}$ extends to an entire function without zeros. Chapter 12 shows that it is the constant $e^{\gamma}$, where $\gamma$ is Euler's constant.
:::

::: exercise exr:ent-compute-sine {level=2 compute=true}
Use @alg:ent-sine-product, in Go or in another language.

1. Compute $P_N(z)$ and the error $|P_N(z) - \sin \pi z|$ for $z = 0.5$, $2.5$ and $0.5 + i$ and $N = 10$, $100$, $1000$ and $10^4$.
2. Check that $N$ times the relative error is close to $|z|^2$.
3. The product of the factors for $n > N$ is close to $e^{-z^2/N}$. Use this to correct $P_N$, and find the new errors.
:::

::: exercise exr:ent-lean-euler {level=2 lean=true}
Mathlib states the sine product as `Complex.tendsto_euler_sin_prod`: for each complex $z$ the partial products $\pi z \prod_{j < n} (1 - z^2/(j + 1)^2)$ tend to $\sin \pi z$. State this in Lean for a general $z$. Then deduce that at $z = \frac{1}{2}$ the partial products tend to $1$.
:::

::: lean exr:ent-lean-euler
:::

::: exercise exr:ent-weierstrass-proof {level=3}
This exercise looks at the choice of the $p_n$ in @thm:ent-weierstrass.

1. Let $\sum_n |a_n|^{-(p + 1)} < \infty$ for an integer $p \ge 0$. Show that the constant choice $p_n = p$ satisfies @eq:ent-weierstrass-condition.
2. Let $a_n = \log(n + 1)$. Show that no constant $p$ satisfies @eq:ent-weierstrass-condition, and that $p_n = n - 1$ does.
3. Build an entire function that has a zero of order $n$ at each point $\sqrt{n}$, for $n \ge 1$, and no other zeros. Which constant $p$ can you use?
:::

::: exercise exr:ent-mittag-leffler-proof {level=3}
Let $\Lambda = \{ m + ni : m, n \in \mathbb{Z} \}$.

1. Show that $\sum_{\omega \in \Lambda, \, \omega \ne 0} |\omega|^{-s} < \infty$ exactly when $s > 2$. Hint: there are $8k$ points of $\Lambda$ with $\max(|m|, |n|) = k$.
2. Show that
$$ \wp(z) = \frac{1}{z^2} + \sum_{\omega \ne 0} \Big( \frac{1}{(z - \omega)^2} - \frac{1}{\omega^2} \Big) $$
converges locally uniformly on $\mathbb{C} \setminus \Lambda$, and is meromorphic with a double pole at each point of $\Lambda$. Which polynomials $q_n$ of @thm:ent-mittag-leffler does this series use?
3. Show that the series without the terms $-\frac{1}{\omega^2}$ does not converge absolutely.
:::

::: exercise exr:ent-jensen-proof {level=3}
1. Show that $\int_0^{2\pi} \log |1 - e^{it}| \, dt = 0$. Hint: apply @eq:ent-jensen to $1 - z$ on the circle $|z| = r < 1$, and let $r \to 1$ with a bound on $\log|1 - re^{it}|$ near $t = 0$.
2. Deduce that @eq:ent-jensen holds when $f$ has zeros on the circle $|z| = r$, where the integral converges as an improper integral.
3. Give a second proof of @thm:ent-jensen for polynomials, from part 1 and the factorization $f(z) = c \prod (z - a_k)$.
:::

::: exercise exr:ent-noninteger-proof {level=3}
1. Let $P$ be a nonzero polynomial and $g$ a polynomial of degree $d$. Show that $P e^{g}$ has the order $d$.
2. Prove @cor:ent-noninteger-order from @thm:ent-hadamard. Apply the first statement to $f - w$.
3. Find all solutions of $\cos \sqrt{z} = 2$, and check that there are infinitely many.
:::

::: exercise exr:ent-hadamard-borel {level=4 source=titchmarsh1939}
This exercise outlines the proof of @thm:ent-hadamard in Titchmarsh's book.

1. Prove the lemma of Borel and Carathéodory. Let $g$ be holomorphic on a neighbourhood of $\bar D(0, R)$ and $A(R) = \max_{|z| = R} \operatorname{Re} g(z)$. Then for $r < R$
$$ \max_{|z| = r} |g(z)| \le \frac{2r}{R - r} A(R) + \frac{R + r}{R - r} |g(0)| . $$
Hint: apply @prop:harm-schwarz-formula, or the Schwarz lemma to $(g - g(0)) / (2A - g)$ when $g(0) = 0$.
2. Let $P$ be the canonical product of the zeros of an entire function of order $\rho$. Show that $\log |P(z)| \ge -|z|^{\rho + \varepsilon}$ for $|z| = r$ on a sequence of radii $r \to \infty$.
3. Apply part 1 to $g = \log(f/P)$ to show that $|g(z)| \le C r^{\rho + \varepsilon}$ on these circles, and conclude with Cauchy's estimates.
:::

::: exercise exr:ent-quotient-region {level=4 source=weierstrass1876}
Let $U$ be a bounded region and $f$ meromorphic on $U$. This exercise shows that $f = g/h$ with $g$ and $h$ holomorphic on $U$. The result holds for every region, and the general case reduces to this one.

1. Let $b_1, b_2, \dots$ be the poles of $f$, each repeated by its order. For each $n$ take a point $c_n \in \mathbb{C} \setminus U$ closest to $b_n$. Show that $|b_n - c_n| \to 0$ when there are infinitely many poles.
2. Show that the product $\prod_n E_n \big( \frac{b_n - c_n}{z - c_n} \big)$ converges locally uniformly on $U$, and that its zeros are the poles of $f$, with their orders.
3. Conclude as in @thm:ent-quotient.
:::
