---
title: The modular function
---

Let $g \in G$. The measure $A \mapsto \mu_G(Ag)$ is left-invariant, because $(hA)g = h(Ag)$. It is a left Haar measure. By @thm:lhaa-haar it is a positive multiple of $\mu_G$, and the factor does not depend on the choice of $\mu_G$.

::: definition def:lhaa-modular (Modular function)
The **modular function** of a Lie group $G$ is the function $\Delta_G \colon G \to (0, \infty)$ with
$$ \mu_G(Ag) = \Delta_G(g) \, \mu_G(A) $$ {#eq:lhaa-modular}
for all Borel sets $A$. The group $G$ is a **unimodular group** if $\Delta_G = 1$, that is, if $\mu_G$ is also a right Haar measure.
:::

For the indicator function of $A$ we have $1_A(xg^{-1}) = 1_{Ag}(x)$. So for each Borel function $f \ge 0$
$$ \int_G f(xg) \, d\mu_G(x) = \Delta_G(g)^{-1} \int_G f(x) \, d\mu_G(x) . $$ {#eq:lhaa-right-translate}

::: proposition prop:lhaa-modular (The modular function and the adjoint representation)
Let $G$ be a Lie group.

1. $\Delta_G$ is a smooth homomorphism, and $\Delta_G(g) = |\det\operatorname{Ad}(g^{-1})|$.
2. For each Borel function $f \ge 0$,
$$ \int_G f(x^{-1}) \, d\mu_G(x) = \int_G f(x)\Delta_G(x)^{-1} \, d\mu_G(x) . $$ {#eq:lhaa-inversion}
This integral is a right Haar measure on $G$, and each right Haar measure is a multiple of it.
3. If $K$ is a compact subgroup of $G$, then $\Delta_G = 1$ on $K$.
:::

::: proof
1\. Let $\omega$ be a left-invariant $n$-form, $\omega \ne 0$, and $\mu_G = |\omega|$. The form $R_g^*\omega$ is left-invariant too, because $R_g$ commutes with left translations. So it is a multiple of $\omega$, and we compute the factor at $e$. For $X_1, \dots, X_n \in \mathfrak{g}$
$$ (R_g^*\omega)_e(X_1, \dots, X_n) = \omega_g(dR_gX_1, \dots, dR_gX_n) = \omega_e(\operatorname{Ad}(g^{-1})X_1, \dots, \operatorname{Ad}(g^{-1})X_n) , $$
because $\omega_g = (L_{g^{-1}})^*\omega_e$ and $dL_{g^{-1}}dR_g = \operatorname{Ad}(g^{-1})$ on $\mathfrak{g}$. So $R_g^*\omega = \det\operatorname{Ad}(g^{-1}) \, \omega$. Part 2 of @lem:lhaa-density gives the formula. $\operatorname{Ad}$ is a smooth homomorphism by @thm:gliea-ad, and the determinant is not $0$. So $\Delta_G$ is smooth, and it is a homomorphism to the commutative group $(0, \infty)$.

2\. Let $\lambda(A) = \int_A \Delta_G^{-1} \, d\mu_G$. It is right-invariant:
$$ \lambda(Ag) = \int_G 1_A(xg^{-1})\Delta_G(x)^{-1} \, d\mu_G(x) = \Delta_G(g)^{-1} \int_G (1_A\Delta_G^{-1})(xg^{-1}) \, d\mu_G(x) = \lambda(A) . $$
The last step is @eq:lhaa-right-translate for $g^{-1}$. The measure $\mu'(A) = \mu_G(A^{-1})$ is right-invariant too, since $(Ag)^{-1} = g^{-1}A^{-1}$. The inversion exchanges left and right Haar measures. So right Haar measures are unique up to a factor by @thm:lhaa-haar, and $\mu' = c\lambda$. To find $c$, let $\varepsilon > 0$ and choose a compact neighborhood $A = A^{-1}$ of $e$ with $|\Delta_G^{-1} - 1| \le \varepsilon$ on $A$. Then $\mu'(A) = \mu_G(A) > 0$ and $|\lambda(A) - \mu_G(A)| \le \varepsilon\mu_G(A)$, so $|1/c - 1| \le \varepsilon$. As $\varepsilon$ was arbitrary, $c = 1$.

3\. $\Delta_G(K)$ is a compact subgroup of $(0, \infty)$. If it contained $t \ne 1$, it would contain all powers of $t$, which are not bounded or not bounded away from $0$. So it is $\{1\}$.
:::

So the inversion takes $\mu_G$ to the measure $\Delta_G^{-1}\mu_G$. In a unimodular group $\int f(x^{-1}) \, dx = \int f(x) \, dx$, and all four changes of variable $x \to gx$, $xg$, $gxg^{-1}$, $x^{-1}$ preserve the integral.

::: example ex:lhaa-axb-modular (A box and its translates)
In the group of the maps $ax + b$ the matrix of $\operatorname{Ad}(a, b)$ has the determinant $a$ (@ex:gliea-ad-affine). So
$$ \Delta_G(a, b) = \frac{1}{a} , \qquad \Delta_G^{-1} \cdot \frac{da \, db}{a^2} = \frac{da \, db}{a} , $$
which agrees with @ex:lhaa-axb. Let $Q$ be the box $1 \le a \le 2$, $0 \le b \le 1$ and $g = (2, 1)$. The left translate $gQ$ is the box $2 \le a \le 4$, $1 \le b \le 3$, again with the left measure $\frac12$. The right translate $Qg$ consists of the points $(2a, a + b)$, a parallelogram with the corners $(2, 1)$, $(4, 2)$, $(4, 3)$, $(2, 2)$. Its left measure is $\int_2^4 a^{-2} \, da = \frac14$, which is $\Delta_G(2, 1) \cdot \frac12$ (@fig:lhaa-modular).
:::

::: figure fig:lhaa-modular {fig=g12-lhaa-modular width=0.9}
The box $Q$ in the half-plane of the maps $ax + b$, its left translate $gQ$ and its right translate $Qg$ for $g = (2, 1)$. The left Haar measures are $\frac12$, $\frac12$ and $\frac14$.
:::

## Unimodular groups

Commutative groups are unimodular, because left and right translations agree. There are four large classes more.

::: proposition prop:lhaa-unimodular (Four classes of unimodular groups)
A Lie group $G$ is unimodular in each of these cases:

1. $G$ is compact.
2. The Lie algebra $\mathfrak{g}$ is [[semisimple-lie-algebra|semisimple]]. $G$ can have any number of components.
3. $G$ is connected, and $\mathfrak{g}$ is [[nilpotent-lie-algebra|nilpotent]].
4. $G$ is discrete.
:::

::: proof
1\. This is part 3 of @prop:lhaa-modular with $K = G$.

2\. Let $g \in G$. The map $\operatorname{Ad}(g)$ is an automorphism of $\mathfrak{g}$ by @thm:gliea-ad, so it preserves the [[killing-form|Killing form]] $\kappa$ by @prop:kill-iso. Let $B$ be the matrix of $\kappa$ and $M$ the matrix of $\operatorname{Ad}(g)$ in a basis. Then $M^{\mathsf{T}}BM = B$, and $\det B \ne 0$ by @thm:kill-cartan-semisimple. So $(\det M)^2 = 1$.

3\. Each $\operatorname{ad} X$ is a nilpotent map, so its trace is $0$. By @eq:gliea-ad-exp $\det\operatorname{Ad}(\exp X) = \det e^{\operatorname{ad} X} = e^{\operatorname{tr}\operatorname{ad} X} = 1$. The elements $\exp X$ generate the connected group $G$ (@lem:lgp-generated), and $\Delta_G$ is a homomorphism.

4\. The number of elements of a set is invariant from both sides.
:::

In part 2 the determinant of $\operatorname{Ad}(g)$ can be $-1$, as for a reflection $g$ in $O(4)$. Case 3 is false without the word "connected". Let $G$ be the group of the maps $x \mapsto 2^kx + b$ with $k \in \mathbb{Z}$ and $b \in \mathbb{R}$. Its Lie algebra is $\mathbb{R}$, which is commutative. The map $\operatorname{Ad}(2^k, b)$ is the multiplication by $2^k$, so $\Delta_G(2^k, b) = 2^{-k}$.

::: pitfall pit:lhaa-subgroup
A closed subgroup of a unimodular group need not be unimodular. The matrices $\begin{pmatrix} a & b \\ 0 & 1/a \end{pmatrix}$ with $a > 0$ form a closed subgroup of the unimodular group $SL(2, \mathbb{R})$. They act by $x \mapsto a^2x + ab$, so this subgroup is isomorphic to the group of the maps $ax + b$. Also, the word "unimodular" for a matrix with determinant $\pm 1$ has another meaning. The matrices $\begin{pmatrix} a & b \\ 0 & 1/a \end{pmatrix}$ have determinant $1$.
:::

::: check chk:lhaa-modular
1. Let $\mu_G(A) = 3$ and $\Delta_G(g) = 2$. Find $\mu_G(gA)$, $\mu_G(Ag)$ and $\mu_G(Ag^{-1})$.
2. Let $G$ be connected. Show that $G$ is unimodular exactly if $\operatorname{tr}\operatorname{ad} X = 0$ for all $X \in \mathfrak{g}$.
3. Why is $SL(n, \mathbb{R})$ unimodular? Why is $GL(n, \mathbb{R})$?
:::
