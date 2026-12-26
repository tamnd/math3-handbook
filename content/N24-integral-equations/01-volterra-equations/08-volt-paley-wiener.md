---
title: The theorem of Paley and Wiener
---

Let $a$ be integrable on the whole half-line $(0, \infty)$. Its resolvent $r$ is in $L^1_{\mathrm{loc}}$. When is $r$ integrable on $(0, \infty)$ too? If it is, then $u = g + r * g$ is bounded for each bounded $g$. We then call the kernel *stable*.

@ex:volt-exponential-kernel shows that small numbers $|a|$ are not the point. What counts is where $1 - \hat a$ is 0. Write $L^1$ for $L^1(0, \infty)$. The transform $\hat a(z)$ exists for $\operatorname{Re} z \ge 0$, on the closed half-plane. The next lemma says what it does there and at infinity.

::: lemma lem:volt-half-plane (The transform on the half-plane) {lean="none: Mathlib has no Laplace transform on a half-plane"}
Let $a \in L^1$. Then $|\hat a(z)| \le \lVert a \rVert_1$ for $\operatorname{Re} z \ge 0$. The function $\hat a$ is continuous on $\operatorname{Re} z \ge 0$ and holomorphic for $\operatorname{Re} z > 0$, and $\hat a(z) \to 0$ as $|z| \to \infty$ in $\operatorname{Re} z \ge 0$.
:::

::: proof
For $\operatorname{Re} z \ge 0$ and $t > 0$ we have $|e^{-zt}| \le 1$. This gives the bound, and dominated convergence gives the continuity. The integral of $\hat a$ over the boundary of a closed triangle in $\operatorname{Re} z > 0$ is 0 by Fubini's theorem, since $z \mapsto e^{-zt}$ is entire. So $\hat a$ is holomorphic there by Morera's theorem (@thm:cif-morera).

For the limit, first let $a = \mathbf{1}_{(b, c)}$. Then $\hat a(z) = \frac{e^{-bz} - e^{-cz}}{z}$, and $|\hat a(z)| \le \frac{2}{|z|}$. So the limit is 0 for each step function. For $a \in L^1$ and $\varepsilon > 0$ there is a step function $b$ with $\lVert a - b \rVert_1 < \varepsilon$ (@thm:lsp-dense). Then $|\hat a(z)| < \varepsilon + |\hat b(z)| < 2\varepsilon$ if $|z|$ is large.
:::

## An algebra for the half-line

The plan is to see $r$ as a part of an inverse. The equation $r = a + a * r$ would say $(1 - a) * (1 + r) = 1$, if $L^1$ had a unit for the convolution. It has none, so we add one.

Let $\mathcal{A}$ be the set of formal sums $\alpha \delta + f$ with $\alpha \in \mathbb{C}$ and $f \in L^1$. The norm is $\lVert \alpha\delta + f \rVert = |\alpha| + \lVert f \rVert_1$, and the product is
$$ (\alpha \delta + f)(\beta \delta + g) = \alpha\beta \, \delta + (\alpha g + \beta f + f * g) . $$ {#eq:volt-algebra}
The space is complete, and $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$. So $\mathcal{A} = \mathbb{C}\delta \oplus L^1(0, \infty)$ is a commutative [[banach-algebra]] with the unit $\delta$, in the sense of @def:gelf-banach-algebra. By @prop:gelf-maximal, an element is invertible if and only if no character is 0 on it. So we need all characters.

::: lemma lem:volt-characters (The characters of the algebra) {lean="none: Mathlib does not have this algebra"}
The characters of $\mathcal{A} = \mathbb{C}\delta \oplus L^1(0, \infty)$ are the map $\varphi_\infty(\alpha\delta + f) = \alpha$ and the maps
$$ \varphi_z(\alpha\delta + f) = \alpha + \hat f(z) , \qquad \operatorname{Re} z \ge 0 . $$ {#eq:volt-characters}
They are all different.
:::

::: proof
These maps are linear, they are 1 at $\delta$, and they respect the product @eq:volt-algebra by @eq:volt-laplace-product. For $f = e^{-t}$ the value $\hat f(z) = \frac{1}{1 + z}$ is not 0, and it is different for different $z$. So the maps are different characters.

Now let $\varphi$ be a character. By @lem:gelf-character-norm, $\varphi(\delta) = 1$ and $|\varphi(x)| \le \lVert x \rVert$. If $\varphi = 0$ on $L^1$, then $\varphi = \varphi_\infty$. Otherwise fix $f \in L^1$ with $\varphi(f) \ne 0$.

*Step 1: a function $\chi$.* For $h \ge 0$ let $f_h(t) = f(t - h)$ for $t > h$ and $f_h(t) = 0$ for $t \le h$. The Laplace transforms show that $f_h * g = f * g_h$ for $g \in L^1$, since both have the transform $e^{-hz} \hat f(z) \hat g(z)$. So $\varphi(f_h) \varphi(g) = \varphi(f) \varphi(g_h)$. With $\chi(h) = \varphi(f_h) / \varphi(f)$ this says
$$ \varphi(g_h) = \chi(h) \, \varphi(g) \qquad (g \in L^1, \ h \ge 0) . $$
Take $g = f_{h'}$ to get $\chi(h + h') = \chi(h) \chi(h')$. Also $\chi(0) = 1$, and $\chi$ is continuous since $h \mapsto f_h$ is continuous into $L^1$ (@prop:lsp-translation). Finally $|\chi(h)| \le C = \lVert f \rVert_1 / |\varphi(f)|$ for all $h$. So $|\chi(h)|^n = |\chi(nh)| \le C$ for all $n$, and $|\chi(h)| \le 1$.

*Step 2: $\chi$ is an exponential.* Choose $c > 0$ with $J = \int_0^c \chi(x) \, dx \ne 0$. This is possible since $\chi(0) = 1$ and $\chi$ is continuous. Then $\chi(h) J = \int_0^c \chi(h + x) \, dx = \int_h^{h + c} \chi(x) \, dx$. The right side has a continuous derivative in $h$, and so has $\chi$. Differentiate $\chi(h + h') = \chi(h) \chi(h')$ in $h'$ at $h' = 0$. This gives $\chi' = \chi'(0) \chi$, so $\chi(h) = e^{-zh}$ with $z = -\chi'(0)$. Since $|\chi| \le 1$, $\operatorname{Re} z \ge 0$.

*Step 3: $\varphi = \varphi_z$.* We show that for each $g \in L^1$
$$ \varphi(f * g) = \varphi(f) \int_0^\infty g(h) \, \chi(h) \, dh . $$ {#eq:volt-character-integral}
Both sides are continuous in $g$ for the norm of $L^1$, and both are linear. So by @thm:lsp-dense we may take $g = \mathbf{1}_{(b, c)}$. Divide $(b, c)$ into $N$ intervals $I_j$ of the length $\eta = \frac{c - b}{N}$, with the left end points $h_j$. Then $(f * g)(t) = \int_b^c f_h(t) \, dh$, and by Tonelli's theorem
$$ \Big\lVert f * g - \sum_{j=1}^N \eta \, f_{h_j} \Big\rVert_1 \le \sum_{j=1}^N \int_{I_j} \lVert f_h - f_{h_j} \rVert_1 \, dh \le (c - b) \sup_{0 \le h \le \eta} \lVert f_h - f \rVert_1 . $$
This tends to 0 as $N \to \infty$. Apply $\varphi$: the numbers $\sum_j \eta \, \varphi(f) \chi(h_j)$ tend to $\varphi(f * g)$. They are Riemann sums, and they tend to $\varphi(f) \int_b^c \chi$. This proves @eq:volt-character-integral. Its left side is $\varphi(f) \varphi(g)$. Divide by $\varphi(f)$ to get $\varphi(g) = \int_0^\infty g(h) e^{-zh} \, dh = \hat g(z)$.
:::

The character $\varphi_\infty$ belongs to the point at infinity: $\varphi_z(x) \to \varphi_\infty(x)$ as $|z| \to \infty$, by @lem:volt-half-plane.

## The theorem

::: theorem thm:volt-paley-wiener (Paley and Wiener) {lean="none: Mathlib does not have this theorem"}
Let $a \in L^1(0, \infty)$, and let $r \in L^1_{\mathrm{loc}}$ be its resolvent. Then $r \in L^1(0, \infty)$ if and only if
$$ 1 - \hat a(z) \ne 0 \quad \text{for all } z \in \mathbb{C} \text{ with } \operatorname{Re} z \ge 0 . $$ {#eq:volt-pw-condition}
In this case $\hat r = \dfrac{\hat a}{1 - \hat a}$ for $\operatorname{Re} z \ge 0$.
:::

::: proof
The plan has four steps.

1. If $r$ is integrable, transform the equation $r = a + a * r$ and see that $1 - \hat a$ has a reciprocal.
2. If $1 - \hat a$ has no zero, all characters of $\mathcal{A}$ are different from 0 at $\delta - a$.
3. So $\delta - a$ has an inverse in $\mathcal{A}$, and it is $\delta + b$ with $b \in L^1$.
4. The function $b$ solves the equation of the resolvent, and so $b = r$.

*Step 1.* Let $r \in L^1$. By @eq:volt-laplace-product, $\hat r = \hat a + \hat a \hat r$ for $\operatorname{Re} z \ge 0$. So $(1 - \hat a)(1 + \hat r) = 1 + \hat r - \hat a - \hat a \hat r = 1$, and $1 - \hat a(z) \ne 0$. The formula for $\hat r$ follows as well.

*Step 2.* Let @eq:volt-pw-condition hold, and let $x = \delta - a \in \mathcal{A}$. By @lem:volt-characters the values of the characters at $x$ are $\varphi_\infty(x) = 1$ and $\varphi_z(x) = 1 - \hat a(z)$ with $\operatorname{Re} z \ge 0$. None of them is 0.

*Step 3.* By @prop:gelf-maximal, $x$ is invertible. Let $y = \beta\delta + b$ be its inverse, with $b \in L^1$. Then $1 = \varphi_\infty(xy) = \beta$.

*Step 4.* The equation $(\delta - a)(\delta + b) = \delta$ says $b - a - a * b = 0$. So $b = a + a * b$. By @prop:volt-convolution-resolvent this equation has only one solution in $L^1_{\mathrm{loc}}$, so $r = b \in L^1$.
:::

The function $\hat a$ is only continuous on the line $\operatorname{Re} z = 0$, and we need the condition there too. At infinity no condition is needed, since $1 - \hat a \to 1$. There is no bound for $\lVert r \rVert_1$ in the theorem, because the proof of @prop:gelf-maximal does not construct the inverse.

::: corollary cor:volt-bounded (Bounded solutions) {lean="none: Mathlib does not have the theorem of Paley and Wiener"}
Let $a \in L^1(0, \infty)$ satisfy @eq:volt-pw-condition, and let $u = g + a * u$ with a bounded measurable function $g$. Then $|u(t)| \le (1 + \lVert r \rVert_1) \sup |g|$ for almost every $t$. If $g(t) \to 0$ as $t \to \infty$, then the function $u = g + r * g$ tends to 0.
:::

::: proof
The bound follows from $u = g + r * g$ and $|(r * g)(t)| \le \lVert r \rVert_1 \sup |g|$. Let $g(t) \to 0$. For fixed $s$ the numbers $g(t - s) \mathbf{1}_{\{s < t\}}$ tend to 0 as $t \to \infty$. So $(r * g)(t) = \int_0^\infty r(s) \, g(t - s) \mathbf{1}_{\{s < t\}} \, ds \to 0$ by dominated convergence with the bound $|r(s)| \sup |g|$.
:::

::: pitfall pit:volt-closed-half-plane (Zeros on the imaginary axis count)
Let $a(t) = e^{-t}$. Then $1 - \hat a(z) = \frac{z}{1 + z}$, and the only zero is $z = 0$, on the boundary. Here $r = 1$, and for $g = 1$ the solution is $u(t) = 1 + t$. So $g$ is bounded, $r$ is bounded, and $u$ is not. It is not enough to look for zeros with $\operatorname{Re} z > 0$.
:::

## How to see the zeros

For many kernels the equation $\hat a(z) = 1$ cannot be solved by hand. A picture helps. Draw the closed curve $\hat a(iy)$ as $y$ goes from $+\infty$ to $-\infty$. It starts and ends at 0. If it does not pass through the point 1, then the number of zeros of $1 - \hat a$ with $\operatorname{Re} z > 0$, with multiplicities, is the winding number of the curve around 1.

This is the argument principle (@thm:amax-argument-principle) for $1 - \hat a$ on a large half-disc whose boundary runs down the imaginary axis and back on an arc. On the arc $1 - \hat a$ is close to 1. We apply the principle to the half-disc moved a little to the right, where $\hat a$ is holomorphic on the boundary, and use the continuity of $\hat a$. So the kernel is stable if and only if the curve neither meets the point 1 nor winds around it.

::: figure fig:volt-half-plane {fig=n24-volt-half-plane width=1}
The curves $\hat a(iy)$, $y \in \mathbb{R}$, for the kernels $a(t) = -\frac c2 t^2 e^{-t}$, and the point 1. (a) For $c = 4$ the small loop ends at $\frac12$. The curve does not wind around 1. (b) For $c = 16$ the small loop ends at 2, and the curve winds around 1 twice. The part of the curve near $-16$ is outside the picture.
:::

::: example ex:volt-feedback (A correction that comes late)
Let $a(t) = -\frac c2 t^2 e^{-t}$ with $c > 0$. The equation $u = 1 + a * u$ describes a quantity that is held down by a reaction to its own past values. The reaction is strongest 2 units of time later. Since $\int_0^\infty t^2 e^{-t} e^{-zt} \, dt = \frac{2}{(1 + z)^3}$, we have $\hat a(z) = -\frac{c}{(1 + z)^3}$. So $\hat a(z) = 1$ means $(1 + z)^3 = -c$, and the zeros are $z = -1 + c^{1/3} w$ with $w^3 = -1$. The largest real part is $-1 + \frac12 c^{1/3}$, for $w = e^{\pm i\pi/3}$. It is negative if and only if $c < 8$.

For $c = 4$ the real part is $-0.206$. The solution has waves that become smaller, and it tends to $\frac{1}{1 + c} = \frac15$. For $c = 16$ the real part is $0.260$, and the waves grow. So a negative kernel can make the solution unstable, if the reaction is late and strong.

| $t$ | 2 | 5 | 10 | 20 | 30 |
| --- | --- | --- | --- | --- | --- |
| $u(t)$, $c = 4$ | $-0.0431$ | $0.4705$ | $0.2845$ | $0.1985$ | $0.1985$ |
| $u(t)$, $c = 16$ | $-0.8200$ | $-1.2592$ | $-8.5781$ | $101.9982$ | $-1140.6459$ |
:::

This is the [[paley-wiener-stability|theorem of Paley and Wiener on Volterra equations]]. It has a discrete form for sequences, and forms for the whole line. Chapter 9 uses the algebra $\mathcal{A}$ again for equations on the half-line with kernels $k(t - s)$ that also look into the future.

::: check chk:volt-paley-wiener
1. For which real $\lambda$ is the kernel $a(t) = \lambda t e^{-t}$ stable?
2. Let $a \in L^1$ be real with $\int_0^\infty a(t) \, dt > 1$. Show that $1 - \hat a$ has a zero $z > 0$ on the real axis.
3. In the proof of @lem:volt-characters, which step fails for the algebra $\mathbb{C}\delta \oplus L^1(\mathbb{R})$? What changes in the list of characters?
:::
