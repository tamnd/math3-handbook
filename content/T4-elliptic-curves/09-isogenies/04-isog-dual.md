---
title: The dual isogeny
---

The 2-isogeny of Chapter 4 had a partner $\psi$ with $\psi\phi = [2]$. Every isogeny has such a partner, and it carries the degree facts that Chapter 6 took on credit.

## Factoring through a separable isogeny

::: lemma lem:isog-factor (Factoring an isogeny)
Let $\phi : E \to E'$ be a separable isogeny, and $\psi : E \to E''$ an isogeny with $\ker \phi \subseteq \ker \psi$. Then there is a unique isogeny $\lambda : E' \to E''$ with $\psi = \lambda\phi$.
:::

::: proof
Let $m = \deg \phi$, so $\#\ker \phi = m$ by @thm:isog-kernel-degree. For $T \in \ker \phi$ the translation $\tau_T(P) = P + T$ is a rational map with the rational inverse $\tau_{-T}$. So $h \mapsto h \circ \tau_T$ is an automorphism of $\overline{K}(E)$. For $T \neq O$ it moves $x$, since $x(P + T) = x(P)$ for all $P$ would force $P + T = -P$, that is $2P = -T$, for all $P$. So these automorphisms are distinct, and they form a group $H$ of order $m$.

Since $\phi\tau_T = \phi$, the group $H$ fixes $\phi^*\overline{K}(E')$. By Artin's theorem (@thm:ftgt-artin) the fixed field $F$ of $H$ has $[\overline{K}(E) : F] = m$. It contains $\phi^*\overline{K}(E')$, which also has index $m$ by @lem:isog-field-degree, so the two fields are equal. Since $\ker \phi \subseteq \ker \psi$, we have $\psi\tau_T = \psi$, so $H$ also fixes $\psi^*\overline{K}(E'')$, and $\psi^*\overline{K}(E'') \subseteq \phi^*\overline{K}(E')$.

So there are $a, b \in \overline{K}(E')$ with $\phi^*a = \psi^*x$ and $\phi^*b = \psi^*y$. They satisfy the equation of $E''$, because $\phi^*$ is injective. So $\lambda = (a, b)$ is a rational map with $\lambda\phi = \psi$ at all but finitely many points, hence everywhere. It sends $O' = \phi(O)$ to $\psi(O) = O''$, and it is not constant since $\psi$ is not. If also $\lambda'\phi = \psi$, then $(\lambda - \lambda')\phi = 0$, and $\phi$ is onto, so $\lambda = \lambda'$.
:::

Here is one consequence. Let $\phi_1 : E \to E_1$ and $\phi_2 : E \to E_2$ be separable with the same kernel. The lemma gives $\phi_2 = \lambda\phi_1$ and $\phi_1 = \lambda'\phi_2$. Then $\lambda'\lambda\phi_1 = \phi_1$, so $\lambda'\lambda$ is the identity by uniqueness, and likewise $\lambda\lambda'$. So $\lambda$ is an isomorphism, and the curve $E/G$ of Vélu's formulas is determined by $G$ up to isomorphism.

## The dual

::: definition def:isog-dual (Dual isogeny)
Let $\phi : E \to E'$ be an isogeny of degree $m$. A **dual isogeny** of $\phi$ is an isogeny $\hat{\phi} : E' \to E$ with $\hat{\phi}\phi = [m]$. The dual of $0$ is $0$.
:::

::: theorem thm:isog-dual (The dual isogeny)
Let $\phi : E \to E'$ be an isogeny of degree $m$.

1. $\phi$ has exactly one dual $\hat{\phi}$, and $\phi\hat{\phi} = [m]$ on $E'$.
2. $\deg \hat{\phi} = m$ and $\hat{\hat{\phi}} = \phi$.
3. For an isogeny $\psi : E' \to E''$, $\widehat{\psi\phi} = \hat{\phi}\hat{\psi}$.
4. For $\phi, \psi \in \operatorname{Hom}(E, E')$, $\widehat{\phi + \psi} = \hat{\phi} + \hat{\psi}$.
5. $\widehat{[n]} = [n]$ for every integer $n$.
:::

::: proof
*Uniqueness.* If $\lambda\phi = \lambda'\phi$, then $(\lambda - \lambda')\phi = 0$. Since $\phi$ is onto by @thm:isog-kernel-degree, $\lambda = \lambda'$.

*Existence for separable $\phi$.* Then $\ker \phi$ has $m$ points, so it lies in $E[m]$ by Lagrange's theorem. @lem:isog-factor with $\psi = [m]$ gives $\hat{\phi}$.

*What we cite.* For inseparable $\phi$ the existence, and part 4 in general, we take from [@silverman2009, Theorems III.6.1 and III.6.2]. In outline, an inseparable isogeny is a separable one after the map $(x, y) \mapsto (x^p, y^p)$ to the curve whose coefficients are raised to the power $p$ [@silverman2009, Corollary II.2.12]. The dual of that map is built from $[p]$, which is inseparable by @sec:isog-degree. The sum rule 4 is the hard part, proved with the divisor class group of the curve.

*The rest.* For 1, $(\phi\hat{\phi})\phi = \phi[m] = [m]\phi$, and $\phi$ is onto, so $\phi\hat{\phi} = [m]$. For 3, $(\hat{\phi}\hat{\psi})(\psi\phi) = \hat{\phi}[\deg \psi]\phi = [\deg \psi \deg \phi]$, and $\deg \psi\phi = \deg \psi \deg \phi$ by @lem:isog-field-degree. Uniqueness gives 3. For 5, $[1]$ and $[-1]$ have degree 1 and square $[1]$, so they are their own duals. Part 4 and induction on $|n|$ give the rest. Part 2 follows from @prop:isog-deg-n below, whose proof uses only 1, 3, 4 and 5: from $\hat{\phi}\phi = [m]$ we get $\deg \hat{\phi} \cdot m = m^2$, so $\deg \hat{\phi} = m$. Then $\phi\hat{\phi} = [\deg \hat{\phi}]$ says that $\phi$ is the dual of $\hat{\phi}$.
:::

For the 2-isogeny of Chapter 4, $\psi\phi = [2]$ by @prop:mord-two-isogeny, so $\psi = \hat{\phi}$. @fig:isog-dual shows the pattern for an isogeny of degree 3.

::: figure fig:isog-dual {fig=t4-isog-dual width=0.8}
An isogeny $\phi : E \to E'$ of degree 3 and its dual $\hat{\phi} : E' \to E$. Here $E$ is $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, $E'$ is $y^2 = x^3 + x + 4$, and $\ker \phi = \{O, (2, 1), (2, 4)\}$. Each of the two maps has a kernel of order 3. The two loops are $[3] = \hat{\phi}\phi$ on $E$ and $[3] = \phi\hat{\phi}$ on $E'$, each with a kernel of order 9.
:::

## Multiplication by n

::: proposition prop:isog-deg-n (The map [n])
Let $n \neq 0$ be an integer.

1. $\deg[n] = n^2$.
2. If $p \nmid n$, then $\#E[n] = n^2$ and $E[n] \cong \mathbb{Z}/n \times \mathbb{Z}/n$.
3. If $p > 0$, then $E[p]$ is trivial or cyclic of order $p$.
:::

::: proof
1. By part 5 of @thm:isog-dual, $[n][n] = \widehat{[n]}[n] = [\deg[n]]$, so $[n^2 - \deg[n]] = 0$. Since $[k] \neq 0$ for $k \neq 0$, we get $\deg[n] = n^2$.

2. By @sec:isog-degree, $[n]$ is separable when $p \nmid n$, so $\#E[n] = n^2$ by @thm:isog-kernel-degree. By @thm:fab-structure, $E[n] \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ with $d_1 \mid \dots \mid d_t$, and $d_t \mid n$. Let $\ell$ be a prime factor of $d_1$. The elements killed by $\ell$ form a group $(\mathbb{Z}/\ell)^t$ inside $E[\ell]$, which has $\ell^2$ points since $p \nmid \ell$. So $t \leq 2$. Then $n^2 = d_1 \cdots d_t \leq n^t$ forces $t = 2$ and $d_1 = d_2 = n$.

3. The map $[p]$ is inseparable, so $\#E[p] < p^2$. Every nonzero element of $E[p]$ has order $p$, so $E[p] \cong (\mathbb{Z}/p)^t$ with $p^t < p^2$, and $t \leq 1$.
:::

Part 1 is the second claim of part (a) of @prop:ecff-degree, and parts 2 and 3 are its part (d). Over $\mathbb{C}$, part 2 is @thm:ctor-torsion again, now with an algebraic proof.

## Degree as a quadratic form

Chapter 6 found that the degree is a quadratic form on the endomorphisms of a curve over $\mathbb{F}_q$ (@lem:ecff-quadratic). The same holds on any group of isogenies.

::: proposition prop:isog-deg-quadratic (The degree is a quadratic form)
Let $E$ and $E'$ be elliptic curves over $K$. For $\phi, \psi \in \operatorname{Hom}(E, E')$ put $B(\phi, \psi) = \deg(\phi + \psi) - \deg \phi - \deg \psi$. Then $B$ is symmetric and bilinear, $B(\phi, \phi) = 2\deg \phi$, and $\deg \phi > 0$ for $\phi \neq 0$. In particular $B(\phi, \psi)^2 \leq 4\deg \phi \deg \psi$.
:::

The proof follows @lem:ecff-quadratic, with @thm:isog-dual in place of the facts on credit; it is @exr:isog-deg-quadratic.

## Hasse's bound with the dual of Frobenius

Chapter 6 proved Hasse's bound (@thm:ecff-hasse) from @prop:ecff-degree. Its parts are now proved: (a) by @lem:isog-field-degree and @prop:isog-deg-n, (b) by @thm:isog-kernel-degree and @lem:isog-differential, (c) by @thm:isog-dual, and (d) by @prop:isog-deg-n. The decisive input is the dual of Frobenius. By @lem:ecff-char-poly it is $\hat{\varphi} = a - \varphi$, where $a$ is the trace. For $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, with $a = -3$, this is $\hat{\varphi} = -3 - \varphi$. Indeed $\varphi^2 + 3\varphi + 5 = 0$ gives $(-3 - \varphi)\varphi = 5$.

The Frobenius endomorphism is inseparable, so the existence of its dual is one of the facts we cite. Here is the full list of what this part of the chapter takes on credit.

1. Rational maps extend to every point, and $x(\phi(P)) = r(x(P))$ away from the poles of $r$ [@silverman2009, Section II.2].
2. An isogeny is a homomorphism (@thm:isog-homomorphism).
3. The number $c_\phi$ is constant and obeys the sum rule (@lem:isog-differential).
4. Vélu's formulas (@thm:isog-velu).
5. The dual of an inseparable isogeny, and the sum rule for duals (@thm:isog-dual).

Everything else in Sections 9.2 to 9.4 is proved here. With these facts granted, the proof of Hasse's bound $|a| \leq 2\sqrt{q}$ is complete.

::: check chk:isog-dual
1. What is the dual of $[i]$ on $y^2 = x^3 - x$?
2. Let $\phi$ have degree 5. What is $\hat{\phi}\phi\hat{\phi}$?
3. Over $\mathbb{F}_7$, is $E[7]$ ever isomorphic to $\mathbb{Z}/7 \times \mathbb{Z}/7$?
:::
