---
title: From progressions to primitive characters
---

The class $a$ modulo $q$ is a mean over characters. Most of these characters belong to smaller moduli.

## Four characters modulo 12

Let $\psi(y, \chi) = \sum_{n \le y} \Lambda(n) \chi(n)$. There are four characters modulo 12, and only one of them is primitive (@ex:anch-conductors). The others come from primitive characters modulo 1, 3 and 4, as @fig:anbv-reduction shows. How much changes if we replace $\chi$ by the primitive character $\chi^*$ behind it?

::: figure fig:anbv-reduction {fig=t3-anbv-reduction width=0.9}
The four characters modulo 12 as rows of values for $1 \le n \le 12$, and the primitive character that induces each of them, with its conductor. A full dot is the value 1, an open dot the value $-1$, and a small cross the value 0. The shaded columns are the $n$ where the two rows can differ.
:::

| Conductor of $\chi$ | $\psi(10^6, \chi)$ | $\psi(10^6, \chi^*)$ | Difference |
| --- | --- | --- | --- |
| 1 | 999560.244 | 999586.597 | 26.353 |
| 3 | 715.697 | 715.004 | 0.693 |
| 4 | -835.822 | -835.822 | 0 |
| 12 | 386.774 | 386.774 | 0 |

The rows of $\chi$ and $\chi^*$ differ only at $n$ with $\gcd(n, 12) > 1$. Among these $n$ only the powers of 2 and of 3 have $\Lambda(n) \ne 0$. There are 19 powers of 2 and 12 powers of 3 up to $10^6$, and $19 \log 2 + 12 \log 3 = 26.353$. For the conductor 3 only powers of 2 matter, with the signs $-1, 1, -1, \dots$, and one term $\log 2$ is left.

::: lemma lem:anbv-reduction (Reduction to primitive characters)
Let $q \ge 1$ and $y \ge 1$.

1. Let $\chi$ be a character modulo $q$, and $\chi^*$ the primitive character that induces it. Then
$$ |\psi(y, \chi) - \psi(y, \chi^*)| \le \sum_{p \mid q} \Big\lfloor \frac{\log y}{\log p} \Big\rfloor \log p \le \omega(q) \log y = O(\log^2 qy) . $$ {#eq:anbv-change}
2. Let $\gcd(a, q) = 1$. Then
$$ |E(y; q, a)| \le \frac{1}{\varphi(q)} \Big( |\psi(y) - y| + \sum_{\chi \ne \chi_0} |\psi(y, \chi^*)| \Big) + \omega(q) \log y . $$ {#eq:anbv-class-bound}
The sum runs over the characters modulo $q$ that are not principal.
:::

::: proof
1. Let $r$ be the conductor of $\chi$. For $\gcd(n, q) = 1$ we have $\chi(n) = \chi^*(n)$. For $\gcd(n, q) > 1$ we have $\chi(n) = 0$ and $|\chi^*(n)| \le 1$. If also $\Lambda(n) \ne 0$, then $n$ is a power of a prime $p \mid q$. There are $\lfloor \frac{\log y}{\log p} \rfloor$ such powers up to $y$, and each has $\Lambda(n) = \log p$. This gives the first two bounds. Since $2^{\omega(q)} \le q$, the last one is at most $\frac{\log q \, \log y}{\log 2}$.

2. By @eq:anch-class-sum with $c_n = \Lambda(n)$ for $n \le y$ and $c_n = 0$ for $n > y$,
$$ E(y; q, a) = \frac{1}{\varphi(q)} \Big( \psi(y, \chi_0) - y + \sum_{\chi \ne \chi_0} \overline{\chi(a)} \, \psi(y, \chi) \Big) . $$ {#eq:anbv-class-formula}
The main term $y$ belongs to the principal character. The primitive character behind $\chi_0$ is the character 1 modulo 1, and $\psi(y, 1) = \psi(y)$. We replace each of the $\varphi(q)$ sums by the sum for the primitive character. By the first part each step costs at most $\omega(q) \log y$, and the factor $\frac{1}{\varphi(q)}$ turns the total cost into one such term. Finally $|\overline{\chi(a)}| = 1$.
:::

The right side of @eq:anbv-class-bound does not contain $a$ any more. So a maximum over $a$ costs nothing from here on.

## Collecting by conductor

Now we add over $q \le Q$. A primitive character $\chi$ modulo $r$ induces exactly one character modulo each multiple $q$ of $r$, and each character modulo $q$ comes from exactly one primitive character (@thm:anch-primitive). So $\chi$ occurs once for each $q \le Q$ with $r \mid q$, and there it has the factor $\frac{1}{\varphi(q)}$. For $1 \le Q \le x$ and $x \ge 2$ we have $\omega(q) \log y \le \frac{\log^2 x}{\log 2} \le 2 \log^2 x$, and we get
$$ \sum_{q \le Q} E^*(x, q) \le \max_{y \le x} |\psi(y) - y| \sum_{q \le Q} \frac{1}{\varphi(q)} + \sum_{1 < r \le Q} \Big( \sum_{\substack{q \le Q \\ r \mid q}} \frac{1}{\varphi(q)} \Big) {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x} |\psi(y, \chi)| + 2 Q \log^2 x . $$ {#eq:anbv-collected}
The first term is the principal part, where $r = 1$. The prime number theorem controls it. All other terms have $r > 1$ and no main term.

How large is the sum over the multiples of $r$? For $r = 1$ and $Q = 10, 100, 1000$ it is 4.583, 8.908 and 13.367. It grows by 4.4 or 4.5 when $Q$ grows by the factor 10, so it looks like $c \log Q$ with $c$ about 1.94.

::: lemma lem:anbv-phi-sum (Sums with the function of Euler)
Let
$$ C = \sum_{d = 1}^\infty \frac{\mu(d)^2}{d \, \varphi(d)} = \prod_p \Big( 1 + \frac{1}{p(p - 1)} \Big) = \frac{\zeta(2) \zeta(3)}{\zeta(6)} = 1.9436\ldots $$ {#eq:anbv-constant}
For all real $K \ge 1$ and $Q \ge 1$ and all integers $r \ge 1$

1. $\displaystyle \sum_{k \le K} \frac{k}{\varphi(k)} \le CK$;
2. $\displaystyle \sum_{k \le K} \frac{1}{\varphi(k)} = C \log K + O(1)$, and the sum is at most $C(1 + \log K)$;
3. $\displaystyle \sum_{q \le Q, \, r \mid q} \frac{1}{\varphi(q)} \le \frac{C}{\varphi(r)} \Big( 1 + \log \frac Qr \Big)$ if $r \le Q$, and the sum is empty if $r > Q$.
:::

::: proof
*The constant.* We have $\varphi(d)^2 \ge \frac d2$. Both sides are multiplicative up to the factor $\frac12$, and $\frac{\varphi(p^j)^2}{p^j} = p^{j - 2}(p - 1)^2$. This is at least 1, except for $p^j = 2$, where it is $\frac12$. So $\frac{1}{d \, \varphi(d)} \le \sqrt2 \, d^{-3/2}$, and the series converges. The product is its Euler product (@thm:ands-euler-product), and the value by the function $\zeta$ is @exr:anbv-zeta-product.

*Parts 1 and 2.* From $\frac{k}{\varphi(k)} = \prod_{p \mid k} \big( 1 + \frac{1}{p - 1} \big)$ we get $\frac{k}{\varphi(k)} = \sum_{d \mid k} \frac{\mu(d)^2}{\varphi(d)}$. There are at most $\frac Kd$ multiples of $d$ up to $K$, so the first sum is at most $\sum_d \frac{\mu(d)^2}{\varphi(d)} \cdot \frac Kd = CK$. For the second one write $k = dm$:
$$ \sum_{k \le K} \frac{1}{\varphi(k)} = \sum_{k \le K} \frac1k \sum_{d \mid k} \frac{\mu(d)^2}{\varphi(d)} = \sum_{d \le K} \frac{\mu(d)^2}{d \, \varphi(d)} \sum_{m \le K/d} \frac1m . $$
The inner sum is at most $1 + \log K$, and this proves the bound. It is also $\log K - \log d + O(1)$ by @prop:ands-basic-sums. The terms with $\log d$ and with $O(1)$ add up to $O(1)$, because $\sum d^{-3/2} \log d$ converges. The factor of $\log K$ is $C$ minus a tail that is $O(K^{-1/2})$, and $K^{-1/2} \log K$ is bounded.

*Part 3.* Write $q = rk$ with $k \le \frac Qr$. In $\varphi(rk) = rk \prod_{p \mid rk} (1 - \frac1p)$ each prime that divides $rk$ divides $r$ or $k$, so $\varphi(rk) \ge \varphi(r) \varphi(k)$. The rest is the bound of part 2 with $K = \frac Qr$.
:::

So a primitive character modulo $r$ counts with the weight $\frac{1}{\varphi(r)}$ up to a logarithm. There are at most $\varphi(r)$ of them. If each $\max_y |\psi(y, \chi)|$ had the size $\sqrt x$, then @eq:anbv-collected would give $Q \sqrt x$ up to logarithms, as in @eq:anbv-under-grh.

## Small conductors

For $r \le (\log x)^D$ the theorem of Siegel and Walfisz controls every character. We need it for all $y \le x$. For small $y$ the condition $r \le (\log y)^D$ can fail, but then the trivial bound is enough.

::: lemma lem:anbv-small-conductors (Small conductors)
Let $D > 0$, and let $\kappa$ be the constant of @eq:ansg-kappa. For $x \ge 3$, $1 < r \le (\log x)^D$ and every primitive character $\chi$ modulo $r$
$$ \max_{1 \le y \le x} |\psi(y, \chi)| = O_D\big( x \, e^{-\frac\kappa2 \sqrt{\log x}} \big) , \qquad \max_{1 \le y \le x} |\psi(y) - y| = O_D\big( x \, e^{-\frac\kappa2 \sqrt{\log x}} \big) . $$ {#eq:anbv-small-conductors}
This proof gives no way to compute the constant for large $D$.
:::

::: proof
Let $L = \log x$. For $L < 2^{D + 1} + 3$ the numbers $x$ are bounded by a constant that depends on $D$, and the claim is trivial. So let $L \ge 2^{D + 1} + 3$.

*Small $y$.* For $y < \sqrt x$ we use $\sum_{n \le y} \Lambda(n) \le 4y$ (@thm:cheb-bounds). The two left sides are at most $5 \sqrt x$. Since $\kappa \le \frac12$ and $L > 1$, we have $\frac\kappa2 \sqrt L \le \frac L2$, and $\sqrt x \le x e^{-\frac\kappa2 \sqrt L}$.

*Large $y$.* For $\sqrt x \le y \le x$ we have $\log y \ge \frac L2 \ge 2^D$. So $r \le L^D \le 2^D (\log y)^D \le (\log y)^{D + 1}$, and @thm:ansg-siegel-walfisz with $A = D + 1$ gives $\psi(y; r, a) = \frac{y}{\varphi(r)} + O_D(y e^{-\kappa \sqrt{\log y}})$. For $r = 1$ this is the second claim. For $r > 1$ the values $\chi(a)$ add up to 0 over the classes modulo $r$, so
$$ \psi(y, \chi) = \sum_{\substack{a \bmod r \\ \gcd(a, r) = 1}} \chi(a) \Big( \psi(y; r, a) - \frac{y}{\varphi(r)} \Big) = O_D\big( \varphi(r) \, y \, e^{-\kappa \sqrt{\log y}} \big) . $$
Here $y \le x$, and $\sqrt{\log y} \ge \sqrt{L/2} \ge 0.7 \sqrt L$. The factor $\varphi(r) \le L^D$ is $O_D(e^{0.2 \kappa \sqrt L})$. Together we have the exponent $-0.5 \kappa \sqrt L$.
:::

Conductors larger than a power of $\log x$ remain. For one such character we have no good bound, and we take all of them together.

::: check chk:anbv-reduction
1. Which characters modulo 8 are not primitive, and what are their conductors?
2. Why is @eq:anbv-change an equality for the principal character?
3. Compute $\sum_{q \le 12, \, 3 \mid q} \frac{1}{\varphi(q)}$, and compare it with $\frac{1}{\varphi(3)} \sum_{k \le 4} \frac{1}{\varphi(k)}$.
:::
