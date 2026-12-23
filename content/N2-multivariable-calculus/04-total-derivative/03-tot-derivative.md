---
title: The total derivative
---

In N1 the derivative of $f$ at $a$ is the number $f'(a)$ with
$$ f(a + h) = f(a) + f'(a) h + h \, \varepsilon(h) , \qquad \varepsilon(h) \to 0 \quad (h \to 0) , $$
by @prop:linear-approximation. The map $h \mapsto f'(a)h$ is linear, and the error $h \, \varepsilon(h)$ is small compared with $h$. In $\mathbb{R}^n$ we keep this form. The increment $\mathbf{h}$ becomes a vector, the number $f'(a)$ becomes a linear map, and the absolute value becomes the norm.

## The definition

::: definition def:total-derivative (Total derivative)
Let $\mathbf{f} \colon U \to \mathbb{R}^m$ and $\mathbf{a} \in U$. The map $\mathbf{f}$ is differentiable at $\mathbf{a}$ if there is a linear map $T \colon \mathbb{R}^n \to \mathbb{R}^m$ with
$$ \lim_{\mathbf{h} \to \mathbf{0}} \frac{\lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - T\mathbf{h} \rVert}{\lVert \mathbf{h} \rVert} = 0 . $$ {#eq:tot-derivative}
Then $T$ is the **total derivative** of $\mathbf{f}$ at $\mathbf{a}$, and we write $D\mathbf{f}(\mathbf{a}) = T$. The map $\mathbf{f}$ is differentiable on $U$ if it is differentiable at each point of $U$.
:::

::: lean def:total-derivative
:::

The limit is a limit of a function of $\mathbf{h}$ in the sense of @def:top-function-limit. It is taken over the $\mathbf{h} \ne \mathbf{0}$ with $\mathbf{a} + \mathbf{h} \in U$, and these $\mathbf{h}$ fill a small ball around $\mathbf{0}$ with its centre removed. In the same way as in N1, @eq:tot-derivative says that
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})\mathbf{h} + \lVert \mathbf{h} \rVert \, \boldsymbol{\varepsilon}(\mathbf{h}) , \qquad \boldsymbol{\varepsilon}(\mathbf{h}) \to \mathbf{0} \quad (\mathbf{h} \to \mathbf{0}) , $$ {#eq:tot-remainder}
where $\boldsymbol{\varepsilon}(\mathbf{h})$ is the quotient of the error by $\lVert \mathbf{h} \rVert$ for $\mathbf{h} \ne \mathbf{0}$ and $\boldsymbol{\varepsilon}(\mathbf{0}) = \mathbf{0}$. The demand is on all small $\mathbf{h}$ together. For each $\varepsilon > 0$ there must be one $\delta > 0$ that works for all directions, as @fig:tot-linear-approximation-rn shows. This is what the directional derivatives of @sec:tot-not-enough do not give.

::: figure fig:tot-linear-approximation-rn {fig=n2-linear-approximation-rn width=0.8}
The relative error $|f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - Df(\mathbf{a})\mathbf{h}| / \lVert \mathbf{h} \rVert$ of $f(x, y) = e^x \cos y$ at $\mathbf{a} = (0, 0)$, where $Df(\mathbf{a})\mathbf{h} = h_1$. The thin lines show it along 12 directions $\mathbf{h} = r(\cos\theta, \sin\theta)$ as functions of $r$, and the thick line is the largest value over all directions. All of them tend to 0 as $r \to 0$, at the rate $r$.
:::

::: example ex:tot-derivative-examples (Derivatives from the definition)
1. A linear map $L \colon \mathbb{R}^n \to \mathbb{R}^m$ satisfies $L(\mathbf{a} + \mathbf{h}) - L\mathbf{a} - L\mathbf{h} = \mathbf{0}$. So $L$ is differentiable at each point, with $DL(\mathbf{a}) = L$. The map $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ has $D\mathbf{f}(\mathbf{a}) = A$ for each $\mathbf{a}$, and a constant map has the derivative 0.
2. Let $f(x, y) = xy$ and $\mathbf{a} = (a, b)$. Then $f(a + h, b + k) - ab = bh + ak + hk$. We take $T(h, k) = bh + ak$. Since $|hk| \le (h^2 + k^2)/2$, the error satisfies
$$ \frac{|hk|}{\lVert (h, k) \rVert} \le \frac{\lVert (h, k) \rVert}{2} \to 0 . $$
So $f$ is differentiable at $(a, b)$, with $Df(a, b)(h, k) = bh + ak$.
3. Let $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2 = \mathbf{x} \cdot \mathbf{x}$ on $\mathbb{R}^n$. Then $f(\mathbf{a} + \mathbf{h}) = \lVert \mathbf{a} \rVert^2 + 2\,\mathbf{a} \cdot \mathbf{h} + \lVert \mathbf{h} \rVert^2$, and the error $\lVert \mathbf{h} \rVert^2$ divided by $\lVert \mathbf{h} \rVert$ tends to 0. So $Df(\mathbf{a})\mathbf{h} = 2\,\mathbf{a} \cdot \mathbf{h}$.
:::

## Uniqueness and first consequences

::: theorem thm:total-derivative-unique (The total derivative is unique)
Let $\mathbf{f} \colon U \to \mathbb{R}^m$ and $\mathbf{a} \in U$. If the linear maps $T$ and $S$ both satisfy @eq:tot-derivative, then $T = S$.
:::

::: proof
Let $\mathbf{u}$ be a unit vector. For small $t > 0$ the point $\mathbf{a} + t\mathbf{u}$ lies in $U$, and $\lVert t\mathbf{u} \rVert = t$. Put $\mathbf{h} = t\mathbf{u}$. By the triangle inequality,
$$ \lVert (T - S)(t\mathbf{u}) \rVert \le \lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - S\mathbf{h} \rVert + \lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - T\mathbf{h} \rVert . $$
The left side is $t \, \lVert (T - S)\mathbf{u} \rVert$, since $T - S$ is linear. We divide by $t = \lVert \mathbf{h} \rVert$ and let $t \to 0$. Both terms on the right tend to 0 by @eq:tot-derivative, so $(T - S)\mathbf{u} = \mathbf{0}$. Each nonzero vector is a multiple of a unit vector, so $T - S$ is the zero map.
:::

::: lean thm:total-derivative-unique
:::

The proof uses the fact that $U$ is open: from $\mathbf{a}$ we can move a little in each direction $\mathbf{u}$. The next result connects the total derivative with the directional derivatives.

::: proposition prop:tot-directional-linear (The derivative gives the directional derivatives)
Let $\mathbf{f}$ be differentiable at $\mathbf{a}$. Then for each $\mathbf{u} \in \mathbb{R}^n$ the directional derivative $D_{\mathbf{u}} \mathbf{f}(\mathbf{a})$ exists, and
$$ D_{\mathbf{u}} \mathbf{f}(\mathbf{a}) = D\mathbf{f}(\mathbf{a})\mathbf{u} . $$ {#eq:tot-directional-linear}
In particular $\partial_i \mathbf{f}(\mathbf{a}) = D\mathbf{f}(\mathbf{a})\mathbf{e}_i$, and $\mathbf{u} \mapsto D_{\mathbf{u}} \mathbf{f}(\mathbf{a})$ is linear.
:::

::: proof
For $\mathbf{u} = \mathbf{0}$ both sides are $\mathbf{0}$. Let $\mathbf{u} \ne \mathbf{0}$, and put $\mathbf{h} = t\mathbf{u}$ with $t \ne 0$ small. By linearity $D\mathbf{f}(\mathbf{a})(t\mathbf{u}) = t \, D\mathbf{f}(\mathbf{a})\mathbf{u}$, so
$$ \Big\lVert \frac{\mathbf{f}(\mathbf{a} + t\mathbf{u}) - \mathbf{f}(\mathbf{a})}{t} - D\mathbf{f}(\mathbf{a})\mathbf{u} \Big\rVert = \lVert \mathbf{u} \rVert \, \frac{\lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - D\mathbf{f}(\mathbf{a})\mathbf{h} \rVert}{\lVert \mathbf{h} \rVert} . $$
As $t \to 0$ we have $\mathbf{h} \to \mathbf{0}$, and the right side tends to 0 by @eq:tot-derivative.
:::

::: lean prop:tot-directional-linear
:::

Now the examples of @sec:tot-not-enough are settled. The function $f$ of @ex:tot-bad-function is not differentiable at the origin, since most of its directional derivatives do not exist there. The function $g$ of @ex:tot-all-directions is not differentiable at the origin either, since $\mathbf{u} \mapsto D_{\mathbf{u}} g(0, 0)$ is not linear. The next result gives a third reason for both.

::: proposition prop:differentiable-continuous-rn (Differentiable maps are continuous)
If $\mathbf{f}$ is differentiable at $\mathbf{a}$, then $\mathbf{f}$ is continuous at $\mathbf{a}$.
:::

::: proof
By @eq:tot-remainder and the operator norm of @def:operator-norm,
$$ \lVert \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) \rVert \le \lVert D\mathbf{f}(\mathbf{a})\mathbf{h} \rVert + \lVert \mathbf{h} \rVert \, \lVert \boldsymbol{\varepsilon}(\mathbf{h}) \rVert \le \big( \lVert D\mathbf{f}(\mathbf{a}) \rVert + \lVert \boldsymbol{\varepsilon}(\mathbf{h}) \rVert \big) \lVert \mathbf{h} \rVert , $$
and the right side tends to 0 as $\mathbf{h} \to \mathbf{0}$.
:::

::: lean prop:differentiable-continuous-rn
:::

## Rules

The derivative of a sum is the sum of the derivatives. If $\mathbf{f}$ and $\mathbf{g}$ are differentiable at $\mathbf{a}$ and $c$ is a number, then $\mathbf{f} + \mathbf{g}$ and $c\mathbf{f}$ are differentiable at $\mathbf{a}$, with
$$ D(\mathbf{f} + \mathbf{g})(\mathbf{a}) = D\mathbf{f}(\mathbf{a}) + D\mathbf{g}(\mathbf{a}) , \qquad D(c\mathbf{f})(\mathbf{a}) = c \, D\mathbf{f}(\mathbf{a}) . $$
To see the first rule, add the two errors of @eq:tot-remainder and use the triangle inequality. The product rule is @exr:tot-product-rule, and the chain rule is the topic of Chapter 5. The next result lets us work one coordinate at a time.

::: proposition prop:tot-coordinates (Differentiability by coordinates)
The map $\mathbf{f} = (f_1, \dots, f_m)$ is differentiable at $\mathbf{a}$ if and only if each $f_i$ is differentiable at $\mathbf{a}$. Then $D\mathbf{f}(\mathbf{a})\mathbf{h} = \big(Df_1(\mathbf{a})\mathbf{h}, \dots, Df_m(\mathbf{a})\mathbf{h}\big)$.
:::

::: proof
A linear map $T \colon \mathbb{R}^n \to \mathbb{R}^m$ has linear coordinates $T_1, \dots, T_m$, and each list of linear maps $T_i \colon \mathbb{R}^n \to \mathbb{R}$ gives such a $T$. For a vector $\mathbf{y} \in \mathbb{R}^m$ we have $|y_i| \le \lVert \mathbf{y} \rVert \le |y_1| + \dots + |y_m|$. We apply this to $\mathbf{y} = \mathbf{f}(\mathbf{a} + \mathbf{h}) - \mathbf{f}(\mathbf{a}) - T\mathbf{h}$, with coordinates $y_i = f_i(\mathbf{a} + \mathbf{h}) - f_i(\mathbf{a}) - T_i\mathbf{h}$. So the quotient in @eq:tot-derivative tends to 0 if and only if the same quotient for each coordinate tends to 0.
:::

::: lean prop:tot-coordinates
:::

::: remark rem:tot-names (Other names)
The total derivative is also the Fréchet derivative or the differential of $\mathbf{f}$ at $\mathbf{a}$. Some books write $d\mathbf{f}_{\mathbf{a}}$ or $\mathbf{f}'(\mathbf{a})$ for it. In Mathlib the statement @eq:tot-derivative is `HasFDerivAt f T a`, and $D\mathbf{f}(\mathbf{a})$ is `fderiv ℝ f a`.
:::

::: check chk:tot-derivative
Show from @def:total-derivative that $f(x, y) = x^2 + y^2$ is differentiable at $(1, 2)$, and find $Df(1, 2)(h, k)$. Then use @prop:differentiable-continuous-rn to show again that the function $g$ of @ex:tot-all-directions is not differentiable at the origin.
:::
