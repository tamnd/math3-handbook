---
title: Hadamard's factorization theorem
---

The factor $e^{g}$ in the Weierstrass theorem can be any entire function without zeros. For functions of finite order Hadamard showed that $g$ is a polynomial, and that the product can be taken with one fixed elementary factor. Then the zeros fix the function up to finitely many constants.

## Genus

::: definition def:ent-genus (Genus)
Let $a_1, a_2, \dots$ be nonzero complex numbers with $|a_n| \to \infty$ and a finite exponent of convergence. The [genus]{.idx} of the sequence is the least integer $p \ge 0$ with $\sum_n |a_n|^{-(p + 1)} < \infty$. The product $\prod_n E_p(z/a_n)$ for this $p$ is the [canonical product]{.idx} of the sequence.
:::

::: lean def:ent-genus
:::

By @thm:ent-weierstrass with all $p_n = p$, the canonical product converges and is entire. If $\lambda$ is the exponent of convergence, then $p \le \lambda \le p + 1$. The zeros of $\sin \pi z$ other than $0$ have the genus $1$, and those of $\cos \sqrt{z}$ have the genus $0$.

## The theorem

::: theorem thm:ent-hadamard (Hadamard's factorization theorem) {lean="none: the factorization theorem of Hadamard is not in Mathlib; the proof is long"}
Let $f$ be entire of finite order $\rho$, with a zero of order $m \ge 0$ at $0$ and the other zeros $a_1, a_2, \dots$, repeated by their orders. Let $p$ be the integer with $p \le \rho < p + 1$. Then $\sum_n |a_n|^{-(p + 1)} < \infty$, and
$$ f(z) = z^m e^{g(z)} \prod_{n} E_p \Big( \frac{z}{a_n} \Big) $$ {#eq:ent-hadamard}
with a polynomial $g$ of degree at most $p$.
:::

::: proof
Let $f_0(z) = f(z)/z^m$. It is entire with $f_0(0) \ne 0$. On $|z| = r \ge 1$ we have $|f_0| \le |f|$, so $f_0$ satisfies the same bounds $M(r) \le e^{r^{\lambda}}$. Fix $\lambda$ with $\rho < \lambda < p + 1$. By @prop:ent-zero-count, $\sum |a_n|^{-(p + 1)} < \infty$ and $n(R) \le R^{\lambda}$ for large $R$. By @thm:ent-weierstrass with $p_n = p$, we have $f_0 = e^{g} P$ with $P = \prod E_p(z/a_n)$ and $g$ entire.

Step 1. From the proof of @prop:ent-elementary-bound, $E_p'(w)/E_p(w) = -w^p/(1 - w)$. So @eq:ent-log-derivative gives, off the zeros,
$$ \frac{f_0'}{f_0}(z) = g'(z) + \sum_n \frac{(z/a_n)^p}{z - a_n} . $$
Each term is $\frac{1}{z - a_n}$ plus a polynomial of degree less than $p$. Differentiate $p$ times, term by term (@cor:cif-series):
$$ \Big( \frac{f_0'}{f_0} \Big)^{(p)}(z) = g^{(p + 1)}(z) + (-1)^p p! \sum_n \frac{1}{(z - a_n)^{p + 1}} . $$ {#eq:ent-hadamard-product}

Step 2. Fix $R$ with no zero on $|z| = R$, and let $\beta_a(z) = \frac{R(z - a)}{R^2 - \bar a z}$ as in @sec:ent-jensen. As in the proof of @thm:ent-jensen, $F = f_0 / \prod_{|a_n| < R} \beta_{a_n}$ has no zeros on a disc $D(0, R')$ with $R' > R$, and $|F| = |f_0|$ on $|z| = R$. Write $F = e^{H}$ there. Schwarz's formula (@prop:harm-schwarz-formula) for $H(Rz)$ gives, for $|z| < R$,
$$ H(z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{Re^{it} + z}{Re^{it} - z} \log |f_0(Re^{it})| \, dt + i \operatorname{Im} H(0) . $$
We differentiate $p + 1$ times under the integral (@prop:cif-integral-holomorphic). On the other side, $H' = F'/F$ is $f_0'/f_0$ minus the sum of $\beta_a'/\beta_a = \frac{1}{z - a} + \frac{\bar a}{R^2 - \bar a z}$ over $|a_n| < R$. With @eq:ent-hadamard-product this gives
$$ \begin{aligned} g^{(p + 1)}(z) = {} & - (-1)^p p! \sum_{|a_n| > R} \frac{1}{(z - a_n)^{p + 1}} + p! \sum_{|a_n| < R} \frac{\bar a_n^{\, p + 1}}{(R^2 - \bar a_n z)^{p + 1}} \\ & + \frac{(p + 1)!}{\pi} \int_0^{2\pi} \frac{Re^{it}}{(Re^{it} - z)^{p + 2}} \log |f_0(Re^{it})| \, dt . \end{aligned} $$

Step 3. Fix $z$, and let $R \to \infty$ through values with no zero on $|z| = R$. Take $R \ge 2|z|$. The first sum is the tail of a convergent series, since $|z - a_n| \ge |a_n|/2$ for $|a_n| \ge 2|z|$. In the second sum, $|R^2 - \bar a_n z| \ge R^2/2$ and $|a_n| < R$, so each term is at most $(2/R)^{p+1}$. There are $n(R) \le R^{\lambda}$ terms, and their total is at most $2^{p+1} R^{\lambda - p - 1} \to 0$. In the integral, the fraction is at most $2^{p + 2} R^{-(p + 1)}$. Write $u = \log |f_0(Re^{it})|$ and $u^+ = \max(u, 0)$. Then $|u| = 2u^+ - u$, the integral of $u^+$ is at most $2\pi R^{\lambda}$, and $-\int u \, dt \le -2\pi \log |f_0(0)|$ by @eq:ent-jensen. So
$$ \int_0^{2\pi} |u| \, dt \le 4\pi R^{\lambda} - 2\pi \log |f_0(0)| , $$
and the integral term is at most a constant times $R^{\lambda - p - 1} \to 0$. Thus $g^{(p + 1)}(z) = 0$ for every $z$, and $g$ is a polynomial of degree at most $p$.
:::

**Hadamard's factorization theorem** turns questions on $f$ into questions on its zeros and a polynomial. The integer $p$ is at most $\rho$, so the degree of $g$ is at most $\rho$ too. @exr:ent-hadamard-borel gives a second proof, with a lemma of Borel and Carathéodory in place of Schwarz's formula.

## Consequences

The sine is a first example. The function $\sin \pi z$ has the order $1$ by @prop:ent-order-examples, and simple zeros at the integers. Here $p = 1$, so
$$ \sin \pi z = z e^{az + b} \prod_{n \ne 0} \Big( 1 - \frac{z}{n} \Big) e^{z/n} = z e^{az + b} \prod_{n \ge 1} \Big( 1 - \frac{z^2}{n^2} \Big) . $$
The sine and $z \prod (1 - z^2/n^2)$ are odd, so $e^{az + b}$ is even, and $a = 0$. As $z \to 0$, the quotient by $z$ tends to $\pi$ on the left and to $e^{b}$ on the right. This is a second proof of @thm:ent-sine-product.

For $\cos \sqrt{z}$ the order is $\frac{1}{2}$ and $p = 0$. The zeros are $a_k = ((k - \frac{1}{2})\pi)^2$ for $k \ge 1$, and the value at $0$ is $1$, so
$$ \cos \sqrt{z} = \prod_{k = 1}^{\infty} \Big( 1 - \frac{4z}{(2k - 1)^2 \pi^2} \Big) . $$
@fig:ent-hadamard shows the function and its zeros on the positive axis. On the negative axis $\cos \sqrt{z} = \cosh \sqrt{|z|}$ has no zeros.

::: figure fig:ent-hadamard {fig=n5-ent-hadamard width=0.56}
The function $\cos \sqrt{x}$ for $-3 \le x \le 130$, a function of order $\frac{1}{2}$. Its zeros on the positive axis are $((k - \frac{1}{2})\pi)^2$: $2.47$, $22.2$, $61.7$ and $120.9$ in this range. They grow like $k^2$, so $n(r)$ is close to $\sqrt{r}/\pi$, and $\sum_k a_k^{-s} < \infty$ exactly for $s > \frac{1}{2}$.
:::

A polynomial $g$ of degree $d$ gives $e^{g}$ of order $d$, an integer. So a function of finite order with finitely many zeros has an integer order. This gives the following.

::: corollary cor:ent-noninteger-order (Functions of order that is not an integer) {lean="none: rests on thm:ent-hadamard"}
An entire function of finite order $\rho$ that is not an integer has infinitely many zeros. It takes every value $w \in \mathbb{C}$ infinitely often.
:::

The proof is @exr:ent-noninteger-proof. The function $\cos \sqrt{z}$ is an example. For integer orders the corollary fails: $e^{z}$ has the order $1$ and omits the value $0$.

A function of finite order without zeros is $e^{g}$ with a polynomial $g$, by @eq:ent-hadamard with no product. This gives Picard's little theorem for functions of finite order: a nonconstant entire function of finite order omits at most one value. @exr:laur-little-picard of Chapter 5 carries out the proof.

::: check chk:ent-hadamard
1. Write $\cos \pi z$ in the form @eq:ent-hadamard. What are $m$, $p$ and $g$?
2. An entire function of order $\frac{3}{2}$ has no zeros. Why is this impossible?
3. Let $f$ be entire of order $1$, with $f(0) = 1$ and no zeros. What can $f$ be?
:::
