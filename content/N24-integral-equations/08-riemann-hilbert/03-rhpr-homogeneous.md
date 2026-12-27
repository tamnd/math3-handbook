---
title: The homogeneous problem
---

We solve $\Phi^+ = G\Phi^-$. If $G = e^h$ with a continuous $h$, then $\Phi = e^\Omega$ is a solution as soon as $\Omega^+ - \Omega^- = h$. This is the jump problem of Chapter 6, and $\Omega = Ch$ solves it. If $\kappa \ne 0$, there is no such $h$. But $t^{-\kappa} G(t)$ has the index 0 if the point 0 is in $D$, and the factor $t^\kappa$ can be moved to the function outside.

In this section 0 is in $D$. This is no loss, because we can move the curve. We also assume $G \in C^\alpha(\Gamma)$ with $0 < \alpha < 1$ and $G(t) \ne 0$ for all $t$. A function in $C^1(\Gamma)$, that is, with a Lipschitz condition (it need not have a derivative), is in $C^\alpha(\Gamma)$ for each $\alpha < 1$. So for the exponent 1 the results hold with any smaller exponent. With the exponent 1 itself they are false, because Privalov's theorem is false for it.

## The canonical solution

By @prop:rhpr-index the function $t^{-\kappa} G(t)$ has a logarithm $h \in C^\alpha(\Gamma)$. We put
$$ \Omega = Ch , \qquad \Omega(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\log \big( \tau^{-\kappa} G(\tau) \big)}{\tau - z} \, d\tau , \qquad X(z) = \begin{cases} e^{\Omega(z)} & \text{if } z \in D , \\ z^{-\kappa} \, e^{\Omega(z)} & \text{if } z \text{ is outside } \Gamma . \end{cases} $$ {#eq:rhpr-canonical}
Another logarithm is $h + 2\pi i k$ with $k \in \mathbb{Z}$. Its Cauchy integral is $\Omega + 2\pi i k$ in $D$ and $\Omega$ outside. So $X$ does not depend on the choice of the logarithm.

::: theorem thm:rhpr-canonical (The canonical solution) {lean="none: rests on the theorem of Privalov, which is not in Mathlib"}
Let $0 < \alpha < 1$, let $G \in C^\alpha(\Gamma)$ have no zeros, and let $\kappa = \operatorname{wind} G$. The function $X$ of @eq:rhpr-canonical has the following properties.

1. $X$ is holomorphic on $\mathbb{C} \setminus \Gamma$ and has no zero there. The limits $X^+$ and $X^-$ exist, are in $C^\alpha(\Gamma)$ and have no zeros. The extension of $X$ to $D \cup \Gamma$ is Hölder continuous with the exponent $\alpha$, and the same holds for the outside near $\Gamma$.
2. $X^+(t) = G(t) \, X^-(t)$ for all $t \in \Gamma$.
3. $z^\kappa X(z) \to 1$ for $z \to \infty$.

$X$ is the only function with property 2 and property 3 that is holomorphic and without zeros off $\Gamma$ and has continuous limits without zeros on both sides of $\Gamma$.
:::

::: proof
*Parts 1 and 2.* By @thm:plem-privalov $\Omega$ is Hölder continuous with the exponent $\alpha$ on $D \cup \Gamma$ and on the outside with $\Gamma$, and by @thm:plem-sokhotski-plemelj $\Omega^+ - \Omega^- = h$. The function $\Omega$ is bounded, because it tends to 0 at $\infty$. The exponential function is Lipschitz continuous on bounded sets, so $e^\Omega$ is also Hölder continuous on both sides. The factor $z^{-\kappa}$ is smooth near $\Gamma$, because $0 \in D$. No factor has a zero. On $\Gamma$
$$ X^+ = e^{\Omega^+} = e^h e^{\Omega^-} = t^{-\kappa} G(t) \cdot t^\kappa X^-(t) = G(t) \, X^-(t) . $$

*Part 3.* A Cauchy integral tends to 0 at $\infty$, so $z^\kappa X(z) = e^{\Omega(z)} \to 1$.

*Uniqueness.* Let $Y$ be another such function. Then $q = \frac YX$ is holomorphic off $\Gamma$, and it has continuous limits on both sides with $q^+ = \frac{GY^-}{GX^-} = q^-$. So $q$ extends to a continuous function on $\mathbb{C}$, and by @lem:plem-glue it is entire. By part 3 for both functions $q(z) \to 1$ for $z \to \infty$. So $q$ is bounded, and by @thm:cif-liouville it is the constant 1.
:::

The function $X$ is the **canonical solution of the Riemann-Hilbert problem** with the coefficient $G$. It solves the homogeneous problem, because it has finite degree at $\infty$. In all formulas of this chapter $X^+$ and $X^-$ are its limits on $\Gamma$.

One often finds $X$ without an integral. By the uniqueness we only have to write $G$ as a quotient $\frac{X^+}{X^-}$, where the numerator extends without zeros to the inside, and the denominator extends without zeros to the outside.

::: example ex:rhpr-rational (Reading the factors)
Let $\Gamma$ be the unit circle and $G(t) = \frac{2t - 1}{t + 3}$, with $\kappa = 1$. The denominator $t + 3$ has no zero inside. The numerator $2t - 1 = 2(t - \frac12)$ has no zero outside. So a function with the jump $G$ is $\frac{1}{z + 3}$ inside and $\frac{1}{2z - 1}$ outside. Property 3 asks for $zX(z) \to 1$, so we multiply by 2:
$$ X(z) = \frac{2}{z + 3} \quad \text{inside} , \qquad X(z) = \frac{1}{z - \frac12} \quad \text{outside} . $$ {#eq:rhpr-rational}
The formula @eq:rhpr-canonical gives the same function. Here $h(t) = \log \frac{2t - 1}{t(t + 3)} = \log \big( 1 - \frac{1}{2t} \big) + \log \frac{2}{t + 3}$. The first term is the boundary value of a function outside with the limit 0 at $\infty$, and the second one of a function inside. So $\Omega(z) = \log \frac{2}{z + 3}$ inside and $\Omega(z) = -\log \big( 1 - \frac{1}{2z} \big)$ outside.
:::

::: example ex:rhpr-exponential (An essential singularity)
Let $\Gamma$ be the unit circle and $G(t) = t^2 e^{t + 1/t}$. Then $\kappa = 2$ and $h(t) = t + \frac1t$. The part $t$ belongs to the inside and $\frac1t$ to the outside, so $\Omega(z) = z$ inside and $\Omega(z) = -\frac1z$ outside. Hence
$$ X(z) = e^z \quad \text{inside} , \qquad X(z) = z^{-2} e^{-1/z} \quad \text{outside} . $$ {#eq:rhpr-exponential}
The function $z^{-2} e^{-1/z}$ has an essential singularity at 0, but 0 is not in its domain. For example $X(\frac i2) = 0.87758 + 0.47943i$ and $X(2i) = -0.21940 - 0.11986i$. On the circle $\arg G = 2 \arg t$, because $t + \frac1t$ is real. So the argument of $X$ jumps by $2 \arg t$ (@fig:rhpr-canonical).
:::

::: figure fig:rhpr-canonical {fig=n24-rhpr-canonical width=0.72}
Curves on which the argument of the canonical solution for $G(t) = t^2 e^{t + 1/t}$ is constant, in steps of $\frac\pi6$. Inside the circle the argument is $\operatorname{Im} z$, so the curves are horizontal. Far away the argument is close to $-2 \arg z$. So on a large circle it goes twice through a full turn, and 24 curves run to $\infty$.
:::

## All solutions

::: theorem thm:rhpr-homogeneous (The homogeneous problem) {lean="none: rests on thm:rhpr-canonical and on lem:plem-glue"}
Let $G$ and $X$ be as in @thm:rhpr-canonical.

1. The solutions of $\Phi^+ = G\Phi^-$ are the functions $\Phi = XP$ with a polynomial $P$. The polynomial is determined by $\Phi$.
2. The solutions that are bounded at $\infty$ form a space of dimension $\kappa + 1$ if $\kappa \ge 0$. They are the functions $XP$ with $\deg P \le \kappa$. If $\kappa < 0$, only 0 is such a solution.
3. The solutions with $\Phi(\infty) = 0$ form a space of dimension $\kappa$ if $\kappa \ge 1$. They are the functions $XP$ with $\deg P \le \kappa - 1$. If $\kappa \le 0$, only 0 is such a solution.
:::

::: proof
Each $XP$ has the four properties of a solution. Now let $\Phi$ be a solution. The function $P = \frac{\Phi}{X}$ is holomorphic off $\Gamma$. On $\Gamma$ its limits from both sides are $\frac{\Phi^+}{X^+} = \frac{G\Phi^-}{GX^-} = \frac{\Phi^-}{X^-}$. So $P$ extends to an entire function by @lem:plem-glue. For large $|z|$ we have $|\Phi(z)| \le M|z|^n$ and $|X(z)| \ge \frac12 |z|^{-\kappa}$, so $|P(z)| \le 2M |z|^N$ with $N = \max(n + \kappa, 0)$. By @prop:cif-polynomial-growth $P$ is a polynomial. This is part 1.

If $P \ne 0$ has the degree $d$ and the leading coefficient $p$, then $z^{\kappa - d} X(z) P(z) \to p \ne 0$. So $XP$ is bounded at $\infty$ if and only if $d \le \kappa$, and it has the limit 0 if and only if $d < \kappa$. The polynomials with $\deg P \le n$ have the dimension $n + 1$ for $n \ge 0$. The map $P \mapsto XP$ is linear and one to one.
:::

This gives the counts of @ex:rhpr-three. For $G = t$ we have $X = 1$ inside and $X = \frac1z$ outside, and $X(z)(c_0 + c_1 z)$ is @eq:rhpr-first. For the coefficient $\frac{2t - 1}{t + 3}$ the solutions that are bounded at $\infty$ are $\frac{2(c_0 + c_1 z)}{z + 3}$ inside and $\frac{c_0 + c_1 z}{z - 1/2}$ outside, as in the introduction.

Each solution inherits the smoothness of $X$. So a solution that we only suppose to be continuous up to $\Gamma$ is Hölder continuous there.

## By the fast Fourier transform

On the unit circle the Cauchy integral is a sum over Fourier coefficients. Let $h(t) = \sum_k c_k t^k$. By @eq:plem-circle
$$ \Omega(z) = \sum_{k \ge 0} c_k z^k \quad (|z| < 1) , \qquad \Omega(z) = -\sum_{k < 0} c_k z^k \quad (|z| > 1) . $$ {#eq:rhpr-fourier}

::: algorithm alg:rhpr-canonical (The canonical solution on the circle)
Input: the coefficient `G` and a power of 2, the number of points $n$. Output: the index and the Fourier coefficients of $h = \log(t^{-\kappa} G)$. The logarithm is followed from point to point as in @eq:rhpr-log-steps, and then a fast Fourier transform gives the coefficients. The values of $X$ come from @eq:rhpr-fourier. This is the function `NewCanonical` of the package `examples/N24/rhp`.

```go file=examples/N24/rhp/rhp.go region=canonical
kappa := Winding(func(s float64) complex128 {
    return G(cmplx.Exp(complex(0, s)))
}, n)
h := make([]complex128, n)
last := G(1)
h[0] = cmplx.Log(last)
for j := 1; j < n; j++ {
    t := Point(j, n)
    next := cmplx.Pow(t, complex(float64(-kappa), 0)) * G(t)
    h[j] = h[j-1] + cmplx.Log(next/last)
    last = next
}
return Canonical{kappa, Fourier(h)}
```
:::

If $G$ is holomorphic and without zeros near the circle, the coefficients $c_k$ fall like a geometric sequence, and the error is tiny already for a small $n$. @exr:rhpr-fft measures it.

::: check chk:rhpr-homogeneous
1. Let $\Gamma$ be the unit circle and $G = 5$. Find $X$ and all solutions that are bounded at $\infty$.
2. Find $X$ for $G(t) = \frac{t - 3}{2t + 1}$ on the unit circle.
3. For which $\kappa$ is there a solution with a finite limit different from 0 at $\infty$ that has no zeros off $\Gamma$, and whose limits on $\Gamma$ have no zeros?
:::
