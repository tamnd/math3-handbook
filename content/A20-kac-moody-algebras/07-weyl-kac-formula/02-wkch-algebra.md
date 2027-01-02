---
title: The algebra of characters
---

The Weyl group does not act on the ring $\mathcal{E}$ of @sec:ihwm-characters. It acts on all formal sums, and we use it only on products that are defined.

We keep $\mathcal{E}$, the products in it, the infinite products, $\operatorname{ch}$, $K(\beta)$ and $[V : L(\mu)]$ from @sec:ihwm-characters. Throughout, $\rho$ is a Weyl vector (@def:ivbf-weyl-vector).

## All formal sums

A *formal sum* is a function $f \colon \mathfrak{h}^* \to \mathbb{Z}$, written $f = \sum_\lambda f(\lambda) e^\lambda$, with no condition on its support. The formal sums form an abelian group, and $\mathcal{E}$ is a subgroup. For two formal sums $f$ and $g$ we say that the product $fg$ *is defined* if, for each $\nu$, only finitely many pairs $(\lambda, \mu)$ with $\lambda + \mu = \nu$ have $f(\lambda)g(\mu) \ne 0$. Then
$$ (fg)(\nu) = \sum_{\lambda + \mu = \nu} f(\lambda) g(\mu) . $$
By @sec:ihwm-characters this holds for $f, g \in \mathcal{E}$, and @fig:wkch-cones shows why.

::: figure fig:wkch-cones {fig=a20-wkch-cones width=0.75}
A rank $2$ picture, with $\lambda - a\alpha_1 - b\alpha_2$ drawn at $\lambda + (-a, -b)$. The dots are the support $D(\lambda_1) \cup D(\lambda_2)$ of an element of $\mathcal{E}$. For a fixed $\nu$, only the weights in the shaded union of two boxes lie above $\nu$, so a coefficient of a product is a finite sum.
:::

The group $W$ acts on all formal sums by
$$ (wf)(\lambda) = f(w^{-1}\lambda), \qquad \text{so that} \qquad w \sum_\lambda c_\lambda e^\lambda = \sum_\lambda c_\lambda e^{w\lambda} . $$
This is an action, since $(w(w'f))(\lambda) = (w'f)(w^{-1}\lambda) = f(w'^{-1}w^{-1}\lambda)$. It does not preserve $\mathcal{E}$. For $\widehat{\mathfrak{sl}}_2$, $\operatorname{ch} M(0)$ has the terms $e^{-k\alpha_1}$, $k \ge 0$, so $r_1 \operatorname{ch} M(0)$ has the terms $e^{k\alpha_1}$. If $k\alpha_1 \le \lambda_j$, then $\lambda_j - k\alpha_1 \in Q_+$, so the coefficient of $\alpha_1$ in $\lambda_j$ is at least $k$. So each cone contains only finitely many $k\alpha_1$, and no finite union of cones contains them all.

::: lemma lem:wkch-action (The Weyl group and products) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $f, g$ be formal sums such that $fg$ is defined, and let $w \in W$. Then $(wf)(wg)$ is defined, and $w(fg) = (wf)(wg)$.
:::

::: proof
For each $\nu$, the pairs $(\lambda', \mu')$ with $\lambda' + \mu' = \nu$ and $(wf)(\lambda')(wg)(\mu') \ne 0$ are the pairs $(w\lambda, w\mu)$ with $\lambda + \mu = w^{-1}\nu$ and $f(\lambda)g(\mu) \ne 0$. There are finitely many, and
$$ \big((wf)(wg)\big)(\nu) = \sum_{\lambda + \mu = w^{-1}\nu} f(\lambda) g(\mu) = (fg)(w^{-1}\nu) = \big(w(fg)\big)(\nu) . $$
:::

We also need sums of infinitely many elements of $\mathcal{E}$. Let $(f_t)_{t \in T}$ be elements of $\mathcal{E}$ with supports in one finite union of cones, such that each $\lambda$ lies in the support of only finitely many $f_t$. Then $\sum_t f_t$ is defined coefficient by coefficient, and it lies in $\mathcal{E}$. For $g \in \mathcal{E}$,
$$ g \sum_t f_t = \sum_t g f_t . $$ {#eq:wkch-distributive}
Indeed, the coefficient of $e^\nu$ on the left is $\sum_{\lambda + \mu = \nu} g(\lambda) \sum_t f_t(\mu)$. Only finitely many pairs $(\lambda, \mu)$ and finitely many $t$ give terms that are not $0$, so we may change the order of the sums. We call such a family *locally finite*.

## The sign and the element $R$

For $w \in W$ put $\varepsilon(w) = (-1)^{\ell(w)}$, with the length $\ell$ of @sec:rirt-coxeter.

::: lemma lem:wkch-sign (The sign is the determinant) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
For each $w \in W$, $\varepsilon(w) = \det(w)$, the determinant of $w$ on $\mathfrak{h}^*$. So $\varepsilon \colon W \to \{\pm 1\}$ is a homomorphism.
:::

::: proof
The reflection $r_i$ fixes each point of the hyperplane $\{\lambda : \langle \lambda, \alpha_i^\vee \rangle = 0\}$, and $r_i\alpha_i = -\alpha_i$, where $\alpha_i$ is not in the hyperplane since $\langle \alpha_i, \alpha_i^\vee \rangle = 2$. So $\det r_i = -1$. If $w = r_{i_1} \cdots r_{i_k}$ is a shortest word, then $\det w = (-1)^k = \varepsilon(w)$. The determinant is a homomorphism, so $\varepsilon$ is one too.
:::

As in @sec:ihwm-characters, the infinite product
$$ R = \prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{\operatorname{mult}\alpha} $$
is defined and lies in $\mathcal{E}$. Its coefficient of $e^{-\gamma}$ is that of the finite product over the $\alpha \le \gamma$. The product of $R$ and $\prod_\alpha (1 - e^{-\alpha})^{-\operatorname{mult}\alpha}$ is $1$: each coefficient is that of a finite product of factors $1 - e^{-\alpha}$ and their inverses. So $R$ is invertible in $\mathcal{E}$, and @eq:ihwm-verma-character gives
$$ e^\rho R \operatorname{ch} M(\lambda) = e^{\lambda + \rho} \qquad (\lambda \in \mathfrak{h}^*) . $$ {#eq:wkch-verma}

## Antisymmetry

A formal sum $F$ is *antisymmetric* if $wF = \varepsilon(w)F$ for all $w \in W$. In finite type, @lem:wchf-alternating describes such sums.

::: lemma lem:wkch-antisymmetric (The Weyl denominator is antisymmetric) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
For every generalized Cartan matrix $A$ and every $w \in W$,
$$ w(e^\rho R) = \varepsilon(w)\, e^\rho R . $$
:::

::: proof
By @lem:wkch-sign and since $W$ acts on formal sums, it is enough to prove $r_i(e^\rho R) = -e^\rho R$ for each $i$.

Fix $i$, and let $R'$ be the product of the factors $(1 - e^{-\alpha})^{\operatorname{mult}\alpha}$ over $\alpha \in \Delta_+ \setminus \{\alpha_i\}$. Since $\operatorname{mult}\alpha_i = 1$, we have $R = (1 - e^{-\alpha_i}) R'$ in $\mathcal{E}$.

First, $r_i R' = R'$. Give each root $\alpha \in \Delta_+ \setminus \{\alpha_i\}$ a set $K_\alpha$ of $\operatorname{mult}\alpha$ *kinds*. Expand the product: the coefficient of $e^{-\beta}$ in $R'$ is $\sum_S (-1)^{|S|}$, over the finite sets $S$ of kinds with distinct elements whose roots add up to $\beta$. There are finitely many such $S$, since only finitely many positive roots are $\le \beta$. By @lem:rirt-simple-permutes, $r_i$ permutes $\Delta_+ \setminus \{\alpha_i\}$, and by @thm:rirt-weyl-roots it keeps the multiplicities. So we can choose bijections $K_\alpha \to K_{r_i\alpha}$ that together give an involution of all kinds. It maps the sets $S$ for $\beta$ onto the sets for $r_i\beta$, and it keeps $|S|$. So $R'$ has the same coefficient at $e^{-\beta}$ and at $e^{-r_i\beta}$, which says $r_i R' = R'$.

Second, $\langle \rho, \alpha_i^\vee \rangle = 1$ gives $r_i\rho = \rho - \alpha_i$ and $r_i(\rho - \alpha_i) = \rho$. So
$$ r_i\big(e^\rho (1 - e^{-\alpha_i})\big) = e^{\rho - \alpha_i} - e^{\rho} = -e^\rho (1 - e^{-\alpha_i}) . $$
The product of $e^\rho(1 - e^{-\alpha_i})$ and $R'$ is defined, so @lem:wkch-action gives $r_i(e^\rho R) = -e^\rho(1 - e^{-\alpha_i}) R' = -e^\rho R$.
:::

In finite type $e^\rho R = \prod_{\alpha > 0}(e^{\alpha/2} - e^{-\alpha/2})$, the left side of @eq:wchf-identity. For $\widehat{\mathfrak{sl}}_2$, since $r_0(\rho - \beta) = \rho - \alpha_0 - r_0\beta$, the reflection $r_0$ exchanges the terms $e^{\rho - \beta}$ of $e^\rho$ times the sum side of @eq:wkch-opening in pairs: $(0, 0)$ with $(1, 0)$, $(0, 1)$ with $(3, 1)$, and $(1, 3)$ with $(6, 3)$. The two terms of each pair have opposite signs.

::: check chk:wkch-algebra

1. For $\widehat{\mathfrak{sl}}_2$, compute $r_1 e^{\rho - (3, 1)}$ in the form $e^{\rho - (a, b)}$, and compare the signs in the table of @sec:wkch-opening.
2. Give two formal sums $f, g$ with supports in cones such that $f(r_1 g)$ is not defined.
:::
