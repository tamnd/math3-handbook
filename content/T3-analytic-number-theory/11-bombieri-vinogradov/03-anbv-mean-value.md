---
title: The mean value
---

For one character with a large conductor we cannot bound $\psi(y, \chi)$ well. The mean over all primitive characters is another matter.

## What do we expect?

Let $x = 10^6$. The next table adds $\frac{r}{\varphi(r)} |\psi(x, \chi)|$ over the primitive characters modulo $r$ for $1 < r \le Q$. The second column adds the weights $\frac{r}{\varphi(r)}$ only, so the quotient is a mean value of $|\psi(x, \chi)|$.

| $Q$ | Sum of the weights | Sum with $\lvert \psi(x, \chi) \rvert$ | Quotient |
| --- | --- | --- | --- |
| 10 | 23.08 | 10078 | 437 |
| 30 | 217.24 | 170347 | 784 |
| 100 | 2389.24 | 2752864 | 1152 |
| 1000 | 239744.60 | 430173017 | 1794 |

The mean stays near $\sqrt x = 1000$ and grows slowly, and the trivial bound for each $|\psi(x, \chi)|$ is about $10^6$. So we expect about $\sqrt x \, Q^2$ for the sum. The theorem contains this term, and two more that come from the method.

::: theorem thm:anbv-vaughan-mean (Mean value of the sums over primes)
There is an absolute constant such that for all real $x \ge 2$ and all integers $Q \ge 1$
$$ \sum_{r \le Q} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x} |\psi(y, \chi)| = O\Big( \big( x + x^{5/6} Q + x^{1/2} Q^2 \big) \log^4 x \Big) . $$ {#eq:anbv-vaughan-mean}
The constant can be computed.
:::

@fig:anbv-mean-terms compares the three terms. The largest term changes at $Q = x^{1/6}$ and at $Q = x^{1/3}$.

::: figure fig:anbv-mean-terms {fig=t3-anbv-mean-terms width=0.85}
The three terms of the theorem for $x = 10^6$ against $Q$, both axes logarithmic, without the factor $\log^4 x$. Solid: $x$. Dashed: $x^{5/6} Q$. Dotted: $x^{1/2} Q^2$. The dots are the sums of the table above with the term $\psi(x)$ for $r = 1$ added.
:::

The proof has the pattern of @thm:anex-vinogradov. There we had one additive character $e(n\alpha)$, and the denominator $q$ of $\frac aq$ gave the saving. Here the saving comes from the number of characters.

::: proof
Let $S(x, Q)$ be the left side and $L = \log 4x$, so that $L = O(\log x)$. All constants below are absolute. We use three bounds for $1 \le t \le 2x$:
$$ \sum_{n \le t} \Lambda(n) \le 4t , \qquad \sum_{n \le t} \Lambda(n)^2 \le 4tL , \qquad \sum_{k \le t} \tau(k)^2 \le t (1 + \log t)^3 \le 8 t L^3 . $$ {#eq:anbv-three-bounds}
The first is @thm:cheb-bounds, and the second follows from it, since $\Lambda(n) \le L$. For the third let $\tau_4(k)$ be the number of ways to write $k$ as an ordered product of four factors. Then $\tau^2 \le \tau_4$ at prime powers, so everywhere, and $\sum_{k \le t} \tau_4(k) \le \sum_{a, b, c \le t} \frac{t}{abc}$.

*Step 1: large $Q$.* Let $Q > \sqrt x$. In @thm:anls-bilinear we take $M = 1$, $a_1 = 1$, $N = \lfloor x \rfloor$ and $b_n = \Lambda(n)$. Then $A = 1$ and $B^2 \le 4xL$, so $S(x, Q) = O\big( \sqrt{1 + Q^2} \, \sqrt{x + Q^2} \, \sqrt{xL} \, L \big) = O\big( x^{1/2} Q^2 L^{3/2} \big)$. From now on let $Q \le \sqrt x$. The term with $r = 1$ is $\max_{y \le x} \psi(y) \le 4x$, and we take $1 < r \le Q$.

*Step 2: four sums.* Let $U$ be an integer with $1 \le U \le \sqrt x$. We choose it in Step 7. @thm:anex-vaughan with $V = U$, multiplied by $\chi(n)$ and summed over $n \le y$, gives $\psi(y, \chi) = T_1 + T_2 - T_3 + T_4$ with
$$ \begin{aligned} T_1 &= \sum_{n \le \min(U, y)} \Lambda(n) \chi(n) , & T_2 &= \sum_{d \le U} \mu(d) \chi(d) \sum_{m \le y/d} \chi(m) \log m , \\ T_3 &= \sum_{k \le U^2} c_k \, \chi(k) \sum_{h \le y/k} \chi(h) , & T_4 &= \sum_{\substack{mk \le y \\ m > U, \, k > U}} \Lambda(m) b_k \, \chi(mk) . \end{aligned} $$ {#eq:anbv-four-sums}
Here $c_k = \sum \Lambda(m) \mu(d)$ over the pairs with $md = k$, $m \le U$ and $d \le U$, and $b_k = \sum \mu(d)$ over the $d \mid k$ with $d > U$. So $|c_k| \le \sum_{m \mid k} \Lambda(m) = \log k$ and $|b_k| \le \tau(k)$.

A primitive character modulo $r$ has the weight $\frac{r}{\varphi(r)}$, and there are at most $\varphi(r)$ of them. So the weights of all characters add up to at most $\sum_{r \le Q} r \le Q^2$.

*Step 3: the short sum.* $|T_1| \le 4U$, and all these terms together are at most $4UQ^2$.

*Step 4: the first sum with a logarithm.* For primitive $\chi$ modulo $r > 1$ the sum of $\chi(m)$ over $m \le t$ is at most $\sqrt r \log r$ in absolute value (@thm:anch-polya-vinogradov). Partial summation with the increasing factor $\log m$ costs a factor $2 \log x$ at most, so $|T_2| \le 2 U \sqrt r \, \log r \, \log x$. All these terms together are at most $2 U Q^{5/2} L^2$.

*Step 5: the sum with $c_k$.* For the $k \le U$ we use the same bound of Pólya and Vinogradov. These $k$ give at most $U L \sqrt r \log r$ for each $\chi$, and $U Q^{5/2} L^2$ in total. If we did this for all $k \le U^2$, we would lose. So we cut $U < k \le U^2$ into blocks $K < k \le 2K$ with $K = 2^i U < U^2$. A block is a bilinear sum with $k \le 2K$, $h \le \frac xK$ and $kh \le y$. Its coefficients $c_k$ and 1 have the square sums $A^2 \le 2K L^2$ and $B^2 \le \frac xK$. By @thm:anls-bilinear the block costs, over all characters,
$$ O\Big( \sqrt{K + Q^2} \, \sqrt{\frac xK + Q^2} \, \sqrt x \, L \cdot L \Big) = O\Big( \sqrt x \, L^2 \Big( \sqrt x + Q \sqrt K + Q \sqrt{\frac xK} + Q^2 \Big) \Big) . $$
Here we used $\sqrt{u + v} \le \sqrt u + \sqrt v$. There are $O(L)$ blocks. The powers $\sqrt K$ and $\frac{1}{\sqrt K}$ form geometric series, and their sums are $O(U)$ and $O(U^{-1/2})$. So $T_3$ costs in total
$$ O\big( U Q^{5/2} L^2 + x L^3 + x^{1/2} Q U L^2 + x Q U^{-1/2} L^2 + x^{1/2} Q^2 L^3 \big) . $$

*Step 6: the sum with two unknown factors.* In $T_4$ we have $U < m < \frac xU$. We cut into blocks $M < m \le 2M$ with $M = 2^i U < \frac xU$. In a block $k \le \frac xM$. By @eq:anbv-three-bounds $A^2 \le \sum_{m \le 2M} \Lambda(m)^2 = O(ML)$ and $B^2 \le \sum_{k \le x/M} \tau(k)^2 = O\big( \frac xM L^3 \big)$. So $AB = O(\sqrt x \, L^2)$, and by @thm:anls-bilinear a block costs $O\big( \sqrt x \, L^3 \big( \sqrt x + Q \sqrt M + Q \sqrt{x/M} + Q^2 \big) \big)$. Now $\sqrt M$ and $\sqrt{x/M}$ are both at most $\sqrt{x/U}$, and again they form geometric series. In total $T_4$ costs
$$ O\big( x L^4 + x Q U^{-1/2} L^3 + x^{1/2} Q^2 L^4 \big) . $$
The exponent 4 has its origin here: one factor $L^2$ from $AB$, one $L$ from the maximum in the large sieve, and one $L$ from the number of blocks.

*Step 7: the choice of $U$.* The steps together give
$$ S(x, Q) = O\Big( \big( x + x^{1/2} Q^2 + U Q^{5/2} + x^{1/2} Q U + x Q U^{-1/2} \big) L^4 \Big) . $$ {#eq:anbv-before-choice}

For $Q \le x^{1/3}$ let $U = \lfloor x^{1/3} \rfloor$. Then $x^{1/2} Q U \le x^{5/6} Q$, and $x Q U^{-1/2} \le \sqrt2 \, x^{5/6} Q$ since $U \ge \frac12 x^{1/3}$. Moreover $U Q^{5/2} \le x^{1/3} Q^{3/2} \cdot Q \le x^{5/6} Q$.

For $x^{1/3} < Q \le x^{1/2}$ let $U = \lfloor x^{2/3} Q^{-1} \rfloor$. Now $x^{1/6} \le x^{2/3} Q^{-1} < x^{1/3}$, so $U \ge 1$. We compare with $x^{1/2} Q^2 > x^{7/6}$. First, $x^{1/2} Q U \le x^{7/6}$. Next, $x Q U^{-1/2} \le \sqrt2 \, x^{2/3} Q^{3/2}$, and this is less than $\sqrt2 \, x^{1/2} Q^2$ since $Q > x^{1/3}$. The last term is $U Q^{5/2} \le x^{2/3} Q^{3/2}$, and it is less than $x^{1/2} Q^2$ as well.

In both cases every term is at most a constant times one of the three terms of the theorem.
:::

The term $x^{5/6} Q$ is the balance of two costs. A larger $U$ makes $T_4$ cheaper, but $T_3$ dearer: $x^{1/2} Q U = x Q U^{-1/2}$ for $U = x^{1/3}$.

## The four parts in numbers

For $x = 10^6$ the table shows $\sum \frac{r}{\varphi(r)} \sum^* |T_j(x)|$ over $1 < r \le Q$. We took $U = V = 100$, but $U = V = 10$ for $Q = 1000$, as in Step 7.

| $Q$ | $T_1$ | $T_2$ | $T_3$ | $T_4$ | Sum with $\lvert \psi(x, \chi) \rvert$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 117 | 849 | 1452 | 9914 | 10078 |
| 30 | 1715 | 12794 | 31551 | 177022 | 170347 |
| 100 | 28810 | 251798 | 690145 | 2750469 | 2752864 |
| 1000 | 628757 | 31590015 | 11065309 | 430670814 | 430173017 |

Almost everything is in $T_4$, the sum with two unknown factors. So the identity does not make the sum smaller. It gives the sum a form for which we have an inequality. The command `go test -v ./T3/average -run TestParts -args -long` in the folder `examples` checks the table in about 90 seconds of processor time.

::: pitfall pit:anbv-max-inside
The maximum over $y$ stands inside the sum over the characters, and each $\chi$ has its own worst $y$. A bound for each fixed $y$ would not be enough. In the proof the maximum costs one logarithm, which is already in @thm:anls-bilinear.
:::

::: check chk:anbv-mean-value
1. Which of the three terms of the theorem is the largest for $x = 10^{12}$ and $Q = 10^3$?
2. Where does the proof use that $\chi$ is primitive?
3. Let $U = 1$ in @eq:anbv-before-choice. For which $Q$ is the bound still better than the trivial bound $xQ^2$ by a power of $x$?
:::
