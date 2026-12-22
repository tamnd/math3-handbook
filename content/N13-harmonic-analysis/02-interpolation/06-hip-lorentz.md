---
title: Lorentz spaces
---

The $L^p$ norm and the weak $L^p$ norm of $f$ depend only on the distribution function $d_f$, that is, on the sizes of the level sets. So we may replace $f$ by the simplest function with the same level sets: a decreasing function on the half-line.

::: definition def:hip-rearrangement (Decreasing rearrangement) {lean="none: Mathlib has no rearrangement of functions"}
Let $\mu$ be $\sigma$-finite and $f$ measurable on $X$. The **decreasing rearrangement** of $f$ is the function
$$ f^*(t) = \inf \{ \alpha \ge 0 : d_f(\alpha) \le t \} \qquad (t > 0) , $$
with $\inf \emptyset = \infty$.
:::

::: figure fig:hip-rearrangement {fig=n13-hip-rearrangement width=0.95}
A function $f$ with two peaks and its rearrangement $f^*$. At each height the two level sets have the same length. At the height $\frac12$ this is $\frac32 + 1 = \frac52$.
:::

In @fig:hip-rearrangement the function $f$ has a peak of height $2$ over $[0, 2]$ and a peak of height $1$ over $[\frac52, \frac92]$. Here $d_f(\alpha) = (2 - \alpha) + (2 - 2\alpha)$ for $0 \le \alpha \le 1$ and $d_f(\alpha) = 2 - \alpha$ for $1 \le \alpha \le 2$. The inverse function is $f^*(t) = 2 - t$ for $t \le 1$ and $f^*(t) = \frac{4 - t}{3}$ for $1 \le t \le 4$.

::: proposition prop:hip-rearrangement (Rules for the rearrangement) {lean="none: Mathlib has no rearrangement of functions"}
Let $f, g$ be measurable, $\alpha \ge 0$ and $s, t > 0$.

1. $f^*(t) > \alpha$ if and only if $d_f(\alpha) > t$. So $f$ and $f^*$ have the same distribution function, and $\lVert f \rVert_p = \lVert f^* \rVert_{L^p(0, \infty)}$ for $1 \le p \le \infty$.
2. $\sup_{t > 0} t^{1/p} f^*(t) = \lVert f \rVert_{p,\infty}$ for $1 \le p < \infty$.
3. $(f + g)^*(s + t) \le f^*(s) + g^*(t)$.
4. $\int_X |f g| \, d\mu \le \int_0^\infty f^*(t) \, g^*(t) \, dt$.
:::

::: proof
1. If $\alpha_k$ decreases to $\alpha$, then the sets $\{ |f| > \alpha_k \}$ increase to $\{ |f| > \alpha \}$. So $d_f$ is continuous from the right, and it is decreasing. Hence $\{ \alpha \ge 0 : d_f(\alpha) \le t \}$ is empty or the closed half-line $[f^*(t), \infty)$. This is the first claim. It says that $\{ t : f^*(t) > \alpha \}$ is the interval $(0, d_f(\alpha))$, whose length is $d_f(\alpha)$. The norms agree by the layer-cake formula.

2. If $t < d_f(\alpha)$, then $t^{1/p} f^*(t) \ge \alpha t^{1/p}$, and $t \to d_f(\alpha)$ gives "$\ge$". If $\alpha < f^*(t)$, then $d_f(\alpha) > t$ and $\alpha \, d_f(\alpha)^{1/p} \ge \alpha t^{1/p}$, and $\alpha \to f^*(t)$ gives "$\le$".

3. Let $a = f^*(s)$ and $b = g^*(t)$ be finite. The set $\{ |f + g| > a + b \}$ lies in $\{ |f| > a \} \cup \{ |g| > b \}$, so its measure is at most $s + t$.

4. By Tonelli's theorem $\int |fg| \, d\mu = \int_0^\infty \! \int_0^\infty \mu\big( \{ |f| > \alpha \} \cap \{ |g| > \beta \} \big) \, d\alpha \, d\beta$. The integrand is at most $\min(d_f(\alpha), d_g(\beta))$. This is the length of the intersection of the intervals $\{ f^* > \alpha \}$ and $\{ g^* > \beta \}$, because both start at $0$. The same formula for $f^*$ and $g^*$ completes the proof.
:::

Parts 1 and 2 show the strong and the weak norm as two norms of one function, $t^{1/p} f^*(t)$, with respect to the measure $\frac{dt}{t}$. There is a whole scale between them.

::: definition def:hip-lorentz (Lorentz space) {lean="none: Mathlib has no Lorentz spaces"}
Let $1 \le p < \infty$ and $1 \le q \le \infty$. The **Lorentz space** $L^{p,q}(\mu)$ is the set of measurable functions $f$ for which
$$ \lVert f \rVert_{p,q} = \Big( \int_0^\infty \big( t^{1/p} f^*(t) \big)^q \, \frac{dt}{t} \Big)^{1/q} \quad (q < \infty) , \qquad \lVert f \rVert_{p,\infty} = \sup_{t > 0} t^{1/p} f^*(t) $$
is finite.
:::

So $L^{p,p} = L^p$ with the same norm, and $L^{p,\infty}$ is weak $L^p$.

::: proposition prop:hip-lorentz (The second exponent) {lean="none: Mathlib has no Lorentz spaces"}
Let $1 \le p < \infty$.

1. $\lVert 1_E \rVert_{p,q} = (\frac pq)^{1/q} \mu(E)^{1/p}$ for $q < \infty$, and $\lVert 1_E \rVert_{p,\infty} = \mu(E)^{1/p}$.
2. If $1 \le q_1 < q_2 \le \infty$, then $\lVert f \rVert_{p,q_2} \le (\frac{q_1}{p})^{\frac{1}{q_1} - \frac{1}{q_2}} \lVert f \rVert_{p,q_1}$. So $L^{p,q_1} \subseteq L^{p,q_2}$.
3. $\lVert f + g \rVert_{p,q} \le 2^{1/p} \big( \lVert f \rVert_{p,q} + \lVert g \rVert_{p,q} \big)$.
:::

::: proof
1. Here $f^* = 1_{(0, \mu(E))}$, and $\int_0^{\mu(E)} t^{q/p - 1} \, dt = \frac pq \mu(E)^{q/p}$.

2. Since $f^*$ is decreasing, for each $t > 0$
$$ \big( t^{1/p} f^*(t) \big)^{q_1} = \frac{q_1}{p} \int_0^t \big( s^{1/p} f^*(t) \big)^{q_1} \frac{ds}{s} \le \frac{q_1}{p} \lVert f \rVert_{p,q_1}^{q_1} . $$
This is the case $q_2 = \infty$. For $q_2 < \infty$ we write $(t^{1/p} f^*)^{q_2} = (t^{1/p} f^*)^{q_2 - q_1} (t^{1/p} f^*)^{q_1}$ and bound the first factor by $\lVert f \rVert_{p,\infty}^{q_2 - q_1}$.

3. By part 3 of @prop:hip-rearrangement, $(f + g)^*(t) \le f^*(\frac t2) + g^*(\frac t2)$. We use Minkowski's inequality in $L^q(\frac{dt}{t})$ and substitute $t = 2s$, which gives the factor $2^{1/p}$.
:::

Part 3 is not the triangle inequality. A function with $\lVert cf \rVert = |c| \lVert f \rVert$, with a factor such as $2^{1/p}$ in the triangle inequality, and with the value $0$ only for $f = 0$, is called a quasi-norm. So each step that adds infinitely many functions in $L^{p,q}$ needs care, and the next proof avoids such sums.

::: example ex:hip-lorentz (A power that is only in weak $L^p$)
On $\mathbb{R}^n$ let $f(x) = |x|^{-n/p}$. Then $\{ |f| > \alpha \}$ is the ball of radius $\alpha^{-p/n}$, so $d_f(\alpha) = \omega_n \alpha^{-p}$ and $f^*(t) = (\omega_n / t)^{1/p}$. The function $t^{1/p} f^*(t)$ is the constant $\omega_n^{1/p}$. So $f$ is in weak $L^p$ with the norm $\omega_n^{1/p}$, and it is in no $L^{p,q}$ with $q < \infty$, because $\int_0^\infty \frac{dt}{t} = \infty$. A factor with a logarithm separates the other spaces: on $(0, 1)$ the function $t^{-1/p} (1 + \log \frac1t)^{-b}$ with $b > 0$ is in $L^{p,q}$ if and only if $bq > 1$.
:::

## Operators that are known on indicator functions

For some operators one can compute or bound $T 1_E$ but not $Tf$ for a general $f$. Is this enough?

::: definition def:hip-restricted (Restricted weak type) {lean="none: Mathlib has no notion of weak type on indicator functions"}
Let $T$ map $S(\mu)$ linearly to the measurable functions on $Y$. For $1 \le p, q \le \infty$, $T$ is of **restricted weak type** $(p, q)$ with the constant $M$ if $\lVert T 1_E \rVert_{q,\infty} \le M \mu(E)^{1/p}$ for each set $E$ of finite measure.
:::

An operator of weak type $(p, q)$ is of restricted weak type $(p, q)$ with the same constant. For one pair of exponents the converse is false. For two pairs the loss disappears between them.

::: theorem thm:hip-restricted (Interpolation of restricted weak types) {lean="none: new; Mathlib has no interpolation theorem for operators"}
Let $\mu$ and $\nu$ be $\sigma$-finite. Let $T$ be linear on $S(\mu)$ and of restricted weak type $(p_0, q_0)$ with the constant $M_0$ and $(p_1, q_1)$ with the constant $M_1$, where
$$ 1 \le p_0, p_1 \le \infty , \qquad 1 < q_0, q_1 \le \infty , \qquad p_0 \ne p_1 , \qquad q_0 \ne q_1 . $$
For $0 < \theta < 1$ let $p$ and $q$ be as in @eq:hip-theta, and suppose that $p \le q$. Then there is a constant $C$ that depends only on $p_0, q_0, p_1, q_1$ and $\theta$ with
$$ \lVert Tf \rVert_q \le C M_0^{1-\theta} M_1^{\theta} \lVert f \rVert_p \qquad (f \in S(\mu)) . $$
So $T$ has exactly one extension to a bounded operator from $L^p(\mu)$ to $L^q(\nu)$.
:::

The proof cuts both $f$ and the test function $h$ into pieces that are close to multiples of indicator functions of sets of measure about $2^k$ and $2^l$. For each pair of pieces we have two bounds and use the better one. The better one decays geometrically away from a line in the $(k, l)$ plane, so the Schur test sums the pieces.

::: proof
Since $p_0 \ne p_1$ and $q_0 \ne q_1$, we have $1 < p < \infty$ and $1 < q < \infty$.

*Step 1: two indicator functions.* Let $E$ and $F$ have finite measure. By parts 4 and 2 of @prop:hip-rearrangement, with $1_F^* = 1_{(0, \nu(F))}$,
$$ \int_F |T 1_E| \, d\nu \le \int_0^{\nu(F)} (T 1_E)^*(t) \, dt \le M_j \mu(E)^{1/p_j} \int_0^{\nu(F)} t^{-1/q_j} \, dt = K_j \, \mu(E)^{1/p_j} \nu(F)^{1/q_j'} , $$
where $K_j = q_j' M_j$. The last integral is finite because $q_j > 1$. So $Tf$ is integrable over each set of finite measure, for each $f \in S(\mu)$.

*Step 2: functions between $0$ and $1$.* Let $\varphi$ be a simple function with $0 \le \varphi \le 1$ and $\varphi = 0$ outside $E$, and let $\psi$ be the same for $F$. If $0 = c_0 < c_1 < \dots < c_m \le 1$ are the values of $\varphi$ and $0$, then $\varphi = \sum_i (c_i - c_{i-1}) 1_{\{\varphi \ge c_i\}}$. The coefficients have a sum of at most $1$, and the sets lie in $E$. The same holds for $\psi$. By linearity and Step 1
$$ \Big| \int_Y (T\varphi) \, \psi \, d\nu \Big| \le K_j \, \mu(E)^{1/p_j} \nu(F)^{1/q_j'} \qquad (j = 0, 1) . $$

*Step 3: the pieces.* Let $f \in S(\mu)$ with $f \ge 0$. For $k \in \mathbb{Z}$ let $E_k = \{ f^*(2^{k+1}) < f \le f^*(2^k) \}$. By the definition of $f^*$, $\mu(E_k) \le d_f(f^*(2^{k+1})) \le 2^{k+1}$. The function $f^*$ takes finitely many values. It is $\lVert f \rVert_\infty$ near $t = 0$, and it is $0$ for $t \ge \mu\{ f \ne 0 \}$. So only finitely many $E_k$ are not empty, and almost everywhere
$$ f = \sum_k f^*(2^k) \, \varphi_k \quad \text{with simple functions} \quad 0 \le \varphi_k \le 1_{E_k} . $$
Let $a_k = 2^{k/p} f^*(2^k)$. Since $f^*$ is decreasing, $2^{k-1} f^*(2^k)^p \le \int_{2^{k-1}}^{2^k} (f^*)^p \, dt$, and the sum over $k$ gives $\lVert a \rVert_{\ell^p} \le 2^{1/p} \lVert f \rVert_p$. In the same way we write $h \in S(\nu)$, $h \ge 0$, as $h = \sum_l h^*(2^l) \psi_l$, and $b_l = 2^{l/q'} h^*(2^l)$ has $\lVert b \rVert_{\ell^{q'}} \le 2^{1/q'} \lVert h \rVert_{q'}$.

*Step 4: the kernel.* By Step 2, with $L_j = 2^{1/p_j + 1/q_j'} K_j$,
$$ \Big| \int_Y (Tf) \, h \, d\nu \Big| \le \sum_{k, l} a_k b_l N(k, l) , \qquad N(k, l) = \min_{j = 0, 1} L_j \, 2^{k (\frac{1}{p_j} - \frac1p) + l (\frac{1}{q_j'} - \frac{1}{q'})} . $$
Let $a = \frac{1}{p_0} - \frac{1}{p_1}$, $b = \frac{1}{q_1} - \frac{1}{q_0}$ and $w = ak + bl$. By @eq:hip-theta the exponent is $\theta w$ for $j = 0$ and $-(1 - \theta) w$ for $j = 1$. Choose the real number $w_0$ with $2^{w_0} = L_1 / L_0$. At $w = w_0$ both numbers in the minimum are $L = L_0^{1-\theta} L_1^\theta$. So with $\eta = \min(\theta, 1 - \theta)$
$$ N(k, l) \le L \, 2^{-\eta |ak + bl - w_0|} . $$
Here $a$ and $b$ are not $0$. For fixed $l$ the numbers $ak + bl - w_0$ with $k \in \mathbb{Z}$ have the distance $|a|$ from each other, so $\sum_k N(k, l) \le L D_a$ with $D_a = 2 / (1 - 2^{-\eta |a|})$. For fixed $k$ the sum over $l$ is at most $L D_b$.

*Step 5: the sum.* By @prop:hip-schur with counting measures and $u = v = 1$, the matrix $N$ has norm at most $LD$ on $\ell^p$, with $D = \max(D_a, D_b)$. So the double sum is at most $L D \lVert a \rVert_{\ell^p} \lVert b \rVert_{\ell^{p'}}$. Because $p \le q$, we have $q' \le p'$ and $\lVert b \rVert_{\ell^{p'}} \le \lVert b \rVert_{\ell^{q'}}$. This is the only place that uses $p \le q$. Together,
$$ \Big| \int_Y (Tf) \, h \, d\nu \Big| \le 2^{1/p + 1/q'} L D \, \lVert f \rVert_p \lVert h \rVert_{q'} \qquad (f, h \ge 0) . $$
A complex $f \in S(\mu)$ is a combination of four functions of this kind with the coefficients $1, -1, i, -i$, and none of them has a larger norm. The same holds for $h$. This costs a factor of at most $16$. Now @lem:hip-converse gives the bound with $C = 16 \cdot 4^{1/p + 1/q'} D \, (q_0')^{1-\theta} (q_1')^{\theta}$. The extension exists and is unique, because $S(\mu)$ is dense in $L^p(\mu)$.
:::

If $T$ is already a bounded linear operator on some $L^r(\mu)$ with $r < \infty$, then the extension agrees with it on $L^p \cap L^r$ by @rem:hip-extension. Chapter 3 uses the theorem in this form for the Hilbert transform.

The three conditions on the exponents have reasons. For $q_j = 1$ the function $T 1_E$ need not be integrable, and Step 1 fails. For $q < p$ the operator $f \mapsto x^{-1/s} f$ of @ex:hip-limits is a counterexample, since it is linear and has all the weak types. For $q_0 = q_1$ the first operator of that example is one.

::: check chk:hip-lorentz
1. Let $f = 3 \cdot 1_{[0, 1]} + 1_{[5, 7]}$ on the line. Find $f^*$, $\lVert f \rVert_{1,\infty}$ and $\lVert f \rVert_1$.
2. For which $q$ is the function $x^{-1/2} 1_{(0,1)}(x)$ in $L^{2,q}(0, \infty)$?
3. A linear operator is of restricted weak type $(2, 2)$ and of restricted weak type $(4, 4)$. For which $p$ is it bounded on $L^p$? What is not known at $p = 2$?
4. Why is $\lVert \cdot \rVert_{p,1}$ on indicator functions as large as $\lVert \cdot \rVert_{p,p}$ up to a constant?
:::
