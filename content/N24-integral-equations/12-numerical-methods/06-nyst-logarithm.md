---
title: Kernels with a singularity
---

If $k(x, y)$ is infinite for $x = y$, then the matrix of @eq:nyst-system has no diagonal. The logarithm of the single layer potential, the kernels $(t - s)^{-\alpha}$ of Volterra and Abel, and a corner of a curve all need something new. The idea is the same in the first two cases. We split the kernel into a singular factor that we know and a smooth factor. Then we replace only the smooth factor by a simple function, and we integrate the product with the singular factor exactly. This is **product integration**. For an unknown function that is not smooth at a known place, we move the nodes to this place.

## Weights for the logarithm

Take the $2n$ nodes $t_j = \frac{\pi j}{n}$, $0 \le j < 2n$. The even number $2n$ takes the place of $N$ in the last section. Let $\mathcal{T}_n$ be the space spanned by the $2n$ functions 1, $\cos ms$, $\sin ms$ for $1 \le m < n$, and $\cos ns$. The function $\sin ns$ is 0 at all nodes, so it is not in the list.

::: proposition prop:nyst-log-weights (Quadrature for a logarithmic kernel) {lean="none: the library has no Fourier series of the logarithm"}
Let
$$ R_j(t) = -\frac{2\pi}{n} \sum_{m=1}^{n-1} \frac{\cos m(t - t_j)}{m} - \frac{\pi}{n^2} \cos n(t - t_j) , \qquad 0 \le j < 2n . $$ {#eq:nyst-log-weights}

1. For $f \in \mathcal{T}_n$ and all $t$
$$ \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) f(s) \, ds = \sum_{j=0}^{2n-1} R_j(t) \, f(t_j) . $$ {#eq:nyst-log-rule}
The functions $R_j$ are the only ones with this property.
2. For all $t$ and $n$ we have $\sum_j |R_j(t)| \le \frac{2\pi^2}{\sqrt3} < 11.4$.
3. There is a function $\omega$ with $\omega(\delta) \to 0$ for $\delta \to 0$ and $\sum_j |R_j(t) - R_j(t')| \le \omega(|t - t'|)$ for all $t$, $t'$ and $n$.
:::

::: proof
1. The function $L(s) = \frac{1}{2n} \big( 1 + 2 \sum_{m=1}^{n-1} \cos ms + \cos ns \big)$ lies in $\mathcal{T}_n$. At a node $\cos nt_l = e^{int_l}$, so $L(t_l)$ is $\frac{1}{2n}$ times the sum of the $2n$ numbers $e^{imt_l}$ with $-n < m \le n$. This is 1 for $l = 0$ and 0 for the other nodes. The function $L(s - t_j)$ also lies in $\mathcal{T}_n$, because $\cos n(s - t_j) = (-1)^j \cos ns$. So $f(s) = \sum_j f(t_j) L(s - t_j)$ for $f \in \mathcal{T}_n$, since both sides have the same values at the $2n$ nodes and the dimension is $2n$. By @eq:siec-log-series and $\log(4 \sin^2 \frac u2) = 2 \log |2 \sin \frac u2|$ we have
$$ \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) \, e^{ims} \, ds = -\frac{2\pi}{|m|} \, e^{imt} \quad (m \ne 0) , \qquad \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) \, ds = 0 . $$ {#eq:nyst-log-modes}
We apply this to $L(s - t_j)$. The result is exactly $R_j(t)$, and this gives @eq:nyst-log-rule. The formula for $f(s) = L(s - t_j)$ also shows that no other functions do this.

2. As a function of $j$, the number $R_j(t)$ is a sum of multiples of the $2n$ vectors $e^{-imt_j}$ with $-n < m \le n$. The factor is $-\frac{\pi}{n|m|} e^{imt}$ for $0 < |m| < n$, it is 0 for $m = 0$, and for $m = n$ it is $-\frac{\pi}{n^2} \cos nt$. These vectors are orthogonal, and the square of their norm is $2n$. So
$$ \sum_j |R_j(t)|^2 = 2n \Big( \sum_{0 < |m| < n} \frac{\pi^2}{n^2 m^2} + \frac{\pi^2}{n^4} \cos^2 nt \Big) \le \frac{2\pi^2}{n} \cdot 2 \sum_{m=1}^\infty \frac{1}{m^2} = \frac{2\pi^4}{3n} . $$
By the inequality of Cauchy and Schwarz $\big( \sum_j |R_j(t)| \big)^2 \le 2n \cdot \frac{2\pi^4}{3n} = \frac{4\pi^4}{3}$.

3. In the same way the square of $\sum_j |R_j(t) - R_j(t')|$ is at most $8\pi^2 \sum_{m \ge 1} \frac{1}{m^2} \max_{\pm} |e^{\pm imt} - e^{\pm imt'}|^2 \le 8 \pi^2 \sum_{m \ge 1} \frac{\min(4, m^2 \delta^2)}{m^2}$ with $\delta = |t - t'|$. This series converges uniformly in $\delta$, and each term tends to 0 for $\delta \to 0$.
:::

This is **quadrature for a logarithmic kernel**. The weights go back to E. Martensen and R. Kussmaul [@martensen1963; @kussmaul1969]. They depend on $t - t_j$ only. For $n = 2$ and $t = t_0$ they are $-\frac{5\pi}{4}$, $\frac\pi4$, $\frac{3\pi}{4}$ and $\frac\pi4$ (@exr:nyst-weights-four). In a program they are one loop:

```go file=examples/N24/nystrom/logarithm.go region=weight
sum := 0.0
for m := 1; m < n; m++ {
    sum += math.Cos(float64(m)*d) / float64(m)
}
N := float64(n)
return -2*math.Pi/N*sum - math.Pi/(N*N)*math.Cos(N*d)
```

Now let a kernel have the form
$$ k(t, s) = k_1(t, s) \, \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) + k_2(t, s) $$ {#eq:nyst-log-kernel}
with functions $k_1$ and $k_2$ that are continuous and have the period $2\pi$ in both variables. We use the new weights for the first term and equal weights for the second one:
$$ (K_n u)(t) = \sum_{j=0}^{2n-1} \Big( R_j(t) \, k_1(t, t_j) + \frac\pi n \, k_2(t, t_j) \Big) \, u(t_j) . $$ {#eq:nyst-log-operator}

## Symm's equation

The operator $S_0$ of Symm's equation has the kernel $-\frac{1}{2\pi} \log |x - y|$. As in @sec:siec-logarithm let $g(s) = \psi(\gamma(s)) |\gamma'(s)|$ and $F = f \circ \gamma$. With the function $q$ of @eq:siec-quotient $|\gamma(t) - \gamma(s)|^2 = 4 \sin^2 \frac{t - s}{2} \, |q(t, s)|^2$. So $S_0 \psi = f$ is the equation $\Lambda g + Bg = F$ with
$$ (\Lambda g)(t) = -\frac{1}{4\pi} \int_0^{2\pi} \log \Big( 4 \sin^2 \frac{t - s}{2} \Big) g(s) \, ds , \qquad (Bg)(t) = -\frac{1}{2\pi} \int_0^{2\pi} \log |q(t, s)| \, g(s) \, ds . $$ {#eq:nyst-symm-split}
@fig:nyst-log shows the two kernels. The function $|q|$ is never 0, and $|q(t, t)| = |\gamma'(t)|$. The second kernel is as smooth as $\gamma'$.

::: figure fig:nyst-log {fig=n24-nyst-log width=0.72}
The kernel $-\frac{1}{2\pi} \log |\gamma(1) - \gamma(s)|$ of Symm's equation on the ellipse with the half axes 2 and 1, as a function of $s$ (solid line). It is the sum of $-\frac{1}{4\pi} \log(4 \sin^2 \frac{1 - s}{2})$ (dashed line) and a smooth function (dotted line). The first part has special weights, and the second one has equal weights.
:::

::: algorithm alg:nyst-symm (Symm's equation on a closed curve)
Input: a smooth curve `c` whose capacity is not 1, a number $n$ and a function $f$. Output: the numbers $g_j \approx \psi(\gamma(t_j)) |\gamma'(t_j)|$ at the $2n$ nodes.

1. Form the matrix with the entries $a_{ij} = -\frac{1}{4\pi} R_j(t_i) - \frac{1}{2n} \log |q(t_i, t_j)|$.
2. Solve $\sum_j a_{ij} g_j = f(\gamma(t_i))$.

The potential at a point $x$ away from the curve is then $-\frac{1}{2n} \sum_j \log|x - \gamma(t_j)| \, g_j$.

```go file=examples/N24/nystrom/logarithm.go region=symm
q := c.Nodes(2 * n)
r := logWeights(n)
a := make([][]float64, 2*n)
for i := range a {
    a[i] = make([]float64, 2*n)
    for j := range a[i] {
        smooth := q.Speed[i]
        if i != j {
            s := math.Sin(math.Pi * float64(i-j) / float64(2*n))
            smooth = math.Hypot(q.X[i]-q.X[j], q.Y[i]-q.Y[j]) / math.Abs(2*s)
        }
        l := (i - j + 2*n) % (2 * n)
        a[i][j] = -r[l]/(4*math.Pi) - math.Log(smooth)/float64(2*n)
    }
}
```
:::

::: example ex:nyst-symm (Symm's equation on the ellipse)
Let $\gamma(t) = (2 \cos t, \sin t)$ and $f = e^{x_1} \cos x_2$. The capacity is $\frac32$ (@ex:layr-capacity-ellipse). Here the solution is known. With $\rho = \frac13$ we have $|q(t, s)| = \frac32 |1 - \rho e^{i(t+s)}|$, and @eq:nyst-symm-split gives
$$ \cos mt \mapsto \frac{1 + \rho^m}{2m} \cos mt , \qquad \sin mt \mapsto \frac{1 - \rho^m}{2m} \sin mt , \qquad 1 \mapsto -\log \tfrac32 . $$ {#eq:nyst-symm-ellipse}
So each Fourier coefficient of $F$ is divided by one number. The table has the largest error of $g$ at the nodes, where $\max |g| = 12.4$, and the error of the potential at $(.5, .3)$. The last columns have the condition numbers in the maximum norm. The matrix of the second kind is the one of $K - \frac12$ on the same nodes.

| $N = 2n$ | error of $g$ | error at $(.5, .3)$ | condition, Symm | condition, second kind |
| --- | --- | --- | --- | --- |
| 8 | $5.5 \cdot 10^{-1}$ | $8.4 \cdot 10^{-2}$ | 10.0 | 3.35 |
| 16 | $6.4 \cdot 10^{-4}$ | $2.6 \cdot 10^{-4}$ | 18.2 | 3.33 |
| 32 | $1.4 \cdot 10^{-11}$ | $2.6 \cdot 10^{-6}$ | 34.4 | 3.33 |
| 48 | $1.6 \cdot 10^{-13}$ | $5.4 \cdot 10^{-10}$ | 50.4 | 3.33 |

The condition number of Symm's equation is about $N + 2$.
:::

Why does this converge? The equation $\Lambda g + Bg = F$ is of the first kind, and @thm:nyst-anselone needs one of the second kind. The proof takes out the operator $\Lambda$, which is diagonal for Fourier series. Its inverse multiplies the coefficient number $m$ by $2|m|$, and this is one derivative. A smooth kernel can lose a derivative and is still smooth.

::: theorem thm:nyst-log-convergence (Convergence for logarithmic kernels) {lean="none: the library has no quadrature rules for integral equations"}
1. Let $k_1$ and $k_2$ be continuous with the period $2\pi$, let $K$ have the kernel @eq:nyst-log-kernel, and suppose that $u = Ku$ has only the solution 0. Then the operators $K_n$ of @eq:nyst-log-operator are collectively compact on the continuous periodic functions, and $K_n u \to Ku$ for each $u$. So the solutions of $u_n = g + K_n u_n$ converge to the solution of $u = g + Ku$ in the maximum norm.
2. If $k_1$, $k_2$ and $g$ have derivatives of all orders, then for each $p$ there is a number $C_p$ with $\lVert u_n - u \rVert \le C_p \, n^{-p}$ for all large $n$.
3. Let $\gamma$ and $f \circ \gamma$ have derivatives of all orders, and let the capacity of $\Gamma$ be different from 1. Then for all large $n$ the system of @alg:nyst-symm has exactly one solution, and for each $p$ there is a number $C_p$ with $\max_j |g_j - \psi(\gamma(t_j)) |\gamma'(t_j)|| \le C_p \, n^{-p}$.
:::

::: proof
*Part 1.* Let $c_0 = \int_0^{2\pi} |\log(4 \sin^2 \frac s2)| \, ds$. For a continuous periodic $f$ let $E_n f(t)$ be the difference of the two sides of @eq:nyst-log-rule. It is 0 for a trigonometric polynomial when $n$ is large. By part 2 of @prop:nyst-log-weights $|E_n f(t)| \le (c_0 + \frac{2\pi^2}{\sqrt3}) \lVert f - p \rVert$ for each polynomial $p$ with $E_n p = 0$. By the theorem of Fejér (@thm:fejr-fejer) $p$ can be as close to $f$ as we want. So $E_n f(t) \to 0$. We apply this to $f = k_1(t, \cdot) u$ and get $(K_n u)(t) \to (Ku)(t)$ for each $t$. Parts 2 and 3 of @prop:nyst-log-weights and the uniform continuity of $k_1$ and $k_2$ show that the functions $K_n u$ with $\lVert u \rVert \le 1$ are bounded and equicontinuous. The rest is as in the proof of @prop:nyst-collective, and then @thm:nyst-anselone applies.

*Part 2, smoothness.* For $r \ge 0$ let $H^r$ be the space of all $v$ with $\sum_m (1 + m^2)^r |\hat v_m|^2 < \infty$. We show that $K$ maps $H^r$ into $H^{r+1}$. Then $u = g + Ku$ lies in $H^0 = L^2$, so in $H^1$, in $H^2$ and so on, and $u$ has derivatives of all orders. For the smooth kernel $k_2$ this is simple. For the other term we write $k_1(t, s) = \sum_{l,m} \kappa_{lm} e^{ilt} e^{ims}$, where the $\kappa_{lm}$ fall faster than each power of $|l| + |m|$. The operator with the logarithm is $-4\pi\Lambda$ with the $\Lambda$ of @eq:nyst-symm-split, and it maps $H^r$ into $H^{r+1}$ by @eq:nyst-log-modes. The multiplication by $e^{ims}$ is bounded on $H^r$ with a norm of at most $(2 (1 + m^2))^{r/2}$, because $1 + (j + m)^2 \le 2 (1 + j^2)(1 + m^2)$. So the sum over $l$ and $m$ of the operators $-4\pi \kappa_{lm} e^{ilt} \, \Lambda \, e^{ims}$ converges in the norm of the operators from $H^r$ to $H^{r+1}$.

*Part 2, the rate.* The functions $f_t = k_1(t, \cdot) u$ have Fourier coefficients with $|\hat f_t(m)| \le C |m|^{-p-1}$, and $C$ does not depend on $t$. The rule is exact for the part of the Fourier series with $|m| < n$. So $|E_n f_t(t)| \le (c_0 + \frac{2\pi^2}{\sqrt3}) \sum_{|m| \ge n} |\hat f_t(m)| \le C' n^{-p}$. The term with $k_2$ has such a bound by part 1 of @thm:nyst-periodic. So $\lVert K_n u - Ku \rVert \le C'' n^{-p}$, and @thm:nyst-anselone gives the claim.

*Part 3.* The plan has four steps.

1. We write the equation in the second kind, $g = G + Hg$, with an integral operator $H$ that has a smooth kernel $h$.
2. The linear system is the same as an equation $g^* = G_n + H_n g^*$ in $\mathcal{T}_n$, where $H_n$ uses equal steps and a kernel $h_n$.
3. $h_n$ is close to $h$, and $G_n$ is close to $G$.
4. Equal steps for the kernel $h$ converge by @thm:nyst-anselone, and a small change of the operators does not matter.

*Step 1.* Let $J$ be the operator with the kernel $\frac{1}{2\pi}$, so $Jg$ is the mean of $g$. Let $\Lambda_1 = \Lambda + J$. It multiplies the coefficient number 0 by 1 and the coefficient number $m$ by $\frac{1}{2|m|}$. Its inverse multiplies by 1 and by $2|m|$. Let
$$ b(t, s) = \frac{1}{2\pi} + \frac{1}{2\pi} \log |q(t, s)| $$
be the kernel of $J - B$. It has derivatives of all orders, and so has the function $h(t, s)$ that we get by applying $\Lambda_1^{-1}$ to $b(t, s)$ as a function of $t$. The equation $\Lambda g + Bg = F$ is $\Lambda_1 g = F + (J - B) g$, and so it is
$$ g = G + Hg , \qquad G = \Lambda_1^{-1} F , \qquad (Hg)(t) = \int_0^{2\pi} h(t, s) \, g(s) \, ds . $$
If $g = Hg$ for a continuous $g$, then $\Lambda g + Bg = 0$, so $S_0 \psi = 0$, and $\psi = 0$ by @thm:siec-symm-curve. So $I - H$ is one to one. The solution $g = G + Hg$ has derivatives of all orders.

*Step 2.* For a continuous $v$ let $P_n v \in \mathcal{T}_n$ be the function with the same values at the $2n$ nodes. Let $g^* = \sum_j g_j L(\cdot - t_j) \in \mathcal{T}_n$ for the unknowns $g_j$. By @eq:nyst-log-rule the first part of the matrix gives the values of $\Lambda g^*$ at the nodes, without an error. For functions in $\mathcal{T}_n$ the mean is $\frac{1}{2n} \sum_j g_j$. So the system says that $\Lambda_1 g^*$ and
$$ F(t) + \frac\pi n \sum_{j=0}^{2n-1} b(t, t_j) \, g^*(t_j) $$
have the same values at the nodes. The first function lies in $\mathcal{T}_n$, since $\Lambda_1$ is diagonal. So it is $P_n$ of the second one. We apply $\Lambda_1^{-1}$ and get
$$ g^* = G_n + H_n g^* , \qquad G_n = \Lambda_1^{-1} P_n F , \qquad (H_n v)(t) = \frac\pi n \sum_{j=0}^{2n-1} h_n(t, t_j) \, v(t_j) , $$ {#eq:nyst-symm-second}
where $h_n(t, s)$ is $\Lambda_1^{-1} P_n$, applied to $b(t, s)$ as a function of $t$. Conversely each continuous solution of @eq:nyst-symm-second lies in $\mathcal{T}_n$, and its values at the nodes solve the system.

*Step 3.* Let $v$ have derivatives of all orders. For $|m| < n$ we have $P_n e^{ims} = e^{ims}$. For $|m| \ge n$ the function $P_n e^{ims}$ is $\cos ns$ or $e^{im's}$ with $|m'| < n$, since only $m$ modulo $2n$ matters at the nodes. So $\Lambda_1^{-1} P_n e^{ims}$ is at most $2n$ in modulus, and $\Lambda_1^{-1} e^{ims}$ is at most $2|m|$. We add this over the Fourier series of $v$:
$$ \lVert \Lambda_1^{-1} (P_n v - v) \rVert \le \sum_{|m| \ge n} (2n + 2|m|) \, |\hat v_m| \le 4 \sum_{|m| \ge n} |m| \, |\hat v_m| \le C_p \, n^{-p} . $$ {#eq:nyst-interpolation-error}
For $v = F$ this is a bound for $\lVert G_n - G \rVert$. For $v = b(\cdot, s)$ it is a bound for $|h_n - h|$, and $C_p$ does not depend on $s$.

*Step 4.* Let $\tilde H_n$ be the operator with equal steps and the kernel $h$. By @thm:nyst-anselone the operators $(I - \tilde H_n)^{-1}$ exist for large $n$ and are bounded by a number $C$. The norm of $H_n - \tilde H_n$ is at most $2\pi \max |h_n - h|$, and it tends to 0. By the Neumann series $(I - H_n)^{-1}$ exists for large $n$ and is bounded by $2C$. So the system has exactly one solution. From $g = G + Hg$ we get
$$ (I - H_n)(g^* - g) = (G_n - G) + (H_n - \tilde H_n) g + (\tilde H_n g - Hg) . $$
The first two terms are $O(n^{-p})$ by Step 3. The last one is the error of equal steps for the functions $h(t, \cdot) g$, and it is $O(n^{-p})$ by part 1 of @thm:nyst-periodic. So $\lVert g^* - g \rVert \le C'_p n^{-p}$, and $g^*(t_j) = g_j$.
:::

The book of R. Kress treats the logarithm with these weights [@kress2014]. Other rules change only a few nodes or weights near the singularity and leave equal steps elsewhere [@kapurrokhlin1997; @alpert1999]. They need only the values of the kernel, and not the function $q$. So they can be used together with the fast method of @sec:nyst-multipole.

*The condition numbers.* For an equation of the second kind the condition numbers stay bounded, by part 4 of @prop:nyst-system and @thm:nyst-anselone. For Symm's equation they grow. Take the vector $z_j = (-1)^j$. It has the values of $\cos ns$ at the nodes, so $\Lambda$ turns it into $\frac{1}{2n} (-1)^j$. The smooth part turns it into a coefficient with a high number of a smooth function, up to an error of the rule, and this is even smaller. So the inverse matrix has a norm of at least about $2n = N$, while the matrix itself does not tend to 0. Compare a curve that is not an ellipse, with the points $(1 + .3 \cos 5t)(\cos t, \sin t)$:

| $N$ | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- |
| condition, Symm | 35 | 63 | 116 | 222 |
| condition, second kind | 10.5 | 10.5 | 10.5 | 10.6 |

A condition number in proportion to $N$ is no danger for elimination. With $N = 1000$ we lose about three digits of sixteen. It is a cost for the iterative solvers of @sec:nyst-projection.

## Kernels of Abel's type

Now let $0 < \alpha < 1$, let $h$ be continuous on $[0, T]^2$, and
$$ (Ku)(t) = \int_0^t \frac{h(t, s)}{(t - s)^\alpha} \, u(s) \, ds , \qquad 0 \le t \le T . $$ {#eq:nyst-abel-kernel}
On a mesh $0 = t_0 < t_1 < \dots < t_m = T$ let $\Pi_m v$ be the function with the values $v(t_i)$ that is linear between neighboring points. We replace the product $h(t, \cdot) u$ by $\Pi_m \big( h(t, \cdot) u \big)$ and keep the factor $(t - s)^{-\alpha}$:
$$ (K_m u)(t) = \int_0^t (t - s)^{-\alpha} \, \Pi_m \big( h(t, \cdot) \, u \big)(s) \, ds . $$ {#eq:nyst-product-operator}

::: proposition prop:nyst-product-integration (Product integration for a weak singularity) {lean="none: the library has no Volterra equations"}
Take a sequence of meshes whose longest steps tend to 0. The operators $K_m$ are collectively compact on $C[0, T]$, and $K_m u \to Ku$ for each $u$. Let $u = g + Ku$ with $g \in C[0, T]$. For large $m$ the equation $u_m = g + K_m u_m$ has exactly one solution, and
$$ \lVert u_m - u \rVert \le C \max_{0 \le t \le T} \big\lVert \Pi_m \big( h(t, \cdot) u \big) - h(t, \cdot) u \big\rVert $$
with a number $C$ that depends neither on $m$ nor on $g$.
:::

::: proof
Let $M = \max |h|$ and $c = \frac{T^{1 - \alpha}}{1 - \alpha}$, the largest value of $\int_0^t (t - s)^{-\alpha} \, ds$. Since $\lVert \Pi_m v \rVert \le \lVert v \rVert$, we have $\lVert K_m u \rVert \le cM \lVert u \rVert$. For $t' < t$ the kernels $(t - s)^{-\alpha}$ and $(t' - s)^{-\alpha}$, which are 0 for $s > t$ and for $s > t'$, differ in the $L^1$ norm by at most
$$ \int_0^{t'} \big( (t' - s)^{-\alpha} - (t - s)^{-\alpha} \big) \, ds + \int_{t'}^t (t - s)^{-\alpha} \, ds \le \frac{2 (t - t')^{1 - \alpha}}{1 - \alpha} . $$
So $|(K_m u)(t) - (K_m u)(t')| \le \lVert u \rVert \big( \frac{2M (t - t')^{1-\alpha}}{1 - \alpha} + c \max_s |h(t, s) - h(t', s)| \big)$. The functions $K_m u$ with $\lVert u \rVert \le 1$ are bounded and equicontinuous, and by @thm:asc-arzela-ascoli the operators are collectively compact. Also
$$ \lVert K_m u - Ku \rVert \le c \, \max_t \big\lVert \Pi_m \big( h(t, \cdot) u \big) - h(t, \cdot) u \big\rVert . $$
The functions $h(t, \cdot) u$ are equicontinuous, so the right side tends to 0 as the steps tend to 0. It remains to show that $u = Ku$ has only the solution 0. We know this from @sec:volt-weak, and there is also a direct proof. For $\mu > 0$ let $\lVert u \rVert_\mu = \max_t e^{-\mu t} |u(t)|$. If $u = Ku$, then
$$ e^{-\mu t} |u(t)| \le M \int_0^t (t - s)^{-\alpha} e^{-\mu(t - s)} e^{-\mu s} |u(s)| \, ds \le \frac{M \, \Gamma(1 - \alpha)}{\mu^{1 - \alpha}} \, \lVert u \rVert_\mu . $$
For large $\mu$ the factor is less than 1, so $u = 0$. Now @thm:nyst-anselone gives the claim.
:::

At the points $t = t_i$ the equation is a triangular linear system, and a program finds $u_i$ from the values before it. The integrals of $(t - s)^{-\alpha}$ times a linear function are elementary. This is the function `Volterra`, and `Pair` gives the two integrals for one step:

```go file=examples/N24/nystrom/product.go region=volterra
u := make([]float64, len(t))
u[0] = g(0)
for i := 1; i < len(t); i++ {
    sum, own := g(t[i]), 0.0
    for j := 1; j <= i; j++ {
        left, right := Pair(t[i], t[j-1], t[j], a)
        sum += left * h(t[i], t[j-1]) * u[j-1]
        if j < i {
            sum += right * h(t[i], t[j]) * u[j]
        } else {
            own = right * h(t[i], t[i])
        }
    }
    u[i] = sum / (1 - own)
}
return u
```

If $u$ and $h$ have two continuous derivatives in $s$, then the error is $O(d^2)$ for the longest step $d$. But the solutions of such equations are in general not smooth at 0. The function $u = e^t \operatorname{erfc} \sqrt t$ of @ex:volt-erfc is like $1 - \frac{2}{\sqrt\pi} \sqrt t$ there. A linear function on the first step cannot follow this. A **graded mesh** has short steps where the solution is not smooth:
$$ t_i = T \Big( \frac im \Big)^r , \qquad 0 \le i \le m , \quad r \ge 1 . $$ {#eq:nyst-graded}
Suppose that $|u(t) - u(0)| \le C t^\beta$ and $|u''(t)| \le C t^{\beta - 2}$ with $0 < \beta < 1$. If $r \ge \frac2\beta$, then the error of the linear interpolation is $O(m^{-2})$, as if $u$ were smooth (@exr:nyst-graded). For a smooth $h$ the same holds for the product $h(t, \cdot) u$, which the method interpolates. For $\beta = \frac12$ this is $r = 4$.

::: example ex:nyst-graded (Equal and graded steps)
The equation $u(t) = 1 - \int_0^t \frac{u(s)}{\sqrt{\pi (t - s)}} \, ds$ on $[0, 1]$ has $\alpha = \frac12$ and $h = -\pi^{-1/2}$. The table has the largest error at the points of the mesh.

| $m$ | 10 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- |
| $r = 1$ | $1.2 \cdot 10^{-2}$ | $6.4 \cdot 10^{-3}$ | $3.4 \cdot 10^{-3}$ | $1.7 \cdot 10^{-3}$ | $8.9 \cdot 10^{-4}$ | $4.5 \cdot 10^{-4}$ |
| $r = 2$ | $1.4 \cdot 10^{-3}$ | $3.6 \cdot 10^{-4}$ | $9.3 \cdot 10^{-5}$ | $2.3 \cdot 10^{-5}$ | $5.9 \cdot 10^{-6}$ | $1.5 \cdot 10^{-6}$ |
| $r = 4$ | $1.2 \cdot 10^{-3}$ | $3.0 \cdot 10^{-4}$ | $7.6 \cdot 10^{-5}$ | $1.9 \cdot 10^{-5}$ | $4.9 \cdot 10^{-6}$ | $1.2 \cdot 10^{-6}$ |

With $r = 4$ two times as many steps divide the error by 4. This is what the proposition and the exercise prove. With $r = 1$ the factor is 2. At the points of the mesh the method is better than its proof: the exponent $r = 2$ is enough here, though the interpolation error is then only $O(m^{-1})$.
:::

Abel's equation of the first kind can use the same weights. Take $\int_0^t (t - s)^{-1/2} u(s) \, ds = f(t)$ on $[0, 1]$ with $u = e^t$, so $f(t) = \sqrt\pi \, e^t \operatorname{erf} \sqrt t$. With step functions (@alg:abeq-invert) the errors are $1.9 \cdot 10^{-2}$, $8.7 \cdot 10^{-3}$, $4.3 \cdot 10^{-3}$ and $2.1 \cdot 10^{-3}$ for 10, 20, 40 and 80 equal steps, at the middle points of the steps. With linear functions and the known value $u(0) = 1$ the errors at the points of the mesh are $2.1 \cdot 10^{-3}$, $5.4 \cdot 10^{-4}$, $1.4 \cdot 10^{-4}$ and $3.4 \cdot 10^{-5}$. These are results of a program. The proof above is for equations of the second kind.

## Corners

At a corner of a curve the kernel of the double layer potential has no bound, and the density is not smooth (@sec:layr-surfaces). The curve is still a union of smooth arcs, and a graded mesh on each arc brings the nodes to the corners. For the side $0 \le v \le 1$ of a polygon take $m$ equal steps in a new variable $s$ and
$$ v(s) = \frac{s^p}{s^p + (1 - s)^p} , \qquad s_j = \frac{j + \frac12}{m} , \quad w_j = \frac{v'(s_j)}{m} . $$ {#eq:nyst-corner-mesh}
Here $v$ goes from 0 to 1. For the integral over the side, multiply $w_j$ by the length of the side. For $p = 1$ the steps are equal. For $p > 1$ the derivative $v'$ is 0 at both ends, and the nodes are close together near the corners.

::: example ex:nyst-square (The Dirichlet problem in a square)
Let $\Omega$ be the square with the corners $(\pm1, \pm1)$ and $f = e^{x_1} \cos x_2$. The table has the error of $D\varphi$ at $(.5, .3)$ for $m$ nodes on each side.

| $m$ | $p = 1$ | $p = 2$ | $p = 3$ | $p = 4$ |
| --- | --- | --- | --- | --- |
| 8 | $4.7 \cdot 10^{-3}$ | $1.1 \cdot 10^{-2}$ | $3.0 \cdot 10^{-2}$ | $5.4 \cdot 10^{-2}$ |
| 16 | $1.2 \cdot 10^{-3}$ | $2.5 \cdot 10^{-5}$ | $9.9 \cdot 10^{-4}$ | $1.2 \cdot 10^{-2}$ |
| 32 | $3.0 \cdot 10^{-4}$ | $1.4 \cdot 10^{-7}$ | $1.0 \cdot 10^{-7}$ | $2.3 \cdot 10^{-5}$ |
| 64 | $7.6 \cdot 10^{-5}$ | $8.6 \cdot 10^{-9}$ | $5.5 \cdot 10^{-14}$ | $8.7 \cdot 10^{-11}$ |

With equal steps the error falls like $m^{-2}$. With $p = 3$ and 256 nodes on the whole curve the result has 13 right digits.
:::

The table is a measurement. Our theorems do not cover it, because the operator is not compact on a curve with corners. R. Kress proved the convergence for a substitution of this kind in 1990 [@kress1990].

::: check chk:nyst-logarithm
1. For which $m$ is @eq:nyst-log-rule exact for $f(s) = \cos ms$ and $n = 8$? What does the rule give for $f(s) = \sin 8s$ at a node?
2. What goes wrong in @alg:nyst-symm if the capacity of the curve is 1?
3. In @eq:nyst-graded let $m = 10$, $T = 1$ and $r = 4$. How long are the first and the last step?
:::
