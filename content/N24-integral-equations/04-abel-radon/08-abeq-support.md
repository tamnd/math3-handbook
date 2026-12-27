---
title: Lines that miss a disc
---

A strong absorber, for example a piece of metal, hides everything on the lines through it. Can we still find the density around it, from the lines that miss it? By @ex:abeq-interior the opposite task is impossible: the lines that meet a disc do not determine the function in the disc. For the lines that miss a disc the answer is yes. The idea is to expand $f$ in a Fourier series in the angle. Each coefficient then satisfies its own equation of Abel's type.

For a bounded Borel function $f$ with $f(x) = 0$ for $|x| \ge b$ and for $l \in \mathbb{Z}$ let
$$ f_l(r) = \frac{1}{2\pi} \int_0^{2\pi} f(r \cos \vartheta, r \sin \vartheta) \, e^{-il\vartheta} \, d\vartheta , \qquad g_l(p) = \frac{1}{2\pi} \int_0^{2\pi} Rf(\varphi, p) \, e^{-il\varphi} \, d\varphi . $$ {#eq:abeq-angle-coefficients}
We also need the Chebyshev polynomials $T_n$, with $T_n(\cos \psi) = \cos n\psi$ (@def:sw-chebyshev-polynomial). So $T_0 = 1$, $T_1(x) = x$ and $T_2(x) = 2x^2 - 1$. By $T_{n + 1}(x) = 2x \, T_n(x) - T_{n - 1}(x)$ each $T_n$ is a polynomial, so it also has values for $|x| > 1$.

::: theorem thm:abeq-cormack (Cormack's formula) {lean="none: Mathlib has no Radon transform"}
Let $f$ be a bounded Borel function on $\mathbb{R}^2$ with $f(x) = 0$ for $|x| \ge b$. For $l \in \mathbb{Z}$ and $0 \le p < b$
$$ g_l(p) = 2 \int_p^b f_l(r) \, T_{|l|} \Big( \frac pr \Big) \frac{r}{\sqrt{r^2 - p^2}} \, dr , $$ {#eq:abeq-cormack}
and $g_l(-p) = (-1)^l g_l(p)$. For $|p| \ge b$ we have $g_l(p) = 0$.
:::

This is **Cormack's formula**. For $l = 0$ it is @eq:abeq-radial-transform for the mean of $f$ over circles.

::: proof
We write points of the plane as complex numbers. The point $t$ of the line is $e^{i\varphi}(p + it)$. For $t \ne 0$ put $p + it = r e^{i\psi}$ with $r = \sqrt{p^2 + t^2}$ and $|\psi| \le \frac\pi2$. Then $\cos \psi = \frac pr$, and $\psi$ changes its sign with $t$. For fixed $t$, the function $f(e^{i\varphi} r e^{i\psi})$ of $\varphi$ is $f(r e^{i\vartheta})$ with $\vartheta = \varphi + \psi$. So
$$ \frac{1}{2\pi} \int_0^{2\pi} f \big( e^{i\varphi}(p + it) \big) \, e^{-il\varphi} \, d\varphi = e^{il\psi} f_l(r) . $$
The function $f$ is bounded, and only $|t| \le b$ counts. So Fubini's theorem allows us to integrate over $t$ first or last, and
$$ g_l(p) = \int_{-\infty}^\infty f_l \big( \sqrt{p^2 + t^2} \big) \, e^{il\psi(t)} \, dt = 2 \int_0^\infty f_l \big( \sqrt{p^2 + t^2} \big) \cos(l\psi(t)) \, dt . $$
Here $\cos(l\psi) = \cos(|l|\psi) = T_{|l|}(\frac pr)$. The substitution $r = \sqrt{p^2 + t^2}$ gives @eq:abeq-cormack.

By @eq:abeq-even $Rf(\varphi, -p) = Rf(\varphi + \pi, p)$. Replace $\varphi$ by $\varphi - \pi$ in the integral for $g_l(-p)$. The factor $e^{il\pi} = (-1)^l$ comes out. A line with $|p| \ge b$ meets no point with $|x| < b$.
:::

::: example ex:abeq-off-center (A disc that is not at the center)
Let $f = 1$ on the disc with the center $(c, 0)$ and the radius $\rho < c$, and 0 outside, with $c = 0.5$ and $\rho = 0.3$. The circle $|x| = r$ meets the disc if $|r - c| < \rho$, in the points with $|\vartheta| < \beta$, where $\cos \beta = \frac{r^2 + c^2 - \rho^2}{2rc}$. So $f_l(r) = \frac{\sin l\beta}{l\pi}$ for $l \ne 0$. On the other side the center has the distance $|p - c \cos \varphi|$ from the line, so
$$ Rf(\varphi, p) = 2 \sqrt{\rho^2 - (p - c \cos \varphi)^2} $$
if the root is of a positive number, and 0 otherwise. The two sides of @eq:abeq-cormack are two different integrals, one over $r$ and one over $\varphi$. The program computes both, and they agree in all digits of the table.

| $p$ | 0.1 | 0.3 | 0.5 | 0.7 |
| --- | --- | --- | --- | --- |
| $g_1(p)$ | 0.0442 | 0.1661 | 0.1586 | 0.0696 |
| $g_2(p)$ | -0.1385 | 0.0055 | 0.0810 | 0.0590 |

The disc has $r \ge 0.2$, so $f_1(0.1) = f_2(0.1) = 0$. But $g_1(0.1)$ and $g_2(0.1)$ are not 0. The line at the distance $0.1$ from 0 meets the points farther out.
:::

::: theorem thm:abeq-support (Support theorem for the Radon transform) {lean="none: Mathlib has no Radon transform"}
Let $f$ be a continuous function on $\mathbb{R}^2$ with compact support, and let $a \ge 0$. If $Rf(\varphi, p) = 0$ for all $\varphi$ and all $p$ with $|p| > a$, then $f(x) = 0$ for all $x$ with $|x| > a$.
:::

This is the **support theorem for the Radon transform** in the plane. The lines with $|p| > a$ are the lines that miss the closed disc $|x| \le a$ (@fig:abeq-hole). For the open disc we also have the lines with $|p| = a$. This makes no difference, since $Rf$ is continuous.

::: figure fig:abeq-hole {fig=n24-abeq-hole width=0.62}
A disc and lines that miss it. The function $f$ is not 0 in the light region and unknown in the dark disc. The lines that miss the disc determine $f$ outside the disc.
:::

::: proof
The plan has three steps. First, each $g_l$ is 0 for $p > a$, so @eq:abeq-cormack is an equation for $f_l$ with the right side 0. Second, in the variables of @eq:abeq-outside it is Abel's equation with a general kernel, and it has only the solution 0. Third, a continuous function on a circle is 0 if all its Fourier coefficients are 0.

*Part 1.* Let $f(x) = 0$ for $|x| \ge b$. If $b \le a$, there is nothing to prove. So let $b > a$, and choose $a'$ with $a < a' < b$. We show that $f(x) = 0$ for $a' \le |x| \le b$. Since $a'$ is arbitrary, this is the theorem.

Let $l \in \mathbb{Z}$. By @eq:abeq-angle-coefficients $g_l(p) = 0$ for $p > a$. The function $f_l$ is continuous, because $f$ is uniformly continuous.

*Part 2.* Put $s = b^2 - r^2$, $t = b^2 - p^2$, $T = b^2 - a'^2$ and $u(s) = f_l(\sqrt{b^2 - s})$. For $a' \le p \le b$ formula @eq:abeq-cormack becomes
$$ \int_0^t \frac{k(t, s)}{\sqrt{t - s}} \, u(s) \, ds = 0 , \qquad k(t, s) = T_{|l|} \left( \sqrt{\frac{b^2 - t}{b^2 - s}} \right) , \qquad 0 < t < T . $$ {#eq:abeq-support-kernel}
For $0 \le s \le t \le T$ the numbers $b^2 - t$ and $b^2 - s$ lie between $a'^2$ and $b^2$. So the quotient under the root lies between $\frac{a'^2}{b^2} > 0$ and 1. Hence $k$ and $\partial_1 k$ are continuous on the closed triangle. On the diagonal $k(t, t) = T_{|l|}(1) = 1$. By part 2 of @thm:abeq-general with $\alpha = \frac12$, the equation has only one solution in $L^1(0, T)$. This is $u = 0$. So $f_l(r) = 0$ for almost every $r \in [a', b]$, and for every such $r$, since $f_l$ is continuous.

*Part 3.* Fix $r \in [a', b]$. The function $\vartheta \mapsto f(r \cos \vartheta, r \sin \vartheta)$ is continuous with the period $2\pi$, and all its Fourier coefficients $f_l(r)$ are 0. So all its Fejér means are 0. They converge to the function (@thm:fejr-fejer), so it is 0.
:::

Here is the place where @thm:abeq-general is needed. The kernel has the factor $T_{|l|}(\frac pr)$, which is not constant for $l \ne 0$. No formula for the solution was used, only that it is unique.

Cormack found such a result in his work on X-rays and called it the hole theorem [@cormack1979]. The lines that miss a hole determine the density around the hole.

## Two warnings

The first warning concerns the compact support.

::: example ex:abeq-power-counterexample (The function $z^{-k}$)
Let $z = x_1 + i x_2$ and let $k \ge 2$ be an integer. On a line with $p \ne 0$ the function $z^{-k}$ is $e^{-ik\varphi} (p + it)^{-k}$. An antiderivative in $t$ is $e^{-ik\varphi} \frac{i}{k - 1} (p + it)^{1 - k}$, and this tends to 0 as $t \to \pm\infty$. So the integral of $z^{-k}$ is 0 over each line that misses 0.

The function is singular at 0, but we can change it there. For $a > 0$ let
$$ f(z) = z^{-k} \quad \text{for } |z| \ge a , \qquad f(z) = \frac{\bar z^k}{a^{2k}} \quad \text{for } |z| < a . $$ {#eq:abeq-power-counterexample}
On $|z| = a$ we have $\bar z = \frac{a^2}{z}$, so $f$ is continuous. Its integral is 0 over each line that misses the closed disc $|z| \le a$, but $f(z) \ne 0$ for all $z \ne 0$. So @thm:abeq-support is false without a condition on the decay of $f$. The decay $|f(z)| \le |z|^{-k}$ is not enough, however large $k$ is.

How fast do the integrals of $z^{-2}$ tend to 0? Over the part $|t| \le L$ of a line the integral has the size $\frac{2L}{p^2 + L^2}$. The table shows the values for three lines.

| line $(\varphi, p)$ | $(0, 1)$ | $(\frac\pi6, \frac12)$ | $(\frac\pi2, \frac14)$ |
| --- | --- | --- | --- |
| $L = 10$ | 0.1980 | 0.0998 - 0.1728 i | -0.1999 |
| size for $L = 100$ | 0.0200 | 0.0200 | 0.0200 |
:::

If $|x|^k f(x)$ is bounded for every $k$, then the theorem holds again. This was proved by Sigurdur Helgason in 1965 [@helgason1965]. We do not prove it here.

The second warning concerns errors in the data. For a smooth $f$ with compact support the equation has the solution
$$ f_l(r) = - \frac1\pi \int_r^\infty g_l'(p) \, T_{|l|} \Big( \frac pr \Big) \frac{dp}{\sqrt{p^2 - r^2}} , \qquad r > 0 , $$ {#eq:abeq-cormack-inverse}
which Cormack published in 1963 [@cormack1963; @natterer2001]. It shows once more that $f_l(r)$ needs only the lines with $p \ge r$. We do not use it and do not prove it. But look at the polynomial: in @eq:abeq-cormack its argument $\frac pr$ is at most 1, and here it is at least 1. For $p = 2r$ we have $T_{10}(2) = 262087$ and $T_{20}(2) \approx 1.4 \cdot 10^{11}$. So an error in the outer data that turns fast with the angle becomes huge on the way in. The data around the hole determine the function there, but not in a stable way.

::: check chk:abeq-support
1. Let $f(x) = x_1 e^{-\pi |x|^2}$. Then $f_1(r) = \frac r2 e^{-\pi r^2}$ and $Rf(\varphi, p) = p \cos \varphi \, e^{-\pi p^2}$. Check @eq:abeq-cormack-inverse for $l = 1$ with the substitution $p^2 = r^2 + q^2$. This function has no compact support, but the formula holds for it too.
2. Is there a bounded Borel function with compact support and with $Rf(\varphi, p) = p$ for $|p| \le 1$ and all $\varphi$?
3. The function $z^{-2}$ has $f_{-2}(r) = r^{-2}$, and all other $f_l$ are 0. Show with the substitution $r = \frac{p}{\cos \psi}$ that the integral in @eq:abeq-cormack, taken up to $\infty$, is 0 for $l = -2$.
:::
