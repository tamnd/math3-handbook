---
title: From products to equations
---

## Division

Let $P(z) = \sum_{|\alpha| \le m} a_\alpha z^\alpha$ be a polynomial in $z \in \mathbb{C}^n$ with complex coefficients, and let $P(\partial) = \sum_{|\alpha| \le m} a_\alpha \partial^\alpha$ be the operator with these coefficients. A wave $e^{2\pi i x \cdot \xi}$ is an eigenfunction of each derivative, and $P(\partial) e^{2\pi i x \cdot \xi} = P(2\pi i \xi) \, e^{2\pi i x \cdot \xi}$. By @prop:tdis-rules the transform turns the operator into a product:
$$ \widehat{P(\partial) u}(\xi) = P(2\pi i \xi) \, \hat u(\xi) \qquad \text{for } u \in \mathcal{S}'(\mathbb{R}^n) . $$ {#eq:pfs-symbol}
We call the function $P(2\pi i \xi)$ the *symbol* of $P(\partial)$. So the equation $P(\partial)u = f$ becomes the division $\hat u = \hat f / P(2\pi i \xi)$. Two things can go wrong.

First, the symbol can have real zeros. For the Laplacian it is $-4\pi^2|\xi|^2$, with one zero. For the wave operator $\partial_t^2 - \Delta$ and the dual variables $(\xi, \tau)$ it is $4\pi^2(|\xi|^2 - \tau^2)$, which vanishes on a cone. Near a zero the reciprocal can fail to be integrable, and then it is not a distribution by itself.

Second, the solution can grow. The transform of $u$ exists only for tempered $u$. The equation $u' - u = 0$ on the line has the solutions $ce^x$, and for $c \ne 0$ the transform does not see them. In the time $t$ the heat equation gives the factor $e^{-4\pi^2 t|\xi|^2}$, which is small for $t > 0$. For $t < 0$ it grows faster than each power of $|\xi|$, and it takes most functions out of $\mathcal{S}'(\mathbb{R}^n)$.

For heat and waves we avoid the zeros: we transform in $x$ only and solve an ordinary equation in $t$. For the general operator we move the integration away from the zeros in @sec:pfs-malgrange.

## Fundamental solutions and their signs

A [[fundamental-solution|fundamental solution]] of $P(\partial)$ is an $E \in \mathcal{D}'(\mathbb{R}^n)$ with $P(\partial)E = \delta$ (@def:lcvx-fundamental). For $f \in C_c^\infty(\mathbb{R}^n)$ the function $E * f$ is smooth and solves $P(\partial)(E * f) = f$ (@prop:lcvx-solve). If $E$ is tempered, then $P(2\pi i \xi) \hat E = 1$.

The sign depends on the operator. The volumes choose different ones for the Laplacian:

| Volume | Operator | Fundamental solution in $\mathbb{R}^3$ | In $\mathbb{R}^2$ |
| --- | --- | --- | --- |
| N7 | $\Delta$ | $-\frac{1}{4\pi|x|}$ | $\frac{1}{2\pi} \log|x|$ |
| N8 and N9 | $-\Delta$ | $\Phi(x) = \frac{1}{4\pi|x|}$ | $\Phi(x) = -\frac{1}{2\pi} \log|x|$ |

In this chapter $\Phi$ always belongs to $-\Delta$, so $-\Delta\Phi = \delta$. For evolution equations we take the operators $\partial_t - \Delta$ and $\partial_t^2 - \Delta$, for which the solutions are positive.

::: example ex:pfs-oscillator (The operator with two zeros)
Let $P(\partial) = \frac{d^2}{dx^2} + 1$ on the line. The symbol $1 - 4\pi^2\xi^2$ vanishes at $\xi = \pm\frac{1}{2\pi}$, and $\frac{1}{1 - 4\pi^2\xi^2}$ is not integrable there. An ordinary equation helps. Let $H$ be the indicator of $(0, \infty)$ and $E = H(x) \sin x$. Then $E' = H(x) \cos x$, since $\sin 0 = 0$, and $E'' = \delta - H(x) \sin x$, since $\cos 0 = 1$. So $E'' + E = \delta$.

Physically, $E$ is the motion of an oscillator that rests until a unit push at the time $0$. The solution without a past is not the only one. We may add $a \cos x + b \sin x$, and $\frac12 \sin|x| = E - \frac12 \sin x$ is even.
:::

## A lemma on testing

To use $P(\partial)E = \delta$ on other distributions we need test functions of the form $P(-\partial)\psi$. The operator $P(-\partial) = \sum a_\alpha (-1)^{|\alpha|} \partial^\alpha$ is the transpose of $P(\partial)$: we have $\langle P(\partial)u, \varphi \rangle = \langle u, P(-\partial)\varphi \rangle$. The *support* of $u$ is the complement of the largest open set on which $u$ is $0$.

::: lemma lem:pfs-testing (Testing with a shifted function)
Let $F \in \mathcal{D}'(\mathbb{R}^n)$ and $\varphi \in C_c^\infty(\mathbb{R}^n)$, and put $\psi(y) = \langle F, \varphi(y + \cdot) \rangle$ for $y \in \mathbb{R}^n$.

1. The function $\psi$ is smooth, and $P(-\partial)\psi(y) = \langle P(\partial)F, \varphi(y + \cdot) \rangle$. If $P(\partial)F = \delta$, then $P(-\partial)\psi = \varphi$.
2. The support of $\psi$ lies in the closed set $\{ a - b : a \in \operatorname{supp} \varphi, \ b \in \operatorname{supp} F \}$.
:::

::: proof
*Part 1.* Let $\check F$ be the reflected distribution, $\langle \check F, \chi \rangle = \langle F, \chi(-\cdot) \rangle$. Then $\psi(y) = \langle \check F, \varphi(y - \cdot) \rangle = (\check F * \varphi)(y)$. By @prop:lcvx-solve this is smooth, and each derivative may be put on $\varphi$. So $P(-\partial)\psi(y) = \langle F, (P(-\partial)\varphi)(y + \cdot) \rangle$, which is $\langle P(\partial)F, \varphi(y + \cdot) \rangle$. For $P(\partial)F = \delta$ this is $\varphi(y)$.

*Part 2.* The support of $\varphi(y + \cdot)$ is $\operatorname{supp} \varphi - y$. If it does not meet $\operatorname{supp} F$, then $\psi(y) = 0$. If it does, then $y = a - b$ with $a \in \operatorname{supp} \varphi$ and $b \in \operatorname{supp} F$. The set of these differences is closed, because $\operatorname{supp} \varphi$ is compact: from $a_j - b_j \to y$ and $a_j \to a$ for a subsequence follows $b_j \to a - y \in \operatorname{supp} F$.
:::

::: check chk:pfs-opening
1. For which real $q$ does the symbol of $-\Delta + q$ on $\mathbb{R}^n$ have no real zero?
2. Let $E$ be the fundamental solution of $\frac{d^2}{dx^2} + 1$ in @ex:pfs-oscillator. Which $u = E * f$ do we get for $f = \mathbf{1}_{[0, \pi]}$ at $x > \pi$?
3. $E$ is a fundamental solution of $P(\partial)$. Give one of $3P(\partial)$, and one of $P(-\partial)$.
:::
