---
title: Exercises
---

::: exercise exr:anls-fractions {level=1}
Let $Q \ge 3$. Find all pairs of fractions with denominators up to $Q$ that have the least distance $\frac1{Q(Q - 1)}$ on the circle. What is the distance from 0 to its neighbours?
:::

::: exercise exr:anls-lower {level=1}
1. Show that the best constant $\Delta$ in @eq:anls-ls satisfies $\Delta \ge N$ and $\Delta \ge R$.
2. Let $0 < \delta \le \frac12$. Find points with distances of at least $\delta$ and $\Delta > \frac1\delta - 1$ for every $N$.
:::

::: exercise exr:anls-two-rows {level=1}
Find the least $\Delta$ with $|a_1 + a_2|^2 + |a_2 + a_3|^2 \le \Delta (|a_1|^2 + |a_2|^2 + |a_3|^2)$ for all complex $a_1, a_2, a_3$. Use @lem:anls-duality. When is there equality?
:::

::: exercise exr:anls-hilbert-classical {level=1}
Let $u_1, \dots, u_R$ be complex and $U(x) = \sum_r u_r e(rx)$. Compute $\int_0^1 (x - \frac12) \, |U(x)|^2 \, dx$, and show that $\big| \sum_{r \ne s} \frac{u_r \overline{u_s}}{r - s} \big| \le \pi \sum_r |u_r|^2$.
:::

::: exercise exr:anls-gallagher-best {level=2}
1. Show that neither $\frac1\delta$ nor $\frac12$ in @lem:anls-gallagher can be replaced by a smaller constant.
2. Which constants does the proof give if $u$ is an end point of an interval $I$ of length $\delta$?
:::

::: exercise exr:anls-minus-one {level=2}
Let $K$ be a positive integer. Apply @thm:anls-additive to the $RK$ points $\frac{\alpha_r + k}K$ with $1 \le k \le K$ and to a sum with the frequencies $Kn$. Deduce @eq:anls-additive with the constant $N + \frac1\delta - 1$.
:::

::: exercise exr:anls-square-plus-one {level=2}
Show that $O\big(\frac N{\log N}\big)$ positive integers $n \le N$ have a prime value $n^2 + 1$, for $N \ge 2$. Compare $L$ with the sum of $\frac{r_2(n)}n$.
:::

::: exercise exr:anls-two-p-plus-one {level=2}
Show that $O\big(\frac x{\log^2 x}\big)$ primes $p \le x$ have a prime value $2p + 1$, for $x \ge 2$. What changes for $p + 6$?
:::

::: exercise exr:anls-k-classes {level=2}
Let $k \ge 1$, and let a set in an interval of length $N \ge 2$ miss $k$ classes modulo each prime $p$ with $k < p \le \sqrt N$. Show that the set has $O_k\big(\frac N{\log^k N}\big)$ elements.
:::

::: exercise exr:anls-zeta-derivative {level=2}
Show that $\int_0^T |\zeta'(\frac12 + it)|^2 \, dt \sim \frac T3 \log^3 T$ for $T \to \infty$. Use @thm:cif-estimates for the derivative of the error.
:::

::: exercise exr:anls-l-half {level=2}
Let $p$ be an odd prime. Show that $\sum_{\chi \ne \chi_0} |L(\frac12, \chi)|^2 = p \log p + O(p)$, where $\chi$ runs over the characters modulo $p$.
:::

::: exercise exr:anls-one-modulus {level=2}
Show that for every $q \ge 1$, with a sum over all characters modulo $q$,
$$ \sum_{\chi \bmod q} \Big| \sum_{n = M + 1}^{M + N} a_n \chi(n) \Big|^2 \le \varphi(q) \Big( \frac Nq + 1 \Big) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$
Find a case of equality up to the 1 in the bracket.
:::

::: exercise exr:anls-mean-nonresidue {level=3}
Assume that each class coprime to $q$ has the share $\frac1{\varphi(q)}$ of the primes, as Chapter 5 proves. Show that the mean of $n_p$ over the odd primes $p \le x$ tends to $\sum_{k \ge 1} \frac{p_k}{2^k} = 3.6746\dots$ Use @thm:anls-brun-titchmarsh for $n_p \le c \log x$ and @lem:anls-exceptions beyond.
:::

::: exercise exr:anls-large-values {level=3}
Let $|a_n| \le 1$ for $n \le N$ and $V > 0$. Let $\mathcal R$ be the number of pairs $(q, \chi)$ with $q \le Q$, a primitive $\chi$ modulo $q$ and $\big| \sum_{n \le N} a_n \chi(n) \big| \ge V$.

1. Show that $\mathcal R \le \frac{(N^k + Q^2) N^k}{V^{2k}} (1 + k \log N)^{k^2 - 1}$ for every integer $k \ge 1$.
2. Let $N^k = Q^2$ and $V = N^\sigma$. Which power of $Q$ bounds $\mathcal R$?
:::

::: exercise exr:anls-twin-constant {level=3}
Let $C_2 = \prod_{p > 2} \big(1 - \frac1{(p - 1)^2}\big) = 0.6601\dots$

1. Show that $L \sim \frac{\log^2 Q}{4C_2}$ for $Q \to \infty$ in the sieve for twin primes.
2. Deduce that the number of twin primes up to $x$ is at most $8 + o(1)$ times $\frac{2C_2 x}{\log^2 x}$, the number that Hardy and Littlewood conjecture.
:::

::: exercise exr:anls-linnik-note {level=4 source=linnik1941}
Let $\mathcal Z$ be a set of $Z$ positive integers up to $X$. For $Y$ primes $p \le \sqrt X$ let it miss at least $f(p)$ classes modulo $p$, with $0 < \tau \le \frac{f(p)}p < 1$. The review of the note in zbMATH (Zbl 0024.29302) gives Linnik's bound as $YZ \le 20\pi X \tau^{-2}$.

1. Deduce $YZ \le 2X\tau^{-1}$ from @thm:anls-sieve.
2. Read the note, and compare its proof with Sections 10.2 to 10.4. Where does the second factor $\tau^{-1}$ come from?
:::

::: exercise exr:anls-random-points {level=2 compute=true}
1. Show that $R$ equally spaced points have the best constant $\Delta = R \lceil \frac NR \rceil$.
2. Compute the mean of $\Delta$ for $R = 10, 20, 40$ random points and $N = 20$. Compare.
:::

::: exercise exr:anls-lean {level=2 lean=true}
State and prove in Lean that statement 1 of @lem:anls-duality implies statement 2.
:::

## Talk about it

- Why can the 32 numbers $S(\frac aq)$ not all be large? Explain it with a picture of the circle.
- "The large sieve knows nothing about primes." Why does it still say something about them?
- Project: sieve an interval by classes modulo the primes up to 50. For which classes is the number that stays near the bound of @alg:anls-sieve-bound?
