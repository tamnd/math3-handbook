---
title: The isoperimetric inequality
---

A curve in the plane is a complex function. Write the point $(x, y)$ as $z = x + iy$. A closed curve run once with constant speed, in the time $2\pi$, is a function $z(\theta)$ of period $2\pi$, and it has Fourier coefficients. Its length and the area it encloses turn out to be sums over these coefficients.

## Length and area from the coefficients

Let $z = x + iy$ be of class $C^1$ on $\mathbb{R}$ with period $2\pi$, and let $c_n = \hat z(n)$. The curve need not be simple. We call
$$ \mathcal{A}(z) = \frac12 \int_{-\pi}^{\pi} \big( x(\theta) y'(\theta) - y(\theta) x'(\theta) \big) \, d\theta $$ {#eq:fwrk-signed-area}
its signed area. For a simple closed curve run counterclockwise, Green's theorem in the form @prop:area-line-integral says that $\mathcal{A}(z)$ is the area of the region inside the curve.

::: proposition prop:fwrk-area (Length and area by coefficients)
Let $z$ be of class $C^1$ on $\mathbb{R}$ with period $2\pi$, and let $c_n = \hat z(n)$. Then
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} |z'(\theta)|^2 \, d\theta = \sum_{n \in \mathbb{Z}} n^2 |c_n|^2 , \qquad \mathcal{A}(z) = \pi \sum_{n \in \mathbb{Z}} n |c_n|^2 . $$ {#eq:fwrk-area}
:::

::: proof
By @prop:fser-derivative, $\widehat{z'}(n) = in c_n$, and Parseval's identity for $z'$ gives the first formula. For the second, $\overline{z} z' = (x - iy)(x' + iy') = (x x' + y y') + i (x y' - y x')$, so $x y' - y x' = \operatorname{Im}(\overline{z} z')$. The polarized form of Parseval's identity, part 4 of @thm:hilb-parseval, gives
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{z(\theta)} \, z'(\theta) \, d\theta = \langle z, z' \rangle = \sum_{n} \overline{c_n} \, (in c_n) = i \sum_n n |c_n|^2 . $$
The series converges absolutely, since $|n| \, |c_n|^2 \le n^2 |c_n|^2$. Take imaginary parts and multiply by $\frac12 \cdot 2\pi = \pi$.
:::

The terms with $n$ and $-n$ have a picture. The pair $c_n e^{in\theta} + c_{-n} e^{-in\theta}$ runs $|n|$ times around an ellipse with the semi-axes $|c_n| + |c_{-n}|$ and $\big| |c_n| - |c_{-n}| \big|$, and its signed area is $n \pi (|c_n|^2 - |c_{-n}|^2)$. So @eq:fwrk-area says that $\mathcal{A}(z)$ is the sum of the signed areas of these ellipses. @fig:fwrk-curve shows a curve and its first ellipses. For the ellipse $z = a \cos\theta + i b \sin\theta$ itself, $c_{\pm 1} = \frac{a \pm b}{2}$ and the other coefficients vanish, so $\mathcal{A}(z) = \pi \big( \frac{(a + b)^2}{4} - \frac{(a - b)^2}{4} \big) = \pi a b$.

::: figure fig:fwrk-curve {fig=n8-fwrk-curve panels=2 width=1.0}
(a)~The closed curve $z = e^{i\theta} + 0.3 e^{-i\theta} + 0.15 i e^{2i\theta} + 0.05 e^{-2i\theta} + 0.03 e^{3i\theta} + 0.08 e^{-3i\theta}$ (solid), its partial sum $S_1 z$, an ellipse (dashed), and $S_2 z$ (dotted). The curve has $L = 6.80456$ and $A = 2.93268$, so $4\pi A/L^2 = 0.79593$. (b)~The ellipses of the pairs $n = \pm 2$ and $n = \pm 3$, enlarged five times, with the signed areas $0.12566$ and $-0.05184$. Added to the area $2.85885$ of $S_1 z$, they give $A$.
:::

## The inequality

The length of a curve of class $C^1$ is $L = \int |z'|$. When the speed $|z'|$ is constant, the first formula of @eq:fwrk-area gives $L$ itself, and this is where arc length enters.

::: theorem thm:fwrk-isoperimetric (The isoperimetric inequality)
Let $C$ be a simple closed curve, parametrized by a periodic map of class $C^1$ on $\mathbb{R}$ with nonzero velocity. Let $L$ be its length and $A$ the area of the region inside it. Then
$$ 4\pi A \le L^2 , $$
with equality exactly when $C$ is a circle.
:::

::: proof
Let $\gamma : [0, L] \to \mathbb{C}$ be the parametrization by arc length, run counterclockwise. It is of class $C^1$ with $|\gamma'| = 1$, because the velocity of the given parametrization does not vanish. Since the given map is periodic and of class $C^1$, $\gamma$ extends to $\mathbb{R}$ with period $L$ and stays of class $C^1$. Put $z(\theta) = \gamma(L\theta/2\pi)$. Then $z$ has period $2\pi$ and constant speed $|z'(\theta)| = L/2\pi$. By @prop:area-line-integral, $A = \mathcal{A}(z)$. So by @eq:fwrk-area,
$$ \frac{L^2}{4\pi^2} = \sum_n n^2 |c_n|^2 , \qquad A = \pi \sum_n n |c_n|^2 , $$
and therefore
$$ L^2 - 4\pi A = 4\pi^2 \sum_{n \in \mathbb{Z}} (n^2 - n) |c_n|^2 . $$ {#eq:fwrk-deficit}
For every integer $n$, $n^2 - n = n(n - 1) \ge 0$, since $n$ and $n - 1$ are never of opposite signs. So $4\pi A \le L^2$. Equality holds exactly when $c_n = 0$ for all $n$ with $n(n - 1) \ne 0$, that is for all $n \ne 0, 1$. Then $z$ and $c_0 + c_1 e^{i\theta}$ are continuous with the same coefficients, and they are equal by @thm:fser-uniqueness. So $C$ is the circle with centre $c_0$ and radius $|c_1|$. Conversely, a circle of radius $r$ has $L^2 = 4\pi^2 r^2 = 4\pi A$.
:::

This is Hurwitz's proof of 1902 [@hurwitz1902]. Wirtinger's inequality gives the inequality, without the case of equality, in one line. Translate the curve so that $c_0 = 0$. Then $A = \frac12 \operatorname{Im} \int \overline{z} z' \le \frac12 \int |z| \, |z'|$, and the Cauchy-Schwarz inequality and @thm:fwrk-wirtinger give
$$ A \le \pi \lVert z \rVert_2 \lVert z' \rVert_2 \le \pi \lVert z' \rVert_2^2 = \pi \frac{L^2}{4\pi^2} = \frac{L^2}{4\pi} . $$

The identity @eq:fwrk-deficit says more than the inequality. The deficit $L^2 - 4\pi A$ controls how far $C$ is from a circle, and @exr:fwrk-stability turns this into a bound on the distance. The proof also shows where the hypotheses enter. Green's theorem needs the curve to be simple, so that $\mathcal{A}(z)$ is the area. For a closed curve that crosses itself, @eq:fwrk-deficit still gives $4\pi \mathcal{A}(z) \le L^2$ for the signed area. The inequality holds for all rectifiable curves, and G3 Chapter 2 proves it by a comparison with a circle due to Erhard Schmidt.

The ellipse with semi-axes $2$ and $1$ shows the size of the deficit. Its length is an elliptic integral, $L = 9.68845$, and its area is $2\pi$, so $4\pi A/L^2 = 0.84117$ (@exr:fwrk-ellipse). The package `heat` of this chapter computes $L$ and $A$ from the coefficients.

::: algorithm alg:fwrk-area (Length and area from coefficients)
1. input: the coefficients $c_n$ of a closed curve for $|n| \le N$, and a number $M > 2N$ of sample points
2. $A \leftarrow \pi \sum_{|n| \le N} n |c_n|^2$
3. for $j = 0, \dots, M - 1$: $\theta_j \leftarrow 2\pi j/M$ and $v_j \leftarrow \big| \sum_{|n| \le N} in c_n e^{in\theta_j} \big|$
4. $L \leftarrow \frac{2\pi}{M} \sum_j v_j$
5. return $L$, $A$ and the ratio $4\pi A/L^2$
:::

Step 4 is the trapezoid rule for $\int |z'|$, which converges fast because $|z'|$ is smooth and periodic when $z'$ does not vanish.

```go file=examples/N8/heat/heat.go region=area
area = 0.0
for n, cn := range c {
    area += float64(n) * real(cn*cmplx.Conj(cn))
}
area *= math.Pi
length = 0.0
for j := 0; j < m; j++ {
    theta := 2 * math.Pi * float64(j) / float64(m)
    var v complex128
    for n, cn := range c {
        v += complex(0, float64(n)) * cn * cmplx.Exp(complex(0, float64(n)*theta))
    }
    length += cmplx.Abs(v)
}
length *= 2 * math.Pi / float64(m)
```

::: check chk:fwrk-isoperimetric
1. Use @eq:fwrk-area to find the signed area of $z(\theta) = e^{-i\theta}$. What does the sign say?
2. For $0 < \varepsilon < 1$ the curve $z = e^{i\theta} + \varepsilon e^{-i\theta}$ is an ellipse. Find its semi-axes, and its area from @eq:fwrk-area.
3. Where does the proof use that $n$ is an integer?
:::
