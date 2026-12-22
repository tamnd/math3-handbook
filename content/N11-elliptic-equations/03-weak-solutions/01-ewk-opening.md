---
title: A wall of two materials
---

## The heat flux is the better unknown

Let $u(x)$ be the temperature in a wall at rest, at the depth $x \in (0, 1)$. Fourier's law says that the heat flux is $q = -A u'$, where $A(x) > 0$ is the conductivity of the material. At rest as much heat enters each slice as leaves it. So $q$ has the same value everywhere. If $A$ and $u'$ are of class $C^1$, this is the equation $-(A u')' = 0$.

::: example ex:ewk-wall (Two layers)
Let $A = 1$ on $(0, \frac12)$ and $A = 4$ on $(\frac12, 1)$, with $u(0) = 1$ and $u(1) = 0$. In a layer of the width $w$ the temperature falls by $\frac{qw}{A}$. Together
$$ 1 = q \Big( \frac{1/2}{1} + \frac{1/2}{4} \Big) = \frac58 \, q , \qquad q = 1.6 . $$
At the joint the temperature is $1 - 0.8 = 0.2$. The slope is $-1.6$ on the left and $-0.4$ on the right (@fig:ewk-opening).
:::

The numbers $\frac wA$ add up like electrical resistances in series. This is the whole computation for a wall with any number of layers.

::: algorithm alg:ewk-layers (A wall of layers)
Input: the widths $w_i$ and the conductivities $A_i$ of the layers, and the temperatures at both ends. Output: the flux $q$ and the temperatures at the joints. Add the resistances $\frac{w_i}{A_i}$. The flux is the difference of the temperatures divided by the sum. In each layer the temperature falls by $q \, \frac{w_i}{A_i}$.
:::

```go file=examples/N11/fem/fem.go region=layers
// Layers returns the flux through a wall of layers with the given widths and
// conductivities, and the temperatures at the ends of the layers.
func Layers(width, cond []float64, left, right float64) (float64, []float64) {
    resistance := 0.0
    for i := range width {
        resistance += width[i] / cond[i]
    }
    flux := (left - right) / resistance
    temp := []float64{left}
    for i := range width {
        temp = append(temp, temp[i]-flux*width[i]/cond[i])
    }
    return flux, temp
}
```

In which sense does $u$ solve the equation $-(A u')' = 0$? At $x = \frac12$ neither $A$ nor $u'$ has a value, so the classical sense is lost. Two ideas help.

1. *Demand the equation in each layer and add a condition at the joint.* The condition is that $u$ and $A u'$ are continuous. This works for two layers. It does not work if $A$ is only measurable, since then there is no joint.
2. *Test the equation.* Multiply by a test function $\varphi$ and integrate by parts:
$$ \int_0^1 A u' \varphi' \, dx = 0 \qquad \text{for all } \varphi \in C_c^\infty(0, 1) . $$ {#eq:ewk-wall}
This needs one derivative of $u$, no derivative of $A$, and no words about joints.

The function $u$ of @ex:ewk-wall satisfies @eq:ewk-wall, because $A u' = -1.6$ is constant and $\int_0^1 \varphi' \, dx = 0$. Conversely, @eq:ewk-wall says that the weak derivative of $A u'$ is $0$, so the flux is constant by @prop:esb-constant. The condition at the joint is contained in the second idea. We did not have to put it in.

::: check chk:ewk-opening
1. A third layer of width $1$ with the conductivity $2$ is put behind the wall of @ex:ewk-wall, and the outer temperatures stay the same. Find the new flux.
2. Which function $u$ solves the problem if we write the equation as $-A u'' = 0$ in both layers, and ask for $u$ of class $C^1$? What is wrong with it?
3. Let $A$ be measurable with $1 \le A \le 4$ on $(0, 1)$. Find the solution of @eq:ewk-wall in $H^1(0, 1)$ with $u(0) = 1$ and $u(1) = 0$, as a formula.
:::
