---
title: "Bessel processes"
---

Let $B$ be a Brownian motion in $\mathbb{R}^d$, $d \ge 2$, from $x \ne 0$ (@def:bmc-brownian-rd). Its distance $\lvert B \rvert$ from the origin is a process in its own right, and Itô's formula writes it as the solution of an equation. The function $\lvert x \rvert$ is smooth only off $0$, so the first question is whether $B$ ever hits $0$. The radial harmonic functions answer it:
$$ \Delta \ln \lvert x \rvert = 0 \;\; (d = 2) , \qquad \Delta \lvert x \rvert^{2 - d} = 0 \;\; (d \ge 3) , $$
on $\mathbb{R}^d \setminus \{0\}$, as a short computation with $\partial_i \lvert x \rvert = x_i / \lvert x \rvert$ shows. These are the functions $h$ of @eq:ctm-radial. Let $S_\rho = \inf \{ t : \lvert B_t \rvert = \rho \}$.

::: proposition prop:itof-polar (Points are polar)
Let $d \ge 2$, $0 < a < \lvert x \rvert < b$, and let $h$ be as above, written as a function of $\lvert y \rvert$. Then
$$ \mathbb{P}_x (S_a < S_b) = \frac{h(b) - h(\lvert x \rvert)}{h(b) - h(a)} , $$ {#eq:itof-annulus}
and almost surely $B_t \ne 0$ for all $t \ge 0$.
:::

::: proof
Apply @prop:itof-harmonic with $U = \mathbb{R}^d \setminus \{0\}$ and the annulus $D = \{ a < \lvert y \rvert < b \}$, whose exit time is $\sigma = S_a \wedge S_b$. It gives $\sigma < \infty$ almost surely and $h(\lvert x \rvert) = \mathbb{E}_x h(\lvert B_\sigma \rvert) = q \, h(a) + (1 - q) \, h(b)$ with $q = \mathbb{P}_x(S_a < S_b)$; solve for $q$. Now let $a \to 0$ with $b$ fixed. For $d = 2$, $q = \ln(b/\lvert x \rvert) / \ln(b/a) \to 0$; for $d \ge 3$, $q = (\lvert x \rvert^{2-d} - b^{2-d}) / (a^{2-d} - b^{2-d}) \to 0$. To hit $0$ before $S_b$, the path must hit every sphere of radius $a$ first, so $\mathbb{P}_x(B \text{ hits } 0 \text{ before } S_b) \le q$ for all $a$, and it is $0$. A continuous path is bounded on $[0, t]$, so $S_b \to \infty$ as $b \to \infty$, and $B$ never hits $0$.
:::

This is part 3 of @prop:ctm-recurrence, and @eq:itof-annulus is its part 1; P4 proved both with Dynkin's formula and a cutoff, and the argument here is the same one in the language of local martingales. What Itô's formula adds is the following. Since $B$ stays in $U = \mathbb{R}^d \setminus \{0\}$, where $\lvert x \rvert$ is in $C^2$ with $\nabla \lvert x \rvert = x/\lvert x \rvert$ and $\Delta \lvert x \rvert = (d - 1)/\lvert x \rvert$, @thm:itof-ito applies to $R = \lvert B \rvert$:
$$ R_t = \lvert x \rvert + W_t + \int_0^t \frac{d - 1}{2 R_s} \, ds , \qquad W_t = \sum_{i=1}^d \int_0^t \frac{B^i_s}{R_s} \, dB^i_s . $$ {#eq:itof-bessel}
$W$ is a continuous local martingale with $W_0 = 0$, and by @prop:itoi-stopping (2) and $\langle B^i, B^j \rangle_t = \delta_{ij} t$,
$$ \langle W \rangle_t = \sum_{i, j} \int_0^t \frac{B^i_s B^j_s}{R_s^2} \, d\langle B^i, B^j \rangle_s = \int_0^t \sum_i \frac{(B^i_s)^2}{R_s^2} \, ds = t . $$
Section 4.2 proves that a continuous local martingale with $\langle W \rangle_t = t$ is a Brownian motion. This chapter uses only the bracket.

::: definition def:itof-bessel (Bessel process)
Let $d \ge 2$ and let $B$ be a Brownian motion in $\mathbb{R}^d$ from $x \ne 0$. The process $R_t = \lvert B_t \rvert$ is the **Bessel process** of dimension $d$ from $\lvert x \rvert$. It solves @eq:itof-bessel, written $dR_t = dW_t + \frac{d - 1}{2 R_t} \, dt$. Its square $R^2$ is the **squared Bessel process** of dimension $d$, and by part 2 of @ex:itof-powers,
$$ d(R_t^2) = 2 R_t \, dW_t + d \, dt = 2 \sqrt{R_t^2} \, dW_t + d \, dt . $$ {#eq:itof-squared-bessel}
:::

The equation $d(\lvert B_t \rvert^2) = 2 \sum_i B^i_t \, dB^i_t + d \, dt$ holds also for $x = 0$ and for $d = 1$, since $\lvert x \rvert^2$ is smooth everywhere. The drift $(d - 1)/(2R)$ pushes $R$ away from $0$, and the push is stronger in higher dimensions. @fig:itof-bessel shows paths for $d = 2$, $3$ and $5$ driven by the same noise.

::: figure fig:itof-bessel {fig=p6-itof-bessel width=0.95}
Bessel processes of dimension $d = 2$, $3$ and $5$ from $R_0 = 1$ on $[0, 2]$, built from one Brownian motion in $\mathbb{R}^5$: the distance of its first $d$ coordinates from $0$. The higher the dimension, the larger the drift $(d - 1)/(2R)$ away from $0$, and none of the paths reaches $0$. The dashed curves are $\sqrt{1 + d t}$, the root of the mean of $R_t^2$.
:::

::: example ex:itof-annulus (Leaving an annulus in three dimensions)
Let $d = 3$, $\lvert x \rvert = 1$, $a = \frac12$ and $b = 4$, with $h(\rho) = 1/\rho$. By @eq:itof-annulus,
$$ \mathbb{P}_x(S_{1/2} < S_4) = \frac{h(4) - h(1)}{h(4) - h(\frac12)} = \frac{\frac14 - 1}{\frac14 - 2} = \frac37 = 0.4286 . $$
The answer does not depend on the direction of $x$. @fig:itof-annulus sketches the situation in a plane through $0$. The Go package simulates the exits by the walk on spheres of @alg:itof-annulus: from $100000$ paths it finds $0.4290$, with the standard error $0.0016$. In dimension $2$ the same annulus gives $\ln 4 / \ln 8 = \frac23$, and in dimension $5$ it gives $63/511 = 0.1233$; the inner sphere is harder to reach in high dimension.
:::

::: figure fig:itof-annulus {fig=p6-itof-annulus width=0.55}
A planar sketch of @ex:itof-annulus: the start at the distance $1$ from $0$, the inner sphere of radius $\frac12$ and the outer sphere of radius $4$, and one path that reaches the inner sphere first. The probability of this event is $\frac37$ in dimension $3$.
:::

::: algorithm alg:itof-annulus (Leaving an annulus by the walk on spheres)
From a point at the distance $\rho$ from $0$, the largest ball around it inside the annulus has the radius $\min(\rho - a, b - \rho)$, and by rotation invariance the path leaves this ball at a uniform point of its sphere. The function `Annulus` jumps from point to point in this way and stops within $10^{-6}$ of one of the two spheres.

```go file=examples/P6/itoformula/itoformula.go region=annulus
for {
    rho := 0.0
    for _, v := range x {
        rho += v * v
    }
    rho = math.Sqrt(rho)
    step := math.Min(rho-a, b-rho) // the radius of the largest ball
    if step < eps {
        if rho-a < b-rho {
            inner++
        }
        break
    }
    var q float64 // a uniform direction from d normals
    for j := 0; j < d; j += 2 {
        u[j], u[j+1] = s.Normals()
    }
    for j := 0; j < d; j++ {
        q += u[j] * u[j]
    }
    q = math.Sqrt(q)
    for j := range x {
        x[j] += step * u[j] / q
    }
}
```
:::

The inverse distance in three dimensions is the example @ex:qvs-inverse-norm of Chapter 1, whose local martingale property was left to this section.

::: proposition prop:itof-inverse-strict (The inverse distance is a strict local martingale)
Let $d = 3$ and $\lvert x \rvert = 1$. Then $N_t = 1/\lvert B_t \rvert$ is a continuous local martingale with $N_t = 1 - \sum_i \int_0^t B^i_s \lvert B_s \rvert^{-3} \, dB^i_s$, and a supermartingale. Its mean is $2\Phi(1/\sqrt t) - 1$, so it is a strict local martingale.
:::

::: proof
The function $1/\lvert y \rvert$ is in $C^2$ on $U = \mathbb{R}^3 \setminus \{0\}$ with $\partial_i (1/\lvert y \rvert) = -y_i/\lvert y \rvert^3$, and it is harmonic there, the case $d = 3$ of $\lvert y \rvert^{2-d}$. By @prop:itof-polar every path stays in $U$, almost surely; on the null set where it does not, redefine $B$ as constant. @thm:itof-ito gives the formula for $N$, a stochastic integral of a continuous adapted process, hence a continuous local martingale; the times $T_n = \inf \{ t : \lvert B_t \rvert \le 1/n \}$ localize it, with $N^{T_n} \le n$. Since $N \ge 0$ it is a supermartingale by @prop:qvs-supermartingale. Its mean is @eq:qvs-inverse-norm-mean, which equals $0.6827$ at $t = 1$ and $0.3829$ at $t = 4$. A martingale has a constant mean, so $N$ is not one.
:::

The stopped processes $N^{T_n}$ are bounded martingales, and yet $N$ is not a martingale. @exr:itof-inverse-l2 shows more: $N$ is bounded in $L^2$, hence uniformly integrable, so even uniform integrability does not make a local martingale a martingale. By the remark at the end of @sec:itof-exponential, $N = \mathcal{E}(L)$ with $L = -\sum_i \int B^i \lvert B \rvert^{-2} \, dB^i$: a stochastic exponential that is a strict local martingale.

::: check chk:itof-bessel
1. Compute $\Delta \lvert x \rvert$ in $\mathbb{R}^d$ off $0$, and check the drift $(d - 1)/(2R)$ of @eq:itof-bessel.
2. For $d = 3$, $\lvert x \rvert = 2$, $a = 1$ and $b = 4$, compute $\mathbb{P}_x(S_1 < S_4)$.
:::
