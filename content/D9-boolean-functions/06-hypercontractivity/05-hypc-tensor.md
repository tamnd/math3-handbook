---
title: From one bit to n bits
---

On two bits, a product $f(x_1, x_2) = f_1(x_1) f_2(x_2)$ is easy. By @prop:nstb-noise-operator, $T_\rho f = (T_\rho f_1)(T_\rho f_2)$, and the norm of a product of functions of distinct coordinates is the product of the norms. So $\lVert T_\rho f \rVert_q = \lVert T_\rho f_1 \rVert_q \lVert T_\rho f_2 \rVert_q \le \lVert f_1 \rVert_p \lVert f_2 \rVert_p = \lVert f \rVert_p$ by the two-point inequality. Most functions are not products. The step from one bit to $n$ bits needs an inequality for all functions on a product, and it is Minkowski's inequality for a mean of functions.

Let $\Omega_1$ and $\Omega_2$ be finite sets with probability measures, and give $\Omega_1 \times \Omega_2$ the product measure. Let $T_1$ and $T_2$ be linear operators on the real functions on $\Omega_1$ and on $\Omega_2$. For a function $F$ on $\Omega_1 \times \Omega_2$, let $T_1 \otimes T_2$ first apply $T_2$ to $y \mapsto F(x, y)$ for each $x$, and then $T_1$ to the result as a function of $x$, for each $y$. On the cube, $\Omega_1 = \{-1, 1\}^{n-1}$, $\Omega_2 = \{-1, 1\}$ and $T_1$, $T_2$ are noise operators. @fig:hypc-induction shows the two steps.

::: figure fig:hypc-induction {fig=d9-hypc-induction width=0.8}
A function on $\Omega_1 \times \Omega_2$ as a table, with $\Omega_1 = \{-1, 1\}^2$ across and $\Omega_2 = \{-1, 1\}$ up. The operator $T_2$ acts in each column, with $x$ fixed. Then $T_1$ acts in each row, with $y$ fixed. The proof of @prop:hypc-tensor bounds the rows with the hypothesis on $T_1$ and the columns with the hypothesis on $T_2$, and Minkowski's inequality joins the two bounds.
:::

::: proposition prop:hypc-tensor (Tensor products of hypercontractive operators) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $1 \le p \le q < \infty$. Assume that $\lVert T_1 u \rVert_q \le \lVert u \rVert_p$ for all real $u$ on $\Omega_1$, and $\lVert T_2 v \rVert_q \le \lVert v \rVert_p$ for all real $v$ on $\Omega_2$. Then $\lVert (T_1 \otimes T_2) F \rVert_q \le \lVert F \rVert_p$ for all real $F$ on $\Omega_1 \times \Omega_2$.
:::

::: proof
Let $G(x, \cdot) = T_2 F(x, \cdot)$ for each $x \in \Omega_1$, so that $(T_1 \otimes T_2) F (\cdot, y) = T_1 G(\cdot, y)$. Write $\mathbb{E}_x$ and $\mathbb{E}_y$ for the means over $\Omega_1$ and $\Omega_2$. The hypothesis on $T_1$, for each fixed $y$, gives
$$ \lVert (T_1 \otimes T_2) F \rVert_q^q = \mathbb{E}_y \, \lVert T_1 G(\cdot, y) \rVert_q^q \le \mathbb{E}_y \Big( \mathbb{E}_x \lvert G(x, y) \rvert^p \Big)^{q/p} . $$
Put $r = q/p \ge 1$ and $H_x(y) = \lvert G(x, y) \rvert^p$. The right side is $\lVert \mathbb{E}_x H_x \rVert_r^r$, with the norm in $y$. The mean $\mathbb{E}_x H_x$ is a finite sum $\sum_x \mu_1(x) H_x$ with weights $\mu_1(x) \ge 0$. By Minkowski's inequality (@thm:lsp-minkowski) for each sum of two functions, by induction on the number of terms, and by $\lVert c H \rVert_r = c \lVert H \rVert_r$ for $c \ge 0$,
$$ \begin{aligned} \lVert \mathbb{E}_x H_x \rVert_r &\le \mathbb{E}_x \lVert H_x \rVert_r = \mathbb{E}_x \Big( \mathbb{E}_y \lvert G(x, y) \rvert^q \Big)^{p/q} \\ &= \mathbb{E}_x \lVert T_2 F(x, \cdot) \rVert_q^p \le \mathbb{E}_x \lVert F(x, \cdot) \rVert_p^p = \lVert F \rVert_p^p , \end{aligned} $$
where the last inequality is the hypothesis on $T_2$ for each fixed $x$. Raise both ends to the power $r$: $\lVert (T_1 \otimes T_2) F \rVert_q^q \le \lVert F \rVert_p^{pr} = \lVert F \rVert_p^q$.
:::

The proof uses $q \ge p$ in one place: Minkowski's inequality needs the exponent $r = q/p$ to be at least $1$. There it says that the norm of a mean is at most the mean of the norms. For $r < 1$ the inequality turns, and the proof fails.

::: theorem thm:hypc-main (The hypercontractive inequality) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Let $f, g : \{-1, 1\}^n \to \mathbb{R}$.

1. If $1 < p \le q < \infty$ and $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$, then $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$.
2. If $0 \le \rho \le 1$, $r, s > 0$ and $\rho^2 \le r s$, and $(x, y)$ is a $\rho$-correlated pair, then $\mathbb{E}[f(x) g(y)] \le \lVert f \rVert_{1+r} \, \lVert g \rVert_{1+s}$.
:::

This is the **hypercontractive inequality**. For $p = q$ it says that $T_\rho$ does not increase any norm. For $p < q$ the range of $\rho$ is exact, by part 2 of @thm:hypc-two-point with $n = 1$. For $-1 \le \rho < 0$ part 1 holds when $\lvert \rho \rvert \le \sqrt{(p - 1)/(q - 1)}$, since $T_\rho f(x) = T_{\lvert \rho \rvert} f(-x)$ by @prop:nstb-noise-operator and the map $x \mapsto -x$ keeps all norms.

::: proof
1. On one bit and for $p < q$, this is @thm:hypc-two-point. On one bit and for $p = q$, the function $\varphi(t) = \lVert a + t b x \rVert_q$ is convex and even. So it is nondecreasing on $[0, \infty)$, as in Step 1 of that proof, and $\lVert T_\rho f \rVert_q = \varphi(\rho) \le \varphi(1) = \lVert f \rVert_q$. Now use induction on $n$. For $n = 0$, $T_\rho f = f$. For $n \ge 1$, $T_\rho$ on $n$ bits is $T_1 \otimes T_2$ with $T_1 = T_\rho$ on $\{-1, 1\}^{n-1}$ and $T_2 = T_\rho$ on the last bit. Both operators are linear. On a character $\chi_S$ the product $T_1 \otimes T_2$ multiplies first by $\rho$ if $n \in S$ and then by $\rho^{\lvert S \setminus \{n\} \rvert}$, in total by $\rho^{\lvert S \rvert}$. The claim for $n - 1$ bits and for one bit, with @prop:hypc-tensor, gives the claim for $n$ bits.
2. If $r s > 1$, lower $r$ to $r_0 = 1/s$. Then $\rho^2 \le 1 = r_0 s$, and $\lVert f \rVert_{1 + r_0} \le \lVert f \rVert_{1+r}$ by @prop:lsp-inclusions. So we may let $r s \le 1$. Put $p = 1 + r$ and $q = 1 + 1/s$, with the conjugate $q' = 1 + s$. Then $p \le q$ and $(p - 1)/(q - 1) = r s \ge \rho^2$. By @prop:nstb-stability, $\mathbb{E}[f(x) g(y)] = \mathbb{E}[g \cdot T_\rho f]$, so Hölder's inequality and part 1 give
$$ \mathbb{E}[f(x) g(y)] \le \lVert g \rVert_{q'} \, \lVert T_\rho f \rVert_q \le \lVert g \rVert_{1+s} \, \lVert f \rVert_{1+r} . $$
:::

Part 2 is symmetric in $f$ and $g$, and in the two exponents. With $r = s = \rho$ it reads $\mathbb{E}[f(x) g(y)] \le \lVert f \rVert_{1+\rho} \lVert g \rVert_{1+\rho}$. For indicators of sets this bounds the probability that $x$ lies in one set and its noisy copy in another (@exr:hypc-two-sets).

::: example ex:hypc-three-norms (Three norms of one function)
Let $f = \prod_{i=1}^3 (1 + x_i)$ on $\{-1, 1\}^3$, the function $8 \cdot 1_{\{(1, 1, 1)\}}$. Then $T_\rho f = \prod_i (1 + \rho x_i)$, and each norm is a product of three equal factors. For $p = 2$, $q = 4$ and $\rho = 1/\sqrt{3}$, the factors are $\lVert 1 + x \rVert_2 = \sqrt{2} \approx 1.414$ and $\lVert 1 + x/\sqrt{3} \rVert_4 \approx 1.328$, from @sec:hypc-two-point. So $\lVert T_\rho f \rVert_4 \approx 2.343$ and $\lVert f \rVert_2 = 2^{3/2} \approx 2.828$.
:::

::: check chk:hypc-tensor

1. Where does the proof of @prop:hypc-tensor use $q \ge p$?
2. On two bits, apply the noise operator of the last bit and then the noise operator of the first bit to $\chi_{\{1, 2\}}$, and compare with $T_\rho \chi_{\{1, 2\}}$.
3. In part 2 of @thm:hypc-main, take $f = g = 1$. Why do both sides equal $1$?
:::
