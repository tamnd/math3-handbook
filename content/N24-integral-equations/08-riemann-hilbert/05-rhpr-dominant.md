---
title: The dominant singular equation
---

Chapter 7 studies the equation $a\varphi + bS\varphi + K\varphi = f$ on $\Gamma$ (@eq:siec-equation), where $S$ is the singular Cauchy operator and $K$ has a weaker singularity. The part without $K$ is the *dominant equation*
$$ a(t) \, \varphi(t) + b(t) \, (S\varphi)(t) = f(t) \qquad (t \in \Gamma) . $$ {#eq:rhpr-dominant}
If $a$ and $b$ are constant, $S^2 = I$ solves it. For variable coefficients $S$ does not commute with them. But the equation is a Riemann-Hilbert problem, and this gives all solutions.

## From the equation to the jump problem

Let $0 < \alpha < 1$, and let $a, b, f \in C^\alpha(\Gamma)$ with
$$ a(t)^2 \ne b(t)^2 \quad \text{for all } t \in \Gamma . $$ {#eq:rhpr-elliptic}
We look for $\varphi \in C^\alpha(\Gamma)$. Its Cauchy integral $\Phi = C\varphi$ satisfies $\varphi = \Phi^+ - \Phi^-$ and $S\varphi = \Phi^+ + \Phi^-$. So @eq:rhpr-dominant says $(a + b) \, \Phi^+ - (a - b) \, \Phi^- = f$, that is,
$$ \Phi^+ = G \, \Phi^- + \frac{f}{a + b} , \qquad G = \frac{a - b}{a + b} , \qquad \Phi(\infty) = 0 . $$ {#eq:rhpr-from-equation}
By @eq:rhpr-elliptic the function $G$ is defined and has no zeros, and $G \in C^\alpha(\Gamma)$.

Conversely, let $\Phi$ be a solution of @eq:rhpr-from-equation with $\Phi(\infty) = 0$. By part 1 of @thm:rhpr-nonhomogeneous $\Phi^+$ and $\Phi^-$ are in $C^\alpha(\Gamma)$, and so is $\varphi = \Phi^+ - \Phi^-$. The functions $\Phi$ and $C\varphi$ have the same jump $\varphi$ and the limit 0 at $\infty$. By the uniqueness in part 4 of @thm:plem-boundary-values $\Phi = C\varphi$. Therefore $\Phi^+ + \Phi^- = S\varphi$, and $\varphi$ solves @eq:rhpr-dominant. So $\varphi \mapsto C\varphi$ is a one to one map of the solutions $\varphi \in C^\alpha(\Gamma)$ of the equation onto the solutions $\Phi$ of the jump problem with $\Phi(\infty) = 0$ (@fig:rhpr-dominant).

::: figure fig:rhpr-dominant {fig=n24-rhpr-dominant width=0.95}
The way from the singular equation to the jump problem and back. The Cauchy integral leads from $\varphi$ to $\Phi$. The canonical solution $X$ solves the jump problem. The difference of the limits leads back to $\varphi$.
:::

## Solution in closed form

Let $\kappa = \operatorname{wind} \frac{a - b}{a + b}$, and let $X$ be the canonical solution for $G = \frac{a - b}{a + b}$, with $0 \in D$. We define a function on $\Gamma$ by
$$ Z(t) = \big( a(t) + b(t) \big) X^+(t) = \big( a(t) - b(t) \big) X^-(t) . $$ {#eq:rhpr-z}
Both formulas agree because $X^+ = GX^-$. The function $Z$ is in $C^\alpha(\Gamma)$ and has no zeros.

::: theorem thm:rhpr-dominant (The dominant equation) {lean="none: rests on the operator S, which is not in Mathlib"}
Let $0 < \alpha < 1$, let $a, b \in C^\alpha(\Gamma)$ satisfy @eq:rhpr-elliptic, and let $\kappa = \operatorname{wind} \frac{a - b}{a + b}$. Consider $A = aI + bS$ as an operator on the Banach space $C^\alpha(\Gamma)$.

1. If $\kappa \ge 0$, then $A\varphi = f$ has a solution for each $f \in C^\alpha(\Gamma)$, and $\dim \ker A = \kappa$.
2. If $\kappa < 0$, then $\ker A = \{0\}$, and $A\varphi = f$ has a solution if and only if
$$ \int_\Gamma \frac{f(\tau)}{Z(\tau)} \, \tau^m \, d\tau = 0 \qquad (m = 0, 1, \ldots, -\kappa - 1) . $$ {#eq:rhpr-dominant-conditions}
These $-\kappa$ conditions are independent.
3. $A$ is a Fredholm operator on $C^\alpha(\Gamma)$ with the index $\operatorname{ind} A = \kappa$.
4. If there are solutions, they are the functions
$$ \varphi = \frac{1}{a^2 - b^2} \left( a f - b Z \, S \Big( \frac fZ \Big) + b Z Q \right) , $$ {#eq:rhpr-closed}
where $Q$ is a polynomial with $\deg Q \le \kappa - 1$ if $\kappa \ge 1$, and $Q = 0$ if $\kappa \le 0$.
:::

::: proof
The solutions $\varphi$ correspond to the solutions $\Phi$ of @eq:rhpr-from-equation with $\Phi(\infty) = 0$. The right side there is $g = \frac{f}{a + b}$, so $\frac{g}{X^+} = \frac fZ$. Now part 4 of @thm:rhpr-nonhomogeneous gives the numbers of constants and conditions in parts 1 and 2. By its part 5 the conditions are independent, because $f = (a + b)g$ with any $g \in C^\alpha(\Gamma)$.

*Part 3.* By @thm:plem-privalov $S$ is bounded on $C^\alpha(\Gamma)$, and the multiplications with $a$ and $b$ are bounded too. The kernel of $A$ has the dimension $\max(\kappa, 0)$. For $\kappa \ge 0$ the range is the whole space. For $\kappa < 0$ the range is the common kernel of $-\kappa$ linear functionals that are independent, so its codimension is $-\kappa$. In both cases $\dim \ker A - \dim \operatorname{coker} A = \kappa$.

*Part 4.* By @thm:rhpr-nonhomogeneous $\Phi = X(\Psi + P)$ with $\Psi = C \big( \frac fZ \big)$ and $\deg P \le \kappa - 1$, which means $P = 0$ for $\kappa \le 0$. Here $\Psi^\pm = \pm \frac{f}{2Z} + \frac12 S \big( \frac fZ \big)$. So
$$ \varphi = X^+(\Psi^+ + P) - X^-(\Psi^- + P) = \frac{X^+ + X^-}{2} \cdot \frac fZ + (X^+ - X^-) \left( \frac12 S \Big( \frac fZ \Big) + P \right) . $$
By @eq:rhpr-z $X^+ = \frac{Z}{a + b}$ and $X^- = \frac{Z}{a - b}$. Hence $X^+ + X^- = \frac{2aZ}{a^2 - b^2}$ and $X^+ - X^- = -\frac{2bZ}{a^2 - b^2}$. With $Q = -2P$ this is @eq:rhpr-closed.
:::

For constant $a$ and $b$ we have $\kappa = 0$, and $Z$ takes one constant value. So $\varphi = \frac{af - bSf}{a^2 - b^2}$, as $S^2 = I$ gives directly.

::: example ex:rhpr-dominant (An equation with the index 1)
Let $\Gamma$ be the unit circle and
$$ (1 + t) \, \varphi(t) + (1 - t) \, (S\varphi)(t) = f(t) . $$ {#eq:rhpr-example-equation}
Here $a + b = 2$ and $a - b = 2t$, so $G(t) = t$ and $\kappa = 1$. The canonical solution is $X = 1$ inside and $X = \frac1z$ outside, and $Z = 2$. So $\Phi = X \, \big( \frac12 Cf + c \big)$ with a constant $c$. With $f = P_+f + P_-f$, where $P_+ f$ has the powers $t^n$ with $n \ge 0$ and $P_- f$ the others,
$$ \Phi^+ = \tfrac12 P_+ f + c , \qquad \Phi^- = \tfrac1t \big( {-\tfrac12} P_- f + c \big) , \qquad \varphi = \tfrac12 \Big( P_+ f + \frac{P_- f}{t} \Big) + c \Big( 1 - \frac1t \Big) . $$ {#eq:rhpr-example-solution}
There is a solution for each $f$, with one free constant. The function $1 - \frac1t$ solves the homogeneous equation: $S \big( 1 - \frac1t \big) = 1 + \frac1t$, and $(1 + t)(1 - \frac1t) + (1 - t)(1 + \frac1t) = 0$.

For $f(t) = t + \frac1t$ the solutions are $\varphi(t) = \frac12 \big( t + \frac{1}{t^2} \big) + c \big( 1 - \frac1t \big)$. @ex:siec-solvability finds the same solutions from the Fourier coefficients.
:::

The closed form @eq:rhpr-closed is also a numerical method. On the circle the function $S$ of $\frac fZ$ comes from the Fourier coefficients of $\frac fZ$, because $S$ keeps the ones with $n \ge 0$ and changes the sign of the others.

::: algorithm alg:rhpr-dominant (The dominant equation on the circle)
Input: the functions `a`, `b`, `f`, the coefficients `p` of the polynomial $Q$, and the number of points $n$, a power of 2. Output: the values of $\varphi$ at the $n$ points, and the index. This is the function `Dominant` of the package `examples/N24/rhp`.

```go file=examples/N24/rhp/rhp.go region=dominant
G := func(t complex128) complex128 { return (a(t) - b(t)) / (a(t) + b(t)) }
x := NewCanonical(G, n)
z := func(t complex128) complex128 { return (a(t) + b(t)) * x.Inside(t) }
c := Fourier(Sample(func(t complex128) complex128 { return f(t) / z(t) }, n))
phi := Sample(func(t complex128) complex128 {
    var q complex128
    for k := len(p) - 1; k >= 0; k-- {
        q = q*t + p[k]
    }
    s := Plus(c, t) + Minus(c, t) // S(f/Z)
    return (a(t)*f(t) - b(t)*z(t)*s + b(t)*z(t)*q) / (a(t)*a(t) - b(t)*b(t))
}, n)
return phi, x.Kappa
```
:::

We test it with $a(t) = e^t + t^2$, $b(t) = e^t - t^2$ and $f(t) = \frac{1}{3/2 + \operatorname{Re} t}$. Here $G(t) = t^2 e^{-t}$, so $\kappa = 2$, and there are two free constants. For $Q = 0$ and for $Q(t) = 1 - 2t$ we put the values of $\varphi$ for $n = 128$ into the equation. The quadrature rule of @alg:plem-singular computes $S\varphi$ from these values, without the Fourier coefficients. In both cases the largest error of the equation is smaller than $10^{-13}$.

## Three numbers with the name index

Three integers in this book have the name index, and they meet here.

- The *index of a curve* about a point is $n(\Gamma, z)$ of N5 (@def:cint-index). For a curve with the period $2\pi$ around 0 it is the winding number.
- The *index of the coefficient* $\kappa = \operatorname{wind} G$ of @def:rhpr-index. For a smooth $G$ it is the index of the closed curve $G \circ \gamma$ about 0.
- The [[fredholm-index|index of a Fredholm operator]] $\operatorname{ind} A = \dim \ker A - \dim \operatorname{coker} A$ (@def:fred-index).

@thm:rhpr-dominant says that the second and the third number are equal for $A = aI + bS$. The first two are defined by a curve, and the third one counts solutions. So we can count the solutions of an equation by looking at a picture of $G(\Gamma)$.

The sign depends on the place of $G$. On the left the operator is $aI + bS = (a + b)P_+ + (a - b)P_-$, and with $G = \frac{a - b}{a + b}$
$$ aI + bS = (a + b) \, (P_+ + G P_-) . $$ {#eq:rhpr-factor-operator}
So $G$ belongs to $P_-$, and the index is $+\operatorname{wind} G$. If the coefficient stands at $P_+$, as in $cP_+ + P_- = c \, (P_+ + \frac1c P_-)$, the index is $-\operatorname{wind} c$. Chapter 11 has the coefficient $c$ at this place, and its index has the minus sign.

The theorem counts Hölder continuous solutions. @thm:siec-solvability looks for solutions in $L^2(\Gamma)$ and adds the operator $K$. For $K = 0$ and Hölder continuous data both spaces give the same solutions, since each solution in $L^2(\Gamma)$ is then Hölder continuous (@prop:siec-regularity). The operator $K$ can change the dimension of the kernel and the number of conditions, but not their difference (@thm:siec-fredholm).

::: check chk:rhpr-dominant
1. Find $\kappa$ for $a(t) = t^2 + 1$ and $b(t) = t^2 - 1$ on the unit circle. How many conditions must $f$ satisfy?
2. Consider $t\varphi + S\varphi = f$ on the circle of radius $\frac12$ with the center 0. Is there a solution for each $f$, and is it unique?
3. Why is $a = b$ at a point of $\Gamma$ not allowed?
:::
