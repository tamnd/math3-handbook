---
title: Inverse theorems
---

## Blocks

Now we know $E_n^*(f)$ and ask about $f$. The idea is to write $f$ as a sum of differences of best approximations. The degrees $2^k$ are the right choice. Then a block has a degree at most $2^k$, and Bernstein's inequality costs only a factor $2^k$ for its derivative.

::: lemma lem:jkbn-blocks (Sums of blocks) {lean="none: Mathlib has no such lemma; it comes with the Lean file of the volume"}
Let $0 < \alpha \le 1$ and $A \ge 0$. For $k \ge 0$ let $P_k$ be a trigonometric polynomial of degree at most $2^k$ with $\lVert P_k \rVert \le A \, 2^{-k\alpha}$. Then $g = \sum_{k \ge 0} P_k$ is continuous. If $\alpha < 1$, there is a $C$ that depends only on $\alpha$ with $\omega(g, h) \le C A h^\alpha$ for $0 < h \le 1$. If $\alpha = 1$, then $\omega_2(g, h) \le 10 A h$ for $h > 0$.
:::

::: proof
The series converges uniformly, so $g$ is continuous. Let $0 < h \le 1$, and let $m \ge 0$ be the integer with $2^m \le \frac1h < 2^{m+1}$. For $k \le m$ we use the derivative, and for $k > m$ the size.

*The case $\alpha < 1$.* By @thm:jkbn-bernstein $\lVert P_k' \rVert \le A \, 2^{k(1 - \alpha)}$. So for $|x - y| \le h$
$$ |g(x) - g(y)| \le h \sum_{k=0}^m A \, 2^{k(1-\alpha)} + 2 \sum_{k > m} A \, 2^{-k\alpha} \le \frac{A h \, 2^{(m+1)(1-\alpha)}}{2^{1-\alpha} - 1} + \frac{2 A \, 2^{-(m+1)\alpha}}{1 - 2^{-\alpha}} . $$
Here $2^{m+1} \le \frac2h$ in the first term and $2^{-(m+1)} < h$ in the second one. So both are at most a constant times $A h^\alpha$.

*The case $\alpha = 1$.* The second difference of $P_k$ is at most $h^2 \lVert P_k'' \rVert \le h^2 \, 4^k \cdot A \, 2^{-k}$, and also at most $4 A \, 2^{-k}$. With $2^m \le \frac1h$ and $2^{-m} < 2h$ we get
$$ \omega_2(g, h) \le A h^2 \sum_{k=0}^m 2^k + 4A \sum_{k > m} 2^{-k} \le 2^{m+1} A h^2 + 4A \, 2^{-m} \le 2Ah + 8Ah . $$
For $h > 1$ we have $\omega_2(g, h) \le 4 \lVert g \rVert \le 8A$.
:::

## The two theorems together

::: theorem thm:jkbn-inverse (Bernstein, Zygmund) {lean="none: Mathlib has no inverse theorem of approximation; the proof comes with the Lean file of the volume"}
Let $f$ be continuous of period $2\pi$.

1. Let $0 < \alpha < 1$. Then $E_n^*(f) = O(n^{-\alpha})$ for $n \to \infty$ if and only if $f$ is Hölder continuous with the exponent $\alpha$.
2. $E_n^*(f) = O(n^{-1})$ for $n \to \infty$ if and only if $f$ is in the Zygmund class.
:::

The part that goes from the rate to the function is the **inverse theorem of approximation**.

::: proof
*From $f$ to the rate, $\alpha < 1$.* If $\omega(f, \delta) \le C \delta^\alpha$, then $E_n^*(f) \le 2C (\frac{\pi}{2(n+1)})^\alpha$ by @thm:jkbn-jackson.

*From $f$ to the rate, $\alpha = 1$.* Let $q = \frac{\pi}{2(n+1)}$, and take $f_{hh}$ from @lem:jkbn-steklov with $h = q$. Its first derivative is continuous. So @thm:jkbn-favard gives $E_n^*(f_{hh}) \le q \, E_n^*(f_{hh}') \le q^2 \lVert f_{hh}'' \rVert$, and
$$ E_n^*(f) \le \lVert f - f_{hh} \rVert + q^2 \lVert f_{hh}'' \rVert \le \frac32 \, \omega_2 \Big( f, \frac{\pi}{2(n+1)} \Big) . $$ {#eq:jkbn-second-jackson}
If $\omega_2(f, h) \le Ch$, this is $O(\frac1n)$.

*From the rate to $f$.* Let $0 < \alpha \le 1$ and $E_n^*(f) \le C n^{-\alpha}$ for all $n \ge 1$. Let $S_k$ be the best approximation of $f$ in $\mathcal{T}_{2^k}$, and let $P_0 = S_0$ and $P_k = S_k - S_{k-1}$ for $k \ge 1$. Then $P_k$ has a degree at most $2^k$, and for $k \ge 1$
$$ \lVert P_k \rVert \le \lVert S_k - f \rVert + \lVert f - S_{k-1} \rVert \le C \, 2^{-k\alpha} + C \, 2^{-(k-1)\alpha} \le 3C \, 2^{-k\alpha} . $$
Moreover $\lVert P_0 \rVert \le \lVert f \rVert + E_1^*(f) \le 2 \lVert f \rVert$. The sum of the blocks is $\lim S_k = f$. So @lem:jkbn-blocks with $A = \max(3C, 2 \lVert f \rVert)$ gives the claim.
:::

For $\alpha = 1$ one would expect Lipschitz functions. They have the rate $\frac1n$, but they are not the only ones.

::: example ex:jkbn-not-lipschitz (The rate $\frac1n$ without a derivative)
Let $f(t) = \sum 2^{-k} \cos 2^k t$ as in @ex:jkbn-lacunary, and let $2^m$ be the first power of 2 with $2^m > n$. The terms with $k < m$ are in $\mathcal{T}_n$. So $E_n^*(f) \le \sum_{k \ge m} 2^{-k} = 2^{1-m} < \frac2n$. But $f$ is nowhere differentiable, so it is not Lipschitz. For $\alpha = 1$ the first computation in the proof of @lem:jkbn-blocks has $m + 1$ equal terms. It gives only $\omega(f, h) = O(h \ln \frac1h)$ for $h \to 0$.
:::

## Higher derivatives

::: corollary cor:jkbn-inverse-smooth (Rates with derivatives) {lean="none: Mathlib has no inverse theorem of approximation; the proof comes with the Lean file of the volume"}
Let $f$ be continuous of period $2\pi$, let $r \ge 1$ be an integer and $0 < \alpha \le 1$. Then $E_n^*(f) = O(n^{-r-\alpha})$ for $n \to \infty$ if and only if $f$ has a continuous derivative $f^{(r)}$ that is Hölder continuous with the exponent $\alpha$ (for $\alpha < 1$) or in the Zygmund class (for $\alpha = 1$).
:::

::: proof
*From $f$ to the rate.* If $f^{(r)}$ is continuous, then $r$ steps with @eq:jkbn-favard-step give $E_n^*(f) \le (\frac{\pi}{2(n+1)})^r E_n^*(f^{(r)})$. The last factor is $O(n^{-\alpha})$ by @thm:jkbn-inverse.

*From the rate to $f$.* We take the blocks of the last proof. Now $\lVert P_k \rVert \le A \, 2^{-k(r + \alpha)}$ for some $A$. By Bernstein's inequality $\lVert P_k^{(j)} \rVert \le 2^{kj} \lVert P_k \rVert \le A \, 2^{-k(r - j + \alpha)}$ for $0 \le j \le r$. So the series $\sum_k P_k^{(j)}$ converge uniformly for all $j \le r$. By @thm:uniform-limit-derivative, used $r$ times, $f^{(r)}$ exists and is $\sum_k P_k^{(r)}$. The blocks $P_k^{(r)}$ satisfy the condition of @lem:jkbn-blocks with $\alpha$.
:::

So for periodic functions the rate and the smoothness are the same information. In particular $f$ has derivatives of all orders if and only if $n^s E_n^*(f) \to 0$ for each $s$.

::: pitfall pit:jkbn-constants (What the constants mean)
The theorem compares powers of $n$, and it says nothing about a single $n$. The constant in $O(n^{-\alpha})$ is not the Hölder constant of $f$. The bound for it in @lem:jkbn-blocks tends to infinity for $\alpha \to 1$ and for $\alpha \to 0$.
:::

::: check chk:jkbn-inverse
1. For a function $f$ the numbers $E_n^*(f)$ have the size $n^{-1/2}$. What do you know about $\omega(f, \delta)$?
2. The numbers $E_n^*(f)$ have the size $n^{-5/2}$. How many continuous derivatives does $f$ have?
3. Where does the proof of @lem:jkbn-blocks fail for $\alpha = 1$ if one uses first differences?
:::
