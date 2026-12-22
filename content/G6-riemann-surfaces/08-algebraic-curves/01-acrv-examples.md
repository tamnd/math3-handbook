---
title: Three curves
---

The volume has met three compact surfaces again and again: a torus, the surface $y^2 = x^5 - 1$ and the Klein quartic. Each of them is a curve given by polynomials. We collect what is known about them, and ask how special they are.

::: example ex:acrv-torus (A torus as a cubic)
Let $X = \mathbb{C}/\Lambda$. By @prop:divl-torus-cubic the map $(\wp : \wp' : 1)$ embeds $X$ in $\mathbb{P}^2$ with the image $Y^2 Z = 4 X^3 - g_2 X Z^2 - g_3 Z^3$. By @thm:ell-rational-in-wp every meromorphic function on $X$ is a rational expression in $\wp$ and $\wp'$. The equation itself comes from a count. The seven functions
$$ 1, \ \wp, \ \wp', \ \wp^2, \ \wp \wp', \ \wp^3, \ \wp'^2 $$ {#eq:acrv-seven}
have poles of order at most $6$ at $0$ and no others. They lie in $L(6 [0])$, which has dimension $6$ by @prop:divl-torus-spaces. So they satisfy a linear relation, and this relation is the cubic equation.
:::

::: example ex:acrv-genus-two (A surface of genus 2)
Let $X$ be the compact surface of $y^2 = x^5 - 1$, with the second chart $v^2 = u - u^6$ of @eq:rsurf-second-chart, where $u = 1/x$ and $v = y/x^3$. At $\infty$ the functions $x$ and $y$ have poles of the orders $2$ and $5$. The ten functions
$$ 1, \ x, \ x^2, \ y, \ x^3, \ xy, \ x^4, \ x^2 y, \ x^5, \ y^2 $$ {#eq:acrv-ten}
lie in $L(10 \infty)$, which has dimension $9$ by @prop:divl-hyperelliptic-basis. Again there is a linear relation, $y^2 - x^5 + 1 = 0$. The projective closure of the curve in $\mathbb{P}^2$ is singular at its point at infinity. But $(1 : x : x^2 : y)$ embeds $X$ in $\mathbb{P}^3$ (@ex:divl-genus-two-map).
:::

::: example ex:acrv-klein (The Klein quartic)
The curve $x^3 y + y^3 z + z^3 x = 0$ in $\mathbb{P}^2$ is smooth (@prop:rsurf-fermat-klein-smooth) and connected of genus $3$ (@prop:brc-plane-curve-genus). Here the surface is given as a projective curve from the start. With $z = 1$ the equation $y^3 + x^3 y + x = 0$ has degree $3$ in $y$, so the function $x$ has degree $3$.
:::

In all three cases we began with functions or an equation. An abstract compact Riemann surface $X$ has only its charts. This chapter proves that it is still a curve in some $\mathbb{P}^n$, the set of the common zeros of polynomials. The proof has two parts. Section 8.3 embeds $X$ by the functions in $L(D)$ for a divisor $D$ of large degree. Section 8.4 finds enough polynomials that vanish on the image. The tool for the second part is the algebra of Section 8.2: any two meromorphic functions on $X$ satisfy a polynomial equation. The same algebra shows in Section 8.5 that the field of the meromorphic functions determines $X$.

::: check chk:acrv-examples
1. In @eq:acrv-seven, find the pole order of each function, and check that the orders $0, 2, 3, 4, 5, 6$ all occur.
2. In @eq:acrv-ten, which two functions have the same pole order?
3. For the Klein quartic with $z = 1$, find the degree of the function $y$.
:::
