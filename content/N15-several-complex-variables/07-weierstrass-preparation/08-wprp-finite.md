---
title: Finite extensions
---

Division by a Weierstrass polynomial compares $\mathcal{O}_n$ with $\mathcal{O}_{n - 1}$. In this section we repeat it. For each ideal $I$ the ring $\mathcal{O}_n/I$ becomes a finite extension of a ring $\mathcal{O}_d$ of germs in fewer variables. Chapter 8 reads this as geometry: the common zeros of $I$ lie over a polydisc in $\mathbb{C}^d$ with finitely many points over each point.

::: proposition prop:wprp-free (One equation) {lean="none: rests on thm:wprp-division"}
Let $f \in \mathcal{O}_n$ be regular of order $k$ in $z_n$, with the Weierstrass polynomial $W$. Then $\mathcal{O}_n/(f)$ is a free module over $\mathcal{O}_{n - 1}$ with the basis $1, z_n, \dots, z_n^{k - 1}$. The inclusion $\mathcal{O}_{n - 1}[z_n] \subseteq \mathcal{O}_n$ gives an isomorphism $\mathcal{O}_{n - 1}[z_n]/(W) \cong \mathcal{O}_n/(f)$.
:::

::: proof
Since $f$ is a unit times $W$, $(f) = (W)$. By @thm:wprp-division each class has exactly one representative $\sum_{j < k} r_jz_n^j$. This is the first statement. By @thm:pring-division the same holds for $\mathcal{O}_{n - 1}[z_n]/(W)$, with the same representatives.
:::

For $n = 1$ and $f = z^k$ this says that $\mathcal{O}_1/(z^k)$ has the dimension $k$ over $\mathbb{C}$. For $f = w^2 - z^3$ the ring $\mathcal{O}_2/(f)$ consists of the elements $r_0(z) + r_1(z)w$ with $w^2 = z^3$.

## Hensel's lemma

A polynomial over $\mathcal{O}_{n - 1}$ that is monic but not a Weierstrass polynomial has zeros at several points over $z' = 0$. Each of these points gives a factor.

::: lemma lem:wprp-hensel (Hensel's lemma for germs) {lean="none: rests on thm:wprp-preparation"}
Let $F \in \mathcal{O}_{n - 1}[z_n]$ be monic, and let $F(0, z_n) = \prod_{i = 1}^{s} (z_n - \lambda_i)^{k_i}$ with different numbers $\lambda_i$ and $k_i \ge 1$. Then there is exactly one system of monic polynomials $F_1, \dots, F_s \in \mathcal{O}_{n - 1}[z_n]$ with $F = F_1 \cdots F_s$ and $F_i(0, z_n) = (z_n - \lambda_i)^{k_i}$. The germ of $F$ at $(0, \lambda_i)$ is the germ of $F_i$ times a unit, and $F_i$ is its Weierstrass polynomial in $z_n - \lambda_i$.
:::

::: proof
We use induction on $s$. For $s = 1$ the polynomial $F$ is a Weierstrass polynomial in $z_n - \lambda_1$, and $F_1 = F$. Let $s > 1$. At the point $(0, \lambda_1)$ the germ of $F$ is regular in $z_n$ of order $k_1$. By @thm:wprp-preparation it is a unit times a Weierstrass polynomial $F_1$ in $z_n - \lambda_1$ of degree $k_1$. By @cor:wprp-polynomial-quotient, applied at this point, $F = F_1G$ with $G \in \mathcal{O}_{n - 1}[z_n]$. Then $G$ is monic, and $G(0, z_n) = \prod_{i > 1} (z_n - \lambda_i)^{k_i}$. So $G$ has the factors $F_2, \dots, F_s$. For the last statement and for the uniqueness, let $F = F_1 \cdots F_s$ be any such product. For $j \ne i$ we have $F_j(0, \lambda_i) \ne 0$. So at $(0, \lambda_i)$ the germ of $F$ is $F_i$ times a unit, and the uniqueness in @thm:wprp-preparation determines $F_i$.
:::

For $F = w^2 - 1 - z$ the numbers are $\lambda = \pm 1$, and the lemma gives the two square roots $\pm\sqrt{1 + z}$ of @ex:wprp-split.

## The normalization theorem

::: theorem thm:wprp-noether (Noether normalization for germs) {lean="none: rests on thm:wprp-division"}
Let $I \ne \mathcal{O}_n$ be an ideal, and let $d = \dim \mathcal{O}_n/I$. After a linear change of coordinates the following holds.

1. The ring homomorphism $\mathcal{O}_d \to \mathcal{O}_n/I$ that takes a germ in $z_1, \dots, z_d$ to its class is injective, and $\mathcal{O}_n/I$ is a finitely generated module over $\mathcal{O}_d$.
2. For each $j$ with $d < j \le n$ the ideal $I$ contains a Weierstrass polynomial $W_j \in \mathcal{O}_d[z_j]$ in $z_j$, with coefficients that depend on $z_1, \dots, z_d$ only.

For finitely many ideals $I_1, \dots, I_m$, each with its own $d$, one linear change serves all of them, and it can be as close to the identity as we like. If the homomorphism $\mathcal{O}_e \to \mathcal{O}_n/I$ is injective and finite for some $e$, then $e = d$.
:::

After a change $L$ the ideal is $\{f \circ L : f \in I\}$, and the dimension $d$ is the same. For $I = 0$ we have $d = n$, and nothing is to be done. In the case $d = 0$ the ring $\mathcal{O}_0$ is $\mathbb{C}$. Then $\mathcal{O}_n/I$ is a vector space of finite dimension, and $I$ contains a power of each coordinate, since a Weierstrass polynomial in $z_j$ with constant coefficients is $z_j^k$.

::: proof
*The number $e$.* Let $\mathcal{O}_e \to \mathcal{O}_n/I$ be injective and finite. By @thm:intx-integral-criteria it is an integral extension. So $\dim \mathcal{O}_n/I = \dim \mathcal{O}_e = e$ by @cor:intx-dimension and @cor:wprp-dimension.

*Part 1.* We use induction on $n$, for finitely many ideals at once. For $n = 0$ each $I_i$ is $0$. Let $n \ge 1$. By @lem:wprp-regular there is a linear change close to the identity after which each ideal $I_i \ne 0$ contains a germ that is regular in $z_n$, and so a Weierstrass polynomial $W^{(i)}$ in $z_n$. If $I_i = 0$, any coordinates serve. For the others let $J_i = I_i \cap \mathcal{O}_{n - 1}$. This is an ideal of $\mathcal{O}_{n - 1}$ and not the whole ring. The map $\mathcal{O}_{n - 1}/J_i \to \mathcal{O}_n/I_i$ is injective. By division by $W^{(i)}$ the powers $1, z_n, \dots, z_n^{k - 1}$ generate $\mathcal{O}_n/I_i$ over $\mathcal{O}_{n - 1}$. So this map is finite. By the induction hypothesis there is one linear change of $z'$, close to the identity, such that for each $i$ a map $\mathcal{O}_{e_i} \to \mathcal{O}_{n - 1}/J_i$ is injective and finite. This change does not touch $z_n$, so $W^{(i)}$ stays a Weierstrass polynomial in $z_n$. The composition $\mathcal{O}_{e_i} \to \mathcal{O}_n/I_i$ is injective and finite, and $e_i$ is the dimension by the first step.

*Part 2.* Let $j > d$. By part 1 the class of $z_j$ in $\mathcal{O}_n/I$ is integral over $\mathcal{O}_d$. So $I$ contains a monic polynomial $F \in \mathcal{O}_d[z_j]$. We have $F(0) = 0$, since $I$ contains no unit. So $0$ is one of the numbers $\lambda_i$ in @lem:wprp-hensel for $F$ in the variables $z_1, \dots, z_d, z_j$. By the lemma $F$ is a unit of $\mathcal{O}_n$ times a Weierstrass polynomial $W_j$ in $z_j$, and $W_j \in I$.
:::

::: example ex:wprp-noether (Two ideals)
Let $I = (zw)$. In the given coordinates $\mathcal{O}_1 = \mathbb{C}\{z\} \to \mathcal{O}_2/I$ is injective, but the module is not finite: no monic polynomial in $w$ is in $I$. After $z = z^* + w$ the ideal contains $w^2 + z^*w$, and $\mathcal{O}_2/I$ is free over $\mathbb{C}\{z^*\}$ with the basis $1, w$.

Let $I = (w^2, zw)$. Then $w^2 \in I$, and $\mathcal{O}_2/I$ is generated by $1$ and $w$ over $\mathbb{C}\{z\}$. The map $\mathbb{C}\{z\} \to \mathcal{O}_2/I$ is injective, so $d = 1$. But the module is not free, because $z \cdot w = 0$ and $w \ne 0$ in it. The theorem says finite, and it does not say free.
:::

::: check chk:wprp-finite
1. What is the dimension of $\mathcal{O}_2/(w^3 - z^2w + z^5)$ as a ring? Which basis does it have over $\mathbb{C}\{z\}$?
2. Why is $d = 0$ for the ideal $(w^2 - z, zw)$ of @ex:wprp-ideal? Which powers of $z$ and of $w$ does it contain?
:::
