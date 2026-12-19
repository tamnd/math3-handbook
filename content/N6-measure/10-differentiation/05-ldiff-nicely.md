---
title: Sets that shrink nicely
---

The balls in @thm:ldiff-lebesgue-differentiation can be replaced by other sets. They need not hold $x$, or be centred at $x$. They must only fill a fixed part of a ball around $x$.

::: definition def:ldiff-shrink-nicely (Sets that shrink nicely)
A sequence of measurable sets $E_1, E_2, \dots$ in $\mathbb{R}^n$ **shrinks nicely** to $x$ if there are radii $r_k \to 0$ and a constant $\kappa > 0$ with
$$ E_k \subseteq B(x, r_k) \qquad \text{and} \qquad m(E_k) \ge \kappa \, m(B(x, r_k)) \qquad \text{for every } k . $$
:::

::: proposition prop:ldiff-nicely (Averages over sets that shrink nicely)
Let $x$ be a Lebesgue point of $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, and let $E_k$ shrink nicely to $x$. Then
$$ \lim_{k \to \infty} \frac{1}{m(E_k)} \int_{E_k} f \, dm = f(x) . $$
:::

::: proof
As in @eq:ldiff-average-error, with $B_k = B(x, r_k)$,
$$ \Big| \frac{1}{m(E_k)} \int_{E_k} f \, dm - f(x) \Big| \le \frac{1}{\kappa \, m(B_k)} \int_{B_k} |f(y) - f(x)| \, dy , $$
which tends to $0$ by @eq:ldiff-lebesgue-point.
:::

On $\mathbb{R}$ the intervals $(x, x + h_k]$ and $(x - h_k, x]$ with $h_k \to 0$ shrink nicely to $x$, with $r_k = 2h_k$ and $\kappa = \frac14$. So do the dyadic intervals: for each $k$, $x$ lies in one interval $I_k = (j 2^{-k}, (j + 1) 2^{-k}]$, and $I_k \subseteq B(x, 2^{1-k})$ with $m(I_k) = \frac14 m(B(x, 2^{1-k}))$. For $\nu = g \cdot m$ with $g$ integrable on $[0, 1]$, the dyadic ratios $\nu(I_k) / m(I_k)$ of @fig:radn-ratios therefore tend to $g(x)$ at each Lebesgue point of $g$, so almost everywhere. This is the promise of @sec:radn-theorem.

In $\mathbb{R}^2$, squares $[0, h]^2$ shrink nicely to the corner $0$ as $h \to 0$. Thin rectangles do not, as @fig:ldiff-nicely shows. The condition $m(E_k) \ge \kappa \, m(B(x, r_k))$ keeps the sets from being much thinner than the ball.

::: figure fig:ldiff-nicely {fig=n6-ldiff-nicely width=0.95}
Left: the dyadic intervals $I_k$ that hold $x = 0.3$ for $k = 1, \dots, 5$ (accent), each inside the window $B(x, 2^{1-k})$ (grey). Right: the rectangles $[0, h] \times [0, h^2]$ for $h = 1$, $0.7$ and $0.45$, and the quarter circles about $0$ through their far corners (dashed). A disc $B(0, r)$ that holds such a rectangle has $r \ge h$, so the rectangle fills at most the part $\frac{h}{\pi}$ of it. This tends to $0$, and the rectangles do not shrink nicely.
:::

Averages with a weight are also local averages. This covers the mollifiers of @def:lsp-mollifier.

::: proposition prop:ldiff-approximate-identity (Approximate identities)
Let $\varphi$ be a bounded measurable function on $\mathbb{R}^n$ that is $0$ outside $B(0, 1)$, with $\int \varphi = 1$, and let $\varphi_\varepsilon(x) = \varepsilon^{-n} \varphi(x / \varepsilon)$. For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, $f * \varphi_\varepsilon(x) \to f(x)$ as $\varepsilon \to 0$ at every Lebesgue point $x$ of $f$, so almost everywhere.
:::

::: proof
Let $|\varphi| \le L$. Then $\varphi_\varepsilon$ is $0$ outside $B(0, \varepsilon)$, $|\varphi_\varepsilon| \le L \varepsilon^{-n}$, and $\int \varphi_\varepsilon = 1$ by @prop:lint-translation. So
$$ |f * \varphi_\varepsilon(x) - f(x)| = \Big| \int (f(x - y) - f(x)) \, \varphi_\varepsilon(y) \, dy \Big| \le \frac{L}{\varepsilon^n} \int_{B(0, \varepsilon)} |f(x - y) - f(x)| \, dy . $$
The map $y \mapsto x - y$ takes $B(0, \varepsilon)$ onto $B(x, \varepsilon)$ and keeps Lebesgue measure (@prop:omeas-dilation). So the right side is $L \, m(B(0, 1))$ times the mean of $|f(z) - f(x)|$ over $B(x, \varepsilon)$, which tends to $0$.
:::

For a mollifier $\varphi$ and $f \in L^p(\mathbb{R}^n)$ with $1 \le p < \infty$, $f * \varphi_\varepsilon \to f$ in $L^p$ (@prop:lsp-mollify), and now also almost everywhere.

::: check chk:ldiff-nicely
1. Do the intervals $(x + h, x + 2h)$ shrink nicely to $x$ as $h \to 0$? With which $r$ and $\kappa$?
2. Do the discs $B(x, h^2)$ shrink nicely to $x$ in $\mathbb{R}^2$ as $h \to 0$? Do the discs $B(x + (h, 0), h)$?
:::
