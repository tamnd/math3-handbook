---
title: Solutions
---

## Check yourself

::: answer chk:anls-opening
1. Take $M = 0$. Then $S(0) = a_1 + a_2$ and $S(\frac12) = -a_1 + a_2$. The sum of the squares is $2|a_1|^2 + 2|a_2|^2$, so $\Delta = 2$.
2. Multiply out. The sum of $e(\frac{(n - m)r}N)$ over $1 \le r \le N$ is $N$ for $n = m$. For $n \ne m$ we have $0 < |n - m| < N$, so it is a geometric sum over all $N$-th roots of unity or over some of them with repetitions, and it is 0.
:::

::: answer chk:anls-points
1. The distances are $0.25$, $0.45$ and $0.2$. So $\delta = 0.2$ is the best.
2. An interval $I_r$ can leave $[0, 1]$. By the period we move the part outside back into $[0, 1]$, and there it meets no other interval.
:::

::: answer chk:anls-sharp
1. The sum is $\frac{u_1 \overline{u_2} - u_2 \overline{u_1}}{\lambda_1 - \lambda_2}$, and its absolute value is $\frac{2 |{\operatorname{Im} u_1 \overline{u_2}}|}{|\lambda_1 - \lambda_2|}$. This is at most $\frac{2 |u_1 u_2|}\delta \le \frac1\delta (|u_1|^2 + |u_2|^2)$. There is equality for $u_2 = \pm i u_1$ and $|\lambda_1 - \lambda_2| = \delta$. So the best constant is $\frac1\delta$.
2. For small $x$ the number $\frac1{\sin \pi x}$ is near $\frac1{\pi x}$. So the factor $\pi$ is divided out.
3. The constant is $200 + 400 = 600$.
:::

::: answer chk:anls-sieve
1. Here $h(1) = h(2) = 1$, $h(3) = h(6) = \frac12$, $h(4) = 0$ and $h(5) = \frac14$, so $L = \frac{13}4$. The bound is $\frac4{13}(N + 36)$. The factor $\frac4{13} = 0.308$ is a little larger than the true density $\frac12 \cdot \frac23 \cdot \frac45 = 0.267$.
2. If $p \mid q$, then $a + qm \equiv a \not\equiv 0 \pmod p$ for all $m$. No class of $m$ is excluded.
:::

::: answer chk:anls-characters
1. It is $\big| \sum a_n \big|^2 + \frac32 \big| \sum a_n \chi_3(n) \big|^2 + 2 \big| \sum a_n \chi_4(n) \big|^2$. There is no primitive character modulo 2, and one modulo 3 and one modulo 4.
2. The first formula fails. For a principal character modulo $q > 1$ the right side of @eq:anch-chi-expansion depends on $\gcd(n, q)$ in another way, and the Gauss sum is $\mu(q)$ and has not the size $\sqrt q$.
:::

::: answer chk:anls-dirichlet-polynomials
1. We have $|1 + 2^{-it}|^2 = 2 + 2\cos(t \log 2)$. The mean is 2, the sum of the squares of the coefficients.
2. The main term is $TN$, and the error is $O(N^2)$. So the formula is asymptotic if $\frac NT \to 0$.
3. For bounded $t$ the term $\frac{T^{1 - s}}{s - 1}$ has the size $\sqrt T$. The integral of its square over $[0, T]$ has the size $T$, so the mixed terms are only bounded by $O(T \sqrt{\log T})$. This is enough for the asymptotic formula, but not for the error $O(T)$.
:::

::: answer chk:anls-nonresidues
1. $n_7 = 3$, because $2 \equiv 3^2$. The residues modulo 23 are 1, 2, 3, 4, 6, 8, 9, 12, 13, 16 and 18, so $n_{23} = 5$. Modulo 71 the numbers 2, 3 and 5 are residues, and 7 is not. So $n_{71} = 7$.
2. We need $\big( \frac2p \big) = \big( \frac3p \big) = 1$, so $p \equiv \pm1 \pmod 8$ and $p \equiv \pm1 \pmod{12}$. This means $p \equiv \pm1 \pmod{24}$.
3. In the step $L \ge B$. With $\nu(p) = 1$ each prime gives only $\frac1{p - 1}$ to $L$, and the sum of these numbers can be small also for many primes.
:::

::: answer chk:anls-bilinear
1. The form of the theorem is stronger. The sum of the maxima is at least the maximum of the sum.
2. With $b_1 = 1$ it says that the sum over $q$ and $\chi$ of $\frac q{\varphi(q)} \max_u \big| \sum_{m \le u} a_m \chi(m) \big|$ is at most $C \sqrt{M + Q^2} \sqrt{1 + Q^2} \, A \log 2M$. So also the maximum of the partial sums costs only a logarithm on the average.
:::

::: answer chk:anls-computing
1. Here $k_{12} = \frac{\sin(-2\pi)}{\sin(-\pi/2)} = 0$, so $K$ is 4 times the unit matrix, and $\Delta = 4$.
2. Each of the $R$ entries of the diagonal is $N$. For $j = 1$ we get the trivial bound $\Delta \le RN$.
:::

## Exercises

::: solution exr:anls-fractions
Let $\frac aq \ne \frac{a'}{q'}$ have this distance. By the proof of @cor:anls-farey the distance is a multiple of $\frac1{qq'}$ if $q \ne q'$, and $qq' \le Q(Q - 1)$ with equality only for $\{q, q'\} = \{Q, Q - 1\}$. For $q = q'$ the distance is at least $\frac1Q > \frac1{Q(Q - 1)}$, since $Q \ge 3$. So let $q = Q$ and $q' = Q - 1$. We need $a(Q - 1) - a'Q \equiv \pm1 \pmod{Q(Q - 1)}$. Modulo $Q$ this says $a \equiv \mp1$, and modulo $Q - 1$ it says $a' \equiv \mp1$. So the pairs are $\frac1Q, \frac1{Q - 1}$ and the mirror image $\frac{Q - 1}Q, \frac{Q - 2}{Q - 1}$.

A fraction $\frac aq$ that is not an integer has at least the distance $\frac1q \ge \frac1Q$ from 0. So the neighbours of 0 are $\frac1Q$ and $\frac{Q - 1}Q$, at the distance $\frac1Q$. This is $Q - 1$ times the least distance.
:::

::: solution exr:anls-lower
1. Take $a_n = e(-n\alpha_1)$. Then $|S(\alpha_1)|^2 = N^2 = N \sum |a_n|^2$, and so $\Delta \ge N$. Now take only one coefficient different from 0. Then $|S(\alpha_r)|^2 = \sum |a_n|^2$ for each $r$, and so $\Delta \ge R$.
2. Let $R = \lfloor \frac1\delta \rfloor \ge 2$ and $\alpha_r = \frac rR$. The distances are at least $\frac1R \ge \delta$. By part 1, $\Delta \ge R > \frac1\delta - 1$.

So a constant that is true for all points with the distance $\delta$ is at least $\max(N, \frac1\delta - 1)$. This is at least half of the constant $N + \frac1\delta - 1$.
:::

::: solution exr:anls-two-rows
The matrix has the rows $(1, 1, 0)$ and $(0, 1, 1)$. The dual form is
$$ |b_1|^2 + |b_1 + b_2|^2 + |b_2|^2 = 2|b_1|^2 + 2|b_2|^2 + 2 \operatorname{Re} b_1 \overline{b_2} \le 3 \big( |b_1|^2 + |b_2|^2 \big) , $$
because $2 |b_1 b_2| \le |b_1|^2 + |b_2|^2$. There is equality exactly for $b_1 = b_2$. So $\Delta = 3$ is the least constant, in both forms.

In the first form the difference of the two sides is a sum of squares:
$$ 3 \sum_n |a_n|^2 - |a_1 + a_2|^2 - |a_2 + a_3|^2 = |a_1 - a_2 + a_3|^2 + |a_1 - a_3|^2 . $$
So there is equality exactly for the multiples of $(1, 2, 1)$. The proof of duality gives the same vector: for $b_1 = b_2 = 1$ the numbers $\sum_r c_{rn} b_r$ are $1, 2, 1$.
:::

::: solution exr:anls-hilbert-classical
For an integer $k \ne 0$ one integration by parts gives $\int_0^1 (x - \frac12) e(kx) \, dx = \frac1{2\pi i k}$. For $k = 0$ the integral is 0. We multiply out $|U|^2 = \sum_{r, s} u_r \overline{u_s} \, e((r - s)x)$ and get
$$ \int_0^1 \Big( x - \frac12 \Big) |U(x)|^2 \, dx = \frac1{2\pi i} \sum_{r \ne s} \frac{u_r \overline{u_s}}{r - s} . $$
On $[0, 1]$ we have $|x - \frac12| \le \frac12$, and $\int_0^1 |U|^2 = \sum |u_r|^2$ by @eq:anls-parseval. So the integral is at most $\frac12 \sum |u_r|^2$ in absolute value. Multiply by $2\pi$. For $u \ne 0$ the inequality is strict, since $|x - \frac12| < \frac12$ for $0 < x < 1$.
:::

::: solution exr:anls-gallagher-best
1. Suppose that $|f(u)| \le \frac A\delta \int_I |f| + B \int_I |f'|$ for all $f$. For $f = 1$ this says $1 \le A$. For $0 < \eta < \frac\delta2$ let $f(x) = \big( 1 - \frac{(x - u)^2}{\eta^2} \big)^2$ for $|x - u| \le \eta$ and $f(x) = 0$ for other $x \in I$. This function has a continuous derivative. It increases from 0 to 1 and decreases to 0, so $\int_I |f'| = 2$. Also $\int_I |f| \le 2\eta$. So $1 \le \frac{2A\eta}\delta + 2B$, and $\eta \to 0$ gives $B \ge \frac12$.
2. Let $I = [u, u + \delta]$. In the mean of $\int_x^u f'(t) \, dt$ over $x \in I$ a point $t$ counts for $x \in [t, u + \delta]$, which has a length of at most $\delta$. So the constants are $\frac1\delta$ and 1. The second one is again the best: take the right half of the bump.
:::

::: solution exr:anls-minus-one
Take $0 < \delta \le 1$. Let $T(\beta) = \sum_n a_n e(Kn\beta)$. The frequencies $Kn$ with $M < n \le M + N$ lie in an interval with $K(N - 1) + 1$ integers, and the other coefficients in this interval are 0. We have $T(\frac{\alpha_r + k}K) = S(\alpha_r)$, because $e(nk) = 1$.

The points have the distance $\frac\delta K$. Indeed the difference of two of them, minus an integer, is $\frac1K (\alpha_r - \alpha_s + m)$ with an integer $m$. For $r \ne s$ its absolute value is at least $\frac\delta K$. For $r = s$ and different $k$ we have $m \ne 0$, and it is at least $\frac1K \ge \frac\delta K$. So @thm:anls-additive gives
$$ K \sum_r |S(\alpha_r)|^2 \le \Big( K(N - 1) + 1 + \frac K\delta \Big) \sum_n |a_n|^2 . $$
Divide by $K$ and let $K \to \infty$. The points and the coefficients do not depend on $K$, so the inequality stays true in the limit, with the constant $N - 1 + \frac1\delta$.
:::

::: solution exr:anls-square-plus-one
We may take $N \ge 4$. Let $Q = \lfloor \sqrt N \rfloor$. If $n^2 + 1$ is a prime above $Q$, then $n^2 \not\equiv -1 \pmod p$ for each prime $p \le Q$. So $\nu(2) = 1$, $\nu(p) = 2$ for $p \equiv 1 \pmod 4$ and $\nu(p) = 0$ for $p \equiv 3 \pmod 4$. The factors in $L$ are $h(2) = 1$ and $h(p) = \frac2{p - 2}$ for $p \equiv 1$.

Let $r(n) = \frac14 r_2(n)$. By @ex:ands-two-squares, $r = 1 * \chi_4$. So $r$ is multiplicative with $r(2^k) = 1$, and $r(p^k) = k + 1$ for $p \equiv 1$. For $p \equiv 3$ it is 1 for even $k$ and 0 for odd $k$. As in the proof of @cor:anls-twin, $h(p) \ge \sum_{k \ge 1} \frac{k + 1}{p^k}$ for $p \equiv 1$, and $h(2) = \sum_{k \ge 1} 2^{-k}$. So $L \ge \sum \frac{r(m)}m$ over all $m \le Q$ without a prime factor $p \equiv 3$. If $r(n) \ne 0$, then $n = m\ell^2$ with such an $m$, where $\ell$ has only prime factors $p \equiv 3$, and $r(n) = r(m)$. Hence
$$ \sum_{n \le Q} \frac{r(n)}n \le \sum_\ell \frac1{\ell^2} \sum_m \frac{r(m)}m \le \frac{\pi^2}6 L . $$
By @prop:ands-circle and partial summation the left side is $\frac\pi4 \log Q + O(1)$. It is at least $r(1) = 1$. So $L \ge c \log Q$ with an absolute $c > 0$.

The $n$ with $n^2 + 1 \le Q$ are fewer than $\sqrt Q$. By @thm:anls-sieve the total number is at most $\sqrt Q + \frac{2N}{c \log Q} = O\big( \frac N{\log N} \big)$.
:::

::: solution exr:anls-two-p-plus-one
Let $Q = \lfloor \sqrt x \rfloor$ with $x \ge 16$, and let $n > Q$ and $2n + 1$ be prime. Modulo each odd prime $p \le Q$ the number $n$ misses the class 0 and the class $b$ with $2b \equiv -1$. They are different. Modulo 2 it misses the class 0. So $\nu(p)$ is the same as for twin primes, and $L$ is the same. The proof of @cor:anls-twin gives the claim.

For $n + 6$ the two classes are 0 and $-6$. They are equal for $p = 2$ and $p = 3$. So $\nu(3) = 1$, and the factor for 3 is $\frac12$ and not 2. Let $L_0$ be the sum over the $q \le Q$ that are not divisible by 3. The sum for the twins is at most $3L_0$, and the new sum is at least $L_0$. So the order stays the same.
:::

::: solution exr:anls-k-classes
We may take $N \ge 4$. Let $Q = \lfloor \sqrt N \rfloor$, and put $\nu(p) = k$ for the primes $p > k$ and $\nu(p) = 0$ for $p \le k$. Bernoulli's inequality gives $(1 - \frac1p)^k \ge 1 - \frac kp$. So for $p > k$
$$ \frac k{p - k} = \Big( 1 - \frac kp \Big)^{-1} - 1 \ge \Big( 1 - \frac1p \Big)^{-k} - 1 = \sum_{j \ge 1} \frac{d_k(p^j)}{p^j} , $$
where $d_k(n)$ is the number of ways to write $n$ as a product of $k$ positive integers. As before, $L \ge \sum \frac{d_k(n)}n$ over all $n \le Q$ without a prime factor $p \le k$. If we also admit the primes $p \le k$, then the sum grows at most by the factor $C_k = \prod_{p \le k} (1 - \frac1p)^{-k}$. So
$$ C_k L \ge \sum_{n \le Q} \frac{d_k(n)}n \ge \Big( \sum_{a \le Q^{1/k}} \frac1a \Big)^k \ge \Big( \frac{\log Q}k \Big)^k . $$
For the second step, a product of $k$ numbers up to $Q^{1/k}$ is at most $Q$. Since $Q \ge N^{1/4}$, we get $L \ge c_k \log^k N$, and the set has at most $\frac{2N}L$ elements.
:::

::: solution exr:anls-zeta-derivative
Let $T$ be large, $x = 2T$ and $r = \frac1{\log x}$. For $s$ near the critical line put $D(s) = \sum_{n \le x} n^{-s}$ and $E(s) = \zeta(s) - D(s)$. The function $E$ is holomorphic for $s \ne 1$, since $x$ is fixed.

*The error.* Let $s_0 = \frac12 + it$ with $T \le t \le 2T$, and $|s - s_0| \le r$. Then $|x^{1/2 - s}| \le x^r = e$. By @lem:anzf-approximation
$$ |E(s)| \le \frac{e \sqrt x}{|s - 1|} + O(e \, x^{-1/2}) = O(T^{-1/2}) . $$
By @thm:cif-estimates $E'(s_0) = O(T^{-1/2} \log T)$. So $\int_T^{2T} |E'(\frac12 + it)|^2 \, dt = O(\log^2 T)$.

*The main part.* We have $D'(\frac12 + it) = -\sum_{n \le x} \frac{\log n}{\sqrt n} n^{-it}$. By @thm:anls-mean-value and partial summation
$$ \int_T^{2T} |D'(\tfrac12 + it)|^2 \, dt = \sum_{n \le 2T} \frac{\log^2 n}n (T + O(n)) = \frac T3 \log^3 T + O(T \log^2 T) . $$
By the inequality of Cauchy and Schwarz the mixed terms are $O((T \log^3 T \cdot \log^2 T)^{1/2}) = O(T)$. So the integral of $|\zeta'|^2$ over $[T, 2T]$ is $\frac T3 \log^3 T + O(T \log^2 T)$ for all $T$ above an absolute $T_1$.

*All of $[0, T]$.* Use this for $2^{-j}T$ as long as $2^{-j}T \ge T_1$. The rest of the interval gives $O(1)$. Since $(\log T - j \log 2)^3 = \log^3 T + O(j^3 \log^2 T)$ for $1 \le j = O(\log T)$ and $\sum j^3 2^{-j}$ converges, the sum is $\frac T3 \log^3 T + O(T \log^2 T)$.
:::

::: solution exr:anls-l-half
*A finite sum.* Let $\chi \ne \chi_0$. The series for $L(\frac12, \chi)$ converges, so we may add it in blocks of length $p$. For $1 \le a < p$ let
$$ w_a = \lim_{K \to \infty} \Big( \sum_{k = 0}^K \frac1{\sqrt{a + kp}} - 2 \sqrt{\frac Kp} \Big) = \frac1{\sqrt a} + c_a . $$
The terms with $k \ge 1$ are $\frac1{\sqrt p} (k + \frac ap)^{-1/2}$. Their sum up to $K$ lies between those of $\frac1{\sqrt p} (k + 1)^{-1/2}$ and $\frac1{\sqrt p} k^{-1/2}$, and both differ from $2 \sqrt{K/p}$ by $O(p^{-1/2})$. So $c_a = O(p^{-1/2})$ with an absolute constant. The limit exists, because the differences of the terms and of $\frac2{\sqrt p} (\sqrt k - \sqrt{k - 1})$ are $O(p^{-1/2} k^{-3/2})$. Since $\sum_a \chi(a) = 0$, the subtracted term changes nothing, and $L(\frac12, \chi) = \sum_{a = 1}^{p - 1} \chi(a) w_a$.

*Orthogonality.* By @thm:anch-orthogonality
$$ \sum_{\chi \bmod p} \Big| \sum_a \chi(a) w_a \Big|^2 = (p - 1) \sum_{a = 1}^{p - 1} w_a^2 . $$
Here $\sum_a w_a^2 = \sum_a \frac1a + O\big( p^{-1/2} \sum_a a^{-1/2} \big) + O(1) = \log p + O(1)$. The principal character gives $\big( \sum_a w_a \big)^2 = O(\sqrt p)^2 = O(p)$. We subtract it and get $p \log p + O(p)$.

So $|L(\frac12, \chi)|$ is about $\sqrt{\log p}$ in mean square over the characters, as $\zeta$ is on the line.
:::

::: solution exr:anls-one-modulus
Multiply out and use @thm:anch-orthogonality. The left side is
$$ \varphi(q) {\sum_{b \bmod q}}^{\!\!*} \, \Big| \sum_{n \equiv b} a_n \Big|^2 , $$
where $n$ runs over $(M, M + N]$. A class has at most $\frac Nq + 1$ elements in the interval. By the inequality of Cauchy and Schwarz the square is at most $(\frac Nq + 1) \sum_{n \equiv b} |a_n|^2$. Sum over $b$.

Let $q \mid N$ and $a_n = 1$ for $\gcd(n, q) = 1$, and $a_n = 0$ for other $n$. Then the left side is $\varphi(q)^2 \frac{N^2}{q^2}$, and $\sum |a_n|^2 = \varphi(q) \frac Nq$. So the left side is $\varphi(q) \frac Nq \sum |a_n|^2$.
:::

::: solution exr:anls-mean-nonresidue
Let $p_1 = 2 < p_2 < \cdots$ be the primes, and let $\Pi$ be the number of odd primes $p \le x$. Constants in $O$ are absolute.

*One value.* Let $k \ge 1$ and $q_k = 8p_2 \cdots p_k$. The class of $p > p_k$ modulo 8 determines $\big( \frac2p \big)$, and with it the class modulo $p_j$ determines $\big( \frac{p_j}p \big)$ by @thm:rcp-reciprocity. For a given class modulo 8, half of the classes modulo $p_j$ give $+1$ and half give $-1$ (@prop:qres-half). So by the Chinese remainder theorem each choice of the $k$ signs belongs to $2^{-k} \varphi(q_k)$ classes modulo $q_k$. By the theorem of Chapter 5 the share of the primes with $n_p = p_k$ tends to $2^{-k}$.

*Values up to $c \log x$.* If $n_p \ge p_k$ and $p > p_k$, then the first $k - 1$ signs are $+1$. So $p$ is in one of $2^{1 - k} \varphi(q_{k - 1})$ classes modulo $q_{k - 1}$. From $4^m \ge \prod_{p \le m} p$ we get $q_{k - 1} \le 4 \cdot 4^{p_k}$. Let $p_k \le \frac14 \log x$. Then $q_{k - 1} \le 4x^{0.35} \le \sqrt x$ for large $x$. By @thm:anls-brun-titchmarsh the number of these $p \le x$ is at most
$$ 2^{1 - k} \varphi(q_{k - 1}) \cdot O\Big( \frac x{\varphi(q_{k - 1}) \log x} \Big) + k = O(2^{-k} \Pi) . $$
We used @thm:cheb-bounds. The $k$ counts the primes up to $p_k$, and it is smaller than $2^{-k} \Pi$ for large $x$. So the primes with $p_k = n_p > y$ and $p_k \le \frac14 \log x$ give to the mean at most $O\big( \sum_{p_k > y} p_k 2^{-k} \big)$. This is small for large $y$, uniformly in $x$, because $p_k = O(k^2)$.

*Values up to $\log^8 x$.* Let $K$ be the largest index with $p_K \le \frac14 \log x$. By @thm:cheb-bounds $K$ is at least a constant times $\frac{\log x}{\log\log x}$. By the last bound at most $O(2^{-K} \Pi)$ primes have $n_p > \frac14 \log x$. Those with $n_p \le \log^8 x$ give to the mean at most $O(2^{-K} \log^8 x)$, and this tends to 0.

*The others.* Use @lem:anls-exceptions with $N = x$ and $y = \log^8 x$. Let $m = \lfloor \frac{2 \log x}{\log y} \rfloor$. Each product of $m$ primes up to $y$ is at most $x^2$, and one number comes from at most $m! \le m^m$ ordered products. So $\Psi \ge \big( \frac{\pi(y)}m \big)^m$. For large $x$ we have $\pi(y) \ge \frac y{4 \log y}$ and $m \le \frac{2 \log x}{\log y}$, so
$$ \frac{\pi(y)}m \ge \frac y{8 \log x} = \frac{\log^7 x}8 , \qquad m \ge \frac{\log x}{4 \log\log x} - 1 . $$
Hence $\Psi \ge x^{7/4 - \varepsilon}$ for each $\varepsilon > 0$ and large $x$. So at most $2x^{1/4 + \varepsilon}$ primes $p \le x$ have $n_p > \log^8 x$. For them $n_p < \sqrt p + 1 \le 2\sqrt x$ (@prop:qres-least-nonresidue). They give at most $4x^{3/4 + \varepsilon}$ to the sum of all $n_p$, and this divided by $\Pi$ tends to 0.

*The limit.* For fixed $y$ the primes with $n_p \le y$ give $\sum_{p_k \le y} p_k 2^{-k} + o(1)$ to the mean. The rest is at most a number that tends to 0 for $y \to \infty$, plus $o(1)$. So the mean tends to $\sum_k p_k 2^{-k}$. The first terms are $1 + 0.75 + 0.625 + 0.4375 + 0.34375 + \cdots$, and 40 terms give 3.6746. In the table of Section 10.7 the mean up to $10^5$ is 3.6004.
:::

::: solution exr:anls-large-values
1. Let $b_n$ be the sum of $a_{n_1} \cdots a_{n_k}$ over all $n_1 \cdots n_k = n$ with $n_i \le N$. Then the $k$-th power of $\sum a_n \chi(n)$ is $\sum_{n \le N^k} b_n \chi(n)$, and $|b_n| \le d_k(n)$, the number of ways to write $n$ as a product of $k$ positive integers. Each of the $\mathcal R$ pairs gives at least $V^{2k}$ to the left side of @eq:anls-multiplicative. So
$$ \mathcal R \, V^{2k} \le (N^k + Q^2) \sum_{n \le N^k} d_k(n)^2 . $$
First, $d_k(n)^2 \le d_{k^2}(n)$. Let $n = x_1 \cdots x_k = y_1 \cdots y_k$. There is a matrix of positive integers $z_{ij}$ with the products $x_i$ in the rows and $y_j$ in the columns. To find it, take one prime at a time. Then we have to fill a matrix of integers $\ge 0$ with given sums. We fill it entry by entry, and each time take the largest number that the rest of the row and of the column permits. The matrix determines the $x_i$ and the $y_j$, and its $k^2$ entries have the product $n$.

Second, $\sum_{n \le x} d_j(n) \le x(1 + \log x)^{j - 1}$ for $x \ge 1$. This holds for $j = 1$. The step from $j - 1$ to $j$ is
$$ \sum_{n \le x} d_j(n) = \sum_{a \le x} \sum_{b \le x/a} d_{j - 1}(b) \le \sum_{a \le x} \frac xa (1 + \log x)^{j - 2} \le x (1 + \log x)^{j - 1} . $$
Take $j = k^2$ and $x = N^k$.
2. The bound is $2Q^4 Q^{-4\sigma} (1 + 2 \log Q)^{k^2 - 1}$, so $\mathcal R = O_{k, \varepsilon}(Q^{4(1 - \sigma) + \varepsilon})$. For $\sigma$ near 1 almost no character has a sum of this size. Bounds of this kind lead to theorems on the density of zeros of L-functions.
:::

::: solution exr:anls-twin-constant
1. Here $h(2) = 1$ and $h(p) = \frac2{p - 2}$ for $p > 2$. Let $f(n) = n h(n)$ for squarefree $n$ and $f(n) = 0$ otherwise. Then $f(2) = 2$ and $f(p) = 2 + \frac4{p - 2}$. Write $f = \tau * g$. The power series of $\tau$ at $p$ is $(1 - z)^{-2}$, so $\sum_k g(p^k) z^k = (1 + f(p) z)(1 - z)^2$, and
$$ g(p) = f(p) - 2 , \quad g(p^2) = 1 - 2f(p) , \quad g(p^3) = f(p) , \quad g(p^k) = 0 \text{ for } k \ge 4 . $$
So $g(2) = 0$, $g(p) = O(\frac1p)$, and $g(p^2)$ and $g(p^3)$ are bounded. Hence $\sum_d |g(d)| d^{-3/4}$ converges.

By @thm:ands-divisor and partial summation $\sum_{m \le y} \frac{\tau(m)}m = \frac12 \log^2 y + O(1 + \log y)$ for $y \ge 1$. So
$$ L = \sum_{n \le Q} \frac{f(n)}n = \sum_{d \le Q} \frac{g(d)}d \Big( \frac12 \log^2 \frac Qd + O(1 + \log Q) \Big) = \frac G2 \log^2 Q + O(1 + \log Q) , \quad G = \sum_{d \ge 1} \frac{g(d)}d . $$
In the last step $\log^2 \frac Qd = \log^2 Q + O(\log Q \cdot \log d)$ for $d \le Q$, the series $\sum \frac{|g(d)| \log d}d$ converges, and the terms $d > Q$ of $G$ are together $O(Q^{-1/4})$.

The factor of $G$ at 2 is $\frac14 (1 + 1) = \frac12$. For $p > 2$ it is
$$ \Big( 1 - \frac1p \Big)^2 \Big( 1 + \frac2{p - 2} \Big) = \frac{(p - 1)^2}{p(p - 2)} = \Big( 1 - \frac1{(p - 1)^2} \Big)^{-1} . $$
So $G = \frac1{2C_2}$ and $L \sim \frac{\log^2 Q}{4C_2}$.
2. Let $Q = \lfloor \frac{\sqrt x}{\log x} \rfloor$. Then $Q^2 = o(x)$ and $\log Q \sim \frac12 \log x$, so $L \sim \frac{\log^2 x}{16 C_2}$. The number of twin primes is at most
$$ Q + \frac{x + Q^2}L = (1 + o(1)) \frac{16 C_2 x}{\log^2 x} = (8 + o(1)) \, \frac{2C_2 x}{\log^2 x} . $$
For $x = 10^6$ the best $Q$ gives the bound 41868.0, and the conjectured number is 6917.5. The quotient is 6.1. The limit 8 is still far away, because $L$ has a second term of the order $\log Q$.
:::

::: solution exr:anls-linnik-note
1. Use @thm:anls-sieve with $N = X$ and $Q = \lfloor \sqrt X \rfloor$, and with $\nu(p) = f(p)$ for the $Y$ primes and $\nu(p) = 0$ for the others. For the $Y$ primes $\frac{f(p)}{p - f(p)} \ge \frac{f(p)}p \ge \tau$. So $L \ge Y\tau$, and $Z \le \frac{2X}{Y\tau}$.
2. This part is a reading task. The constant $20\pi$ and the exponent of $\tau$ in the note are not the best, but the idea is there: many sums at rational points cannot all be large. For $\tau = \frac12$ both bounds have the same order. This is the case that Linnik needs for the least nonresidue.
:::

::: solution exr:anls-random-points
1. Let $\alpha_r = \frac rR$. By the orthogonality of the numbers $e(\frac{br}R)$ we have $\sum_r |S(\frac rR)|^2 = R \sum_{b \bmod R} \big| \sum_{n \equiv b} a_n \big|^2$. A class modulo $R$ has at most $\lceil \frac NR \rceil$ elements in the interval, and some class has this number. So the inequality of Cauchy and Schwarz gives the constant $R \lceil \frac NR \rceil$, with equality if $a_n = 1$ on this class and 0 otherwise.
2. The program draws 50 sets of random points for each $R$, with the seed 7, and takes the mean of @alg:anls-best-constant.

| $R$ | Random points, mean of $\Delta$ | Equally spaced points |
| --- | --- | --- |
| 10 | 46.25 | 20 |
| 20 | 67.29 | 20 |
| 40 | 102.51 | 40 |

Two random points are often much closer than $\frac1N$, and then their sums are nearly the same number. So the constant for random points is 2 to 3 times as large. The least distance matters, as in @thm:anls-additive. The program is in `examples/T3/largesieve/constant.go`.
:::

::: solution exr:anls-lean
We take $a_n = \overline{\sum_r c_{rn} b_r}$ and follow the proof of @lem:anls-duality. The steps `h1`, `h2` and `h3` are the exchange of the two sums, the triangle inequality and the inequality of Cauchy and Schwarz. The hypothesis $0 \le \Delta$ is needed for the case $E = 0$. The other direction is the same theorem for the transposed matrix `fun n r => c r n`.

```lean
import Mathlib

open Finset ComplexConjugate

/-- One direction of the duality principle. -/
theorem duality {ι κ : Type*} [Fintype ι] [Fintype κ] (c : ι → κ → ℂ) (Δ : ℝ) (hΔ : 0 ≤ Δ)
    (h : ∀ a : κ → ℂ, ∑ r, ‖∑ n, c r n * a n‖ ^ 2 ≤ Δ * ∑ n, ‖a n‖ ^ 2) (b : ι → ℂ) :
    ∑ n, ‖∑ r, c r n * b r‖ ^ 2 ≤ Δ * ∑ r, ‖b r‖ ^ 2 := by
  set a : κ → ℂ := fun n => conj (∑ r, c r n * b r) with ha
  set E : ℝ := ∑ n, ‖∑ r, c r n * b r‖ ^ 2 with hE
  have hE0 : 0 ≤ E := sum_nonneg fun _ _ => sq_nonneg _
  have haE : ∑ n, ‖a n‖ ^ 2 = E :=
    sum_congr rfl fun n _ => by rw [show ‖a n‖ = ‖∑ r, c r n * b r‖ from RCLike.norm_conj _]
  -- exchange the two sums
  have h1 : (E : ℂ) = ∑ r, b r * ∑ n, c r n * a n := by
    have : (E : ℂ) = ∑ n, a n * ∑ r, c r n * b r := by
      rw [hE]
      push_cast
      exact sum_congr rfl fun n _ => (Complex.conj_mul' _).symm
    rw [this]
    simp_rw [mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun r _ => sum_congr rfl fun n _ => by ring
  -- the triangle inequality, then Cauchy and Schwarz
  have h2 : E ≤ ∑ r, ‖b r‖ * ‖∑ n, c r n * a n‖ := by
    calc E = ‖(E : ℂ)‖ := by rw [Complex.norm_real, Real.norm_of_nonneg hE0]
      _ ≤ ∑ r, ‖b r * ∑ n, c r n * a n‖ := by rw [h1]; exact norm_sum_le _ _
      _ = _ := by simp only [norm_mul]
  have h3 : E ^ 2 ≤ (∑ r, ‖b r‖ ^ 2) * (Δ * E) := by
    calc E ^ 2 ≤ (∑ r, ‖b r‖ * ‖∑ n, c r n * a n‖) ^ 2 := by gcongr
      _ ≤ (∑ r, ‖b r‖ ^ 2) * ∑ r, ‖∑ n, c r n * a n‖ ^ 2 := sum_mul_sq_le_sq_mul_sq _ _ _
      _ ≤ _ := by
        have := h a
        rw [haE] at this
        gcongr
  rcases hE0.eq_or_lt with h0 | h0
  · rw [← h0]
    exact mul_nonneg hΔ (sum_nonneg fun _ _ => sq_nonneg _)
  · nlinarith
```
:::
