---
title: The theorem
---

All parts are ready. The conductors fall into ranges, and each range has its tool.

::: theorem thm:anbv-bombieri-vinogradov (Bombieri and Vinogradov)
Let $A > 0$ and $B = A + 5$. For all $x \ge 3$ and all $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \ \max_{y \le x} \ \max_{\gcd(a, q) = 1} \Big| \psi(y; q, a) - \frac{y}{\varphi(q)} \Big| = O_A\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-bombieri-vinogradov}
The constant depends only on $A$, and this proof gives no way to compute it.
:::

This is the [[bombieri-vinogradov-theorem|**Bombieri-Vinogradov theorem**]]. It reaches the same $Q$ as the generalized Riemann hypothesis, up to the power of the logarithm.

::: proof
Let $L = \log x$, $R_1 = L^{A + 5}$ and $1 \le Q \le \sqrt x \, L^{-B}$. The left side is the sum of $E^*(x, q)$. We start from @eq:anbv-collected and bound the inner sums there by the third part of @lem:anbv-phi-sum, which is at most $\frac{C(1 + L)}{\varphi(r)}$. There are three contributions.

*Step 1: the cost of the reduction.* It is $2 Q L^2 \le 2 \sqrt x \, L^2 = O_A(x L^{-A})$.

*Step 2: small conductors.* These are the $r \le R_1$, with the principal part $r = 1$. There are at most $\varphi(r)$ primitive characters modulo $r$, and each has the weight $\frac{C(1 + L)}{\varphi(r)}$. By @lem:anbv-small-conductors with $D = A + 5$ the contribution is at most $R_1 \cdot C(1 + L) \cdot O_A\big( x e^{-\frac\kappa2 \sqrt L} \big) = O_A\big( x L^{A + 6} e^{-\frac\kappa2 \sqrt L} \big) = O_A(x L^{-A})$.

*Step 3: large conductors.* The rest is $R_1 < r \le Q$. We cut it into blocks $R < r \le 2R$ with $R = 2^i R_1 < Q$. In a block $\frac{1}{\varphi(r)} \le \frac1R \cdot \frac{r}{\varphi(r)}$. So the block contributes at most
$$ \frac{C(1 + L)}{R} \sum_{r \le 2R} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x} |\psi(y, \chi)| = O\Big( L^5 \Big( \frac xR + x^{5/6} + x^{1/2} R \Big) \Big) $$
by @thm:anbv-vaughan-mean with $\lfloor 2R \rfloor$ in place of $Q$. Now add the blocks. The numbers $\frac1R$ and $R$ form geometric series with the sums at most $\frac{2}{R_1}$ and $2Q$. The number of blocks is $O(L)$. The large conductors contribute
$$ O\Big( \frac{x L^5}{R_1} + x^{5/6} L^6 + x^{1/2} Q L^5 \Big) . $$ {#eq:anbv-large-conductors}
The first term is $x L^{-A}$ by the choice of $R_1$. The second is $O_A(x L^{-A})$. The third is at most $x L^{5 - B} = x L^{-A}$ by the choice of $B$.
:::

@fig:anbv-ranges shows where each part of the proof works. The third term of @eq:anbv-large-conductors stops us at $\sqrt x$. It comes from the term $Q^2$ in the large sieve, which counts the characters up to a constant. For $Q > \sqrt x$ the term $Q^2$ is larger than the length $x$ of the sum, and the large sieve gains nothing from this length. The first term stops us at the other end: it is good only if $r$ is larger than a power of $\log x$. So the large sieve needs help for small conductors.

::: figure fig:anbv-ranges {fig=t3-anbv-ranges width=0.95}
The conductors $r$ on a logarithmic scale, and the tool for each range: Siegel and Walfisz up to $(\log x)^{A + 5}$, then the mean value theorem with $U = x^{1/3}$ and with $U = x^{2/3} r^{-1}$. Beyond $\sqrt x$ the bound is worse than the trivial one.
:::

## What can be computed

The constants in Steps 1 and 3 depend at most on $A$, and they can be computed from the proofs. In Step 2 we used @thm:ansg-siegel-walfisz for moduli up to a power of the logarithm larger than 5. There the constant comes from Siegel's theorem, and its proof gives no way to compute it. So for a given $x$ and $Q$ the theorem gives no number.

::: remark rem:anbv-effective (An effective form)
The obstacle is one modulus at most. By @thm:anzr-page there is at most one primitive character $\chi_1$ with a modulus $r_1 \le R_1$ and a real zero $\beta_1 > 1 - \frac{c}{2 \log R_1}$. If we leave out all $q$ that are multiples of $r_1$, then neither $\chi_1$ nor any modulus with $\chi_1$ occurs in Step 2. For the other $r \le R_1$ we use @thm:ansg-exceptional. An exceptional zero there satisfies $\beta \le 1 - \frac{c}{2 \log R_1}$, and its term is at most $\frac{x^\beta}{\beta} = O\big( x \exp(-\frac{cL}{2 \log R_1}) \big)$. This is $O_{A,N}(x L^{-N})$ for every $N$, with a constant that can be computed. So the theorem without the multiples of $r_1$ is effective.
:::

::: pitfall pit:anbv-empty-range
The theorem is about large $x$. For $A = 1$ we have $B = 6$. For $x = 10^6$ this gives $(\log x)^6 = 6.95 \cdot 10^6$, and $\sqrt x$ is only 1000. Then no $q$ satisfies the condition. The first $x > 3$ with a nonempty range is about $9 \cdot 10^{19}$. The table for $x = 10^6$ does not illustrate the theorem. It shows that the truth is much better than the proof.
:::

A smaller $B$ is known, such as $B = A + \frac72$ [@vaughan1975], but no value of $B$ matters in the applications of this chapter. The exponent $\frac12$ of $x$ matters.

::: check chk:anbv-theorem
1. The theorem with $A = 3$ gives which $B$? Up to which $Q$ does it hold for $x = e^{400}$, as a power of $e$?
2. Why can we not take $R_1 = 1$ and drop Step 2?
3. Let $x \ge 3$ and $Q \le \sqrt x (\log x)^{-6}$. How many moduli $q \in (\frac Q2, Q]$ can have $E^*(x, q) > \frac{x}{Q \sqrt{\log x}}$ at most, up to a constant?
:::
