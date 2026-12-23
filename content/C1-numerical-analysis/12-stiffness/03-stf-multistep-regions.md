---
title: Regions of multistep methods
---

A linear multistep method @eq:lmm-method applied to the test equation @eq:stf-test becomes a linear difference equation. With $f_{n + j} = \lambda y_{n + j}$ and $z = h \lambda$,
$$ \sum_{j = 0}^{k} (\alpha_j - z \beta_j) \, y_{n + j} = 0 , $$ {#eq:stf-lmm-test}
whose characteristic polynomial is the stability polynomial $\rho(\zeta) - z \sigma(\zeta)$. By @thm:lmm-difference-equation all its solutions are bounded if and only if this polynomial satisfies the root condition, which is the definition of $\mathcal{S}$ in @def:stf-region. For $z = 0$ it is the root condition for $\rho$, so $0 \in \mathcal{S}$ exactly when the method is zero-stable. Throughout this chapter we assume that $\rho$ and $\sigma$ have no common root; a common factor would only add a root that does not depend on $z$.

For small $z$ one root of the stability polynomial follows the exact solution. If the method has order $p$, then $\rho(e^{z}) - z \sigma(e^{z}) = O(z^{p + 1})$ by @thm:lmm-order-conditions with $h = z$ and $y = e^{t}$. Since the root 1 of $\rho$ is simple for a zero-stable consistent method, the implicit function theorem gives a root $\zeta_1(z) = e^{z} + O(z^{p + 1})$, the principal root. The other $k - 1$ roots start at the other roots of $\rho$, and they are the parasitic roots. A multistep method fails on stiff problems when a parasitic root leaves the disc, or when the principal root does.

## The boundary locus

If $z$ lies on the boundary of $\mathcal{S}$, some root of $\rho - z \sigma$ lies on the unit circle, say $\zeta = e^{i \theta}$. Then $\rho(e^{i \theta}) = z \sigma(e^{i \theta})$, and $\sigma(e^{i \theta}) \ne 0$, since otherwise $\rho$ and $\sigma$ would have the common root $e^{i \theta}$. So $z$ lies on the closed curve
$$ \Gamma = \Big\{ \frac{\rho(e^{i \theta})}{\sigma(e^{i \theta})} : 0 \le \theta \le 2 \pi \Big\} , $$ {#eq:stf-locus}
the **boundary locus** of the method. The curve cuts the plane into connected pieces, and on each piece the count of roots inside the disc does not change.

::: proposition prop:stf-boundary-locus (The boundary locus) {lean="none: the proof needs the connected components of the complement of a curve and a count of the roots of a polynomial on each component, and it is long"}
Let $G$ be a connected component of $\mathbb{C} \setminus \Gamma$, and let $z_\infty = \alpha_k/\beta_k$ when $\beta_k \ne 0$. Then either every point of $G$ other than $z_\infty$ lies in $\mathcal{S}$, or no point of $G$ does. So the boundary of $\mathcal{S}$ is contained in $\Gamma$.
:::

::: proof
For $z \in G$ the polynomial $\pi_z(\zeta) = \rho(\zeta) - z \sigma(\zeta)$ has no root on the circle $\lvert \zeta \rvert = 1$, since such a root would put $z$ on $\Gamma$. By the argument principle the number of roots of $\pi_z$ in the open disc, counted with multiplicity, is
$$ N(z) = \frac{1}{2 \pi i} \oint_{\lvert \zeta \rvert = 1} \frac{\rho'(\zeta) - z \sigma'(\zeta)}{\rho(\zeta) - z \sigma(\zeta)} \, d\zeta . $$
The integrand is continuous in $z$ and $\zeta$ on $G$ times the circle, so $N$ is continuous on $G$. It takes integer values, so it is constant on the connected set $G$. For $z \ne z_\infty$ the polynomial $\pi_z$ has degree $k$, and since no root lies on the circle, $z \in \mathcal{S}$ if and only if all $k$ roots lie in the open disc, that is $N(z) = k$. This holds for all such $z \in G$ or for none.
:::

So the region is found in two steps: draw $\Gamma$, then test one point in each piece. The program computes the points of the locus.

```go file=examples/C1/stiff/stiff.go region=boundary-locus
zs := make([]complex128, n+1)
for m := range zs {
    zeta := cmplx.Exp(complex(0, 2*math.Pi*float64(m)/float64(n)))
    rho, sigma, pw := complex(0, 0), complex(0, 0), complex(1, 0)
    for j := range alpha {
        rho += complex(alpha[j], 0) * pw
        sigma += complex(beta[j], 0) * pw
        pw *= zeta
    }
    zs[m] = rho / sigma
}
return zs
```

@fig:stf-boundary-locus shows the steps for the Adams-Bashforth method of order 2, with $\rho(\zeta) = \zeta^{2} - \zeta$ and $\sigma(\zeta) = \frac{1}{2} (3 \zeta - 1)$. The point $\zeta = 1$ goes to $z = 0$ and $\zeta = -1$ goes to $z = 2/(-2) = -1$. The locus is a closed curve through these two points. At $z = -\frac{1}{2}$, inside the curve, $\pi_z(\zeta) = \zeta^{2} - \frac{1}{4} \zeta - \frac{1}{4}$ has the roots $0.640$ and $-0.390$, both in the disc. So $\mathcal{S}$ is the inside of the curve, and on the real axis it is $[-1, 0]$.

::: figure fig:stf-boundary-locus {fig=c1-stf-boundary-locus width=0.95}
The boundary locus of AB2. (a) The unit circle with the points $\zeta = e^{i \theta}$ for $\theta = k \pi/3$. (b) Their images $z = \rho(\zeta)/\sigma(\zeta)$, with the same labels; the curve passes through 0 and $-1$, and the shaded inside is $\mathcal{S}$.
:::

## Adams methods and BDF

@fig:stf-adams-regions shows the regions of the Adams methods of Chapter 11. The explicit methods have small regions, which shrink as the order grows: on the real axis they end at $-2$, $-1$, $-\frac{6}{11}$ and $-0.3$ for AB1 to AB4. The region of AB3 even reaches into the right half plane, up to $\operatorname{Re} z = 0.1$. The implicit methods have larger regions, ending at $-6$, $-3$ and $-1.84$ for AM3 to AM5, but these are bounded too. AM1 is implicit Euler and AM2 is the trapezoidal method, whose regions contain the whole left half plane, as @sec:stf-a-stability proves. So Adams methods of order 3 or more are no better on stiff problems than explicit Runge-Kutta methods of the same cost.

::: figure fig:stf-adams-regions {fig=c1-stf-adams-regions width=0.95}
(a) The regions of the Adams-Bashforth methods AB1 to AB4, which end at $-2$, $-1$, $-\frac{6}{11}$ and $-0.3$ on the real axis. (b) The regions of the Adams-Moulton methods AM3 to AM5, which end at $-6$, $-3$ and $-1.84$ and reach up to $3.19$, $1.90$ and $1.51$. The two panels have different scales.
:::

The backward differentiation formulas behave in the opposite way. Their region is the outside of a bounded set, as @fig:stf-bdf-regions shows. For BDF1, which is implicit Euler, the unstable set is the disc $\lvert z - 1 \rvert < 1$. For higher orders the unstable set grows. On the positive real axis it reaches 2, 4, $6.67$, $10.67$, $17.07$ and $27.73$ for BDF1 to BDF6, where the exact solution grows and stability is not wanted anyway. The whole negative real axis lies in $\mathcal{S}$ for all six methods. For BDF3 to BDF6 the unstable set crosses into the left half plane near the imaginary axis, so the region contains a sector around the negative real axis but not the whole half plane. @sec:stf-a-stability measures these sectors.

::: figure fig:stf-bdf-regions {fig=c1-stf-bdf-regions width=0.95}
The regions of BDF1 to BDF6 (shaded), each the outside of the white unstable set, which reaches 2, 4, $6.67$, $10.67$, $17.07$ and $27.73$ on the positive real axis. The dashed rays bound the largest sector $\lvert \arg(-z) \rvert \le \alpha$ inside the region, with $\alpha = 90°$, $90°$, $86.03°$, $73.35°$, $51.84°$ and $17.84°$. The panels have different scales.
:::

::: check chk:stf-multistep-regions
1. Write the stability polynomial of the trapezoidal method as a multistep method and find its root.
2. Compute the point of the boundary locus of AB2 for $\theta = \pi/2$.
3. Why is $z = 3$ not in the region of BDF2, while $z = 5$ is?
:::
