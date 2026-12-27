---
title: Close to the boundary
---

A solution of a boundary integral equation is a density on the curve, and its values at the nodes can have 14 right digits. But the potential of this density at a point $x$ needs one more integral, and its kernel has a pole at the distance of $x$ from the curve. In @sec:layr-opening the sum had the error $.0085$ at the point $(1.9, 0)$ with 64 nodes, while the density was exact to rounding. The same thing happens for a Cauchy integral in @ex:plem-distances. We first look at an example in which the sum has a closed form, and then we repair it in three ways.

## An example with a closed form

::: proposition prop:nyst-close-example (The Cauchy integral of the constant 1) {lean="none: the library has no trapezoid rule for periodic functions"}
Let $\gamma(t) = e^{it}$, let $\zeta_j = e^{2\pi ij/N}$ for $0 \le j < N$, and let $S_N(z)$ be the rule with $N$ equal steps for the integral $\frac{1}{2\pi i} \int_{|\zeta| = 1} \frac{d\zeta}{\zeta - z}$. For all $z$ with $z^N \ne 1$
$$ S_N(z) = \frac1N \sum_{j=0}^{N-1} \frac{\zeta_j}{\zeta_j - z} = \frac{1}{1 - z^N} . $$ {#eq:nyst-close-sum}
The integral is 1 for $|z| < 1$ and 0 for $|z| > 1$. So the error is $\frac{z^N}{1 - z^N}$ inside and $\frac{1}{1 - z^N}$ outside. Let $0 < d < 1$. At each point with $|z| = 1 - d$ or $|z| = \frac{1}{1 - d}$ the error is at most
$$ \frac{e^{-dN}}{1 - e^{-dN}} . $$
It is below $\varepsilon$ for $N \ge \frac1d \log \big( 1 + \frac1\varepsilon \big)$. At the point $z = 1 - d$ it is at least $(1 - d)^N$.
:::

::: proof
With $\zeta = e^{it}$ we have $\frac{1}{2\pi i} d\zeta = \frac{1}{2\pi} \zeta \, dt$, so the weight of each node is $\frac{\zeta_j}{N}$. Let $|z| < 1$. The geometric series gives
$$ \frac1N \sum_j \frac{1}{1 - z \zeta_j^{-1}} = \sum_{m=0}^\infty z^m \cdot \frac1N \sum_j \zeta_j^{-m} . $$
The inner mean is 1 if $N$ divides $m$, and otherwise 0. So the sum is $\sum_{l \ge 0} z^{lN} = \frac{1}{1 - z^N}$. Both sides of @eq:nyst-close-sum are rational functions of $z$, so they agree wherever they are defined. For the error put $q = (1 - d)^N$. Then $q \le e^{-dN}$. For $|z| = 1 - d$ the error is at most $\frac{q}{1 - q}$. For $|z| = \frac{1}{1 - d}$ it is at most $\frac{1}{q^{-1} - 1}$, and this is the same number. The function $\frac{q}{1 - q}$ grows with $q$. With $q \le e^{-dN}$ the bound $\frac{1}{e^{dN} - 1}$ is at most $\varepsilon$ if $e^{dN} \ge 1 + \frac1\varepsilon$. For $z = 1 - d$ the error is $\frac{q}{1 - q} \ge q$.
:::

The integrand is as simple as it can be, and the error still depends on the product $dN$ only. The nodes have the distance $h = \frac{2\pi}{N}$, and $e^{-dN} = e^{-2\pi d/h}$. So the error is a function of $\frac dh$. At the distance $h$ it is about $1.9 \cdot 10^{-3}$, and at the distance $5h$ it is about $2.3 \cdot 10^{-14}$. For a general curve @thm:nyst-periodic gives the same picture. The function $\gamma(\tau) - z$ is 0 near $\tau = t_0 + \frac{id}{|\gamma'(t_0)|}$ or its conjugate, where $\gamma(t_0)$ is the point of $\Gamma$ nearest to $z$. The nodes near $\gamma(t_0)$ have the distance $h \approx \frac{2\pi}{N} |\gamma'(t_0)|$, and again the error is about $e^{-2\pi d/h}$. A. H. Barnett calls this the 5h rule [@barnett2014]: at the distance $5h$ or more, the plain sum is good to about 14 digits.

::: figure fig:nyst-near {fig=n24-nyst-near width=0.8}
The error of the plain sum for the potential inside the ellipse of @sec:layr-opening with 32 nodes. The darkest cells have an error above $10^{-1}$, and each lighter step stands for a factor 100. The dashed curves are the ellipses with the same foci on which the width $a'$ of @eq:nyst-inner-width is $.4$, $.25$ and $.1$. The cross is the point $(1.9, 0)$.
:::

## Three repairs

Let $\varphi$ be the density and $u$ its double layer potential @eq:layr-opening-u at points $z = x_1 + ix_2$ inside $\Gamma$. Let the complex number $n$ be the outer normal. Then $\frac{(x - y) \cdot n}{|x - y|^2} = \operatorname{Re} \frac{n}{z - \zeta}$ with $\zeta = y_1 + iy_2$, and $n \, ds = -i \, d\zeta$. So
$$ u(x) = -\operatorname{Re} \Phi(z) , \qquad \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\zeta)}{\zeta - z} \, d\zeta \approx \sum_j \frac{\varphi_j \, n_j w_j}{2\pi (\zeta_j - z)} . $$ {#eq:nyst-double-cauchy}
Each repair for the potential is also one for the Cauchy integral, and the other way round.

**Subtract a constant.** Let $\zeta_0$ be a node near $z$. By @lem:layr-gauss the density 1 has the potential $-1$ inside. So
$$ u(x) = -\varphi(\zeta_0) + \int_\Gamma \frac{(x - y) \cdot n(y)}{2\pi |x - y|^2} \, \big( \varphi(y) - \varphi(\zeta_0) \big) \, ds(y) . $$ {#eq:nyst-subtract}
This is @alg:plem-near. The new density is small where the kernel is large, so the error is multiplied by a small factor. But the poles of the kernel are where they were, and the exponent does not change. This is why the error in @ex:plem-distances does not decrease with $n$ as long as the distance of the nodes is larger than $d$: the factor $e^{-2\pi d/h}$ starts to work only when $h$ is about as small as $d$. At $d = 0$ the integrand becomes smooth, and nothing more is necessary. The rule @alg:plem-singular for points on the curve takes the nodes at an odd distance from the point. The large terms cancel by symmetry, and the rest is the rule with $\frac n2$ equal steps for a smooth function. So @thm:nyst-periodic gives its rate.

**Take more nodes.** The density has the width $a$ of the kernel on the curve, and it can be much wider than the one of the potential. So the $N$ values of $\varphi$ determine it, and trigonometric interpolation gives its values at $mN$ parameters. Then we use the rule with $mN$ steps. The system stays small, and only the last sum has more terms. This repair changes the exponent from $a'N$ to $ma'N$, and it works with a fixed $m$ for all points with $d \ge \frac{5h}{m}$. The integer $m$ must grow when $d \to 0$.

**Expand around another point.** The function $\Phi$ is holomorphic inside $\Gamma$, so it is the sum of its Taylor series around each inner point $c$ in a disc. We take a center $c$ at a distance from $\Gamma$ that is safe for the rule, compute some coefficients there, and use the series at $z$. The coefficients are integrals over $\Gamma$ with the kernel $(\zeta - c)^{-l-1}$, and @eq:nyst-double-cauchy gives
$$ a_l = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\zeta)}{(\zeta - c)^{l+1}} \, d\zeta \approx \sum_j \frac{\varphi_j \, n_j w_j}{2\pi (\zeta_j - c)^{l+1}} . $$ {#eq:nyst-local-coefficients}
The polynomial $\sum_{l \le p} a_l (z - c)^l$ is a **[[local-expansion|local expansion]]** of $\Phi$, and the method is **[[quadrature-by-expansion|quadrature by expansion]]**. It was developed by A. Klöckner, A. Barnett, L. Greengard and M. O'Neil [@klockner2013].

```go file=examples/N24/nystrom/near.go region=local
a := make([]complex128, p+1)
for j := range phi {
    y := complex(q.X[j], q.Y[j])
    n := complex(q.NX[j], q.NY[j])
    term := n * complex(phi[j]*q.W[j]/(2*math.Pi), 0)
    for l := range a {
        term /= y - c
        a[l] += term
    }
}
return a
```

## The two errors of a local expansion

::: proposition prop:nyst-local-expansion (Truncation and quadrature) {lean="none: the library has no trapezoid rule for periodic functions"}
Let $\gamma$ be a closed curve with a parameter of period $2\pi$, let $\Phi$ be the Cauchy integral of $\varphi$ inside $\Gamma$, and let $c$ be a point inside. Let $a_l$ be the numbers @eq:nyst-local-coefficients, and let $a_l^N$ be the values of the rule with $N$ equal steps for them.

1. Suppose that $\Phi$ extends to a holomorphic function with $|\Phi| \le M$ in the disc $|z - c| < R$. Let $0 < \theta < 1$. Then for $|z - c| \le \theta R$ and each $p \ge 0$
$$ \Big| \Phi(z) - \sum_{l=0}^p a_l (z - c)^l \Big| \le \frac{M \, \theta^{p+1}}{1 - \theta} . $$
2. Let $r > 0$ and $a > 0$. Suppose that $\gamma$ and $\varphi \circ \gamma$ extend to holomorphic functions in the strip $|\operatorname{Im} \tau| < a$ with $|\varphi(\gamma(\tau)) \gamma'(\tau)| \le M'$ and $|\gamma(\tau) - c| \ge \frac r2$ there. Then for $|z - c| \le r$ and each $p \ge 0$
$$ \Big| \sum_{l=0}^p (a_l^N - a_l) (z - c)^l \Big| \le \frac{2^{p+3} \, M'}{r \, (e^{aN} - 1)} . $$
:::

::: proof
1. The coefficients $a_l$ are the Taylor coefficients of $\Phi$ at $c$, as we see when we differentiate the Cauchy integral $l$ times and divide by $l!$. By Cauchy's estimate on circles with radii up to $R$ we have $|a_l| \le M R^{-l}$. The remainder is at most $\sum_{l > p} M \theta^l$.
2. The integrand for $a_l$ is $\frac{1}{2\pi i} \varphi(\gamma(\tau)) \gamma'(\tau) (\gamma(\tau) - c)^{-l-1}$. In the strip it is holomorphic and at most $\frac{M'}{2\pi} \big( \frac2r \big)^{l+1}$. So @eq:nyst-periodic-bound gives $|a_l^N - a_l| \le \frac{2M'}{e^{aN} - 1} \big( \frac2r \big)^{l+1}$. For $|z - c| \le r$ the sum is at most
$$ \frac{2M'}{e^{aN} - 1} \cdot \frac1r \sum_{l=0}^p 2^{l+1} \le \frac{2M'}{r (e^{aN} - 1)} \cdot 2^{p+2} . $$
:::

Let $r$ be the distance of $c$ from $\Gamma$, and let $|\gamma'| \le G$ in the strip. Then $|\gamma(\tau) - \gamma(\operatorname{Re} \tau)| \le G |\operatorname{Im} \tau|$, so part 2 holds with $a = \frac{r}{2G}$ if the strip is as wide as that. This is the reason for a safe distance: $aN$ is in proportion to $\frac rh$, and it has to be larger than $p \log 2$ by the number of digits that we want. The first error becomes smaller with $p$ and with a smaller $\theta$, and the second one grows with $p$. So for a fixed $N$ there is a best $p$, and more terms make the result worse.

Part 1 holds up to the curve and beyond it. If $\varphi$ and $\gamma$ have holomorphic extensions, then $\Phi$ extends from the inside to a larger domain, and $R$ can be larger than the distance of $c$ from $\Gamma$. So the series also gives the limit of $\Phi$ at the point of $\Gamma$ nearest to $c$.

In a composite rule with panels of length $h$, the center goes with the curve: at each point of $\Gamma$ one takes a center at a distance $r$ in proportion to $h$. For the single layer potential of the Helmholtz equation and Gauss's rule with $q$ nodes on each panel, Theorem 1 of [@klockner2013] bounds the error by $C r^{p+1} + C' \big( \frac{h}{4r} \big)^{2q}$. Here $C$ and $C'$ depend on the density, on $p$ and on $q$. So $r > \frac h4$ is necessary for a good result. With $r = \frac h2$ the second term does not tend to 0 for $h \to 0$. It is only small, and one chooses $q$ so that it lies below the accuracy that one needs. For analytic curves and equal steps, Theorem 11 of [@barnett2014] shows that the double layer has an error that decreases exponentially. We do not prove these theorems here.

::: example ex:nyst-close (The point $(1.9, 0)$)
We take the ellipse and the data of @sec:layr-opening again. The width @eq:nyst-inner-width at $z = 1.9$ is $.112$. At the center $c = 1.6$ the numbers $w$ are not real, $|w|^2 = \frac13$, and the width is $\frac12 \log 3 = .549$. The table has the errors $|u_N - u|$ at $(1.9, 0)$, where $u = 6.6859$.

| $N$ | 16 | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- |
| plain sum | $2.2$ | $.32$ | $8.5 \cdot 10^{-3}$ | $6.4 \cdot 10^{-6}$ | $3.6 \cdot 10^{-12}$ |
| constant subtracted | $5.2 \cdot 10^{-2}$ | $7.4 \cdot 10^{-3}$ | $2.0 \cdot 10^{-4}$ | $1.5 \cdot 10^{-7}$ | $7.7 \cdot 10^{-14}$ |
| sum with $4N$ nodes | $8.5 \cdot 10^{-3}$ | $6.4 \cdot 10^{-6}$ | $3.6 \cdot 10^{-12}$ | $< 10^{-14}$ | $< 10^{-14}$ |
| expansion, $p = 5$ | $.81$ | $1.8 \cdot 10^{-3}$ | $5.2 \cdot 10^{-6}$ | $5.2 \cdot 10^{-6}$ | $5.2 \cdot 10^{-6}$ |
| expansion, $p = 10$ | $1.9$ | $5.5 \cdot 10^{-2}$ | $3.5 \cdot 10^{-10}$ | $2.3 \cdot 10^{-13}$ | $2.3 \cdot 10^{-13}$ |
| expansion, $p = 15$ | $2.2$ | $.30$ | $8.4 \cdot 10^{-5}$ | $< 10^{-14}$ | $< 10^{-14}$ |

The subtraction divides the error by 43 for all large $N$, and the rate stays. The third row is the first one with $4N$ in place of $N$, so the interpolation costs nothing in accuracy. In the last three rows both errors are visible. For $p = 5$ the truncation error $5.2 \cdot 10^{-6}$ remains for all $N$. For $N = 32$ and $N = 64$ the step from $p = 10$ to $p = 15$ makes the result worse. The center has the distance $.4$ from the curve. For $N = 128$ this is $8h$ with the distance $h$ of the nodes near $(2, 0)$, and 16 terms give the full accuracy.

The same series with $p = 10$ at the point $(2, 0)$ of the curve has the errors $2.5 \cdot 10^{-6}$ for $N = 64$ and $5.4 \cdot 10^{-12}$ for $N = 128$. Here $u = f$ is the given value on the curve.
:::

In practice the repairs are used together. With $4N$ interpolated values the coefficients $a_l$ are accurate for a center at the distance of about $2.5h$, as Barnett reports for one example with $p = 10$. Most points $x$ lie far from the curve, and there the plain sum with $N$ terms is right. The coefficients for many centers and the sums at many points are the same kind of task, and it has a fast solution. This is the subject of the next section.

::: check chk:nyst-close
1. How many nodes does the rule of @prop:nyst-close-example need for the error $10^{-10}$ at $|z| = .99$? What is the answer at $|z| = .999$?
2. Let $N = 100$. Which value does $S_N(z)$ of @eq:nyst-close-sum have at $z = .999$, close to a node, and which value has it at $z = .999 \, e^{i\pi/100}$, between two nodes?
3. An expansion around $c$ is used at $z$ with $|z - c| = \frac R2$. How many terms make the truncation error smaller than $10^{-6} M$?
:::
