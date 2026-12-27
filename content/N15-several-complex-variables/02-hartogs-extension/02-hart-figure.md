---
title: The Hartogs figure
---

We start in the bidisc $\Delta^2$. Take two numbers $a$ and $b$ between 0 and 1, and remove a set from $\Delta^2$ that is much larger than a point.

::: definition def:hart-figure (Hartogs figure) {lean="none: not in Mathlib"}
Let $0 < a, b < 1$. The **Hartogs figure** with these numbers is
$$ H = \{ (z, w) \in \Delta^2 : \lvert z \rvert < a \ \text{ or } \ \lvert w \rvert > b \} . $$ {#eq:hart-figure}
In $\Delta^n$ with $n \ge 2$ it is the set of all $(z', w) \in \Delta^{n-1} \times \Delta$ with $\lvert z' \rvert_\infty < a$ or $\lvert w \rvert > b$.
:::

@fig:hart-figure shows $H$ in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. The missing part is given by $a \le \lvert z \rvert < 1$ and $\lvert w \rvert \le b$. By @eq:hsev-volume it has the volume $\pi^2 (1 - a^2) b^2$, and the bidisc has the volume $\pi^2$. For $a = 0.1$ and $b = 0.9$ about 80 percent of the bidisc is missing.

::: figure fig:hart-figure {fig=n15-hart-figure width=0.95 panels=2}
Left: the Hartogs figure for $a = b = \frac12$ in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. The dashed line at height $c$ stands for the circles of integration, one for each $z$. Right: the plane of $w$ for one $z$ with $\lvert z \rvert \ge a$. The function is known in the ring, and the integral over the circle $\lvert \zeta \rvert = c$ gives the value at $w$.
:::

## The extension

For fixed $z$ a circle $\lvert \zeta \rvert = c$ with $b < c < 1$ lies in the slice of $H$. So we can write down Cauchy's integral for each $z \in \Delta$, also if $f(z, \cdot)$ is not defined in the whole disc. We prove this in a form that later sections need. The disc of all $z$ becomes a domain $D$, and the small disc $\lvert z \rvert < a$ becomes any open part $D_0$ of it.

::: theorem thm:hart-figure (Extension from a Hartogs figure) {lean="none: not in Mathlib; the Lean exercise of this chapter has the first step"}
Let $n \ge 2$, let $D \subseteq \mathbb{C}^{n-1}$ be a domain, $D_0 \subseteq D$ open and not empty, and $0 \le b < R \le \infty$. Put
$$ H = \{ (z', w) \in D \times \mathbb{C} : \lvert w \rvert < R \text{ and } ( z' \in D_0 \text{ or } \lvert w \rvert > b ) \} . $$ {#eq:hart-general}
Each $f \in \mathcal{O}(H)$ has exactly one extension $F \in \mathcal{O}(D \times D(0, R))$, where $D(0, \infty) = \mathbb{C}$. For $z' \in D$ and $\lvert w \rvert < c$ with $b < c < R$ it is
$$ F(z', w) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = c} \frac{f(z', \zeta)}{\zeta - w} \, d\zeta . $$ {#eq:hart-integral}
In particular, each holomorphic function on the Hartogs figure in $\Delta^n$ extends to $\Delta^n$.
:::

::: proof
*The integral is holomorphic.* Fix $c$ with $b < c < R$, and let $F_c(z', w)$ be the integral for $z' \in D$ and $\lvert w \rvert < c$. All points $(z', \zeta)$ with $\lvert \zeta \rvert = c$ lie in $H$. The integrand is continuous in $(z', w, \zeta)$, so $F_c$ is continuous by @thm:mct-parameter-continuity. By @prop:cif-integral-holomorphic $F_c$ is holomorphic in each of the variables $z_1, \ldots, z_{n-1}, w$. So $F_c \in \mathcal{O}(D \times D(0, c))$ by @thm:hsev-equivalent.

*It does not depend on the circle.* Let $b < c < c' < R$ and $\lvert w \rvert < c$. For fixed $z'$ the function $\zeta \mapsto f(z', \zeta) / (\zeta - w)$ is holomorphic on the annulus $\max(b, \lvert w \rvert) < \lvert \zeta \rvert < R$. By @thm:laur-laurent its integral over a circle $\lvert \zeta \rvert = s$ in this annulus does not depend on $s$. So $F_c = F_{c'}$ where both are defined. All these functions together give one function $F \in \mathcal{O}(D \times D(0, R))$.

*It extends $f$.* Let $z' \in D_0$. Then $f(z', \cdot)$ is holomorphic on the whole disc $D(0, R)$, and @thm:cif-integral-formula gives $F(z', w) = f(z', w)$. So $F = f$ on $D_0 \times D(0, R)$. The rest of $H$ lies in $H_1 = D \times \{ b < \lvert w \rvert < R \}$. This set is a product of two domains, so it is a domain. On its open part with $z' \in D_0$ we have $F = f$. By @thm:hsev-identity $F = f$ on $H_1$, and so on all of $H$.

*There is one extension.* The set $D \times D(0, R)$ is a domain and $H$ is an open part of it, not empty. Use @thm:hsev-identity again. For the last claim take $D = \Delta^{n-1}$, $D_0 = P(0, (a, \ldots, a))$ and $R = 1$.
:::

The proof needs the small disc $\lvert z \rvert < a$ only once: there $F = f$. Without it the integral still gives a holomorphic function, but this function need not extend $f$. For $f = \frac1w$ on the ring the integral is 0.

The extension has no new size. Suppose that $\lvert f \rvert \le M$ on $H$. For fixed $z'$ the maximum of $\lvert F(z', \cdot) \rvert$ over $\lvert w \rvert \le c$ is taken on the circle $\lvert w \rvert = c$, which lies in $H$. So $\lvert F \rvert \le M$.

::: example ex:hart-circle (Eight, sixteen and thirty-two points)
Let $f(z, w) = \frac{e^{zw}}{2 - z - w}$ on the Hartogs figure with $a = b = \frac12$. The point $(0.8, 0.3)$ does not lie in $H$. We use only the values of $f$ at the points $(0.8, \zeta)$ on the circle $\lvert \zeta \rvert = 0.6$. With $\zeta_k = 0.6 \, e^{2\pi i k / N}$ and $d\zeta = i \zeta \, dt$ the integral @eq:hart-integral becomes the sum
$$ F_N(z, w) = \frac1N \sum_{k=0}^{N-1} f(z, \zeta_k) \, \frac{\zeta_k}{\zeta_k - w} . $$ {#eq:hart-sum}
The formula for $f$ makes sense at $(0.8, 0.3)$ too, and it gives $e^{0.24} / 0.9 = 1.412499$. This is the value of the extension.

| $N$ | $F_N(0.8, 0.3)$ | error |
|---|---|---|
| 8 | 1.429418 | $1.7 \cdot 10^{-2}$ |
| 16 | 1.412565 | $6.6 \cdot 10^{-5}$ |
| 32 | 1.412499 | $1.0 \cdot 10^{-9}$ |

As in @prop:cif-trapezoid-error, two ratios decide about the error. The pole of the kernel gives $\lvert w \rvert / c = 0.3 / 0.6 = \frac12$. The function $\zeta \mapsto f(0.8, \zeta)$ has its pole at $\zeta = 1.2$, and this gives $0.6 / 1.2 = \frac12$. So we expect errors that fall like $2^{-N}$, up to a constant.
:::

```go file=examples/N15/hartogs/hartogs.go region=extend
// Extend returns the sum for Cauchy's integral of f(z, .) at w.
// It uses N points on the circle of radius c around 0.
func Extend(f Func, c float64, N int, z, w complex128) complex128 {
    var sum complex128
    for k := 0; k < N; k++ {
        t := cmplx.Rect(c, 2*math.Pi*float64(k)/float64(N))
        sum += f(z, t) * t / (t - w)
    }
    return sum / complex(float64(N), 0)
}
```

## Points and shells

For a round hole the radius of the circle must change with $z'$. @fig:hart-shell shows this for a shell.

::: figure fig:hart-shell {fig=n15-hart-shell width=0.6}
The shell $r < \lvert (z, w) \rvert < R$ in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. Three thin Hartogs figures are drawn darker, each with its own heights for the circles. The one on the right lies in the shell, and its extension fills a strip of the hole. The next one uses this strip, and so on to the left.
:::

::: corollary cor:hart-isolated (No isolated points, no holes in shells) {lean="none: not in Mathlib"}
Let $n \ge 2$.

1. Let $0 \le r < R \le \infty$. Each holomorphic function on the shell $S = \{ z \in \mathbb{C}^n : r < \lvert z \rvert < R \}$ has exactly one holomorphic extension to the ball $B(0, R)$, with $B(0, \infty) = \mathbb{C}^n$.
2. Let $\Omega \subseteq \mathbb{C}^n$ be open and $a \in \Omega$. Each $f \in \mathcal{O}(\Omega \setminus \{a\})$ has exactly one extension in $\mathcal{O}(\Omega)$. So a holomorphic function has no isolated singularity.
3. Let $f \in \mathcal{O}(\Omega)$ and $f(a) = 0$. Then $a$ is not an isolated zero of $f$.
:::

::: proof
*Part 1.* For $z' \in \mathbb{C}^{n-1}$ with $\lvert z' \rvert < R$ let $J(z')$ be the interval of all $c > 0$ with $r^2 < \lvert z' \rvert^2 + c^2 < R^2$. It is not empty. For $c \in J(z')$ the points $(z', \zeta)$ with $\lvert \zeta \rvert = c$ lie in $S$. For $\lvert w \rvert < c$ let $F(z', w)$ be the integral @eq:hart-integral. As in the last proof it does not depend on $c \in J(z')$. Each $w$ with $\lvert z' \rvert^2 + \lvert w \rvert^2 < R^2$ has a $c \in J(z')$ with $c > \lvert w \rvert$. So $F$ is defined on $B(0, R)$. If $c \in J(z')$, then $c \in J(\tilde z')$ for all $\tilde z'$ near $z'$. So near each point we can use one $c$, and $F$ is holomorphic as before.

For $r < \lvert z' \rvert < R$ the function $f(z', \cdot)$ is holomorphic on the whole disc $\lvert w \rvert^2 < R^2 - \lvert z' \rvert^2$, and $F = f$ there by Cauchy's formula. These points form an open part of $S$ that is not empty. The shell is connected, so $F = f$ on $S$. The ball is connected, so there is only one extension.

*Part 2.* Choose $\varepsilon > 0$ with $B(a, \varepsilon) \subseteq \Omega$. Part 1 with $r = 0$ and $R = \varepsilon$, moved to the center $a$, extends $f$ to $B(a, \varepsilon)$. The value at $a$ is the limit of $f$ at $a$, so it is unique.

*Part 3.* Suppose that $f$ has no other zero in $B(a, \varepsilon) \subseteq \Omega$. By part 2 the function $\frac1f$ on $B(a, \varepsilon) \setminus \{a\}$ has an extension $g$. Then $fg = 1$ outside $a$, and by continuity also at $a$. But $f(a) g(a) = 0$.
:::

For $n = 1$ all three parts are false: take $\frac1z$ and $z$. The proof breaks at the words "for $r < \lvert z' \rvert < R$", because there is no variable $z'$ that can leave the hole.

::: check chk:hart-figure
1. Let $a = b$. For which $a$ does the missing part of the Hartogs figure have the largest volume, and which part of the volume of $\Delta^2$ is this?
2. The function $\frac{1}{z - \frac34}$ is holomorphic for $\lvert z \rvert < \frac12$. Why does it not contradict @thm:hart-figure with $a = \frac12$?
3. Compute the integral @eq:hart-integral for $f(z, w) = \frac zw + w^2$ on the set $\frac12 < \lvert w \rvert < 1$. Does it extend $f$?
:::
