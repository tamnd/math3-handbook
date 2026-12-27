---
title: Small secret exponents
---

Decryption costs about $2 \log_2 d$ products modulo $N$ by @prop:zn-power-cost. So a small $d$ makes decryption fast, and a designer may choose $d$ first and compute $e$ from it. Wiener showed that this is fatal when $d$ is below about $N^{1/4}$: the public key is enough to find $d$ [@wiener1990]. The tool is the theory of continued fractions of T1 Chapter 7. In this section, $\varphi(N) = (p - 1)(q - 1)$, and $d$ is an inverse of $e$ modulo $\varphi(N)$, as in the paper of Wiener. Since $\lambda_C(N)$ divides $\varphi(N)$, such a $d$ also decrypts.

## Legendre's criterion for rational numbers

The fraction $e/N$ is rational, and T1 proves Legendre's criterion only for irrational numbers (@thm:cfr-legendre-criterion). So we prove the rational case first. Convergents are those of @def:cfr-convergent, for the expansion of @def:cfr-partial-quotient.

::: lemma lem:rsac-legendre-rational (Legendre's criterion, rational case)
Let $x$ be a rational number, and let $a$ and $b$ be integers with $b \ge 1$ and $\gcd(a, b) = 1$. If $|x - a/b| < 1/(2b^2)$, then $a/b$ is a convergent of $x$.
:::

::: proof
If $x = a/b$, then $a/b$ is the last convergent of $x$. Otherwise write $x - a/b = \varepsilon \theta / b^2$ with $\varepsilon = \pm 1$ and $0 < \theta < 1/2$. By @prop:cfr-rational-finite, $a/b$ has two expansions $[a_0; a_1, \ldots, a_n]$ as a simple continued fraction, and their lengths differ by 1. Choose the one with $(-1)^n = \varepsilon$. Let $p_i/q_i$ be its convergents, as in @thm:cfr-recurrence. By @prop:cfr-determinant, $p_n/q_n$ is in lowest terms with $q_n \ge 1$, so $p_n = a$ and $q_n = b$. Also $q_{n-1} \le q_n$: this is $0 \le 1$ for $n = 0$, and for $n \ge 1$ it follows from $q_n = a_n q_{n-1} + q_{n-2}$ with $a_n \ge 1$.

Put $\omega = 1/\theta - q_{n-1}/q_n$. Then $\omega > 2 - 1 = 1$. Since $x$ is rational, so are $\theta$ and $\omega$. By @thm:cfr-recurrence with $t = \omega$ and by @prop:cfr-determinant,
$$ [a_0; a_1, \ldots, a_n, \omega] - \frac{p_n}{q_n} = \frac{\omega p_n + p_{n-1}}{\omega q_n + q_{n-1}} - \frac{p_n}{q_n} = \frac{p_{n-1} q_n - p_n q_{n-1}}{q_n(\omega q_n + q_{n-1})} = \frac{(-1)^n}{q_n(\omega q_n + q_{n-1})} . $$
The choice of $\omega$ gives $q_n(\omega q_n + q_{n-1}) = q_n^2/\theta$, so the right side is $\varepsilon\theta/b^2$, and $x = [a_0; a_1, \ldots, a_n, \omega]$.

Let $\omega = [b_0; b_1, \ldots, b_m]$ be the expansion of $\omega$. Since $\omega > 1$, $b_0 \ge 1$. The expansion ends with $b_m \ge 2$ if $m \ge 1$, and if $m = 0$ then $b_0 = \omega > 1$ is an integer, so $b_0 \ge 2$. By the recursion of @def:cfr-continued-fraction and induction on $n$, $x = [a_0; a_1, \ldots, a_n, b_0, \ldots, b_m]$. This is a simple continued fraction whose last entry is at least 2, so by the uniqueness in @prop:cfr-rational-finite it is the expansion of $x$. Its $n$-th convergent is $p_n/q_n = a/b$.
:::

## Wiener's theorem

::: theorem thm:rsac-wiener (Wiener)
Let $N = pq$ with primes $q < p < 2q$. Let $1 < e < \varphi(N)$ and $d \ge 1$ with $ed = 1 + k\varphi(N)$ for an integer $k$. If $d < N^{1/4}/3$, then $\gcd(k, d) = 1$ and $k/d$ is a convergent of $e/N$.
:::

::: proof
Since $e > 1$, $ed > 1$, so $k \ge 1$. Since $ed - k\varphi(N) = 1$, $\gcd(k, d) = 1$. Since $e < \varphi(N)$, $k\varphi(N) = ed - 1 < \varphi(N) d$, so $k < d$.

From $q < p < 2q$ we get $q < \sqrt N$ and $q^2 > N/2$, so $p = N/q < \sqrt{2N}$ and $p + q - 1 < (\sqrt 2 + 1)\sqrt N < 3\sqrt N$. Now $N - \varphi(N) = p + q - 1$, so
$$ kN - ed = k(N - \varphi(N)) - 1 = k(p + q - 1) - 1 . $$ {#eq:rsac-wiener-gap}
This is at least $2k - 1 > 0$ and less than $3k\sqrt N$. Divide by $Nd$ and use $k < d$:
$$ 0 < \frac{k}{d} - \frac{e}{N} < \frac{3k}{d\sqrt N} < \frac{3}{\sqrt N} . $$
The hypothesis $d < N^{1/4}/3$ gives $9d^2 < \sqrt N$, so $3/\sqrt N < 1/(3d^2) < 1/(2d^2)$. By @lem:rsac-legendre-rational with $a = k$ and $b = d$, the fraction $k/d$ is a convergent of $e/N$.
:::

The adversary does not know $k$ and $d$, but it can test each convergent. If $k/d$ is the right one, then $\varphi(N) = (ed - 1)/k$, and $p$ and $q$ are the roots of
$$ X^2 - (N - \varphi(N) + 1)X + N = 0 , $$ {#eq:rsac-wiener-quadratic}
since $p + q = N - \varphi(N) + 1$ and $pq = N$.

::: algorithm alg:rsac-wiener (Wiener's attack)
1. input: a public key $(N, e)$ with $N = pq$
2. compute the partial quotients of $e/N$ by @alg:cfr-expand, and the convergents $k_i/d_i$ by @thm:cfr-recurrence
3. for $i = 0, 1, 2, \ldots$:
4. $\quad$ if $k_i = 0$ or $k_i \nmid e d_i - 1$: go to the next $i$
5. $\quad$ $\varphi' := (e d_i - 1)/k_i$, $s := N - \varphi' + 1$ and $D := s^2 - 4N$
6. $\quad$ if $D < 0$ or $D$ is not a square: go to the next $i$
7. $\quad$ $r := \sqrt D$, $P := (s + r)/2$ and $Q := (s - r)/2$
8. $\quad$ if $P$ and $Q$ are integers with $1 < Q$ and $PQ = N$: return $d_i$, $P$ and $Q$
9. return "fail"
:::

A return is always right. If $PQ = N$ with $1 < Q \le P$, then $\{P, Q\} = \{p, q\}$, so $\varphi' = N - (P + Q) + 1 = \varphi(N)$ and $e d_i \equiv 1 \pmod{\varphi(N)}$. Under the hypotheses of @thm:rsac-wiener the attack does return, at the latest at the convergent $k/d$. The number of convergents is small: $q_n = a_n q_{n-1} + q_{n-2} \ge 2q_{n-2}$, so $q_n \ge 2^{(n-1)/2}$, and all the denominators are at most $N$. So there are at most $2\log_2 N + 2$ convergents, and each test costs a few products and an integer square root. The attack runs in time polynomial in $\log N$.

Together, @thm:rsac-wiener and @alg:rsac-wiener are **Wiener's attack**: the recovery of a small secret exponent from the convergents of $e/N$.

::: example ex:rsac-wiener (Wiener's attack on the running modulus)
Take $N = 1032247 = 1019 \cdot 1013$, so $q < p < 2q$ and $N^{1/4}/3 \approx 10.62$. The owner chooses $d = 7$, which gives $e = 588695$ and $k = 4$. The public key is $(1032247, 588695)$. The expansion of $e/N$ starts $[0; 1, 1, 3, 17, 1, 6, \ldots]$ and has 15 partial quotients. The convergents start $0/1$, $1/1$, $1/2$, $4/7$, $69/121$.

- $0/1$ is skipped, since $k_0 = 0$.
- $1/1$ gives $\varphi' = 588694$, $s = 443554$ and $D = 196736021928$, which is not a square.
- $1/2$ gives $\varphi' = 1177389$, $s = -145141$ and $D = 21061780893$, not a square. (Also $\varphi' > N$, which no $\varphi(N)$ can be.)
- $4/7$ gives $\varphi' = (7 \cdot 588695 - 1)/4 = 1030216$, $s = 2032$ and $D = 2032^2 - 4N = 36$. So $r = 6$, $P = 1019$ and $Q = 1013$.

The attack returns $d = 7$ and the factors. As the proof predicts, $kN - ed = 4 \cdot 2031 - 1 = 8123$, and $|e/N - 4/7| = 8123/7225729 \approx 0.00112$, well below $1/(2 \cdot 7^2) \approx 0.0102$. @fig:rsac-convergents shows the distances of the first convergents.
:::

::: figure fig:rsac-convergents {fig=c9-rsac-convergents width=0.9}
The first eight convergents $p_i/q_i$ of $e/N = 588695/1032247$, on a logarithmic scale. The dots show the distance $|e/N - p_i/q_i|$, and the curve $1/(2q_i^2)$ is the bound of Legendre's criterion. The distance falls quickly, and at $i = 3$ the convergent is $4/7 = k/d$, where the test of @alg:rsac-wiener succeeds.
:::

The bound of @thm:rsac-wiener is sufficient, not necessary. With $d = 13$, above $10.62$, the same modulus gives $e = 396237$ and $k = 5$. The convergents of $e/N$ are $0/1$, $1/2$, $1/3$, $2/5$, $3/8$, $5/13$, and the test at $5/13$ again gives $s = 2032$ and the factors. With $d = 27$ the modulus gives $e = 763123$ and $k = 20$. Now $|e/N - 20/27| \approx 0.00146$, above $1/(2 \cdot 27^2) \approx 0.00069$. The denominators of the convergents are $1, 1, 3, 4, 23, 280, \ldots$, and 27 is not among them, so the attack fails. A program run checked these three cases.

Boneh and Durfee later raised the bound to $d < N^{0.292}$ with lattice methods, as Boneh's survey reports [@boneh1999]. The lesson is not a safer bound but a full-size $d$. For RSA keys, the signature standard FIPS 186-5 of February 2023 asks for $2^{n/2} < d < \lambda_C(N)$, where $n$ is the bit length of $N$. In the rare case that the inverse of $e$ is smaller, it asks for new primes [@fips1865]. On the page of NIST, visited on 25 December 2026, this standard is the final version.

## Small roots modulo N

A small $e$ leads to a different attack. In @sec:rsac-textbook the cube $m^3$ was smaller than the product of three moduli, so it came out as an integer. Coppersmith found a far more general tool [@coppersmith1997]. We state it in the form of Boneh's survey [@boneh1999]. The degree is $\delta$, so that $d$ keeps its meaning.

::: proposition prop:rsac-coppersmith (Coppersmith)
Let $N$ be an integer and let $f \in \mathbb{Z}[x]$ be a monic polynomial of degree $\delta$. Let $\epsilon \ge 0$ and $X = N^{1/\delta - \epsilon}$. There is an algorithm that, given $N$ and $f$, finds all integers $x_0$ with $|x_0| < X$ and $f(x_0) \equiv 0 \pmod N$. Its running time is dominated by one run of the lattice reduction algorithm LLL on a lattice of dimension $O(w)$, with $w = \min(1/\epsilon, \log_2 N)$.
:::

The algorithm needs no factor of $N$. Its proof builds a lattice from the polynomials $N^{m - v} x^u f(x)^v$ and finds a short vector, which gives a polynomial with the root $x_0$ over the integers. Coppersmith gives the proof in his paper [@coppersmith1997], and Section 4.1 of Boneh's survey sketches it in a simpler form due to Howgrave-Graham [@boneh1999]. Here we only use the proposition. With $\epsilon = 0$ the dimension is $O(\log N)$, so the time is polynomial in $\log N$ and $\delta$.

The use for RSA with $e = 3$ is direct. Suppose that the adversary knows all of a message except a part $x_0$: $m = m_0 + x_0$ with $m_0$ known and $|x_0| < N^{1/3}$. Then $f(x) = (m_0 + x)^3 - c$, with its coefficients reduced modulo $N$, is monic of degree 3, and $f(x_0) \equiv 0 \pmod N$. The proposition finds $x_0$. So with $e = 3$, a message of a fixed known form is not protected if its unknown bits form one block of less than a third of its length (@exr:rsac-partial-message). Håstad's attack on related messages, named in @sec:rsac-textbook, is another use. Both attacks need a message with structure that the adversary knows. A random padding, as in @sec:rsac-padding, takes that structure away.

::: pitfall pit:rsac-small-d (The bound is not a safety line)
It is tempting to read @thm:rsac-wiener as "a $d$ above $N^{1/4}/3$ is safe". The case $d = 13$ above shows that the attack can succeed above the bound, and lattice methods go further, up to $N^{0.292}$ [@boneh1999]. Take $d$ as the inverse of a fixed $e$, so that $d$ has full size, and use the CRT form of @ex:rsac-crt-form for speed.
:::

::: check chk:rsac-small-exponents
1. For $N = 1032247$, which of $d = 9$, $d = 10$ and $d = 11$ satisfy the hypothesis $d < N^{1/4}/3$ of @thm:rsac-wiener?
2. In @ex:rsac-wiener the convergent $1/2$ gives $\varphi' = 1177389$. Why can the test reject it before any square root?
3. With $e = 3$ and $N$ of 2048 bits, about how many unknown bits of a message can @prop:rsac-coppersmith find?
:::
