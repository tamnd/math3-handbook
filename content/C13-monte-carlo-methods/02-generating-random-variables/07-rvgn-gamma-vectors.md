---
title: Gamma variables, Gaussian vectors and the sphere
---

A normal sampler is a building block. This section builds three samplers on it: the gamma law by a transformed rejection, Gaussian vectors by a linear map, and uniform points on a sphere by a normalisation. We write $\operatorname{Gamma}(a)$ for the gamma law of @def:gamma-law with the shape $a > 0$ and the rate $1$. Its density is $x^{a-1} e^{-x} / \Gamma(a)$ on $(0, \infty)$.

## The method of Marsaglia and Tsang

Marsaglia and Tsang propose a normal variable, transform it by a cube, and correct the law by rejection [@marsaglia2000a]. For $a \ge 1$ put

$$ d = a - \tfrac{1}{3} , \qquad c = \frac{1}{\sqrt{9 d}} , \qquad w = 1 + c z , \qquad k(w) = 3 d \log w - d w^3 + d + \tfrac{9}{2} d (w - 1)^2 . $$ {#eq:rvgn-mt-k}

Since $z = (w - 1) / c$, the last term of $k$ equals $z^2 / 2$.

::: theorem thm:rvgn-marsaglia-tsang (Gamma by Marsaglia and Tsang) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
1. Let $a \ge 1$. Repeat rounds: draw $Z \sim \mathcal{N}(0, 1)$ and $U$ uniform on $(0, 1]$, independent, and put $W = 1 + c Z$. Accept when $W > 0$ and $\log U \le k(W)$, and then return $X = d W^3$. Then $X \sim \operatorname{Gamma}(a)$. A round accepts with the probability $p_a = (2\pi)^{-1/2} \int_{\{w > 0\}} e^{k(w) - z^2/2} \, dz$.
2. Let $0 < a < 1$. If $Y \sim \operatorname{Gamma}(a + 1)$ and $U$ is uniform on $(0, 1]$, independent of $Y$, then $Y U^{1/a} \sim \operatorname{Gamma}(a)$.
:::

::: proof
Plan: show $k \le 0$, so the test is the test of a rejection sampler with a normal proposal; @thm:rejection-correct gives the law of the accepted $Z$; a change of variables carries it to $X$. Part 2 is a computation with Tonelli.

Part 1. We have $k(1) = 0$, and
$$ k'(w) = \frac{3d}{w} - 3 d w^2 + 9 d (w - 1) = \frac{3 d}{w} \big( 1 - 3w + 3w^2 - w^3 \big) = \frac{3 d (1 - w)^3}{w} . $$
So $k$ increases on $(0, 1]$ and decreases on $[1, \infty)$, and $k \le 0$. Put $t(z) = k(w) - z^2/2 = 3 d \log w - d w^3 + d$ for $w > 0$, and $e^{t} = 0$ for $w \le 0$. Let $g$ be the normal density, let $f = (2\pi)^{-1/2} e^{t} / p_a$, and let $M = 1 / p_a$. Then $f / (M g) = e^{k} \le 1$, and the test $\log U \le k(W)$ is the test $U M g(Z) \le f(Z)$ of @def:rejection-sampler. By @thm:rejection-correct the accepted $Z$ has the density $f$, which is proportional to $w^{3d} e^{-d w^3}$ on $\{ z > -1/c \}$.

The map $z \mapsto x = d (1 + c z)^3$ is a smooth increasing bijection from $(-1/c, \infty)$ onto $(0, \infty)$. Its inverse has the derivative $\frac{dz}{dx} = \frac{1}{3 c} d^{-1/3} x^{-2/3}$. With $w^{3d} = (x / d)^{d}$, the density of $X$ is proportional to $x^{d} e^{-x} x^{-2/3} = x^{a - 1} e^{-x}$. Both densities integrate to $1$, so they are equal, and $X \sim \operatorname{Gamma}(a)$.

Part 2. $S = U^{1/a}$ has $\mathbb{P}(S \le s) = s^a$, so it has the density $a s^{a-1}$ on $(0, 1]$. For a Borel set $B \subseteq (0, \infty)$, put $x = y s$ in the inner integral:
$$ \begin{aligned} \mathbb{P}(Y S \in B) &= \int_0^\infty \frac{y^a e^{-y}}{\Gamma(a + 1)} \int_0^y \mathbf{1}_B(x) \, \frac{a x^{a-1}}{y^a} \, dx \, dy = \int_B \frac{a x^{a-1}}{\Gamma(a + 1)} \int_x^\infty e^{-y} \, dy \, dx = \int_B \frac{x^{a-1} e^{-x}}{\Gamma(a)} \, dx . \end{aligned} $$
The second equality is the theorem of Tonelli, and the last uses $\Gamma(a + 1) = a \, \Gamma(a)$.
:::

The proof of part 1 uses $a \ge 1$ only through $d > 0$. So part 1 holds for every $a > 1/3$. The paper states the method for $a \ge 1$ and uses part 2 below $1$.

::: example ex:rvgn-gamma-2 (One round for a = 2)
For $a = 2$ we get $d = 5/3$ and $c = 1/\sqrt{15} = 0.258199$. With SplitMix64 and seed $72$, the first round draws $z = -0.798178$ and $u = 0.904202$. Then $w = 0.793911$, $\log u = -0.100703$ and $k(w) = -0.002704$. The test passes, and the round returns $x = d w^3 = 0.833998$.
:::

The midpoint rule with the step $10^{-5}$ gives these acceptance probabilities $p_a$.

| $a$ | $1$ | $1.5$ | $2$ | $4$ | $8$ |
| --- | --- | --- | --- | --- | --- |
| $p_a$ | $0.951668$ | $0.973162$ | $0.981660$ | $0.992029$ | $0.996282$ |

The paper states efficiencies above $0.951$, $0.981$, $0.992$ and $0.996$ at $a = 1, 2, 4, 8$, and our values agree. For $a = 2$ and $10^6$ samples with seed $71$, we measure $1.01884 \pm 0.00014$ rounds per sample, and the sample mean is $1.99957 \pm 0.00142$ against the exact mean $2$. The paper also gives a squeeze, $U < 1 - 0.0331 z^4$, that avoids the logarithms in most rounds.

```go file=examples/C13/rng/gamma.go region=gamma
// Gamma samples the gamma law with shape a > 0 and scale 1 by the method of
// Marsaglia and Tsang (2000). For a >= 1 it proposes z standard normal,
// sets w = 1 + c z with d = a - 1/3 and c = 1/sqrt(9 d), and accepts
// x = d w^3 when w > 0 and log U <= z^2/2 + d - d w^3 + d log(w^3).
// For a < 1 it returns Gamma(a + 1) times U^(1/a). It also returns the
// number of rounds, so the tests can measure the acceptance.
func Gamma(s Source, a float64) (float64, int) {
    if a < 1 {
        y, rounds := Gamma(s, a+1)
        return y * math.Pow(UniformPos(s), 1/a), rounds
    }
    d := a - 1.0/3
    c := 1 / math.Sqrt(9*d)
    rounds := 0
    for {
        rounds++
        z := Zig128.Normal(s)
        w := 1 + c*z
        if w <= 0 {
            continue
        }
        w3 := w * w * w
        if math.Log(UniformPos(s)) <= z*z/2+d-d*w3+d*math.Log(w3) {
            return d * w3, rounds
        }
    }
}
```

## Gaussian vectors

::: proposition prop:rvgn-gaussian-vector (Gaussian vectors by Cholesky) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $\Sigma$ be a symmetric positive definite $n \times n$ matrix, let $L$ be its Cholesky factor, so $L L^\top = \Sigma$, and let $\mu \in \mathbb{R}^n$. If $Z_1, \dots, Z_n$ are independent and $\mathcal{N}(0, 1)$, then $\mu + L Z \sim \mathcal{N}(\mu, \Sigma)$.
:::

::: proof
The factor $L$ exists by @thm:cholesky. By independence, the characteristic function of $Z$ is $\prod_j e^{-t_j^2 / 2} = e^{-|t|^2/2}$. So $Z$ is a Gaussian vector with the mean $0$ and the covariance $I$, in the sense of @def:lind-gaussian-vector. Part 1 of @prop:lind-gaussian-linear with $A = L$ gives $\mu + L Z \sim \mathcal{N}(\mu, L L^\top) = \mathcal{N}(\mu, \Sigma)$.
:::

The proof uses only $A A^\top = \Sigma$. So any such $A$ works, also for a singular $\Sigma$, for example a symmetric square root. Cholesky is the cheap choice: it costs about $n^3 / 3$ operations once, and $L$ is triangular. For $\Sigma = \begin{pmatrix} 4 & 2 \\ 2 & 3 \end{pmatrix}$ we get $L = \begin{pmatrix} 2 & 0 \\ 1 & \sqrt{2} \end{pmatrix}$, so $X_1 = 2 Z_1$ and $X_2 = Z_1 + \sqrt{2} Z_2$.

## Uniform points on the sphere

Let $S^{d-1} = \{ x \in \mathbb{R}^d : |x| = 1 \}$, and let $\mathbb{B}$ be the closed unit ball. For a Borel set $B \subseteq S^{d-1}$, the cone $C(B) = \{ s \theta : 0 < s \le 1, \ \theta \in B \}$ is the set of $x \in \mathbb{B} \setminus \{0\}$ with $x / |x| \in B$, so it is Borel.

::: definition def:rvgn-uniform-sphere (Uniform law on the sphere) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
The **uniform distribution on the sphere** $S^{d-1}$ is the measure $\sigma(B) = \lambda(C(B)) / \lambda(\mathbb{B})$ on the Borel sets of $S^{d-1}$.
:::

Cones of disjoint sets are disjoint, so $\sigma$ is a probability measure. Rotations keep $\lambda$, so they keep $\sigma$.

::: proposition prop:rvgn-sphere (Normalised normal vectors) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $Z = (Z_1, \dots, Z_d)$ have independent $\mathcal{N}(0, 1)$ coordinates, and put $R = |Z|$ and $\Theta = Z / R$. Then $\Theta$ has the law $\sigma$, and $\Theta$ is independent of $R$.
:::

::: proof
Plan: the density of $Z$ depends only on $|x|$; we split Lebesgue measure into a radial part and the measure $\sigma$; then the probability factors.

The density of $Z$ is $\prod_j \varphi(x_j) = q(|x|)$ with $q(s) = \varphi(0)^{d-1} \varphi(s)$. Fix a Borel $B \subseteq S^{d-1}$, let $E_B = \{ x \ne 0 : x / |x| \in B \}$, and let $\nu_B$ be the image of $\lambda$ on $E_B$ under $x \mapsto |x|$, as in @def:mfn-image. The set $E_B \cap \{ |x| \le s \}$ is $s \, C(B)$. By @prop:omeas-dilation,
$$ \nu_B((0, s]) = \lambda(s \, C(B)) = s^d \lambda(C(B)) = \sigma(B) \, s^d \lambda(\mathbb{B}) = \sigma(B) \, \nu_{S^{d-1}}((0, s]) . $$
The intervals $(0, s]$ are closed under intersection, they generate the Borel sets of $(0, \infty)$, and $(0, n]$ has finite measure. So @prop:salg-sigma-finite-uniqueness gives $\nu_B = \sigma(B) \, \nu_{S^{d-1}}$. For a Borel $A \subseteq (0, \infty)$, part 1 of @prop:lint-translation gives
$$ \mathbb{P}(\Theta \in B, \ R \in A) = \int_{E_B} \mathbf{1}_A(|x|) \, q(|x|) \, dx = \int_A q \, d\nu_B = \sigma(B) \int_A q \, d\nu_{S^{d-1}} = \sigma(B) \, \mathbb{P}(R \in A) . $$
With $A = (0, \infty)$ we get $\mathbb{P}(\Theta \in B) = \sigma(B)$, and then the display is the independence of $\Theta$ and $R$. The event $Z = 0$ has probability zero.
:::

::: example ex:rvgn-sphere-caps (Polar caps)
On $S^2$ the height $\Theta_3$ is uniform on $[-1, 1]$ (@exr:rvgn-sphere-angles), so the two caps $|\Theta_3| > 0.9$ have the probability $0.1$. With $10^6$ points and seed $81$, the normal method gives $0.10004 \pm 0.00030$. A tempting shortcut draws the polar angle uniform on $[0, \psi]$ and the longitude uniform on $[0, 2\psi)$. It puts the mass $2 \arccos(0.9) / \psi = 0.28713$ on the caps, and the same run measures $0.28717 \pm 0.00045$.
:::

::: figure fig:rvgn-sphere {fig=c13-rvgn-sphere width=0.8}
Histograms of the height $\Theta_3$ of $10^5$ points on $S^2$, seed $81$. (a) Normalised normal vectors, against the flat density $\frac{1}{2}$. (b) Uniform polar angle and longitude, against the density $1 / (\psi \sqrt{1 - t^2})$; the poles get too much mass.
:::

::: check chk:rvgn-gamma-vectors

1. Why does the gamma sampler reject a round with $W \le 0$ without a test?
2. Give a matrix $A$ with $A A^\top = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, and describe the law of $A Z$.
3. How do you get a uniform point in the unit ball $\mathbb{B} \subseteq \mathbb{R}^d$ from $\Theta$ and one more uniform $U$?
:::
