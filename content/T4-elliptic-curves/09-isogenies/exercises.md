---
title: Exercises
---

::: exercise exr:isog-two-kernel {level=1}
Let $\phi(x, y) = (x - 1/x, \ y(1 + 1/x^2))$ be the 2-isogeny from $y^2 = x^3 - x$ to $y^2 = x^3 + 4x$. (a) Show that $\ker \phi = \{O, (0, 0)\}$. (b) Show that $\phi$ maps $(1, 0)$ and $(-1, 0)$ to $(0, 0)$. (c) Show that the fibre of $\phi$ through a point $P$ is $\{P, P + (0, 0)\}$.
:::

::: exercise exr:isog-deg-three {level=1}
Use the division polynomials of Chapter 3 to show that $\deg[3] = 9$. Deduce that $\#E[3] = 9$ when $p \neq 3$, and that $\psi_3$ then has 4 distinct roots.
:::

::: exercise exr:isog-negation {level=1}
Show that $(x, y) \mapsto (x, -y)$ is the isogeny $[-1]$. Find its degree and its constant $c_{[-1]}$, and show that $[-1]$ is its own dual.
:::

::: exercise exr:isog-frobenius-degrees {level=1}
Let $E$ be $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, with $a = -3$. (a) Find the degrees of $\varphi - 1$, $\varphi + 1$ and $\varphi + 3$. (b) Show that all three are separable, and give the order of each kernel. (c) Show that the kernel of $\varphi + 3$ meets $E(\mathbb{F}_5)$ only in $O$.
:::

::: exercise exr:isog-lean-partner {level=1 lean=true}
The 2-isogeny of @prop:isog-two-isogeny takes $y^2 = x^3 + ax^2 + bx$ to $y^2 = x^3 + a'x^2 + b'x$ with $a' = -2a$ and $b' = a^2 - 4b$. Prove in Lean that $a'^2 - 4b' = 16b$. Deduce that the image curve is nonsingular.
:::

::: exercise exr:isog-image-x3-x2-x {level=2}
Let $E$ be $y^2 = x^3 + x^2 + x$. (a) Find the image of the 2-isogeny with kernel $\{O, (0, 0)\}$, first by @prop:isog-two-isogeny and then by Vélu's formulas, and match the two answers. (b) Compute both j-invariants, and show that the two curves are not isomorphic over $\overline{\mathbb{Q}}$.
:::

::: exercise exr:isog-i-squared {level=2}
Let $E$ be $y^2 = x^3 - x$. (a) Show that $[i](x, y) = (-x, iy)$ maps $E$ to itself, and that $[i]^2 = [-1]$. (b) Find $\deg[i]$ and $c_{[i]}$. (c) Show that $\widehat{[i]} = [-i] = [i]^3$.
:::

::: exercise exr:isog-three-isogenous {level=2}
On $y^2 = x^3 + 1$, Section 9.3 used the root $x_Q = 0$ of $\psi_3$. (a) Show that the other three subgroups of order 3 have $x_0^3 = -4$, and that none of them is defined over $\mathbb{Q}$. (b) Show that Vélu's formulas give $y^2 = x^3 - 30x_0^2x + 253$ for each of them. (c) Show that all three images have $j = -12288000$.
:::

::: exercise exr:isog-weil-two {level=2}
Let $E$ be $y^2 = (x - e_1)(x - e_2)(x - e_3)$ and $T_i = (e_i, 0)$. (a) Show that $f_{2,T_i} = x - e_i$. (b) Show that $e_2(T_i, T_j) = -1$ for $i \neq j$. (c) Check $e_2(T_1 + T_2, T_1) = e_2(T_1, T_1)\,e_2(T_2, T_1)$.
:::

::: exercise exr:isog-velu-compute {level=2 compute=true}
Let $E$ be $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, with 105 points and $j = 34$. (a) Find the roots of $\psi_3$ in $\mathbb{F}_{101}$. (b) For each root, compute the image curve by `Velu`, its j-invariant and its number of points. (c) For each of the two isogenies, find the number of points of $E(\mathbb{F}_{101})$ in the kernel and the size of the image of $E(\mathbb{F}_{101})$. (d) Run `TwoGraph` on $y^2 = x^3 + 2x + 3$ and describe the component: its number of vertices, its cycle and its leaves.
:::

::: exercise exr:isog-isogenous-count {level=2}
(a) Let $\phi : E \to E'$ be an isogeny of curves over $\mathbb{F}_q$ whose coefficients lie in $\mathbb{F}_q$. Show that $\varphi_{E'}\phi = \phi\varphi_E$, and deduce $\#E(\mathbb{F}_q) = \#E'(\mathbb{F}_q)$. (b) Over $\mathbb{F}_{101}$, find the image of the 2-isogeny of $y^2 = x^3 + 2x + 3$ with kernel $\{O, (100, 0)\}$, and check that both curves have 96 points.
:::

::: exercise exr:isog-homomorphism-tori {level=3}
Let $E$ and $E'$ be curves over $\mathbb{C}$ with lattices $\Lambda$ and $\Lambda'$. Assume that an isogeny $\phi$ comes from a holomorphic map of the tori that sends 0 to 0. (a) Use @thm:ctor-maps to show that $\phi$ is a homomorphism. (b) Show that $\ker \phi \cong c^{-1}\Lambda'/\Lambda$ for some $c \neq 0$ with $c\Lambda \subseteq \Lambda'$, so that $\#\ker \phi$ is the index of $c\Lambda$ in $\Lambda'$. (c) What is $c$ for $[n]$, and what is $\#\ker[n]$?
:::

::: exercise exr:isog-deg-quadratic {level=3}
Prove @prop:isog-deg-quadratic. Follow the proof of @lem:ecff-quadratic, and use @thm:isog-dual for the facts that Chapter 6 took on credit.
:::

::: exercise exr:isog-roots-of-unity {level=3}
Prove @prop:isog-roots-of-unity. (a) Use parts 3 and 4 of @thm:isog-weil-properties to show $\mu_n \subseteq K$. (b) Deduce that $E[n] \not\subseteq E(\mathbb{Q})$ for $n \geq 3$. (c) Show that $\mu_n$ has $n$ elements when $p \nmid n$, and deduce $n \mid q - 1$ over $\mathbb{F}_q$. (d) Can $E[5] \subseteq E(\mathbb{F}_{19})$ for some curve $E$ over $\mathbb{F}_{19}$?
:::

::: exercise exr:isog-no-zero-divisors {level=3}
(a) Show that $\operatorname{End}(E)$ has no zero divisors. (b) Show that $n\phi = 0$ with $n \neq 0$ forces $\phi = 0$ in $\operatorname{Hom}(E, E')$. (c) Show that the units of $\operatorname{End}(E)$ are the endomorphisms of degree 1, and find four units of $\operatorname{End}(E)$ for $y^2 = x^3 - x$.
:::

::: exercise exr:isog-dual-frobenius {level=3}
Let $E$ be a curve over $\mathbb{F}_p$ with trace $a$. (a) Show that $\hat{\varphi} = a - \varphi$ and $c_{\hat{\varphi}} = a$. (b) Use $[p] = \hat{\varphi}\varphi$ to show that $E[p] \cong \mathbb{Z}/p$ when $p \nmid a$, and that $E[p]$ is trivial when $p \mid a$. (c) Compare with the definition of supersingular curves in Chapter 6.
:::

::: exercise exr:isog-velu1971 {level=4 source=velu1971}
Vélu built his formulas from the translations by the points of $G$ [@velu1971]. Let $T = (e, 0)$ be a point of order 2 on $y^2 = f(x)$. (a) Show that $x(P + T) = e + f'(e)/(x - e)$ for $P = (x, y) \neq O, T$. (b) Deduce @eq:isog-velu-map for $G = \{O, T\}$ from $X = x(P) + (x(P + T) - e)$. (c) Show that $X(P + T) = X(P)$. (d) For $f = x^3 + ax^2 + bx$ and $e = 0$, show that Vélu's curve becomes the curve of @prop:isog-two-isogeny after $x \mapsto x - a$.
:::

::: exercise exr:isog-deuring1941 {level=4 source=deuring1941}
Deuring found the quaternion algebras behind supersingular curves [@deuring1941]. Let $E$ be $y^2 = x^3 - x$ over $\mathbb{F}_p$ with $p \equiv 3 \pmod 4$, $\beta = [i]$ and $\gamma = \varphi$. Let $\alpha = a + b\beta + c\gamma + d\beta\gamma$ with integers $a, b, c, d$. (a) Find $\hat{\alpha}$. (b) Show that $\deg \alpha = a^2 + b^2 + p(c^2 + d^2)$. (c) Deduce that $1, \beta, \gamma, \beta\gamma$ are independent over $\mathbb{Z}$. (d) Find $t$ and $\deg$ in part 1 of @thm:isog-endomorphism-classification for $\beta\gamma$ and for $1 + \gamma$.
:::

## Talk about it

1. Chapter 4 wrote down a 2-isogeny and its partner by hand. What does Vélu's formula explain about those two maps, and what does the dual explain?
2. The degree counts the kernel only for separable isogenies. Why does Frobenius break the count, and why is it still the most useful endomorphism over a finite field?
3. Teach it: explain to a classmate with @fig:isog-i-action why $\operatorname{End}(E)$ is larger than $\mathbb{Z}$ for $y^2 = x^3 - x$, and what $1 + [i]$ does to the points of order 2.
4. Project: with `TwoGraph`, draw the components of the 2-isogeny graph over $\mathbb{F}_{101}$ for several curves. Record the shape of each component and the trace $a$ of its curves, and look for a rule that links them.
