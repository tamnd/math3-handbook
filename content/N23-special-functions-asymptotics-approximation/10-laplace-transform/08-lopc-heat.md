---
title: Heat in a rod, and large times
---

## A hot end

A long rod has the temperature 0. At the time 0 its end $x = 0$ is brought to the temperature 1 and is kept there. What is the temperature $u(x, t)$ at the distance $x$ after the time $t$? In suitable units the problem is
$$ u_t = u_{xx} \quad (x > 0 , \ t > 0) , \qquad u(x, 0) = 0 , \qquad u(0, t) = 1 . $$ {#eq:lopc-heat-problem}
We take the transform in $t$ and do not ask yet if this is allowed. With $U(x, s) = \mathcal{L}\{u(x, \cdot)\}(s)$ the equation becomes $s U = U_{xx}$, and the condition at the end becomes $U(0, s) = \frac1s$. The solution that stays bounded for large $x$ is $U = \frac1s e^{-x\sqrt s}$. Which function has this transform? The answer has the complementary error function (@def:gmfn-erf).

::: proposition prop:lopc-heat (Two transforms from the heat equation) {lean="none: Mathlib has no transform of the complementary error function"}
Let $x > 0$, and let $\sqrt s$ be the principal root. For $\operatorname{Re} s > 0$
$$ \int_0^\infty e^{-st} \, \frac{x}{2\sqrt\pi \, t^{3/2}} \, e^{-x^2/(4t)} \, dt = e^{-x\sqrt s} , \qquad \int_0^\infty e^{-st} \operatorname{erfc}\Big( \frac{x}{2\sqrt t} \Big) \, dt = \frac{e^{-x\sqrt s}}{s} . $$ {#eq:lopc-heat}
:::

::: proof
*An integral.* For $b > 0$ let $K(b) = \int_0^\infty e^{-v^2 - b^2/v^2} \, dv$. Since $v^2 + \frac{b^2}{v^2} = \big( v - \frac bv \big)^2 + 2b$,
$$ e^{2b} K(b) = \int_0^\infty e^{-(v - b/v)^2} \, dv = \int_0^\infty e^{-(v - b/v)^2} \, \frac{b}{v^2} \, dv , $$
where the second form comes from the substitution $v \to \frac bv$. We take the mean of the two forms. The function $w = v - \frac bv$ increases from $-\infty$ to $\infty$, with $dw = \big( 1 + \frac{b}{v^2} \big) dv$. So $e^{2b} K(b) = \frac12 \int_{-\infty}^\infty e^{-w^2} \, dw$, and by @thm:gaussian-integral
$$ K(b) = \frac{\sqrt\pi}{2} \, e^{-2b} . $$ {#eq:lopc-glasser}

*The first formula.* Let $h(t) = \frac{x}{2\sqrt\pi} t^{-3/2} e^{-x^2/(4t)}$ for $t > 0$. We put $v = \frac{x}{2\sqrt t}$, so $t = \frac{x^2}{4v^2}$ and $h(t) \, dt$ becomes $\frac{2}{\sqrt\pi} e^{-v^2} \, dv$ with the direction reversed. For $s > 0$
$$ \int_0^\infty e^{-st} h(t) \, dt = \frac{2}{\sqrt\pi} \int_0^\infty e^{-v^2 - s x^2/(4v^2)} \, dv = \frac{2}{\sqrt\pi} \, K\Big( \frac{x\sqrt s}{2} \Big) = e^{-x\sqrt s} . $$
The function $h$ is integrable on $(0, \infty)$, with the integral 1. So its transform is holomorphic for $\operatorname{Re} s > 0$, and $e^{-x\sqrt s}$ is holomorphic there too. By the identity theorem (@thm:cif-identity) the formula holds for $\operatorname{Re} s > 0$.

*The second formula.* The same substitution on $(0, t]$ gives
$$ \int_0^t h(w) \, dw = \frac{2}{\sqrt\pi} \int_{x/(2\sqrt t)}^\infty e^{-v^2} \, dv = \operatorname{erfc}\Big( \frac{x}{2\sqrt t} \Big) . $$ {#eq:lopc-heat-primitive}
By the rule for a primitive its transform is $\frac1s e^{-x\sqrt s}$.
:::

::: example ex:lopc-heat (The temperature)
Let $u(x, t) = \operatorname{erfc}\big( \frac{x}{2\sqrt t} \big)$. The way to this function was formal, so we check it directly. By @eq:lopc-heat-primitive $u_t = \frac{x}{2\sqrt\pi} t^{-3/2} e^{-x^2/(4t)}$. Also $u_x = -\frac{1}{\sqrt{\pi t}} e^{-x^2/(4t)}$, and its derivative in $x$ is the same function as $u_t$. So $u_t = u_{xx}$ for $x, t > 0$. For fixed $x > 0$ we have $u \to 0$ as $t \to 0+$, and for fixed $t > 0$ we have $u \to 1$ as $x \to 0+$. At the corner $x = t = 0$ there is no limit, since $u$ depends only on $\frac{x}{\sqrt t}$.

At $x = 1$ and $t = 1$ the temperature is $\operatorname{erfc}\big( \frac12 \big) = 0.4795001222$. At the distance 2 the same temperature comes at the time 4. @fig:lopc-heat shows $u$ at four times.
:::

::: figure fig:lopc-heat {fig=n23-lopc-heat width=0.85}
The temperature $u(x, t) = \operatorname{erfc}\big( \frac{x}{2\sqrt t} \big)$ in the half-line for $0 \le x \le 6$ at the times $t = 0.1$, $0.5$, $2$ and $8$. All four curves start at the value 1. Each has the slope $-\frac{1}{\sqrt{\pi t}}$ there. The dots are the points with the temperature $\operatorname{erfc}(\frac12)$, at $x = \sqrt t$.
:::

We claim that $u$ is a solution, not that it is the only one. The formal method found a bounded solution because it assumed that $U$ exists and stays bounded in $x$. Without a condition on the growth there are others. Let $w = \partial_x v$, where $v$ is Tychonoff's solution on the whole line (@exr:fpde-tychonoff). Then $w$ solves the heat equation, and $w(x, 0) = 0$ and $w(0, t) = 0$, because $v$ is even in $x$. But $w$ is not 0, and $u + w$ also solves @eq:lopc-heat-problem.

## Large times

Often $F$ is known and $f$ is not, and we want $f(t)$ for large $t$. The poles with the largest real part give the answer for a rational $F$. If $F$ has a branch point at 0 and no other singularity outside the negative axis, then the behavior of $F$ at 0 decides. This was the promise of @sec:asxp-loop. We bend the Bromwich line to the loop $H_{r,\eta}$ of that section.

::: theorem thm:lopc-large-time (Large times) {lean="none: Mathlib has no asymptotic theorem for inverse Laplace transforms"}
Let $f$ be locally integrable on $[0, \infty)$, and let its transform $F$ converge at some point. Let $F$ have a holomorphic continuation, again called $F$, to $|\operatorname{Arg} s| < \pi$. Let $0 < \eta < \frac\pi2$, and suppose that

1. $F(s) \to 0$ as $|s| \to \infty$, uniformly for $|\operatorname{Arg} s| \le \pi - \eta$;
2. $F(s) \sim \sum_{n \ge 0} a_n s^{\lambda_n - 1}$ as $s \to 0$, uniformly for $|\operatorname{Arg} s| \le \pi - \eta$, with real numbers $\lambda_0 < \lambda_1 < \cdots$ and $\lambda_n \to \infty$.

Then $f$ agrees almost everywhere on $(0, \infty)$ with the continuous function
$$ J(t) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{ts} F(s) \, ds \qquad (t > 0) , $$ {#eq:lopc-loop}
where $r > 0$ is arbitrary, and
$$ J(t) \sim \sum_{n=0}^\infty \frac{a_n}{\Gamma(1 - \lambda_n)} \, t^{-\lambda_n} \qquad (t \to \infty) . $$ {#eq:lopc-large-time}
The terms with $\lambda_n \in \{1, 2, 3, \dots\}$ are 0.
:::

The inversion theorem of @sec:lopc-inversion does not apply to $f$, because $f$ need not have bounded variation, and $F$ need not be integrable on a line. We apply it to the second primitive of $f$, whose transform $\frac{F(s)}{s^2}$ is small enough. Then we differentiate twice.

::: proof
Let $\varphi(t) = \int_0^t \int_0^w f(u) \, du \, dw$. The transform of $f$ converges at some real $s_0 > 0$. By @eq:lopc-primitive-bound the function $f_1(t) = \int_0^t f$ is $O(e^{s_0 t})$, and so is $\varphi$. We use the rule for a primitive twice. For $\operatorname{Re} s > s_0$ the transform of $\varphi$ converges absolutely, and it is $\frac{F(s)}{s^2}$. Fix $c > s_0$ and $t > 0$. The function $\varphi$ has the continuous derivative $f_1$, so it has bounded variation near $t$. By @thm:lopc-bromwich
$$ \varphi(t) = \lim_{R \to \infty} \frac{1}{2\pi i} \int_{c - iR}^{c + iR} e^{ts} \, \frac{F(s)}{s^2} \, ds . $$

*From the line to the loop.* Take $r < c$. We compare the part of the line in $|s| \le R$ with the part of $H_{r,\eta}$ in $|s| \le R$. The ends are joined by two arcs of the circle $|s| = R$. The region between them lies in the slit plane, where $e^{ts} F(s) s^{-2}$ is holomorphic, so Cauchy's theorem applies. On the arcs $\operatorname{Re} s \le c$, so $|e^{ts}| \le e^{ct}$, and $|F(s)| \le 1$ for large $R$ by hypothesis 1. So the arcs contribute at most $2\pi R \cdot \frac{e^{ct}}{R^2}$, which tends to 0. The part of the line that is cut off between $|s| = R$ and $|{\operatorname{Im} s}| = R$ has a bounded length, and it contributes $O(R^{-2})$. Hence
$$ \varphi(t) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{ts} \, \frac{F(s)}{s^2} \, ds \qquad (t > 0) . $$ {#eq:lopc-second-primitive}

*Two derivatives.* On the loop $|s| \ge r$, and $F$ is bounded by a constant $B$, because it is continuous and tends to 0 at infinity. On the two rays $|e^{ts}| = e^{-t|s|\cos\eta}$. Let $t \ge t_1 > 0$. The derivatives in $t$ of the integrand up to the order 2 are at most $B (1 + r^{-2}) \, e^{-t_1 |s| \cos\eta}$ on the rays, and they are bounded on the arc for bounded $t$. So we can differentiate twice under the integral (@thm:mct-parameter-derivative), and the result is continuous. This gives $\varphi'' = J$ on $(0, \infty)$, with $J$ from @eq:lopc-loop.

*The function $f$.* We have $\varphi' = f_1$, and the derivative of $f_1$ is $f$ almost everywhere (@thm:ldiff-ftc). So $f = J$ almost everywhere.

*The expansion.* By hypothesis 1 $F$ is bounded for $|s| \ge 1$ in the closed sector. So @thm:asxp-loop applies to $F$ with $c = 0$. It says that $J(t)$ does not depend on $r$, and it gives @eq:lopc-large-time.
:::

::: example ex:lopc-large-time (The inverse of $\frac{1}{s + \sqrt s}$)
Let $F(s) = \frac{1}{s + \sqrt s} = \frac{1}{\sqrt s (1 + \sqrt s)}$. In the slit plane $\operatorname{Re} \sqrt s > 0$, so $|1 + \sqrt s| \ge 1$, and $F$ is holomorphic with $|F(s)| \le |s|^{-1/2}$. For $|s| < 1$
$$ F(s) = \sum_{n=0}^\infty (-1)^n s^{(n - 1)/2} , \qquad \lambda_n = \frac{n + 1}{2} , \quad a_n = (-1)^n . $$
The remainder after $n$ terms is $\frac{(-1)^n s^{(n-1)/2}}{1 + \sqrt s}$, so the expansion is uniform. The terms with odd $n$ give 0. With $\Gamma(\frac12) = \sqrt\pi$, $\Gamma(-\frac12) = -2\sqrt\pi$ and $\Gamma(-\frac32) = \frac43 \sqrt\pi$ the inverse $f$ satisfies
$$ f(t) = \frac{1}{\sqrt{\pi t}} - \frac{1}{2\sqrt\pi \, t^{3/2}} + \frac{3}{4\sqrt\pi \, t^{5/2}} + O(t^{-7/2}) \qquad (t \to \infty) . $$

Is $F$ a transform, and of what? Let $f(t) = e^t \operatorname{erfc}(\sqrt t)$. Then $f' = f - \frac{1}{\sqrt{\pi t}}$ and $f(0) = 1$, and $f$ is bounded, because $e^{y^2} \operatorname{erfc}(y) = \frac{2}{\sqrt\pi} \int_0^\infty e^{-w^2 - 2yw} \, dw \le 1$ for $y \ge 0$. So $s F - 1 = F - s^{-1/2}$ for $s > 1$, by @eq:lopc-derivative-rule and $\int_0^\infty t^{-1/2} e^{-st} \, dt = \sqrt{\pi/s}$. This gives $F = \frac{1 - s^{-1/2}}{s - 1} = \frac{1}{s + \sqrt s}$, and by the identity theorem the formula holds for $\operatorname{Re} s > 0$.

| $t$ | one term | two terms | three terms | $f(t)$ |
| --- | --- | --- | --- | --- |
| 10 | 0.178412 | 0.169492 | 0.170830 | 0.170578 |
| 100 | 0.0564190 | 0.0561369 | 0.0561411 | 0.0561410 |
:::

::: pitfall pit:lopc-other-singularities (A singularity on the imaginary axis)
The behavior of $F$ at 0 is enough only if there is no other singularity in the slit plane. The function $F(s) = \frac{1}{\sqrt s \, (s^2 + 1)}$ is $s^{-1/2} + O(s^{3/2})$ at 0, and this suggests $f(t) \sim \frac{1}{\sqrt{\pi t}}$. But the poles at $\pm i$ add the term $2 \operatorname{Re} \frac{e^{it}}{2i\sqrt i} = \sin\big( t - \frac\pi4 \big)$, which does not decay. For large $t$ it is the main term.
:::

::: check chk:lopc-heat
1. At which time does the temperature at $x = 3$ reach $\operatorname{erfc}(1) = 0.157299$?
2. Let $F(s) = \frac{1}{1 + \sqrt s}$. Find the main term of its inverse for large $t$.
3. Which hypothesis of @thm:lopc-large-time fails for $F(s) = e^{\sqrt s}$? Is $F$ a transform?
:::
