---
title: Relative bounds
---

::: definition def:krel-relatively-bounded (Relatively bounded operator)
Let $A$ and $B$ be operators in $\mathcal{H}$ with $D(A) \subset D(B)$. $B$ is **relatively bounded** with respect to $A$, or $A$-bounded, if there are $a, b \ge 0$ with
$$ \lVert B x \rVert \le a \lVert A x \rVert + b \lVert x \rVert \qquad (x \in D(A)) . $$ {#eq:krel-relative}
The infimum of the numbers $a$ for which some $b$ satisfies @eq:krel-relative is the **relative bound** of $B$ with respect to $A$.
:::

A smaller $a$ usually needs a larger $b$. A bounded $B$ has relative bound $0$ (@exr:krel-bounded).

::: proposition prop:krel-relative-resolvent (Relative bounds by the resolvent)
Let $A$ be self-adjoint and $D(A) \subset D(B)$. For real $\mu \ne 0$, $B (A - i\mu)^{-1}$ is defined on all of $\mathcal{H}$; let $c(\mu) \in [0, \infty]$ be its norm.

1. If @eq:krel-relative holds, then $c(\mu) \le a + b/|\mu|$.
2. If $c(\mu) < \infty$, then @eq:krel-relative holds with $a = c(\mu)$ and $b = c(\mu) |\mu|$.
3. $c(\mu)$ does not increase as $|\mu|$ grows, and the relative bound is $\lim_{|\mu| \to \infty} c(\mu)$.

So $B$ is $A$-bounded with relative bound below $1$ if and only if $c(\mu) < 1$ for all large $|\mu|$.
:::

::: proof
For $x \in D(A)$, $\langle A x, x \rangle$ is real, so the cross terms cancel in
$$ \lVert (A - i\mu) x \rVert^2 = \lVert A x \rVert^2 + \mu^2 \lVert x \rVert^2 . $$ {#eq:krel-pythagoras}
The operator $A - i\mu$ maps $D(A)$ onto $\mathcal{H}$ (@thm:sadj-basic-criterion), so $(A - i\mu)^{-1}$ maps $\mathcal{H}$ onto $D(A) \subset D(B)$.

*Part 1.* For real $X, Y \ge 0$, $a X \le a \sqrt{X^2 + \mu^2 Y^2}$ and $b Y = \frac{b}{|\mu|} |\mu| Y \le \frac{b}{|\mu|} \sqrt{X^2 + \mu^2 Y^2}$. With $X = \lVert A x \rVert$, $Y = \lVert x \rVert$ and @eq:krel-pythagoras,
$$ \lVert B x \rVert \le a X + b Y \le \Big( a + \frac{b}{|\mu|} \Big) \lVert (A - i\mu) x \rVert . $$
For $y \in \mathcal{H}$ put $x = (A - i\mu)^{-1} y$. Then $\lVert B (A - i\mu)^{-1} y \rVert \le (a + b/|\mu|) \lVert y \rVert$.

*Part 2.* For $x \in D(A)$, $\lVert B x \rVert = \lVert B (A - i\mu)^{-1} (A - i\mu) x \rVert \le c(\mu) (\lVert A x \rVert + |\mu| \lVert x \rVert)$.

Part 3 is @exr:krel-relative-resolvent. For the last statement: if @eq:krel-relative holds with $a < 1$, part 1 gives $c(\mu) < 1$ for $|\mu| > b/(1 - a)$; conversely $c(\mu) < 1$ for one $\mu$ gives @eq:krel-relative with $a = c(\mu) < 1$ by part 2.
:::

Relative bounds are usually proved on a core. Let $D$ be a core of a closed $A$ (@def:ubd-core), let $B$ be closed, and let @eq:krel-relative hold for $x \in D$. For $x \in D(A)$ choose $x_n \in D$ with $x_n \to x$ and $A x_n \to A x$. By @eq:krel-relative, $(B x_n)$ is a Cauchy sequence, so $x \in D(B)$ and $B x_n \to B x$ since $B$ is closed. So $D(A) \subset D(B)$, and @eq:krel-relative holds on $D(A)$.

::: example ex:krel-oscillator-x (The position on the oscillator)
Let $A$ be the closure of the oscillator $-\frac{d^2}{dx^2} + x^2$ on $C_c^\infty(\mathbb{R})$, which is self-adjoint (@ex:sadj-oscillator), and let $B = M_x$, the multiplication by $x$ on its maximal domain, which is closed. For $u \in C_c^\infty(\mathbb{R})$, an integration by parts gives
$$ \lVert x u \rVert^2 \le \lVert u' \rVert^2 + \lVert x u \rVert^2 = \langle u, A u \rangle \le \lVert A u \rVert \lVert u \rVert \le \Big( \frac{\varepsilon}{2} \lVert A u \rVert + \frac{1}{2\varepsilon} \lVert u \rVert \Big)^2 $$
for every $\varepsilon > 0$, since $\sqrt{X Y} \le \frac12 (\varepsilon X + Y / \varepsilon)$. By the closure argument above, $D(A) \subset D(M_x)$ and $\lVert x u \rVert \le \frac\varepsilon2 \lVert A u \rVert + \frac{1}{2\varepsilon} \lVert u \rVert$ on $D(A)$. So the relative bound of $x$ is $0$, although $x$ is not bounded.
:::

For hydrogen, test $V = -1/|x|$ on Gaussians. For $u = e^{-r^2/2s^2}$ in $\mathbb{R}^3$, polar coordinates give $\lVert u \rVert^2 = \pi^{3/2} s^3$, $\lVert V u \rVert^2 = 2\pi^{3/2} s$ and $\lVert \Delta u \rVert^2 = \frac{15}{4} \pi^{3/2} s^{-1}$, since $\Delta u = (r^2 s^{-4} - 3 s^{-2}) u$. So
$$ \frac{\lVert V u \rVert}{\lVert u \rVert} = \frac{\sqrt 2}{s} \to \infty , \qquad \frac{\lVert V u \rVert}{\lVert \Delta u \rVert} = \sqrt{\frac{8}{15}} \, s \to 0 \qquad (s \to 0) , $$ {#eq:krel-gaussian-ratios}
so $V$ is not bounded but is small against $-\Delta$ on narrow bumps (@fig:krel-relative). @thm:krel-kato proves that its relative bound is $0$.

::: figure fig:krel-relative {fig=n12-krel-relative width=0.95}
(a) The Gaussians $u = e^{-r^2/2s^2}$, normalized in $L^2(\mathbb{R}^3)$, for $s = 1$, $\frac12$ and $\frac14$, against $r$. (b) The ratios of @eq:krel-gaussian-ratios against $s$, on logarithmic scales: $\lVert V u \rVert / \lVert u \rVert$ grows like $s^{-1}$, and $\lVert V u \rVert / \lVert \Delta u \rVert$ falls like $s$.
:::

::: check chk:krel-relative
1. Let $A$ be self-adjoint and not bounded, and $B = \lambda A$ with $\lambda > 0$. Find $c(\mu)$ and the relative bound of $B$.
2. Let $A = M_t$ and $B = M_{|t|^{1/2}}$ on $L^2(\mathbb{R})$. Show that $c(\mu) = (2|\mu|)^{-1/2}$, so the relative bound is $0$.
:::
