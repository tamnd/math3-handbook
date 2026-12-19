---
title: Exercises
---

::: exercise exr:mord-two-heights {level=1}
Compute $H$ and $h$ for $-\tfrac32$ and for $\tfrac{129}{100}$.
:::

::: exercise exr:mord-count-three {level=1}
List the rational numbers $x$ with $H(x) \leq 3$. How many are there, and how does the number compare with the bound in the proof of @prop:mord-finite-height?
:::

::: exercise exr:mord-rank-x3-plus-1 {level=1}
Euler showed that the six points of @prop:glaw-e1-z6 are all of $E(\mathbb{Q})$ for $y^2 = x^3 + 1$. Find the rank and the torsion subgroup, and check that $[E(\mathbb{Q}) : 2E(\mathbb{Q})] = 2^r\,|E(\mathbb{Q})[2]|$.
:::

::: exercise exr:mord-model-heights {level=1}
The change $X = 4x$, $Y = 8y + 4$ takes $y^2 + y = x^3 - x$ to $Y^2 = X^3 - 16X + 16$. Compute $H(x)$ and $H(X)$ for $5P = (\tfrac14, -\tfrac58)$ and $7P = (-\tfrac59, \tfrac{8}{27})$. Then prove $H(x)/4 \leq H(4x) \leq 4H(x)$ for every rational $x$.
:::

::: exercise exr:mord-torsion-height-zero {level=1}
On $y^2 = x^3 + 1$ let $P = (2, 3)$. Compute $h(2^nP)/4^n$ for $n = 0, 1, 2, 3$, and explain the limit by @prop:mord-canonical-quadratic.
:::

::: exercise exr:mord-lean-doubling {level=1 lean=true}
On $y^2 = x^3 - 2$ the tangent at $P = (3, 5)$ has slope $3x^2/(2y)$. In Lean, prove by `norm_num` over $\mathbb{Q}$ that this slope is $\tfrac{27}{10}$, that $(\tfrac{27}{10})^2 - 2 \cdot 3 = \tfrac{129}{100}$, and that $(\tfrac{129}{100}, -\tfrac{383}{1000})$ lies on the curve.
:::

::: exercise exr:mord-alpha-x3-minus-x {level=2}
Find the image of $\alpha$ on $y^2 = x^3 - x$. Which candidates of @prop:mord-alpha-image occur?
:::

::: exercise exr:mord-double-three-five {level=2}
On $y^2 = x^3 - 2$ let $P = (3, 5)$. Compute $h(2P) - 4h(P)$ and $h(4P) - 4h(2P)$ with $\Phi$ and $\Psi$ of @ex:mord-double-three-five, and compare them with $\kappa'' = \log 17$.
:::

::: exercise exr:mord-x3-plus-1-mod-2 {level=2}
Compute $E(\mathbb{Q})/2E(\mathbb{Q})$ for $y^2 = x^3 + 1$ by 2-isogeny, without Euler's theorem. (a) Move the point $(-1, 0)$ to $(0, 0)$, and find $a$, $b$ and $\bar{E}$. (b) Show $\alpha(\Gamma) = \{1, 3\}$. (c) Show $\bar{\alpha}(\bar{\Gamma}) = \{1, -3\}$; for the class $-1$, reduce @eq:mord-quartic modulo 3. (d) Find $[\Gamma : 2\Gamma]$ and $r$.
:::

::: exercise exr:mord-x3-minus-x-rank {level=2}
Show that $y^2 = x^3 - x$ has rank 0 with @prop:mord-index-formula, and find $[\Gamma : 2\Gamma]$.
:::

::: exercise exr:mord-x3-plus-x-rank {level=2}
Show that $y^2 = x^3 + x$ has rank 0. Here $\alpha$ is small and $\bar{\alpha}$ is as large as it can be.
:::

::: exercise exr:mord-canonical-37a {level=2 compute=true}
Run @alg:mord-canonical for $P = (0, 0)$ on $y^2 + y = x^3 - x$ with $n \leq 12$. Give $\hat{h}(P)$ to four digits, and say from which $n$ on the first four digits no longer change.
:::

::: exercise exr:mord-descent-m {level=3}
Let $m \geq 2$, and replace (c) and (d) of @thm:mord-descent by: $h(mP) \geq m^2h(P) - \kappa$ for all $P$, and $\Gamma/m\Gamma$ is finite. Prove that $\Gamma$ is still finitely generated.
:::

::: exercise exr:mord-second-lemma {level=3}
Let $D$ be the discriminant of $f$ in @eq:mord-integral, and put
$$ f_1 = -12X^2Z - 8aXZ^2 + (4a^2 - 16b)Z^3 , \qquad g_1 = 3X^3 - aX^2Z - 5bXZ^2 + (2ab - 27c)Z^3 . $$
(a) Check that $f_1\Phi + g_1\Psi = 4DZ^7$. (b) Show that $\gcd(\Phi(m, e^2), \Psi(m, e^2))$ divides $4D$. (c) Prove part (b) of @thm:mord-height-lemmas with this identity and an explicit $C$, without the resultant: treat $|m| \geq Ae^2$ and $|m| < Ae^2$ separately, for a suitable $A$.
:::

::: exercise exr:mord-alpha-hom {level=3}
Prove the statement after @prop:mord-alpha-hom: $\bar{\alpha}$ is a homomorphism with kernel $\phi(\Gamma)$. For the kernel, show that $\bar{x} = w^2$ with $w \neq 0$ has the preimage $x = (w^2 - a + \bar{y}/w)/2$, $y = wx$.
:::

::: exercise exr:mord-index-formula {level=3}
(a) Show that $E$ and $\bar{E}$ have the same rank. (b) The partner of $\bar{E}$ is $y^2 = x^3 + 4ax^2 + 16bx$. Show that @prop:mord-index-formula gives the same $2^r$ for $\bar{E}$ as for $E$. (c) Show that $\varepsilon\,[\Gamma : 2\Gamma] = \bar{\varepsilon}\,[\bar{\Gamma} : 2\bar{\Gamma}]$, where $\bar{\varepsilon}$ is 1 or 2 as $b$ is a square or not.
:::

::: exercise exr:mord-mordell1922 {level=4 source=mordell1922}
Mordell's descent halves points, as step 3 of the proof of @thm:mord-descent does. Let $E$ be @eq:mord-integral and $P = (x_1, y_1)$ a point with $2P \neq O$. (a) Show that the $x$-coordinates of the points $Q \in E(\mathbb{C})$ with $2Q = P$ are roots of $\Phi(X, 1) - x_1\Psi(X, 1)$. (b) Show that there are four such $Q$, with four different $x$-coordinates. (c) On $y^2 = x^3 - 2$ take $P = (\tfrac{129}{100}, -\tfrac{383}{1000})$. Find the quartic, its rational roots, and every rational $Q$ with $2Q = P$.
:::

::: exercise exr:mord-weil1929 {level=4 source=weil1929}
Weil proved the theorem over every number field. Take $K = \mathbb{Q}(i)$, $E : y^2 = x^3 - 2x$ and $P = (-1, 1)$. (a) Show that $[i](x, y) = (-x, iy)$ is an admissible change of variables from $E$ to itself, so an automorphism of $E(K)$, and that $[i]^2 = -1$. (b) Show that $P$ has infinite order, with @thm:tors-nagell-lutz applied to $2P$. (c) Show that $P$ and $[i]P$ generate a subgroup of $E(K)$ of rank 2, so $E$ has rank at least 2 over $K$.
:::
