---
title: Extrapolation
---

At present $\varphi_m(l) = 0$ for $N$ points $l$ and all $\lvert m\rvert \leq N^2$, because $\Phi$ was made for it. Can we pay with some derivatives and get more points? We can: we lose half of the derivatives, and the number of points grows by a power of $N$.

For integers $J \geq 0$ let
$$ S_J = N^{1 + J/(8n)}, \qquad T_J = \frac{N^2}{2^J} . $$ {#eq:dbak-steps}

::: proposition prop:dbak-extrapolation (Extrapolation) {lean="none: a step of the proof on paper"}
Let $J_1 \geq 0$ be an integer, let $N$ be large, now also depending on $J_1$, and take the functions of @prop:dbak-auxiliary. Then for $0 \leq J \leq J_1$
$$ \varphi_m(l) = 0 \qquad\text{for } \lvert m\rvert \leq T_J \text{ and all integers } l \text{ with } 1 \leq l \leq S_J . $$ {#eq:dbak-extrapolation}
:::

With each step the order $T_J$ falls and the number $S_J$ of points grows, as in @fig:dbak-extrapolation.

::: figure fig:dbak-extrapolation {fig=t8-dbak-extrapolation width=0.85}
The steps for $n = 2$. The horizontal axis is the exponent $\log S_J/\log N$, and the vertical axis is $T_J/N^2$. Each step halves the order and multiplies the number of points by $N^{1/16}$. The dashed line is the goal $S_J = N^6$.
:::

The proof is by induction on $J$. For $J = 0$ the claim is @prop:dbak-auxiliary. So let $J < J_1$, suppose that @eq:dbak-extrapolation holds for $J$, and let $\lvert m\rvert \leq T_{J+1}$, $S_J < l \leq S_{J+1}$ and $f = \varphi_m$. We must show that $f(l) = 0$. We write $S = \lfloor S_J\rfloor$ and $T = \lfloor T_{J+1}\rfloor + 1$.

*Zeros of high order.* By @eq:dbak-phi-prime, used $j$ times, the derivative $f^{(j)}$ is a linear combination of the functions $\varphi_{m + m'}$ with $\lvert m'\rvert = j$. For $j \leq T_{J+1}$ we have $\lvert m + m'\rvert \leq 2T_{J+1} = T_J$. So by hypothesis $f^{(j)}(k) = 0$ for $0 \leq j \leq T - 1$ and $k = 1, \dots, S$. Hence $f$ has a zero of order at least $T$ at each of these $k$, and $g = f/E$ with $E(z) = \prod_{k=1}^S(z - k)^T$ is an entire function.

*The circle.* Let $\rho = N^{1 + (J+2)/(8n)}$. Then $\rho = N^{1/(8n)}S_{J+1}$, and for large $N$ this is at least $2S_{J+1}$. The points and the circle are in @fig:dbak-circles. For $\lvert z\rvert = \rho$ we have $\lvert z - k\rvert \geq \rho - S_J \geq \frac\rho2$, and $\lvert l - k\rvert < l \leq S_{J+1}$. So
$$ \Bigl\lvert\frac{E(l)}{E(z)}\Bigr\rvert \leq \Bigl(\frac{2S_{J+1}}{\rho}\Bigr)^{ST} = \bigl(2N^{-1/(8n)}\bigr)^{ST} . $$ {#eq:dbak-ratio}
The point $l$ is inside the circle. By the maximum principle for $g$ (@thm:cif-maximum-modulus), $\lvert g(l)\rvert$ is at most the largest value of $\lvert g\rvert$ on the circle. Therefore
$$ \lvert f(l)\rvert \leq \bigl(2N^{-1/(8n)}\bigr)^{ST}\max_{\lvert z\rvert = \rho}\lvert f(z)\rvert . $$ {#eq:dbak-max-principle}

::: figure fig:dbak-circles {fig=t8-dbak-circles width=0.7}
One step. The filled points are the zeros $1, \dots, S$ of high order. The hollow points are the new integers up to $S_{J+1}$. The circle has the radius $\rho$, which is $N^{1/(8n)}$ times larger.
:::

*Both bounds.* Let $X = N^{3 + J/(8n)}$. As $S \geq \frac12S_J$ and $T \geq T_{J+1}$,
$$ ST \geq \frac12N^{1 + J/(8n)} \cdot \frac{N^2}{2^{J+1}} = \frac{X}{2^{J+2}} . $$ {#eq:dbak-gain}
Now $L \leq N^{2 - 2/(8n)}$ gives $L\rho \leq N^{3 + J/(8n)} = X$. So part 1 of @lem:dbak-values bounds $\lvert f\rvert$ on the circle by $\exp(c(N^3 + X)) \leq \exp(2cX)$. Together with @eq:dbak-max-principle
$$ \log\lvert f(l)\rvert \leq X\Bigl(2c - \frac{1}{2^{J+2}}\log\frac{N^{1/(8n)}}{2}\Bigr) . $$ {#eq:dbak-upper}
On the other side, $Ll \leq LS_{J+1} \leq N^{3 + (J-1)/(8n)} \leq X$. If $f(l) \neq 0$, then part 3 of @lem:dbak-values gives
$$ \log\lvert f(l)\rvert \geq -c(N^3 + Ll) \geq -2cX . $$ {#eq:dbak-lower}
The number $J$ is less than the fixed number $J_1$. So for large $N$ the logarithm in @eq:dbak-upper is greater than $2^{J_1 + 2} \cdot 4c$ for the constants $c$ of the two inequalities. Then @eq:dbak-upper contradicts @eq:dbak-lower. Hence $f(l) = 0$. This proves @prop:dbak-extrapolation.

The balance is close. Both bounds have the same power $X$, and the gain is one factor $\log N$. It beats the constants because the number of steps is fixed before $N$ is chosen.

::: example ex:dbak-parameters (The exponents for two and three logarithms)
The table has exponents of $N$. The column "gain" is the exponent of $ST$.

| $n$ | $J$ | $L$ | $S_J$ | $\rho$ | gain | $L\rho$ | $LS_{J+1}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $2$ | $0$ | $15/8$ | $1$ | $9/8$ | $3$ | $3$ | $47/16$ |
| $2$ | $79$ | $15/8$ | $95/16$ | $97/16$ | $127/16$ | $127/16$ | $63/8$ |
| $3$ | $0$ | $23/12$ | $1$ | $13/12$ | $3$ | $3$ | $71/24$ |
| $3$ | $167$ | $23/12$ | $191/24$ | $193/24$ | $239/24$ | $239/24$ | $119/12$ |

In each row the gain is equal to $L\rho$, and $LS_{J+1}$ is smaller. The next section uses $J_1 = 16n^2 + 8n$ steps. This is $80$ for $n = 2$ and $168$ for $n = 3$, and then $S_{J_1} = N^{2n+2}$. For $n = 2$ the last order $T_{80} = N^2/2^{80}$ is at least $N^{15/8}$ only for $N \geq 2^{640}$. This does no harm, because $N$ is not part of the result.
:::

::: pitfall pit:dbak-order (First the steps, then the size)
We cannot take infinitely many steps with one $N$. After $J > 2\log N/\log2$ steps the order $N^2/2^J$ is less than $1$. The order of choice is: $n$ and the numbers $\alpha_i$, $\beta_r$; then $J_1$; then $N$; then the coefficients $p(\lambda)$.
:::

::: check chk:dbak-extrapolation
1. For $n = 2$ and $J = 16$, what are the exponents of $S_J$ and the factor $T_J/N^2$?
2. Why must the point $l$ be an integer in this section?
3. Suppose that $L$ were $N^{2 - 1/(8n)}$. Compare the exponents of $L\rho$ and $ST$. Does the step still work?
:::
