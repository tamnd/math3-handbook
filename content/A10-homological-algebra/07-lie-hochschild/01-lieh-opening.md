---
title: A product that moves
---

## Two algebras of small dimension

Let $k$ be a field. The algebra $k[x]/(x^2)$ has the basis $1, x$ and the one rule $x^2 = 0$. Replace the rule by $x^2 = t$ for a number $t \in k$. Call this algebra $A_t$. Its basis is again $1, x$. For $k = \mathbb{C}$ and $t \neq 0$ it is $\mathbb{C}[x]/((x - \sqrt{t})(x + \sqrt{t}))$, which is $\mathbb{C} \times \mathbb{C}$ by the Chinese remainder theorem. So the algebra changes at once when $t$ leaves $0$ (@fig:lieh-opening).

Try the same with the algebra $M_2(k)$ of $2 \times 2$ matrices. A new product near the old one has the form
$$ a \ast b = ab + t\,m_1(a, b) + t^2m_2(a, b) + \cdots , $$ {#eq:lieh-opening}
with bilinear maps $m_i$. The map $m_1$ has $4^3 = 64$ coefficients. But we shall see that every associative product of this form is the old one, written in other coordinates.

Work modulo $t^2$, so only $m_1$ matters. Compare the coefficients of $t$ in $(a \ast b) \ast c$ and $a \ast (b \ast c)$. They agree exactly when
$$ a\,m_1(b, c) - m_1(ab, c) + m_1(a, bc) - m_1(a, b)\,c = 0 \qquad \text{for all } a, b, c . $$ {#eq:lieh-opening-cocycle}
A change of coordinates $a \mapsto a + t\varphi(a)$ with a linear map $\varphi$ adds to $m_1$ the bilinear map
$$ (a, b) \mapsto a\,\varphi(b) - \varphi(ab) + \varphi(a)\,b . $$ {#eq:lieh-opening-coboundary}
So the products modulo $t^2$, up to a change of coordinates, are the solutions of the linear equations @eq:lieh-opening-cocycle modulo the maps @eq:lieh-opening-coboundary. This is a cohomology group. For $A = k[x]/(x^2)$ the product $x \ast x = t$ has $m_1(x, x) = 1$. A map @eq:lieh-opening-coboundary has at $(x, x)$ the value $2x\varphi(x) - \varphi(0)$, which is a multiple of $x$. So $m_1$ is not of this form.

The formula @eq:lieh-opening-cocycle looks like the cocycles of a group (Chapter 6), and Lie algebras have a third version. All three are groups $\operatorname{Ext}$ over a suitable ring.

::: check chk:lieh-opening
1. Derive @eq:lieh-opening-cocycle.
2. For which $t \in \mathbb{R}$ is the algebra $A_t$ over $\mathbb{R}$ a field?
3. Let $A = k$. Show that every bilinear $m_1$ has the form @eq:lieh-opening-coboundary.
:::
