---
title: Deformations
---

## Square zero extensions

Let $A$ be an algebra over $k$ and $M$ an $A$-bimodule. A **square zero extension** of $A$ by $M$ is an algebra $E$ with a surjective homomorphism $p\colon E \to A$, whose kernel is $M$ with $M \cdot M = 0$, such that $p(e)m = em$ and $mp(e) = me$ for $e \in E$ and $m \in M$. Equivalence is an isomorphism that is the identity on $M$ and on $A$. The extension *splits* when a homomorphism of algebras $s\colon A \to E$ has $ps = 1$.

::: theorem thm:lieh-square-zero (Square zero extensions and $HH^2$) {lean="none: the statement uses Hochschild cohomology, which Mathlib does not have"}
Choose a linear section $s$ of $p$ and put $f(a, b) = s(a)s(b) - s(ab) \in M$. The map $E \mapsto [f]$ is a bijection from the equivalence classes of square zero extensions of $A$ by $M$ to $HH^2(A, M)$. An extension splits exactly when its class is $0$.
:::

::: proof
For a bilinear $f\colon A \times A \to M$ take on $M \oplus A$ the product
$$ (m, a)(n, b) = (mb + an + f(a, b), \, ab) . $$ {#eq:lieh-product}
In $\big((m, a)(n, b)\big)(l, c) - (m, a)\big((n, b)(l, c)\big)$ the terms with $m, n, l$ cancel, and what is left in $M$ is
$$ f(a, b)c + f(ab, c) - a f(b, c) - f(a, bc) = -(bf)(a, b, c) . $$ {#eq:lieh-associator}
So the product is associative exactly when $bf = 0$. In this case $bf = 0$ at $(1, 1, a)$ and $(a, 1, 1)$ gives $f(1, a) = f(1, 1)a$ and $f(a, 1) = af(1, 1)$, so $(-f(1, 1), 1)$ is an identity element. Hence we have a square zero extension $E_f$.

The rest is as in @thm:lieh-extensions. A section $s$ gives an isomorphism of $E$ with $E_f$. Another section $s + h$ gives
$$ f'(a, b) = f(a, b) + a h(b) - h(ab) + h(a) b , $$
since $h(a)h(b) = 0$. This is $f + bh$. Two extensions with $f' = f + bh$ are equivalent. The extension splits exactly when $f = 0$ for some section, because then $s(1)$ is the identity element $(0, 1)$ of $E_0$.
:::

## Products that depend on a parameter

::: definition def:lieh-deformation (Deformation) {lean="none: Mathlib has no first order deformations of an algebra"}
A **first order deformation** of $A$ is an associative product on $A[t]/(t^2) = A \oplus At$ that is bilinear over $k[t]/(t^2)$ and is the product of $A$ modulo $t$. Two of them are *equivalent* when a $k[t]/(t^2)$-linear bijection $A[t]/(t^2) \to A[t]/(t^2)$ that is the identity modulo $t$ carries one product to the other. In the same way a *formal deformation* is a product on the power series $A[[t]]$ over $k[[t]]$.
:::

A bilinear product over $k[t]/(t^2)$ is known by its values on $A$. They are $a \ast b = ab + t\,m_1(a, b)$, as in @eq:lieh-opening.

::: theorem thm:lieh-deformation (First order deformations and $HH^2$) {lean="none: the statement uses Hochschild cohomology, which Mathlib does not have"}
The map that takes $\ast$ to the class of $m_1$ is a bijection from the equivalence classes of first order deformations of $A$ to $HH^2(A)$.
:::

::: proof
By @eq:lieh-opening-cocycle the product is associative exactly when $bm_1 = 0$. An equivalence has the form $\varphi(a) = a + t\varphi_1(a)$ with a linear map $\varphi_1\colon A \to A$. Let $\varphi$ carry the product with $m_1'$ to the one with $m_1$. The coefficient of $t$ in $\varphi(a \ast' b) = \varphi(a) \ast \varphi(b)$ gives
$$ m_1'(a, b) + \varphi_1(ab) = m_1(a, b) + a\varphi_1(b) + \varphi_1(a)b , $$ {#eq:lieh-equivalence}
that is, $m_1' = m_1 + b\varphi_1$ with the differential $b$.
:::

::: example ex:lieh-opening-answer (The opening question)
For $A = k[x]/(x^2)$ let $\ast$ be the product with $x \ast x = t$. The opening showed that its $m_1$ is not a coboundary. So its class in $HH^2(A)$ is not $0$. @fig:lieh-table shows the tables of the algebras. For $A = M_2(k)$ we have $HH^2(A) = 0$ by @thm:lieh-separable and @ex:lieh-separable. So every first order deformation of $M_2(k)$ is equivalent to the one with $m_1 = 0$.
:::

::: figure fig:lieh-table {fig=a10-lieh-table width=0.95}
The multiplication tables of $k[x]/(x^2)$, of its deformation with $x^2 = t$, and of $k \times k$ in the basis $1$ and $x = (1, -1)$, for $2 \neq 0$ in $k$.
:::

## Obstructions

Suppose that a product $\ast$ on $A[t]/(t^{n+1})$ is associative, with the maps $m_1, \dots, m_n$. Read the same formula modulo $t^{n+2}$. The *associator* $(a \ast b) \ast c - a \ast (b \ast c)$ is then $t^{n+1}o(a, b, c)$ with
$$ o(a, b, c) = \sum_{i=1}^{n} \big( m_i(m_{n+1-i}(a, b), c) - m_i(a, m_{n+1-i}(b, c)) \big) . $$ {#eq:lieh-obstruction}

::: theorem thm:lieh-obstruction (The obstruction class) {lean="none: the statement uses Hochschild cohomology, which Mathlib does not have"}
The map $o$ is a cocycle in $C^3(A, A)$. A bilinear map $m_{n+1}$ makes $\ast + t^{n+1}m_{n+1}$ associative modulo $t^{n+2}$ exactly when $bm_{n+1} = o$. So the deformation extends to $A[t]/(t^{n+2})$ exactly when the **obstruction class** $[o] \in HH^3(A)$ is $0$.
:::

::: proof
Write $\operatorname{as}(a, b, c) = (a \ast b) \ast c - a \ast (b \ast c)$. For every bilinear product
$$ \begin{aligned} & a \ast \operatorname{as}(b, c, d) - \operatorname{as}(a \ast b, c, d) + \operatorname{as}(a, b \ast c, d) \\ & \quad - \operatorname{as}(a, b, c \ast d) + \operatorname{as}(a, b, c) \ast d = 0 , \end{aligned} $$ {#eq:lieh-pentagon}
since each of the five products of $a, b, c, d$ comes twice, with opposite signs (@fig:lieh-associativity). Here $\operatorname{as} = t^{n+1}o$ and $t^{n+2} = 0$. So in @eq:lieh-pentagon only the product of $A$ counts, and the left side is $t^{n+1}(bo)(a, b, c, d)$. Hence $bo = 0$. By @eq:lieh-associator with $f = m_{n+1}$ the new term changes the associator by $-t^{n+1}bm_{n+1}$.
:::

::: figure fig:lieh-associativity {fig=a10-lieh-associativity width=0.85}
The five products of four elements. Each side of the pentagon is one use of the associative law, and its label is the associator that measures the failure. The sum around the pentagon, with signs, is @eq:lieh-pentagon.
:::

::: corollary cor:lieh-rigid (Rigid algebras) {lean="none: the statement uses Hochschild cohomology, which Mathlib does not have"}
If $HH^2(A) = 0$, then every formal deformation of $A$ is equivalent to the product of $A[[t]]$ with all $m_i = 0$. If $HH^3(A) = 0$, then every first order deformation extends to a formal deformation.
:::

::: proof
The second claim follows from @thm:lieh-obstruction, one power of $t$ after the other. For the first one let $m_1 = \dots = m_{n-1} = 0$. The coefficient of $t^n$ in the associative law gives $bm_n = 0$, so $m_n = b\psi$ for a linear map $\psi$. As in @eq:lieh-equivalence, the bijection $a \mapsto a + t^n\psi(a)$ carries the product to one with $m_1 = \dots = m_n = 0$. In the composite of these bijections for $n = 1, 2, \dots$ only finitely many matter for each coefficient, so the composite exists.
:::

So $M_2(k)$ does not move, and no separable algebra does.

## Wedderburn's principal theorem

Let $A$ have finite dimension over $k$, with the Jacobson radical $J = \operatorname{rad} A$. Then $J$ is nilpotent (@thm:jrad-artinian-nilpotent), and $A/J$ is semisimple.

::: theorem thm:lieh-wedderburn (Wedderburn's principal theorem) {lean="none: the proof needs Wedderburn's principal theorem, which Mathlib does not have"}
Let $A$ be an algebra of finite dimension with $A/J$ separable. Then $A$ has a subalgebra $S$ with $A = S \oplus J$ as vector spaces. So $S \cong A/J$.
:::

::: proof
Put $S_0 = A/J$. We find homomorphisms of algebras $\sigma_n\colon S_0 \to A/J^n$ that are the identity modulo $J$. Take $\sigma_1 = 1$. Let $\sigma_n$ be given with $n \geq 1$, and put
$$ E = \{(e, x) \in A/J^{n+1} \times S_0 : e \text{ and } \sigma_n(x) \text{ agree in } A/J^n\} . $$
The projection $E \to S_0$ is surjective. Its kernel is $M = J^n/J^{n+1}$, and $M \cdot M = 0$ since $2n \geq n + 1$. So $E$ is a square zero extension of $S_0$. As $S_0$ is separable, $HH^2(S_0, M) = 0$, and $E$ splits by @thm:lieh-square-zero. The splitting $S_0 \to E$ followed by $E \to A/J^{n+1}$ is $\sigma_{n+1}$ (@fig:lieh-wedderburn).

For $J^n = 0$ we have $\sigma_n\colon S_0 \to A$ with $\pi\sigma_n = 1$, where $\pi\colon A \to A/J$. Take $S = \sigma_n(S_0)$.
:::

::: figure fig:lieh-wedderburn {fig=a10-lieh-wedderburn width=0.9}
The lift of $A/J$ through the powers of the radical. Each step to the right has the kernel $J^n/J^{n+1}$ of square $0$. The obstruction to the next dashed arrow is a class in $HH^2(A/J, J^n/J^{n+1})$, and this group is $0$.
:::

::: example ex:lieh-wedderburn (A choice, and a failure)
1. In the algebra of upper triangular $2 \times 2$ matrices $J = kE_{12}$. For each $c \in k$ the elements $1$ and $E_{11} + cE_{12}$ span a subalgebra $S_c \cong k \times k$ with $A = S_c \oplus J$. So $S$ is not unique.
2. Let $k$ have characteristic $p$, let $t \in k$ have no root of degree $p$ in $k$, and take $A = k[x]/((x^p - t)^2)$. Here $J = (x^p - t)$, and $A/J$ is the field $K$ of @ex:lieh-separable. A subalgebra $S \cong K$ with $A = S \oplus J$ has an element $y = x + (x^p - t)g$ with $y^p = t$. But $y^p = x^p + (x^p - t)^pg^p = x^p$, since $p \geq 2$. As $x^p \neq t$ in $A$, there is no such $S$.
:::

::: check chk:lieh-deformation
1. Show that $A \oplus M$ with $f = 0$ is an algebra with an identity element.
2. Let $m_1$ be a cocycle with $m_1(m_1(a, b), c) = m_1(a, m_1(b, c))$ for all $a, b, c$. Which deformation of $A$ does it give?
3. Find all first order deformations of $k$ up to equivalence.
:::
