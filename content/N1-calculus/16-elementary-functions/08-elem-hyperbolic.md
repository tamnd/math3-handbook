---
title: The hyperbolic functions
---

The series of the sine and the cosine are the odd part and the even part of the series of exp, with the signs changed in turn. If we keep the signs, we get two more functions.

::: definition def:sinh (Hyperbolic sine)
The **hyperbolic sine** is the function $\sinh : \mathbb{R} \to \mathbb{R}$ with
$$ \sinh x = \frac{e^x - e^{-x}}{2} = \sum_{k=0}^\infty \frac{x^{2k+1}}{(2k+1)!} = x + \frac{x^3}{6} + \frac{x^5}{120} + \cdots . $$ {#eq:elem-sinh}
:::

::: lean def:sinh
:::

::: definition def:cosh (Hyperbolic cosine)
The **hyperbolic cosine** is the function $\cosh : \mathbb{R} \to \mathbb{R}$ with
$$ \cosh x = \frac{e^x + e^{-x}}{2} = \sum_{k=0}^\infty \frac{x^{2k}}{(2k)!} = 1 + \frac{x^2}{2} + \frac{x^4}{24} + \cdots . $$ {#eq:elem-cosh}
:::

::: lean def:cosh
:::

The series follow from @eq:elem-exp-series: in $e^x + e^{-x}$ the odd powers cancel and the even powers double, and in $e^x - e^{-x}$ it is the other way. So $\cosh$ is even and $\sinh$ is odd, $\cosh 0 = 1$ and $\sinh 0 = 0$. Also $\cosh x + \sinh x = e^x$.

::: proposition prop:elem-hyperbolic
For all real $x$ and $y$:

1. $\sinh' = \cosh$ and $\cosh' = \sinh$.
2. $\cosh^2 x - \sinh^2 x = 1$.
3. $\sinh(x + y) = \sinh x \cosh y + \cosh x \sinh y$ and $\cosh(x + y) = \cosh x \cosh y + \sinh x \sinh y$.
4. $\cosh x \ge 1$, and $\sinh$ is a strictly increasing bijection of $\mathbb{R}$ onto $\mathbb{R}$.
:::

::: proof
Part 1 follows from $\exp' = \exp$ and the chain rule: $(e^{-x})' = -e^{-x}$. For part 2, $(\cosh x - \sinh x)(\cosh x + \sinh x) = e^{-x} e^x = 1$. For part 3, expand the right side with the definitions; for the first formula,
$$ \tfrac14 \big[(e^x - e^{-x})(e^y + e^{-y}) + (e^x + e^{-x})(e^y - e^{-y})\big] = \tfrac14 \big[2 e^{x+y} - 2 e^{-x-y}\big] = \sinh(x + y) , $$
and the second is the same work. For part 4, $\cosh x = 1 + x^2/2 + \dots \ge 1$ since all terms are at least 0, so $\sinh' = \cosh > 0$. Also $\sinh x \ge x$ for $x \ge 0$, and $\sinh$ is odd, so $\sinh x \to \pm\infty$ as $x \to \pm\infty$, and @thm:intermediate-value gives every real value.
:::

::: lean prop:elem-hyperbolic
:::

Compare part 2 with @prop:sin-sq-add-cos-sq. The point $(\cos t, \sin t)$ lies on the circle $x^2 + y^2 = 1$; the point $(\cosh t, \sinh t)$ lies on the hyperbola $x^2 - y^2 = 1$, on its right branch since $\cosh t \ge 1$. This is the origin of the name; @fig:elem-sinh-cosh shows both pictures. As $t$ runs over $\mathbb{R}$ the point runs over the whole right branch once, by part 4 of the proposition.

::: figure fig:elem-sinh-cosh {fig=n1-sinh-cosh width=1}
(a) The hyperbolic cosine (the U shape) and the hyperbolic sine on $[-2.2, 2.2]$. For large $x$ both lie close to $e^x/2$ (dotted), since they differ from it by $\pm e^{-x}/2$. (b) The point $(\cosh t, \sinh t)$ runs along the right branch of the hyperbola $x^2 - y^2 = 1$; the point for $t = 1$ is $(1.5431, 1.1752)$. The asymptotes $y = \pm x$ are dashed.
:::

Some values: $\cosh 1 = 1.5430806$, $\sinh 1 = 1.1752012$, $\cosh 2 = 3.7621957$. A chain hangs in the shape of the graph of $\cosh$, scaled; the hyperbolic functions also come back in Chapter 17, as solutions of $y'' = y$, beside the solutions $\sin$ and $\cos$ of $y'' = -y$.

The inverse of $\sinh$ has a closed form. To solve $\sinh x = y$, put $u = e^x > 0$. Then $u - 1/u = 2y$, so $u^2 - 2yu - 1 = 0$, and the positive root is $u = y + \sqrt{y^2 + 1}$. So
$$ \operatorname{arsinh} y = \ln\big(y + \sqrt{y^2 + 1}\big) , $$ {#eq:elem-arsinh}
for example $\operatorname{arsinh} 1 = \ln(1 + \sqrt 2) = 0.8813736$. The inverse of the sine has no such formula in terms of $\exp$ and $\ln$ on the real line.

::: check chk:elem-hyperbolic
1. Show that $\tanh x = \sinh x / \cosh x$ satisfies $\tanh' = 1 - \tanh^2$, and find its limits at $\pm\infty$.
2. Compute $\cosh(\ln 2)$ and $\sinh(\ln 2)$ exactly.
3. Find the derivative of $\operatorname{arsinh} y$ from @eq:elem-arsinh, and check it against @thm:inverse-derivative.
:::
