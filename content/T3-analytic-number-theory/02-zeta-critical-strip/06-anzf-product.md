---
title: The product over the zeros
---

A polynomial is known from its zeros, up to a constant. Is $\zeta$ known from its zeros too? N5 has the tool. Hadamard's theorem writes an entire function of finite order as a product over its zeros. The function $\zeta$ has a pole at $1$, and its trivial zeros belong to the gamma factor. We first remove both.

## Riemann's xi function

**Riemann's xi function** is
$$ \xi(s) = \tfrac12 s (s - 1) \, \pi^{-s/2} \, \Gamma\Big( \frac s2 \Big) \zeta(s) = (s - 1) \, \pi^{-s/2} \, \Gamma\Big( \frac s2 + 1 \Big) \zeta(s) . $$ {#eq:anzf-xi}
By @thm:gz-functional-equation the two poles of $\pi^{-s/2} \Gamma(\frac s2) \zeta(s)$ are simple and lie at $0$ and $1$. So $\xi$ is entire, and $\xi(s) = \xi(1 - s)$. The second form gives $\xi(0) = -\zeta(0) = \frac12$. The function is real on the real axis, and also on the critical line, where $\overline{\xi(s)} = \xi(\bar s) = \xi(1 - s) = \xi(s)$. The gamma factor has no zeros, and it cancels the trivial zeros. So the zeros of $\xi$ are the nontrivial zeros of $\zeta$, with the same orders.

::: lemma lem:anzf-xi-order (Order of xi)
There is a constant $C$ with $|\xi(s)| \le e^{C|s| \log|s|}$ for $|s| \ge 2$, and $\frac{\log \xi(\sigma)}{\sigma} \to \infty$ as $\sigma \to \infty$. So $\xi$ has order $1$.
:::

::: proof
Since $\xi(s) = \xi(1 - s)$, let $\sigma \ge \frac12$. Then @eq:anzf-zeta-first gives $|(s - 1) \zeta(s)| = O(|s|^3)$, and $|\pi^{-s/2}| \le 1$. By @thm:anzf-stirling, $\log|\Gamma(\frac s2 + 1)| = O(|s| \log|s|)$. This is the first claim. For real $\sigma \ge 2$ we have $\zeta(\sigma) \ge 1$, so $\log \xi(\sigma) \ge \log \Gamma(\frac\sigma2 + 1) - \frac\sigma2 \log \pi$. By Stirling's formula this is $\frac\sigma2 \log \sigma + O(\sigma)$. So the order of @def:ent-order is at most each $\lambda > 1$ and not less than $1$.
:::

## The product

::: theorem thm:anzf-product (Product over the zeros)
Let $\rho$ run through the nontrivial zeros of $\zeta$, repeated by their orders. Then $\sum_\rho |\rho|^{-1 - \varepsilon} < \infty$ for each $\varepsilon > 0$, and
$$ \xi(s) = e^{A + Bs} \prod_\rho \Big( 1 - \frac s\rho \Big) e^{s/\rho} , $$ {#eq:anzf-product}
where the product converges absolutely and locally uniformly. Here $e^A = \frac12$, and $B$ is real with
$$ B = - \sum_\rho \operatorname{Re} \frac1\rho . $$ {#eq:anzf-b-sum}
All terms $\operatorname{Re} \frac1\rho = \frac{\beta_\rho}{|\rho|^2}$ are positive, and this sum converges absolutely.
:::

::: proof
The order of $\xi$ is $1$ and $\xi(0) = \frac12$. The first claim is @prop:ent-zero-count, and @thm:ent-hadamard with $p = 1$ gives the product, with a polynomial $A + Bs$ of degree at most $1$. At $s = 0$ we get $e^A = \frac12$. Since $\sum |\rho|^{-2} < \infty$ and $0 < \beta_\rho < 1$, the sum in @eq:anzf-b-sum converges absolutely.

By @eq:ent-log-derivative, away from the zeros,
$$ \frac{\xi'}{\xi}(s) = B + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anzf-xi-log-derivative}
and this series converges absolutely. At $s = 0$ it gives $\frac{\xi'}{\xi}(0) = B$, which is real, since $\xi$ is real on the real axis. From $\xi(s) = \xi(1 - s)$ we get $\frac{\xi'}{\xi}(1) = -B$. So at $s = 1$
$$ -2B = \sum_\rho \Big( \frac{1}{1 - \rho} + \frac1\rho \Big) = \sum_\rho \operatorname{Re} \frac{1}{1 - \rho} + \sum_\rho \operatorname{Re} \frac1\rho . $$
The map $\rho \mapsto 1 - \rho$ permutes the zeros, so the last two sums are equal.
:::

::: pitfall pit:anzf-sum-inverse (The sum of 1/rho)
The series $\sum_\rho \frac1\rho$ does not converge absolutely, by @exr:anzf-divergent. It has a value only if we fix an order. The sum over $|\gamma_\rho| \le T$ contains $\rho$ and $\bar\rho$ together, so it is real, and it tends to $-B$ as $T \to \infty$. In the same way the factors $e^{s/\rho}$ are needed for the absolute convergence of the product. With the order by $|\gamma_\rho|$ they cancel against $e^{Bs}$:
$$ \xi(s) = \tfrac12 \lim_{T \to \infty} \prod_{|\gamma_\rho| \le T} \Big( 1 - \frac s\rho \Big) . $$ {#eq:anzf-product-pairs}
:::

::: corollary cor:anzf-infinitely-many (Infinitely many zeros)
$\zeta$ has infinitely many nontrivial zeros.
:::

::: proof
If there were finitely many, @eq:anzf-product would be a polynomial times $e^{A + B's}$ with a constant $B'$. Then $\log \xi(\sigma) = O(\sigma)$ for $\sigma \ge 2$, against @lem:anzf-xi-order.
:::

For a zero $\frac12 + i\gamma_\rho$ on the critical line and its conjugate, the two factors in @eq:anzf-product-pairs at $s = \frac12 + it$ multiply to $\frac{\gamma_\rho^2 - t^2}{\gamma_\rho^2 + 1/4}$. @fig:anzf-product compares such products with $\xi$. The product with $100$ pairs is still too large at $t = 10$: it gives $0.0519$, and $\xi(\frac12 + 10i) = 0.0380$. The product has the right zeros at once, but its values converge slowly.

::: figure fig:anzf-product {fig=t3-anzf-product width=0.85}
$\xi(\frac12 + it)$ for $0 \le t \le 16$ (solid), and the product over the first $5$ (dotted), $20$ (dash-dotted) and $100$ (dashed) pairs of zeros. At $t = 0$ all curves are between $0.497$ and $0.499$, and all are $0$ at $t = 14.1347$.
:::

## The logarithmic derivative

The product gives the formula on which Chapters 6 and 7 are built.

::: corollary cor:anzf-log-derivative (The logarithmic derivative of zeta)
For $s \neq 1$ that is not a zero of $\zeta$,
$$ \frac{\zeta'}{\zeta}(s) = B - \frac{1}{s - 1} + \tfrac12 \log \pi - \frac12 \, \frac{\Gamma'}{\Gamma}\Big( \frac s2 + 1 \Big) + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anzf-log-derivative}
where the series converges absolutely, and
$$ B = \tfrac12 \log(4\pi) - 1 - \tfrac\gamma2 = -0.0230957\ldots $$ {#eq:anzf-b-value}
:::

::: proof
The second form in @eq:anzf-xi gives $\frac{\xi'}{\xi}(s) = \frac{1}{s - 1} - \frac12 \log \pi + \frac12 \frac{\Gamma'}{\Gamma}(\frac s2 + 1) + \frac{\zeta'}{\zeta}(s)$. Combine this with @eq:anzf-xi-log-derivative. For $B$ put $s = 0$, where the sum over the zeros is $0$. This needs the value $\zeta'(0) = -\frac12 \log 2\pi$ of Section 2.8, whose proof does not use this section. @exr:anzf-b-value has the computation.
:::

So @eq:anzf-b-sum says that $\sum_\rho \operatorname{Re} \frac1\rho = 0.0230957\ldots$ This small number is known exactly, although no zero is known exactly.

::: example ex:anzf-sum-pairs (How the sum fills up)
A pair $\frac12 \pm i\gamma_\rho$ gives $2 \operatorname{Re} \frac1\rho = \frac{1}{1/4 + \gamma_\rho^2}$ to the sum. The zeros of Section 2.9 give these partial sums.

| pairs | $1$ | $10$ | $100$ | $200$ | all |
|---|---|---|---|---|---|
| sum | $0.0049990$ | $0.0135352$ | $0.0199849$ | $0.0210349$ | $0.0230957$ |

The first pair already gives a fifth of the sum. The rest comes slowly, since $200$ pairs reach only the height $396$.
:::

::: check chk:anzf-product
1. What is $\frac{\xi'}{\xi}(\frac12)$?
2. What does a trivial zero of $\zeta$ do in @eq:anzf-log-derivative?
3. Suppose that $\xi(\frac12 + 5i)$ were computed from the product with too few pairs. Why is the result too large?
:::
