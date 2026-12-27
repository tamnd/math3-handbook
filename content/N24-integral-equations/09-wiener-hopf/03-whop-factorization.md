---
title: Factorization
---

On the whole line we divide by $\sigma$. What does this give on the half-line? Let $u \in L^1(0, \infty)$ solve $W_\sigma u = g$, and extend $u$ and $g$ by 0. Then $u - k * u = g$ holds for $x > 0$ only. For $x < 0$ the left side is some function $f_-$ that we do not know. The transforms satisfy
$$ \sigma(\omega) \, \hat u(\omega) = \hat g(\omega) + \hat f_-(\omega) . $$ {#eq:whop-half-line-transform}
This is one equation for two unknown functions. But $\hat u$ is holomorphic in the upper half-plane, and $\hat f_-$ is holomorphic in the lower one. Suppose that $\sigma = \sigma_- \sigma_+$, where $\sigma_+$ and $\frac{1}{\sigma_+}$ belong to the upper half-plane, and $\sigma_-$ and $\frac{1}{\sigma_-}$ to the lower one. Then
$$ \sigma_+ \hat u = \frac{\hat g}{\sigma_-} + \frac{\hat f_-}{\sigma_-} . $$
The left side is the transform of a function on $(0, \infty)$, and the last term is the transform of a function on $(-\infty, 0)$. So we split the function with the transform $\frac{\hat g}{\sigma_-}$ at $x = 0$. The part on $(0, \infty)$ has the transform $\sigma_+ \hat u$, and the unknown function $f_-$ is gone. This section finds the factors.

## Functions of the two half-planes

Let $\mathcal{W}_+$ be the set of all $\alpha + \hat f \in \mathcal{W}$ with $f = 0$ on $(-\infty, 0)$, and let $\mathcal{W}_-$ be the set with $f = 0$ on $(0, \infty)$. Both are closed subalgebras of $\mathcal{W}$ with the unit 1, since the convolution of two functions on $(0, \infty)$ is a function on $(0, \infty)$. Only the constants are in both.

For $\tau = \alpha + \hat f \in \mathcal{W}_+$ the integral $\int_0^\infty f(x) e^{i\omega x} \, dx$ exists for $\operatorname{Im} \omega \ge 0$. It is the Laplace transform of $f$ at $z = -i\omega$. By @lem:volt-half-plane the function $\tau$ is continuous for $\operatorname{Im} \omega \ge 0$ and holomorphic for $\operatorname{Im} \omega > 0$. It satisfies $|\tau| \le \lVert \tau \rVert$, and $\tau(\omega) \to \alpha$ as $|\omega| \to \infty$ in this half-plane. A function $\tau \in \mathcal{W}_-$ has the same properties for $\operatorname{Im} \omega \le 0$. We use the same letter for the function on the half-plane.

::: definition def:whop-factorization (Wiener-Hopf factorization) {lean="none: rests on def:whop-operator"}
Let $\sigma = 1 - \hat k$ with $k \in L^1(\mathbb{R})$. A **Wiener-Hopf factorization** of $\sigma$ is an equation
$$ \sigma(\omega) = \sigma_-(\omega) \, \sigma_+(\omega) \qquad (\omega \in \mathbb{R}) $$ {#eq:whop-factorization}
with $\sigma_+, \frac{1}{\sigma_+} \in \mathcal{W}_+$ and $\sigma_-, \frac{1}{\sigma_-} \in \mathcal{W}_-$, where $\sigma_+$ and $\sigma_-$ have the limit 1 at $\infty$.
:::

So $\sigma_+$ has no zero with $\operatorname{Im} \omega \ge 0$, and $\sigma_-$ has none with $\operatorname{Im} \omega \le 0$. If the two factors are rational, the zeros and the poles of $\sigma_+$ are in the *lower* half-plane, and those of $\sigma_-$ are in the *upper* one (@fig:whop-planes).

For $\lambda = \frac38$ we read the factors from the symbol:
$$ \sigma(\omega) = \frac{\omega^2 + \frac14}{\omega^2 + 1} = \frac{\omega - \frac i2}{\omega - i} \cdot \frac{\omega + \frac i2}{\omega + i} = \sigma_-(\omega) \, \sigma_+(\omega) . $$ {#eq:whop-opening-factors}
By @eq:whop-two-transforms $\sigma_+ = 1 - \frac{i/2}{\omega + i}$ is 1 minus the transform of $\frac12 e^{-x}$ on $(0, \infty)$. Also $\frac{1}{\sigma_+} = 1 + \frac{i/2}{\omega + i/2}$ is 1 plus the transform of $\frac12 e^{-x/2}$.

::: figure fig:whop-planes {fig=n24-whop-planes width=0.95}
Zeros (circles) and poles (crosses) of two symbols. The factor $\sigma_+$ takes those in the lower half-plane, and $\sigma_-$ those in the upper half-plane. Left: the symbol @eq:whop-opening-factors for $k(x) = \frac38 e^{-|x|}$. Right: the symbol for $k(x) = \frac34 e^{-|x|} \cos x$ in @ex:whop-cosine.
:::

::: proposition prop:whop-unique-factors (Uniqueness of the factors) {lean="none: rests on def:whop-factorization"}
Let $\sigma = \sigma_- \sigma_+$ be a Wiener-Hopf factorization. Let $\tau_+$ be continuous without zeros for $\operatorname{Im} \omega \ge 0$, holomorphic for $\operatorname{Im} \omega > 0$, with the limit 1 as $|\omega| \to \infty$. Let $\tau_-$ have the same properties for $\operatorname{Im} \omega \le 0$ and $\operatorname{Im} \omega < 0$. If $\sigma = \tau_- \tau_+$ on $\mathbb{R}$, then $\tau_+ = \sigma_+$ and $\tau_- = \sigma_-$. In particular $\sigma$ has at most one Wiener-Hopf factorization.
:::

::: proof
For real $\omega$ we have $\frac{\tau_+}{\sigma_+} = \frac{\sigma_-}{\tau_-}$. Let $F$ be the left side for $\operatorname{Im} \omega \ge 0$ and the right side for $\operatorname{Im} \omega \le 0$. Then $F$ is continuous on $\mathbb{C}$ and holomorphic off the real line, and $F(\omega) \to 1$ as $|\omega| \to \infty$.

We show that $F$ is entire. By Morera's theorem (@thm:cif-morera) it is enough that the integral over the boundary of each triangle $T$ is 0. The real line cuts $T$ into at most two convex polygons. Let $Q$ be the upper one. For $\varepsilon > 0$ the integral of $F$ over the boundary of $Q + i\varepsilon$ is 0 by Cauchy's theorem. As $\varepsilon \to 0$, it tends to the integral over the boundary of $Q$, because $F$ is uniformly continuous on compact sets. The lower polygon is similar.

So $F$ is entire and bounded, and by Liouville's theorem (@thm:cif-liouville) it is constant. The constant is the limit 1.
:::

The proposition asks less of $\tau_+$ and $\tau_-$ than the definition. So we can find the factors with any method. If they have these properties, they are the right ones.

::: corollary cor:whop-even (Even kernels) {lean="none: rests on prop:whop-unique-factors"}
Let $k$ be even, and let $\sigma$ have a Wiener-Hopf factorization. Then $\sigma_-(\omega) = \sigma_+(-\omega)$, and $\sigma_+(0)^2 = \sigma(0)$. If $k$ is also real, then $\sigma_+(0) = \sqrt{\sigma(0)} > 0$.
:::

::: proof
Since $\sigma(-\omega) = \sigma(\omega)$, the functions $\tau_+(\omega) = \sigma_-(-\omega)$ and $\tau_-(\omega) = \sigma_+(-\omega)$ give another factorization. By uniqueness they are $\sigma_+$ and $\sigma_-$. If $k$ is real, then $\sigma(\omega)$ is real for real $\omega$. The complex conjugates of $\sigma_-(\bar\omega)$ and $\sigma_+(\bar\omega)$ are again factors. So $\sigma_-(\omega) = \overline{\sigma_+(\bar\omega)}$, and with the first part $\sigma_+(-\omega) = \overline{\sigma_+(\bar\omega)}$. For $\omega = -i\eta$ with $\eta \ge 0$ this says that $\sigma_+(i\eta)$ is real. It is never 0, and it tends to 1 as $\eta \to \infty$, so it is positive.
:::

## The winding number

A factorization does not always exist. The kernel $k$ can have the symbol $\frac{\omega - i}{\omega + i}$, which has a zero in the upper half-plane and a pole in the lower one. Neither a factor $\sigma_+$ nor a factor $\sigma_-$ can take the zero and leave the pole. We need this function often, so it gets a letter:
$$ t(\omega) = \frac{\omega - i}{\omega + i} , \qquad \omega = i \, \frac{1 + t}{1 - t} . $$ {#eq:whop-cayley}
It maps the upper half-plane onto the disc $|t| < 1$, the lower half-plane onto the outside of the circle with $\infty$, and the real line onto the unit circle without the point 1. For $t = e^{i\theta}$ we have $\omega = -\cot \frac\theta2$. So when $\omega$ goes from $-\infty$ to $\infty$, the point $t$ goes once around the circle in the positive direction, from 1 to 1.

Let $\sigma = 1 - \hat k$ have no zero on $\mathbb{R}$. The function $G(t) = \sigma(\omega)$ with $G(1) = 1$ is continuous on the unit circle without zeros. Its index in the sense of @def:rhpr-index is an integer.

::: definition def:whop-index (Winding number of the symbol) {lean="none: rests on def:rhpr-index"}
The integer $\kappa = \operatorname{wind} G$ is the *winding number* of the symbol $\sigma$. It says how often the closed curve $\sigma(\omega)$ goes around 0, for $\omega$ from $-\infty$ to $\infty$, from the point 1 back to the point 1.
:::

We need three facts from @prop:rhpr-index. The winding number of a product is the sum of the winding numbers. If $|\tau(\omega) - \sigma(\omega)| < |\sigma(\omega)|$ for all $\omega$ and also at $\infty$, then $\tau$ and $\sigma$ have the same winding number. For a rational $\sigma$, $\kappa$ is the number of zeros minus the number of poles in the upper half-plane. So the function $t(\omega)$ has the winding number 1, and $t^n$ has the winding number $n$. @fig:whop-symbols shows four symbols.

::: figure fig:whop-symbols {fig=n24-whop-symbols width=0.95}
Four closed curves $\sigma(\mathbb{R})$. Each starts and ends at the point 1. The arrows show the direction for increasing $\omega$, and the small cross is the point 0. From left to right: $\frac{\omega + i/2}{\omega + i}$ with $\kappa = 0$, $\frac{\omega - i}{\omega + i}$ with $\kappa = 1$, $\frac{\omega + 2i}{\omega - i}$ with $\kappa = -1$, and $\frac17 (5t^2 + 2t)$ with $\kappa = 2$.
:::

## The factorization theorem

A rational symbol with $\kappa = 0$ is factored by sorting its zeros and poles. For the general symbol we need an approximation by rational ones.

::: lemma lem:whop-approximation (Rational transforms) {lean="none: rests on eq:whop-transform"}
For $f \in L^1(\mathbb{R})$ and $\varepsilon > 0$ there is a function $f_1 \in L^1(\mathbb{R})$ with $\lVert f - f_1 \rVert_1 < \varepsilon$ such that $\hat f_1$ is a rational function. It can be a finite sum of functions $c \, e^{-nx}$ on $(0, \infty)$ and $c \, e^{nx}$ on $(-\infty, 0)$, with $n = 1, 2, \dots$
:::

::: proof
It is enough to do this on $(0, \infty)$. The continuous functions with compact support are dense (@thm:lsp-dense), so we may assume that $f$ is continuous on $[0, \infty)$ and 0 for large $x$. Put $F(s) = \frac1s f(-\log s)$ for $0 < s \le 1$ and $F(0) = 0$. Then $F$ is continuous on $[0, 1]$, and $f(x) = e^{-x} F(e^{-x})$. By @thm:sw-weierstrass there is a polynomial $P$ with $|F - P| < \varepsilon$ on $[0, 1]$. The function $f_1(x) = e^{-x} P(e^{-x})$ satisfies $|f(x) - f_1(x)| < \varepsilon e^{-x}$, so $\lVert f - f_1 \rVert_1 < \varepsilon$. It is a sum of terms $c \, e^{-nx}$ with $n \ge 1$, and by @eq:whop-two-transforms its transform is rational.
:::

::: theorem thm:whop-factorization (Wiener-Hopf factorization) {lean="none: rests on def:whop-factorization"}
Let $\sigma = 1 - \hat k$ with $k \in L^1(\mathbb{R})$ have no zero on $\mathbb{R}$, and let $\kappa$ be its winding number.

1. $\sigma$ has a Wiener-Hopf factorization if and only if $\kappa = 0$.
2. For each $\kappa$ there are unique functions $\sigma_-$ and $\sigma_+$ as in @def:whop-factorization with
$$ \sigma(\omega) = \sigma_-(\omega) \left( \frac{\omega - i}{\omega + i} \right)^{\!\kappa} \sigma_+(\omega) . $$ {#eq:whop-general-factorization}
:::

::: proof
The plan for $\kappa = 0$: we write $\sigma = r(1 + s)$ with a rational function $r$ and a small $s$. The logarithm of $1 + s$ is a series, and it splits at $x = 0$. The factors of $r$ are read from its zeros and poles, and $\kappa = 0$ makes the counts fit.

*Step 1: the rational function.* By @thm:whop-wiener $\frac1\sigma \in \mathcal{W}$. Let $M = \big\lVert \frac1\sigma \big\rVert$. By @lem:whop-approximation there is a $k_1$ with a rational transform and $\lVert k - k_1 \rVert_1 \le \frac{1}{3M}$. Let $r = 1 - \hat k_1$ and $q = \frac{\sigma - r}{\sigma}$. Then $q \in \mathcal{W}$ and $\lVert q \rVert \le M \cdot \frac{1}{3M} = \frac13$. Since $r = \sigma(1 - q)$ and $|q(\omega)| \le \frac13$, the function $r$ has no zero on $\mathbb{R}$. The series $\frac{1}{1 - q} = 1 + q + q^2 + \cdots$ converges in $\mathcal{W}$. So
$$ \sigma = r (1 + s) , \qquad s = q + q^2 + \cdots , \qquad \lVert s \rVert \le \tfrac13 + \tfrac19 + \cdots = \tfrac12 . $$
The values of $1 + s$ are in the disc with the center 1 and the radius $\frac12$, so the winding number of $1 + s$ is 0. Hence $r$ has the winding number $\kappa$. All of $\sigma$, $r$ and $1 + s$ have the limit 1 at $\infty$.

*Step 2: the factors of $1 + s$.* The series
$$ \ell = s - \tfrac12 s^2 + \tfrac13 s^3 - \cdots $$
converges in $\mathcal{W}$, and $e^{\ell(\omega)} = 1 + s(\omega)$ for each $\omega$. Its limit at $\infty$ is 0. So $\ell = \hat f$ with $f \in L^1(\mathbb{R})$. Let $f_+ = f$ on $(0, \infty)$ and 0 elsewhere, and $f_- = f - f_+$. The exponential series of $\hat f_+$ converges in the closed algebra $\mathcal{W}_+$, so $e^{\hat f_+}$ and its inverse $e^{-\hat f_+}$ are in $\mathcal{W}_+$. They have the limit 1. In the same way $e^{\hat f_-}$ and its inverse are in $\mathcal{W}_-$. Therefore $1 + s = e^{\hat f_-} e^{\hat f_+}$ is a factorization.

*Step 3: the factors of $r$ for $\kappa = 0$.* The rational function $r$ has the limit 1, so it has as many zeros as poles, counted with their orders. None of them is real. In the upper half-plane the number of zeros minus the number of poles is $\kappa = 0$. So the counts are equal in the upper half-plane, and then in the lower one too. Pair each zero $a$ in the lower half-plane with a pole $b$ in the lower half-plane, and let $r_+$ be the product of the fractions
$$ \frac{\omega - a}{\omega - b} = 1 + \frac{b - a}{\omega - b} . $$
By @eq:whop-two-transforms each fraction is in $\mathcal{W}_+$, and so is its inverse, because $a$ and $b$ have the same role. The pairs in the upper half-plane give $r_-$ with $r_-, \frac{1}{r_-} \in \mathcal{W}_-$. Then $r = r_- r_+$, and
$$ \sigma_- = r_- \, e^{\hat f_-} , \qquad \sigma_+ = r_+ \, e^{\hat f_+} $$
give a Wiener-Hopf factorization of $\sigma$.

*Step 4: other $\kappa$.* The function $t^{-\kappa} \sigma$ is in $\mathcal{W}$ and has the limit 1, no zero, and the winding number 0. Its factorization is @eq:whop-general-factorization. The factors are unique by @prop:whop-unique-factors.

*Step 5: the converse in part 1.* Let $\sigma = \sigma_- \sigma_+$ be a factorization. As a function of $t$, $\sigma_+$ is continuous on the closed disc $|t| \le 1$ without zeros. Call it $G_+(t)$. The functions $G_+(\varrho t)$ with $0 \le \varrho \le 1$ join $G_+$ to a constant, so $\operatorname{wind} G_+ = 0$ by part 3 of @prop:rhpr-index. For $\sigma_-$ the functions $G_-(t/\varrho)$ do the same. So $\kappa = 0$.
:::

## The logarithm and the split

The proof uses the logarithm only for the small part $1 + s$. For a computation we take the logarithm of the whole symbol.

::: example ex:whop-split (The split for λ = 3/8)
Since $\log \frac{\omega^2 + 1/4}{\omega^2 + 1} = -\int_{1/2}^1 \frac{2a}{\omega^2 + a^2} \, da$, the function $\log \sigma$ is the transform of
$$ \ell(x) = -\int_{1/2}^1 e^{-a|x|} \, da = \frac{e^{-|x|} - e^{-|x|/2}}{|x|} , \qquad \ell(0) = -\tfrac12 . $$
The part of $\ell$ on $(0, \infty)$ has the transform $-\int_{1/2}^1 \frac{i}{\omega + ia} \, da = \log \frac{\omega + i/2}{\omega + i}$. This is $\log \sigma_+$ (@fig:whop-split).
:::

::: figure fig:whop-split {fig=n24-whop-split width=0.95}
The function $\ell$ of @ex:whop-split with $\hat\ell = \log \sigma$, cut at $x = 0$. The part on the right has the transform $\log \sigma_+$, and the part on the left has the transform $\log \sigma_-$.
:::

On the unit circle the split is a split of a Fourier series, and a fast Fourier transform does it. Let $\kappa$ be the winding number of $\sigma$, and let $G(t) = \sigma(\omega)$. By part 5 of @prop:rhpr-index $t^{-\kappa} G(t) = e^{h(t)}$ with a continuous function $h$ on the circle, and we choose $h(1) = 0$. Let $c_n$ be the Fourier coefficients of $h$, and suppose that $\sum |c_n| < \infty$. This holds, for example, if $G$ is continuously differentiable. Then
$$ \sigma_+ = \exp \Big( \sum_{n \ge 1} c_n (t^n - 1) \Big) , \qquad \sigma_- = \exp \Big( \sum_{n \le -1} c_n (t^n - 1) \Big) . $$ {#eq:whop-fourier-factors}
Indeed, the sum of the two exponents is $h(t) - h(1) = h(t)$. The first series converges uniformly for $|t| \le 1$ and is holomorphic inside, and the second one does this for $|t| \ge 1$. Both are 0 at $t = 1$, that is, at $\omega = \infty$. So @prop:whop-unique-factors applies.

::: algorithm alg:whop-factors (The factors by a fast Fourier transform)
Input: the symbol $\sigma$ as a function, the number $n$ of points on the circle, a power of 2, and a point $\omega$ with $\operatorname{Im} \omega \ge 0$. Output: $\kappa$ and $\sigma_+(\omega)$. The function `Factor` of the package `examples/N24/wienerhopf` takes $G$ at the $n$ points. The program of @alg:rhpr-canonical finds $\kappa$ and the coefficients `f.x.C` of $h$. The method `Plus` then sums the first series of @eq:whop-fourier-factors.

```go file=examples/N24/wienerhopf/wienerhopf.go region=plus
t := (w - 1i) / (w + 1i)
return cmplx.Exp(rhp.Plus(f.x.C, t) - rhp.Plus(f.x.C, 1))
```
:::

For $\lambda = \frac38$ we can check the program by hand. From @eq:whop-cayley
$$ G(t) = \frac{(3 + t)(3t + 1)}{16 \, t} = \tfrac{9}{16} \big( 1 + \tfrac t3 \big) \big( 1 + \tfrac{1}{3t} \big) , \qquad c_n = c_{-n} = \frac{(-1)^{n+1}}{n \, 3^n} \quad (n \ge 1) . $$
So $\sigma_+ = \frac{1 + t/3}{1 + 1/3} = \frac{3 + t}{4}$, and this is $\frac{\omega + i/2}{\omega + i}$. The coefficients decrease fast, so few points are enough. For a symbol that is not smooth at $\omega = \infty$ as a function of $t$, more points are necessary.

::: check chk:whop-factorization
1. Find $\kappa$ and the factors of $\sigma(\omega) = \frac{(\omega - 3i)(\omega + 2i)}{\omega^2 + 1}$.
2. Find $\kappa$ and the functions $\sigma_-$ and $\sigma_+$ in @eq:whop-general-factorization for $\sigma(\omega) = \frac{\omega + 2i}{\omega - i}$.
3. Let $k = 0$ on $(-\infty, 0)$, and let $\sigma$ have no zero on $\mathbb{R}$ and $\kappa = 0$. Show that $\sigma_- = 1$.
:::
