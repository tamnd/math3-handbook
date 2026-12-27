---
title: The index of the coefficient
---

How often does $G(t)$ go around 0 when $t$ goes once around $\Gamma$? For a piecewise smooth curve the winding number of N2 is the answer (@def:winding-number), but it needs a derivative. Our function $G$ is only continuous. So we follow a logarithm of $G$ along $\Gamma$.

## A logarithm along the curve

::: lemma lem:rhpr-logarithm (A continuous logarithm) {lean="none: Mathlib has the lifting of paths to a covering, but no index of a curve"}
Let $f \colon \mathbb{R} \to \mathbb{C} \setminus \{0\}$ be continuous. There is a continuous function $\ell \colon \mathbb{R} \to \mathbb{C}$ with $e^{\ell(s)} = f(s)$ for all $s$. If $\ell_1$ is another one, then $\ell_1 - \ell = 2\pi i k$ with a fixed integer $k$.
:::

::: proof
First let $s$ be in a bounded interval $[-r, r]$. There $|f| \ge m > 0$, and $f$ is uniformly continuous. So there are points $-r = s_0 < s_1 < \dots < s_n = r$ with $|f(s) - f(s_{j-1})| < m$ for $s_{j-1} \le s \le s_j$. For these $s$ the number $\frac{f(s)}{f(s_{j-1})}$ is in the disc with the center 1 and the radius 1, where the principal logarithm $\operatorname{Log}$ is continuous. Choose $\ell(s_0)$ with $e^{\ell(s_0)} = f(s_0)$, and define step by step
$$ \ell(s) = \ell(s_{j-1}) + \operatorname{Log} \frac{f(s)}{f(s_{j-1})} \qquad (s_{j-1} \le s \le s_j) . $$ {#eq:rhpr-log-steps}
This function is continuous on $[-r, r]$, and $e^\ell = f$.

If $\ell$ and $\ell_1$ are two such functions on an interval, then $\frac{\ell_1 - \ell}{2\pi i}$ is continuous and has integer values. So it is constant. This is the second claim. We add a constant to the function on $[-r, r]$ so that all these functions have the same value at $s = 0$. Then they agree where both are defined, and together they give a function on $\mathbb{R}$.
:::

Now let $\gamma$ be the parametrization of $\Gamma$ with the period $2\pi$ and $f = G \circ \gamma$. Then $e^{\ell(s + 2\pi)} = e^{\ell(s)}$, so $s \mapsto \ell(s + 2\pi)$ is another logarithm of $f$. By the lemma $\ell(s + 2\pi) - \ell(s) = 2\pi i \kappa$ with an integer $\kappa$ that does not depend on $s$. It also does not depend on the choice of $\ell$, because a constant cancels in the difference. The real part $\log |f|$ of $\ell$ has the period $2\pi$. So $2\pi\kappa$ is the change of the argument of $G$ along $\Gamma$.

::: definition def:rhpr-index (Index of the coefficient) {lean="none: Mathlib has no index of a continuous function on a closed curve"}
Let $G$ be continuous on $\Gamma$ without zeros, and let $\ell$ be a continuous logarithm of $G \circ \gamma$. The **index of the coefficient** $G$ is the integer
$$ \kappa = \operatorname{wind} G = \frac{\ell(s + 2\pi) - \ell(s)}{2\pi i} . $$ {#eq:rhpr-index}
:::

From here to @sec:rhpr-dominant the letter $\kappa$ is always this integer. @sec:rhpr-arcs and @sec:rhpr-hilbert use it for a similar integer, and they define it there. The word "index" has other meanings in this book, and @sec:rhpr-dominant brings three of them together. In the other direction of $\Gamma$ the sign of $\kappa$ would change. We always have $D$ on the left. @fig:rhpr-winding shows three examples.

::: figure fig:rhpr-winding {fig=n24-rhpr-winding width=0.95}
The curves $G(\Gamma)$ for three coefficients on the unit circle. Left: $G(t) = \frac{2t - 1}{t + 3}$ goes once around 0, so $\kappa = 1$. Middle: $G(t) = 2 + t$ does not go around 0, so $\kappa = 0$. Right: $G(t) = \frac{1}{t^2} + \frac{2}{5t}$ goes twice around 0 in the other direction, so $\kappa = -2$.
:::

## How to compute with it

::: proposition prop:rhpr-index (Properties of the index) {lean="none: rests on def:rhpr-index"}
Let $G$ and $H$ be continuous functions on $\Gamma$ without zeros.

1. $\operatorname{wind}(GH) = \operatorname{wind} G + \operatorname{wind} H$. In particular $\operatorname{wind} \frac1G = -\operatorname{wind} G$. Also $\operatorname{wind} \overline{G} = -\operatorname{wind} G$.
2. If $|H(t) - G(t)| < |G(t)|$ for all $t \in \Gamma$, then $\operatorname{wind} H = \operatorname{wind} G$.
3. If $G_x(t)$ is continuous in $(x, t) \in [0, 1] \times \Gamma$ and is never 0, then $\operatorname{wind} G_x$ does not depend on $x$.
4. If $G \circ \gamma$ is piecewise smooth, then $\operatorname{wind} G$ is the winding number of the curve $G \circ \gamma$ around 0. Let $F$ be meromorphic on an open set that contains $D \cup \Gamma$, without zeros and poles on $\Gamma$. If $G = F$ on $\Gamma$, then $\operatorname{wind} G$ is the number of zeros minus the number of poles of $F$ in $D$, each counted with its order.
5. $\operatorname{wind} G = 0$ if and only if $G = e^h$ with a continuous function $h$ on $\Gamma$. If in this case $G \in C^\alpha(\Gamma)$ with $0 < \alpha \le 1$, then $h \in C^\alpha(\Gamma)$.
:::

::: proof
*Part 1.* If $\ell_G$ and $\ell_H$ are logarithms of $G \circ \gamma$ and $H \circ \gamma$, then $\ell_G + \ell_H$ is one of $(GH) \circ \gamma$, and $\overline{\ell_G}$ is one of $\overline{G} \circ \gamma$. The complex conjugate of $2\pi i \kappa$ is $-2\pi i \kappa$.

*Part 2.* The function $\frac HG$ has values in the disc with the center 1 and the radius 1. So $\operatorname{Log} \frac{H}{G} \circ \gamma$ is a continuous logarithm with the period $2\pi$. Hence $\operatorname{wind} \frac HG = 0$, and part 1 gives the claim.

*Part 3.* The function $|G_x(t)|$ has a minimum $m > 0$ on the compact set $[0, 1] \times \Gamma$, and $G_x(t)$ is uniformly continuous there. So $|G_x - G_y| < m$ on $\Gamma$ if $|x - y|$ is small enough. By part 2 the index is constant on short intervals, and so on $[0, 1]$.

*Part 4.* Let $f = G \circ \gamma$ be piecewise smooth. The function $\ell(s) = \ell(0) + \int_0^s \frac{f'(u)}{f(u)} \, du$ with $e^{\ell(0)} = f(0)$ satisfies $(f e^{-\ell})' = 0$ on each smooth piece, so it is a continuous logarithm. Therefore
$$ \kappa = \frac{1}{2\pi i} \int_0^{2\pi} \frac{f'(u)}{f(u)} \, du . $$ {#eq:rhpr-index-integral}
Since $\kappa$ is real, it is the real part of the right side. For $f = x + iy$ this real part is $\frac{1}{2\pi} \int \frac{x y' - y x'}{x^2 + y^2} \, du$, the winding number of @def:winding-number. If $G = F|_\Gamma$, then the right side of @eq:rhpr-index-integral is $\frac{1}{2\pi i} \int_\Gamma \frac{F'(z)}{F(z)} \, dz$. The curve $\Gamma$ has the index 1 about each point of $D$ and 0 about each point outside. So the claim is the argument principle (@thm:argp-argument-principle).

*Part 5.* If $\kappa = 0$, then $\ell$ has the period $2\pi$, so $h(\gamma(s)) = \ell(s)$ defines a function $h$ on $\Gamma$. It is continuous, because $\gamma$ is a homeomorphism of the circle $\mathbb{R} / 2\pi\mathbb{Z}$ onto $\Gamma$. If $G = e^h$ with a continuous $h$, then $\ell = h \circ \gamma$ has the period $2\pi$, and $\kappa = 0$.

Let $G = e^h$ be in $C^\alpha(\Gamma)$ and $|G| \ge m > 0$. For $|u| \le \frac12$ we have $|e^u - 1| \ge |u| - \sum_{k \ge 2} \frac{|u|^k}{k!} \ge \frac12 |u|$. There is a $\delta > 0$ with $|h(t) - h(\tau)| \le \frac12$ for $|t - \tau| \le \delta$. For such points and $u = h(t) - h(\tau)$
$$ |h(t) - h(\tau)| \le 2 \left| \frac{G(t)}{G(\tau)} - 1 \right| \le \frac{2}{m} \, |G(t) - G(\tau)| \le \frac{2 \lVert G \rVert_\alpha}{m} \, |t - \tau|^\alpha . $$
For $|t - \tau| > \delta$ we have $|h(t) - h(\tau)| \le 2 \max |h| \, \delta^{-\alpha} \, |t - \tau|^\alpha$.
:::

By part 4 the function $t - z_0$ has the index 1 if $z_0 \in D$, and 0 if $z_0$ is outside. For a rational function we count: $\frac{2t - 1}{t + 3}$ on the unit circle has the zero $\frac12$ inside and the pole $-3$ outside, so $\kappa = 1$. The function $t^2 e^{t + 1/t}$ is the product of $t^2$ and $e^h$ with $h(t) = t + \frac1t$. So parts 1 and 5 give $\kappa = 2$.

Part 2 says that the index is stable. If we change $G$ by less than its smallest modulus, $\kappa$ stays the same. If the curve $G(\Gamma)$ comes near 0, a small change can move it over 0. Then $\kappa$ jumps, by 1 if one piece of the curve crosses 0. We will see that a solution is lost or won.

::: algorithm alg:rhpr-index (The index by a program)
Input: the closed curve `g`, a function of the parameter $s$, which is $G \circ \gamma$, and the count $n$ of the steps. Output: the index. The program adds the changes of the argument. In each step the argument of $G$ must change by less than $\pi$ in absolute value, and this holds if $n$ is large enough. This is the function `Winding` of the package `examples/N24/rhp`.

```go file=examples/N24/rhp/rhp.go region=winding
sum, last := 0.0, g(0)
for j := 1; j <= n; j++ {
    next := g(2 * math.Pi * float64(j) / float64(n))
    sum += cmplx.Phase(next / last)
    last = next
}
return int(math.Round(sum / (2 * math.Pi)))
```
:::

The sum is an integer multiple of $2\pi$ up to rounding, for each $n$. So the output is always an integer, but it can be the wrong one.

::: pitfall pit:rhpr-steps (Too few steps)
For $G = t^5$ on the unit circle the program gives 1 with 4 steps, $-1$ with 6 steps, $-3$ with 8 steps, and the right value 5 for all $n \ge 11$. For $n = 8$ the argument grows by $\frac{5\pi}{4}$ in each step, and the program takes this for $-\frac{3\pi}{4}$. No output shows the error. A test only at the sample points is no proof: for $n = 5$ all quotients are 1, and the program gives 0. A bound for the derivative is enough. If $|G| \ge m > 0$ and $\big| \frac{d}{ds} G(\gamma(s)) \big| \le L$, take $n > \frac{2\pi L}{m}$. Then $G$ changes by less than $m$ in each step, and the argument by less than $\frac\pi2$. To double $n$ until the output stays the same is useful, but it is no proof.
:::

::: check chk:rhpr-index
1. Find the index of $\frac{1}{t^2 - 4}$ on the unit circle and on the circle $|t| = 3$.
2. Let $G$ be continuous on $\Gamma$ with $\operatorname{Re} G(t) > 0$ for all $t$. Show that $\operatorname{wind} G = 0$.
3. Why is there no continuous function $h$ on the unit circle with $e^{h(t)} = t$?
:::
