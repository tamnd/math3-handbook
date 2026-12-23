---
title: Products over a factor
---

Choose two points $x$ and $x'$ of $X$ independently, under the condition that they have the same image in the factor. This gives a measure on $X \times X$. In this section all spaces are standard.

::: definition def:edc-relative (Relatively independent joining)
Let $\pi : X \to Y$ and $\pi' : X' \to Y$ be factor maps of two systems to the same system $(Y, \mathcal{C}, \nu, S)$. Let $\mu_y$ and $\mu'_y$ be their conditional measures of part 3 of @thm:edc-disintegration. The **relatively independent joining** of the two systems over $Y$ is the measure
$$ \lambda(W) = \int_Y (\mu_y \times \mu'_y)(W) \, d\nu(y) $$ {#eq:edc-relative}
on $X \times X'$. For two copies of one system and $\mathcal{Y} = \pi^{-1}\mathcal{C}$ we write $\mu \times_{\mathcal{Y}} \mu$.
:::

For $W = A \times A'$ the function $y \mapsto \mu_y(A) \, \mu'_y(A')$ is measurable, and the π-λ theorem gives the measurability for each $W$. If the systems and $S$ are invertible, $\lambda$ is a joining in the sense of @def:orn-joining. See part 3 below, and @exr:edc-common-factor for two systems. @fig:edc-relative shows an example.

::: figure fig:edc-relative {fig=n16-edc-relative width=0.95 panels=2}
Left: a system over a factor $Y$ with three points. The bars are the weights of the points of $X$. Right: the measure $\mu \times_{\mathcal{Y}} \mu$. Over each point of $Y$ there is one block, and the measure on it is the product of $\mu_y$ with itself. Outside the blocks the measure is $0$.
:::

::: proposition prop:edc-relative (The relatively independent joining)
Let $\pi$ be a factor map, $\mathcal{Y} = \pi^{-1}\mathcal{C}$ and $\lambda = \mu \times_{\mathcal{Y}} \mu$.

1. For all bounded measurable $f$ and $g$
$$ \int f(x) \, g(x') \, d\lambda(x, x') = \int \mathbb{E}[f \mid \mathcal{Y}] \, \mathbb{E}[g \mid \mathcal{Y}] \, d\mu , $$ {#eq:edc-relative-integral}
and $\lambda$ is the only measure with this property.
2. For each bounded measurable $H$ on $X \times X$ we have $\int H \, d\lambda = \int \big( \int H(x, x') \, d\mu_x(x') \big) d\mu(x)$.
3. Both projections of $\lambda$ are $\mu$. If $T$ and $S$ are invertible, then $T \times T$ keeps $\lambda$.
4. The set $X \times_Y X = \{ (x, x') : \pi(x) = \pi(x') \}$ has the measure $\lambda(X \times_Y X) = 1$. If $C \in \mathcal{Y}$, then $C \times X$ and $X \times C$ differ by a null set of $\lambda$.
:::

::: proof
*Part 1.* By @eq:edc-relative the left side is $\int_Y \int f \, d\mu_y \int g \, d\mu_y \, d\nu(y)$. Since $\nu = \pi_*\mu$ and $\mu_x = \mu_{\pi(x)}$, this is the right side. For $f = 1_A$ and $g = 1_B$ we get the values of $\lambda$ on the sets $A \times B$. These form a π-system that generates the σ-algebra of $X \times X$, so the values determine $\lambda$.

*Part 2.* The inner integral is measurable in $x$ for $H = 1_{A \times B}$, and by the π-λ theorem for each $H$. So the right side is the integral of $H$ for a measure on $X \times X$. For $H = 1_{A \times B}$ its value is $\int 1_A \, \mathbb{E}[1_B \mid \mathcal{Y}] \, d\mu = \int \mathbb{E}[1_A \mid \mathcal{Y}] \, \mathbb{E}[1_B \mid \mathcal{Y}] \, d\mu$. So the measure is $\lambda$ by part 1.

*Part 3.* Put $g = 1$ or $f = 1$ in @eq:edc-relative-integral. For the invariance, $\mathcal{Y}$ is invariant by @thm:edc-factors, and @prop:edc-equivariance gives
$$ \int f(Tx) \, g(Tx') \, d\lambda = \int \big( \mathbb{E}[f \mid \mathcal{Y}] \, \mathbb{E}[g \mid \mathcal{Y}] \big) \circ T \, d\mu = \int f(x) \, g(x') \, d\lambda . $$
So $T \times T$ keeps the measure of each set $A \times B$. Use @prop:mps-pi-system.

*Part 4.* The set is measurable, since the diagonal of the metric space $Y$ is closed. For almost every $y$ we have $\mu_y(\pi^{-1}\{y\}) = 1$, so $\mu_y \times \mu_y$ gives the measure $1$ to $X \times_Y X$. If $C = \pi^{-1}B$ and $\pi(x) = \pi(x')$, then $x \in C$ exactly if $x' \in C$.
:::

If $T$ and $S$ are invertible, then $\mu \times_{\mathcal{Y}} \mu$ is a joining of the system with itself. By part 4 the σ-algebra $\mathcal{Y}$ has only one copy in the product. An invariant σ-algebra $\mathcal{Y}$ of an invertible standard system has a factor map by @thm:edc-factors, up to null sets. So $\mu \times_{\mathcal{Y}} \mu$ is defined. By @eq:edc-relative-integral it depends only on $\mathcal{Y}$ and not on the choice of the factor map.

Apply @eq:edc-relative-integral to $g \cdot U^n f$ and its conjugate. For bounded $f, g$ and $n \in \mathbb{Z}$ this gives
$$ \int \big\lvert \mathbb{E}[g \cdot U^n f \mid \mathcal{Y}] \big\rvert^2 \, d\mu = \int g(x) \, \overline{g(x')} \, f(T^n x) \, \overline{f(T^n x')} \, d\lambda(x, x') . $$ {#eq:edc-correlation}
So the ergodic theorems for $(X \times X, \lambda, T \times T)$ apply to the correlations inside the fibers.

::: example ex:edc-skew (A skew product over its first coordinate)
Let $\alpha$ be irrational, $F(x, y) = (x + \alpha, y + x)$ on $\mathbb{T}^2$ and $\pi(x, y) = x$. The conditional measures are $\delta_x \times m$. So $\lambda$ is the law of the pair $\big( (x, y), (x, y') \big)$ with independent uniform $x, y, y'$. On these triples $F \times F$ is the map $(x, y, y') \mapsto (x + \alpha, y + x, y' + x)$. The function $y - y'$ is invariant. So the joining is not ergodic, though $F$ is ergodic (@prop:uqe-tower). For each $c$ the pairs with $y - y' = c$ form a copy of the system $F$, by $(x, y, y') \mapsto (x, y)$. These copies are the ergodic parts of $\lambda$. In Chapter 11 a system is a *weakly mixing extension* of $Y$ if $\mu \times_{\mathcal{Y}} \mu$ is ergodic. So $F$ is not one.
:::

::: check chk:edc-relative
1. Let $X$ have four points of weight $\frac14$, and let $\pi$ map two of them to $a$ and two to $b$. How many points of $X \times X$ have positive measure for $\mu \times_{\mathcal{Y}} \mu$, and which weights do they have?
2. For which functions $f$ is $\int f(x) \overline{f(x')} \, d\lambda = 0$?
3. In @ex:edc-skew, compute both sides of @eq:edc-correlation for $f(x, y) = e^{2\pi i y}$ and $g = \overline{f}$.
:::
