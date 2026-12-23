---
title: The Weyl integration formula
---

A class function on $G$ is determined by its values on $T$. So its integral over $G$ must be an integral over $T$. But a point $t$ of $T$ stands for its whole conjugacy class, and the classes have different sizes. The map
$$ q \colon G/T \times T \to G , \qquad q(gT, t) = gtg^{-1} , $$
of @eq:mtor-q tells us the size.

## The weight function

For $t \in T$ let
$$ J(t) = \prod_{\alpha \in \Phi^+} |1 - e^{-\alpha}(t)|^2 = \prod_{\alpha \in \Phi} (1 - e^{\alpha}(t)) . $$ {#eq:wint-density}
The two products agree, because $\overline{e^\alpha(t)} = e^{-\alpha}(t)$. By @lem:mtor-regular $J(t) = 0$ exactly if $t$ is singular. We need the total mass of $J$, and for it the denominator identity of A9.

::: lemma lem:wint-denominator (The denominator on the torus)
For $w \in W$ let $\det(w) = \pm1$ be the determinant of $w$ on $i\mathfrak{t}$. Then $w\rho - \rho$ is a sum of roots, so it is in $X^*(T)$, and
$$ \prod_{\alpha \in \Phi^+} (1 - e^{-\alpha}) = \sum_{w \in W} \det(w)\, e^{w\rho - \rho} \quad \text{on } T , \qquad \int_T J(t) \, dt = |W| . $$ {#eq:wint-denominator}
:::

::: proof
If $\Phi$ is empty, all terms are $1$. Otherwise we use @prop:mtor-roots-a9 and @thm:mtor-weyl-roots to go to the root system of A9. The reflection $s_i$ of $\alpha_i$ takes $\alpha_i$ to $-\alpha_i$ and permutes the other positive roots (@lem:wgrp-simple-permutes). So $s_i\rho = \rho - \alpha_i$, and hence $\rho(\alpha_i^\vee) = 1$. The $s_i$ generate $W$, and $W$ permutes the roots, so $w\rho - \rho$ is a sum of roots for each $w$.

The first equation is @prop:wchf-denominator, multiplied by $e^{-\rho}$. The sign $\varepsilon(w)$ of A9 is $\det(w)$, because each reflection has the determinant $-1$. After the multiplication both sides are combinations of $e^\beta$ with $\beta$ in the root lattice $\mathbb{Z}\Phi \subseteq X^*(T)$. The rule that takes $e^\beta$ to the function $e^\beta$ on $T$ keeps sums and products, so the equation holds for functions on $T$.

Let $H_\rho \in i\mathfrak{t}$ be the element with $(H_\rho, H) = \rho(H)$, for the scalar product @eq:mtor-form. As $\rho(\alpha_i^\vee) > 0$ for all $i$, it lies in the chamber $C$, so only $w = e$ fixes $\rho$ (@thm:mtor-weyl-roots). So the $|W|$ weights $w\rho - \rho$ are different. For different weights $\mu, \nu$ the mean of $e^\mu\overline{e^\nu} = e^{\mu - \nu}$ over $T$ is $0$, and for $\mu = \nu$ it is $1$. So the mean of the square of the absolute value of the sum is $|W|$, and this square is $J$.
:::

## The formula

The group $G$ acts on $G/T$. Let $d(gT)$ be the measure on $G/T$ that is the image of $dg$ under $G \to G/T$. It is invariant and has the total mass $1$, and
$$ \int_{G/T} F(gT) \, d(gT) = \int_G F(gT) \, dg . $$ {#eq:wint-quotient}

::: theorem thm:wint-integration (Weyl integration formula)
Let $G$ be a compact connected Lie group with a maximal torus $T$. For each continuous function $f \colon G \to \mathbb{C}$
$$ \int_G f(x) \, dx = \frac{1}{|W|}\int_T \Big( \int_{G/T} f(gtg^{-1}) \, d(gT) \Big) \prod_{\alpha \in \Phi^+} |1 - e^{-\alpha}(t)|^2 \, dt . $$ {#eq:wint-integration}
The formula also holds for each Borel function $f \ge 0$, and for each $f \in L^1(G)$. If $f$ is a class function, then
$$ \int_G f(x) \, dx = \frac{1}{|W|}\int_T f(t)\, J(t) \, dt . $$ {#eq:wint-class}
:::

This is the **Weyl integration formula**.

::: proof
If $G = T$, then both sides are $\int_T f(t) \, dt$. So let $T \ne G$.

*Forms.* We use the splitting $\mathfrak{g} = \mathfrak{m} \oplus \mathfrak{t}$ and the orientations of the proof of @thm:mtor-conjugacy. Choose a volume element on $\mathfrak{m}$ and one on $\mathfrak{t}$ for these orientations, and their product on $\mathfrak{g}$. Left translations make them into invariant forms of the highest degree: $\omega_G$ on $G$, $\omega_T$ on $T$, and $\omega_{G/T}$ on $G/T$. The last one is well defined, because $\operatorname{Ad}(s)|_{\mathfrak{m}}$ has the determinant $1$ for $s \in T$. Integration against each form gives an invariant measure, and all three total masses are positive. On $G$ and on $T$ these measures are multiples of the Haar measures. On $G/T$ let $\nu$ be an invariant measure of total mass $1$. For continuous $F$ and each $g \in G$ we have $\int F(gx) \, d\nu(x) = \int F \, d\nu$. We take the mean over $g$ and exchange the integrals. For each $x$ the mean of $F(gx)$ is $\int_G F(gT) \, dg$, so $\nu = d(gT)$.

*The Jacobian.* By @eq:mtor-jacobian the pullback $q^*\omega_G$ is the product of $\omega_{G/T}$ and $\omega_T$ times the determinant of $\operatorname{Ad}(t^{-1}) - 1$ on $\mathfrak{m}$. We compute it on $\mathfrak{m}_{\mathbb{C}}$. This space is invariant under $T$ and a complement of $\mathfrak{t}_{\mathbb{C}}$, so it is the sum of the $\mathfrak{g}_\alpha$ (@eq:mtor-root-spaces). They have the dimension $1$ (@prop:mtor-roots-a9), and $\operatorname{Ad}(t^{-1})$ acts on $\mathfrak{g}_\alpha$ by $e^{-\alpha}(t)$. So the determinant is
$$ \prod_{\alpha \in \Phi} (e^{-\alpha}(t) - 1) = \prod_{\alpha \in \Phi^+} |e^{-\alpha}(t) - 1|^2 = J(t) . $$

*The degree.* Let $f$ be smooth. The degree of $q$ is $|W|$ (@eq:mtor-degree), so the integral of $q^*(f\omega_G)$ is $|W|$ times the integral of $f\omega_G$ (@def:drc-degree). With one constant $c > 0$, which collects the three total masses, this says
$$ |W|\int_G f(x) \, dx = c\int_T\int_{G/T} f(gtg^{-1})\, J(t) \, d(gT) \, dt . $$
For $f = 1$ the right side is $c|W|$ by @lem:wint-denominator, so $c = 1$. Each continuous function is a uniform limit of smooth functions, and both sides change little when $f$ changes little. So the formula holds for continuous $f$.

*Borel functions.* The right side of @eq:wint-integration is the integral of $f$ for a finite Borel measure on $G$, namely the image under $q$ of the measure $|W|^{-1}J(t) \, d(gT) \, dt$. It has the same integrals of continuous functions as the Haar measure. So the two measures agree (@thm:rmk-riesz), and the formula holds for Borel functions $f \ge 0$ and for integrable $f$.

*Class functions.* If $f$ is a class function, then $f(gtg^{-1}) = f(t)$, and the inner integral is $f(t)$.
:::

Take for $f$ the function that is $1$ at the singular elements and $0$ elsewhere. On $T$ it is $0$ where $J \ne 0$. So the singular elements have measure $0$, in accordance with @prop:mtor-singular-codimension.

::: example ex:wint-so3 (Rotations and unit quaternions)
*$SO(3)$.* Let $T$ consist of the turns $R(\theta)$ about the $z$-axis. By @ex:mtor-coroots the roots are $\pm\alpha$ with $e^\alpha(R(\theta)) = e^{i\theta}$. So $J = |1 - e^{-i\theta}|^2 = 2 - 2\cos\theta$, and $|W| = 2$. For a class function
$$ \int_{SO(3)} f = \frac12 \int_{-\pi}^{\pi} f(R(\theta))\,(2 - 2\cos\theta) \, \frac{d\theta}{2\pi} = \int_0^\pi f(R(\theta))\, \frac{1 - \cos\theta}{\pi} \, d\theta , $$
because $R(\theta)$ and $R(-\theta)$ are conjugate. This is the density of the angle in @eq:lhaa-angle.

*$SU(2)$.* Here $e^\alpha(d(t)) = e^{2it}$, so $J = |1 - e^{-2it}|^2 = 4\sin^2t$. We get the density $\frac2\pi\sin^2t$ on $[0, \pi]$, as in @thm:sutw-integration.
:::

## The eigenvalues of a random unitary matrix

::: corollary cor:wint-eigenvalues (Eigenvalues of a random unitary matrix)
Let $f$ be a continuous function on $U(1)^n$ that does not change when its arguments are permuted. For $g \in U(n)$ let $f(g)$ be its value at the eigenvalues of $g$, with multiplicity. Then
$$ \int_{U(n)} f(g) \, dg = \frac{1}{n!\,(2\pi)^n}\int_{[0, 2\pi]^n} f(e^{i\theta_1}, \dots, e^{i\theta_n}) \prod_{j<k} |e^{i\theta_j} - e^{i\theta_k}|^2 \, d\theta_1 \cdots d\theta_n . $$ {#eq:wint-eigenvalues}
:::

::: proof
Let $T$ be the diagonal torus. The function $f$ on $T$ is continuous and $W = S_n$ keeps it, so by @cor:mtor-classes it extends to one continuous class function, and this is $f(g)$. The positive roots are $\theta_j - \theta_k$ with $j < k$, and $|1 - e^{-i(\theta_j - \theta_k)}| = |e^{i\theta_j} - e^{i\theta_k}|$. Now use @eq:wint-class with $|W| = n!$.
:::

So the angles $(\theta_1, \dots, \theta_n)$, in a random order, have the density $\frac{1}{n!(2\pi)^n}\prod_{j<k} |e^{i\theta_j} - e^{i\theta_k}|^2$. For $n = 2$ this is $\frac{1}{4\pi^2}(1 - \cos(\theta_1 - \theta_2))$, see @fig:wint-density.

::: figure fig:wint-density {fig=g12-wint-density width=0.72}
The density of the two angles of a random matrix of $U(2)$, on the square $[0, 2\pi]^2$ whose opposite sides are glued. Dark means a large density. It is $0$ on the diagonal $\theta_1 = \theta_2$ and largest for $\theta_1 = \theta_2 \pm \pi$. The points are the angles of $400$ random matrices, each with its two angles in a random order.
:::

How often are the two eigenvalues close? Let $0 < \varepsilon < \pi$. The angle $\psi$ between them has the density $\frac{1}{2\pi}(1 - \cos\psi)$ on $[-\pi, \pi]$. So the probability that $|\psi| < \varepsilon$ is $\frac1\pi(\varepsilon - \sin\varepsilon)$, which is about $\frac{\varepsilon^3}{6\pi}$ for a small $\varepsilon$. For two independent points it is $\frac\varepsilon\pi$. One says that the eigenvalues repel each other. With many eigenvalues we can see this in one picture (@fig:wint-spacing).

::: figure fig:wint-spacing {fig=g12-wint-spacing width=0.95}
Left: the $20$ eigenvalues of one random matrix of $U(20)$. Right: $20$ independent random points. The independent points form groups and leave holes. The eigenvalues are spread more evenly.
:::

::: pitfall pit:wint-weight (Two factors that are easy to forget)
If you leave out $J$, you get the mean over $T$ and not over $G$. For $U(2)$ the mean of $|\operatorname{tr} t|^2$ over $T$ is $2$, but over $G$ it is $1$. If you leave out $\frac{1}{|W|}$, then the function $1$ has the mean $|W|$. Test each formula of this kind with $f = 1$ first.
:::

::: check chk:wint-integration
1. Write $J$ for $SU(3)$ with the angles $\theta_1, \theta_2, \theta_3$ and $\theta_1 + \theta_2 + \theta_3 = 0$.
2. Compute the mean of $|\operatorname{tr} g|^4$ over $U(2)$ from the density of $\psi$.
3. What does @thm:wint-integration say if $G$ is a torus?
:::
