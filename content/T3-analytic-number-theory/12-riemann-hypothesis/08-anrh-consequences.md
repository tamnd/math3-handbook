---
title: Two consequences, and more
---

The Riemann hypothesis and its generalization give strong bounds in problems that do not mention zeros. We prove one example in full. The other results of this section are stated with their sources.

## The least nonresidue

Let $p$ be an odd prime. How large is the least [[quadratic-nonresidue|quadratic nonresidue]] modulo $p$? In the following proof a character that is 1 on all small primes would have to agree with $\zeta$ too long.

::: theorem thm:anrh-ankeny (Ankeny)
Let $\chi$ be a character modulo $q$ with $\chi \neq \chi_0$. Suppose that all zeros of $L(s, \chi)$ with $0 < \sigma < 1$ have $\sigma = \frac12$. Then there is a prime $\ell$ with $\ell \nmid q$, $\chi(\ell) \neq 1$ and
$$ \ell \le C \log^2 q , $$ {#eq:anrh-ankeny}
where $C$ is an absolute constant.
:::

::: proof
Let $y \ge 2$, and suppose that $\chi(\ell) = 1$ for all primes $\ell \le y$ with $\ell \nmid q$. Fix a weight $w \ge 0$ of class $C^2$ that is 0 outside $[\frac12, 1]$, with $W(1) = \int w(u) \, du = 1$. We compute the sum $\sum_n \chi(n) \Lambda(n) \, w(\frac ny)$ in two ways.

*Step 1: with primes.* We have $\chi(n) = 1$ for all prime powers $n \le y$ that are prime to $q$. The powers of the primes that divide $q$ contribute $O(\log q \log y)$ as in @eq:anxf-imprimitive. By the prime number theorem the sum is
$$ \sum_n \Lambda(n) \, w\Big( \frac ny \Big) + O(\log q \log y) = y + o(y) + O(\log q \log y) \qquad (y \to \infty) . $$

*Step 2: with zeros.* Let $\chi^*$ be the primitive character that induces $\chi$. It has the same zeros for $0 < \sigma < 1$, and replacing $\chi$ by $\chi^*$ costs $O(\log q \log y)$. The Mellin transform of $w(\frac uy)$ is $y^s W(s)$. By @eq:anxf-smooth-perron the sum for $\chi^*$ is
$$ - \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} \frac{L'}{L}(s, \chi^*) \, W(s) \, y^s \, ds . $$
We move the line to $\sigma = -\frac12$, as in the proof of @thm:anxf-smooth. There is no pole at $1$. The zeros in the strip give $-\sum_\rho W(\rho) y^\rho$, and a possible zero at $0$ gives $O(1)$. On the new line $\frac{L'}{L}(s, \chi^*) = O(\log q(|t| + 2))$ by @eq:anxf-unit-interval-l and @eq:anxf-local-sum-l. Since $W(s) = O(\frac{1}{1 + t^2})$ there and on the critical line, the integral is $O(y^{-1/2} \log q)$. All $\rho$ have the real part $\frac12$, so
$$ \Big| \sum_\rho W(\rho) y^\rho \Big| = O\Big( \sqrt y \sum_\rho \frac{1}{1 + \gamma_\rho^2} \Big) = O(\sqrt y \log q) . $$

*Step 3: comparison.* Together $y + o(y) = O(\sqrt y \log q + \log q \log y) = O(\sqrt y \log q)$. So there is an absolute $y_0$ with $\sqrt y = O(\log q)$ for $y \ge y_0$. This means $y = O(\log^2 q)$, and it holds for $y < y_0$ too, because $q \ge 3$. If $y = C \log^2 q$ with a large $C$, there is a contradiction.
:::

The proof does not give a number for $C$. For that we would need a weight and all the constants above.

::: corollary cor:anrh-nonresidue (Least quadratic nonresidue)
If the generalized Riemann hypothesis holds, then the least quadratic nonresidue modulo an odd prime $p$ is $O(\log^2 p)$.
:::

::: proof
Take $\chi(n) = \big( \frac np \big)$ and $q = p$. The prime $\ell$ of the theorem has $\chi(\ell) = -1$.
:::

The least nonresidue is always a prime, because a product of residues is a residue. Let $n_p$ be this prime. Among the primes $100 < p \le 10^6$ the quotient $\frac{n_p}{\log^2 p}$ is largest for $p = 479$. There $n_p = 13$ and the quotient is $0.3413$. The largest $n_p$ in this range is 43, for $p = 366\,791$. Without a hypothesis the best known bounds are powers of $p$. @thm:anls-linnik says only that exceptions to a bound $p^\varepsilon$ are rare.

- *Constants.* Ankeny proved his theorem in 1952 [@ankeny1952]. Bach made it explicit in 1990 [@bach1990]: if the generalized Riemann hypothesis holds, every proper subgroup of $(\mathbb{Z}/q\mathbb{Z})^\times$ misses a prime $\ell < 2 \log^2 q$, and one with $\ell \nmid q$ and $\ell < 3 \log^2 q$. Lamzouri, Li and Soundararajan have $n_p < \log^2 p$ for all primes $p \ge 5$ [@lamzourietal2015].
- *Miller's test.* If an odd number $n$ is composite, the bases $b$ for which $n$ passes the [[miller-rabin-test|Miller-Rabin test]] lie in a proper subgroup modulo $n$, or $n$ is a prime power and fails for a small base. So the generalized Riemann hypothesis implies that a base $b \le C \log^2 n$ proves that $n$ is composite. This gives a test without chance in polynomial time [@miller1976]. The hypothesis is needed for the characters modulo the divisors of $n$, and not only for $\zeta$.

## Distances between zeros

How are the zeros on the line distributed? For $\alpha \in \mathbb{R}$ let
$$ F(\alpha, T) = \Big( \frac{T}{2\pi} \log T \Big)^{-1} \sum_{0 < \gamma, \gamma' \le T} T^{i\alpha(\gamma - \gamma')} \, \frac{4}{4 + (\gamma - \gamma')^2} . $$ {#eq:anrh-pair}
Montgomery proved in 1973, under the Riemann hypothesis, that for each fixed $\alpha$ with $0 < |\alpha| < 1$
$$ F(\alpha, T) \to |\alpha| \qquad (T \to \infty) $$
[@montgomery1973]. This theorem says something about $\sum r\big( (\gamma - \gamma') \frac{\log T}{2\pi} \big)$ only if the Fourier transform of $r$ is 0 outside $(-1, 1)$. His *conjecture* is a different statement: $F(\alpha, T) \to 1$ for $|\alpha| \ge 1$. It would imply that the differences of the normalized heights have the density
$$ 1 - \Big( \frac{\sin \pi u}{\pi u} \Big)^2 . $$ {#eq:anrh-pair-density}
The same density belongs to the eigenvalues of large random Hermitian matrices. Odlyzko's computations agree with it well [@odlyzko1987]. The conjecture is open, even if we assume the Riemann hypothesis.

## A constant that would have to be zero

The function $\xi(\frac12 + \frac{iz}{2})$ is a Fourier integral. One can multiply the function inside the integral by $e^{tu^2}$ and get a family $H_t(z)$, with $H_0(z) = \frac18 \xi(\frac12 + \frac{iz}{2})$. There is a real number $\Lambda$, the *de Bruijn-Newman constant*, such that all zeros of $H_t$ are real if and only if $t \ge \Lambda$ [@debruijn1950] [@newman1976]. The Riemann hypothesis is equivalent to $\Lambda \le 0$. Rodgers and Tao proved $\Lambda \ge 0$ in 2020 [@rodgerstao2020], and $\Lambda \le 0.2$ is known [@platttrudgian2021]. So if the hypothesis is true, then $\Lambda = 0$.

::: check chk:anrh-consequences
1. Why is the least quadratic nonresidue a prime?
2. Where does the proof of @thm:anrh-ankeny use $\chi \neq \chi_0$?
3. Which part of @eq:anrh-pair-density is a theorem?
:::
