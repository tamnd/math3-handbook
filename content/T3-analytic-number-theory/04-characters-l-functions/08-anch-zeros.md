---
title: Zeros of L-functions
---

The results of Chapter 2 on the zeros of $\zeta$ have a form for $L(s, \chi)$. In this section $\chi$ is a primitive character modulo $q > 1$ with the parity $a$, unless we say something else.

## Trivial and nontrivial zeros

::: proposition prop:anch-zeros (Where the zeros are)
1. All zeros of $\xi(s, \chi)$ lie in the [[critical-strip|critical strip]] $0 \le \sigma \le 1$. They are the zeros of $L(s, \chi)$ with $0 \le \sigma \le 1$ and the same orders, except that for $a = 0$ the order at $s = 0$ is one less.
2. All other zeros of $L(s, \chi)$ are simple and lie at $-a - 2k$, for the integers $k \ge 0$ with $a + 2k > 0$.
3. If $\rho$ is a zero of $\xi(s, \chi)$, then $1 - \bar\rho$ is one too, and $\bar\rho$ and $1 - \rho$ are zeros of $\xi(s, \bar\chi)$, with the same orders.
:::

::: proof
For $\sigma > 1$ all factors in @eq:anch-xi are not $0$. By @eq:anch-functional-equation, $\xi(s, \chi) \neq 0$ also for $\sigma < 0$. The gamma factor has no zeros, and it has simple poles at the points $-a - 2k$ with $k \ge 0$. At a pole with $a + 2k > 0$ the function $\xi(s, \chi)$ is finite and not $0$, so $L(s, \chi)$ has a simple zero. For $a = 0$ there is also a pole at $s = 0$, which lowers the order of the zero of $L$ by one. At all other points the orders are equal. Part 3 is @eq:anch-xi-reflection and $\overline{\xi(\bar s, \chi)} = \xi(s, \bar\chi)$.
:::

The zeros at $0, -2, -4, \dots$ for an even $\chi$ and at $-1, -3, -5, \dots$ for an odd $\chi$ are the [[trivial-zero|trivial zeros]]. The zeros of $\xi(s, \chi)$ are the [[nontrivial-zero|nontrivial zeros]] of $L(s, \chi)$. We write them $\rho = \beta_\rho + i \gamma_\rho$ and repeat them by their orders. For a complex character only the symmetry $\rho \mapsto 1 - \bar\rho$ is left, the reflection in the line $\sigma = \frac12$.

::: example ex:anch-complex-zeros (No symmetry about the real axis)
For the character modulo $5$ with $\chi(2) = i$ the zeros with $|\gamma_\rho| \le 10$ are on the critical line, at the heights $-9.4429$, $-4.1329$, $6.1836$ and $8.4572$. For $\bar\chi$ all signs change. For the real character $\chi_{-4}$ the zeros come in pairs $\frac12 \pm i\gamma$ (@fig:anch-strip).
:::

::: figure fig:anch-strip {fig=t3-anch-strip width=0.95}
The zeros of $L(s, \chi_{-4})$ with $\sigma > -8$ and $|t| \le 30$. Here $t$ runs to the right, and $\sigma$ runs upward. The $20$ nontrivial zeros (dots) lie on the critical line (dashed). The trivial zeros (circles) are $-1, -3, -5, -7$. The strip is shaded.
:::

Chapter 5 proves that $L(1, \chi) \neq 0$ for every $\chi \neq \chi_0$, without this section. So we may use it here.

::: remark rem:anch-imprimitive (Zeros of a character that is not primitive)
Let the primitive character $\chi^*$ modulo $f > 1$ induce $\chi$ modulo $q$. By @eq:anch-l-induced, $L(s, \chi)$ has the zeros of $L(s, \chi^*)$ and those of $1 - \chi^*(p) p^{-s}$ for the primes with $p \mid q$ and $p \nmid f$. If $\chi^*(p) = e(\alpha)$, the new zeros are the points $\frac{2\pi i (\alpha + k)}{\log p}$ with $k \in \mathbb{Z}$, on the line $\sigma = 0$. For the character modulo $12$ induced from $\chi_{-4}$ we have $\chi^*(3) = -1$, and the new zeros have the heights $\pm 2.8596, \pm 8.5788, \dots$
:::

## The product

::: theorem thm:anch-product (Product over the zeros)
Let $\chi$ be a primitive character modulo $q > 1$ with $L(1, \chi) \neq 0$, and let $\rho$ run through the nontrivial zeros of $L(s, \chi)$, repeated by their orders. Then $\sum_\rho |\rho|^{-1 - \varepsilon} < \infty$ for each $\varepsilon > 0$, there are infinitely many $\rho$, and
$$ \xi(s, \chi) = \xi(0, \chi) \, e^{B(\chi) s} \prod_\rho \Big( 1 - \frac s\rho \Big) e^{s/\rho} , $$ {#eq:anch-product}
where the product converges absolutely and locally uniformly. The constant is $B(\chi) = \frac{\xi'}{\xi}(0, \chi)$, and
$$ B(\bar\chi) = \overline{B(\chi)} , \qquad \operatorname{Re} B(\chi) = - \sum_\rho \operatorname{Re} \frac1\rho . $$ {#eq:anch-b-sum}
The terms of the last sum are $\ge 0$, and it converges.
:::

::: proof
*Step 1: growth.* For $\sigma \ge \frac12$ the second bound in @eq:anch-l-tail is $|L(s, \chi)| \le 2q|s|$. By @thm:anzf-stirling, $\log |\Gamma(\frac{s + a}{2})| \le C |s| \log |s|$ for $\sigma \ge \frac12$ and $|s| \ge 2$. So $|\xi(s, \chi)| \le \exp(C' |s| \log |s|)$ there, with a constant $C'$ that depends on $q$. The functional equation gives the same for $\sigma < \frac12$, since $|W(\chi)| = 1$. For real $\sigma \ge 2$ we have $|L(\sigma, \chi)| \ge 2 - \zeta(2) > 0.35$, and Stirling's formula gives $\frac1\sigma \log |\xi(\sigma, \chi)| \to \infty$. Hence $\xi(s, \chi)$ has order $1$, and it is not of the form $P(s) e^{Bs}$ with a polynomial $P$.

*Step 2: the product.* Since $L(1, \chi) \neq 0$, also $L(1, \bar\chi) = \overline{L(1, \chi)} \neq 0$, and $\xi(0, \chi) = W(\chi) \xi(1, \bar\chi) \neq 0$. @prop:ent-zero-count gives the convergence of $\sum |\rho|^{-1 - \varepsilon}$, and @thm:ent-hadamard with $p = 1$ gives @eq:anch-product. If there were finitely many $\rho$, the right side would have the form $P(s) e^{Bs}$, against Step 1.

*Step 3: the constant.* By @eq:ent-log-derivative, away from the zeros,
$$ \frac{\xi'}{\xi}(s, \chi) = B(\chi) + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anch-xi-log-derivative}
and the series converges absolutely. At $s = 0$ the left side is $B(\chi)$. The conjugate of $\xi(\bar s, \chi)$ is $\xi(s, \bar\chi)$, so $B(\bar\chi) = \overline{B(\chi)}$. By the functional equation $\frac{\xi'}{\xi}(0, \chi) = - \frac{\xi'}{\xi}(1, \bar\chi)$. The zeros for $\bar\chi$ are the $\bar\rho$. So $B(\chi) = - B(\bar\chi) - \sum_\rho \big( \frac{1}{1 - \bar\rho} + \frac{1}{\bar\rho} \big)$. Take the real parts. Since $0 \le \beta_\rho \le 1$ and $\sum |\rho|^{-2} < \infty$, the terms $\operatorname{Re} \frac{1}{\bar\rho} = \frac{\beta_\rho}{|\rho|^2}$ and $\operatorname{Re} \frac{1}{1 - \bar\rho}$ are $\ge 0$ and have convergent sums. These are equal, because $\rho \mapsto 1 - \bar\rho$ permutes the zeros. Hence $2 \operatorname{Re} B(\chi) = -2 \sum_\rho \operatorname{Re} \frac1\rho$.
:::



::: corollary cor:anch-log-derivative (The logarithmic derivative)
Let $\chi$ be a primitive character modulo $q > 1$. For every $s$ that is not a zero of $L(s, \chi)$ and not a pole of the gamma factor,
$$ \frac{L'}{L}(s, \chi) = B(\chi) - \frac12 \log \frac q\pi - \frac12 \, \frac{\Gamma'}{\Gamma}\Big( \frac{s + a}{2} \Big) + \sum_\rho \Big( \frac{1}{s - \rho} + \frac1\rho \Big) , $$ {#eq:anch-log-derivative}
$$ \operatorname{Re} \frac{L'}{L}(s, \chi) = - \frac12 \log \frac q\pi - \frac12 \operatorname{Re} \frac{\Gamma'}{\Gamma}\Big( \frac{s + a}{2} \Big) + \sum_\rho \operatorname{Re} \frac{1}{s - \rho} . $$ {#eq:anch-log-derivative-real}
:::

::: proof
The hypothesis of @thm:anch-product holds by Chapter 5. Take the logarithmic derivative of @eq:anch-xi and use @eq:anch-xi-log-derivative. For the second formula take real parts. The sum of the terms $\operatorname{Re} \frac1\rho$ cancels $\operatorname{Re} B(\chi)$ by @eq:anch-b-sum.
:::

Chapter 6 needs the second formula. For $\sigma > 1$ every term $\operatorname{Re} \frac{1}{s - \rho} = \frac{\sigma - \beta_\rho}{|s - \rho|^2}$ is positive.



## The size in the strip

::: proposition prop:anch-convexity (Convexity bound)
Let $\varepsilon > 0$. For every primitive character $\chi$ modulo $q > 1$, for $0 \le \sigma \le 1$ and all real $t$,
$$ L(\sigma + it, \chi) = O_\varepsilon\Big( \big( q (|t| + 2) \big)^{\frac{1 - \sigma}{2} + \varepsilon} \Big) . $$ {#eq:anch-convexity}
The constant depends only on $\varepsilon$.
:::

::: proof
We bound $L$ on two lines and use @thm:anzf-phragmen-lindelof. We may assume $\varepsilon \le 1$. On the line $\sigma = 1 + \varepsilon$ we have $|L(s, \chi)| \le \zeta(1 + \varepsilon)$. On the line $\sigma = -\varepsilon$ the functional equation @eq:anch-l-asymmetric gives
$$ |L(-\varepsilon + it, \chi)| = O_\varepsilon\Big( \big( q (|t| + 2) \big)^{\frac12 + \varepsilon} \Big) . $$ {#eq:anch-left-line}
For $|t| \ge 2$ this is @eq:anch-factor-size. For $|t| \le 2$ the quotient of the gamma functions is bounded in terms of $\varepsilon$, since it is continuous in $t$.

Now fix a real $t_0$, put $Q = q (|t_0| + 2)$, and for $z = x + iy$ let
$$ G(z) = L(z + it_0, \chi) \, Q^{\frac{z - 1 - \varepsilon}{2}} \, e^{z^2} \qquad (-\varepsilon \le x \le 1 + \varepsilon) . $$
Here $|e^{z^2}| = e^{x^2 - y^2} \le e^4 e^{-y^2}$. By @eq:anch-l-polynomial the function $G$ is bounded in this strip, so it satisfies the growth condition @eq:anzf-pl-growth. On the right edge $|G(z)| \le e^4 \zeta(1 + \varepsilon)$. On the left edge $|t_0 + y| + 2 \le (|t_0| + 2)(1 + |y|)$, so by @eq:anch-left-line $|G(z)| = O_\varepsilon\big( (1 + |y|)^{\frac12 + \varepsilon} e^{-y^2} \big) = O_\varepsilon(1)$. So $|G(z)| = O_\varepsilon(1)$ in the whole strip. At $z = \sigma$ this says $|L(\sigma + it_0, \chi)| = O_\varepsilon\big( Q^{\frac{1 + \varepsilon - \sigma}{2}} \big)$.
:::

For example $L(\frac12, \chi) = O_\varepsilon(q^{1/4 + \varepsilon})$. For a character that is not primitive the finite product in @eq:anch-l-induced adds a factor of at most $2^{\omega(q)}$ for $\sigma \ge 0$.

::: check chk:anch-zeros
1. Let $\chi$ be even, primitive and complex. What are the trivial zeros of $L(s, \bar\chi)$?
2. A zero $\rho = 0.6 + 7i$ of $L(s, \chi)$ would give three more points where $L(s, \chi)$ or $L(s, \bar\chi)$ is $0$. Which points for which function?
3. Which heights have the zeros on $\sigma = 0$ of $L(s, \chi)$ for the character modulo $10$ that is induced from $\chi_5$?
:::
