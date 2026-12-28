---
title: Cohomology of the sheaf of holomorphic functions
---

[[sheaf-cohomology|Sheaf cohomology]] is defined with injective or flasque resolutions, and nobody computes with them. For $\mathcal{O}$ we want a resolution by differential forms. It works because smooth functions can be cut off, so sheaves of smooth objects have no cohomology in positive degrees.

::: lemma lem:stei-fine (Modules over the smooth functions) {lean="none: Mathlib has sheaf cohomology, but not this vanishing"}
Let $X$ be a smooth manifold, $\mathcal{C}^\infty$ the sheaf of its smooth complex functions and $\mathcal{F}$ a sheaf of $\mathcal{C}^\infty$-modules. Then $H^q(U, \mathcal{F}) = 0$ for each open $U \subseteq X$ and each $q \ge 1$.
:::

::: proof
Let $\mathcal{G}(V) = \prod_{x \in V} \mathcal{F}_x$ for open $V$. This sheaf is [[flasque-sheaf|flasque]], it is a $\mathcal{C}^\infty$-module, and it contains $\mathcal{F}$. Let $\mathcal{Q} = \mathcal{G}/\mathcal{F}$ with the projection $\pi : \mathcal{G} \to \mathcal{Q}$. We show that $\pi : \mathcal{G}(U) \to \mathcal{Q}(U)$ is onto.

Let $s \in \mathcal{Q}(U)$. There are an open cover $(U_i)$ of $U$ and sections $g_i \in \mathcal{G}(U_i)$ with $\pi(g_i) = s$ on $U_i$. Let $(\chi_i)$ be a smooth partition of unity on $U$ with $\operatorname{supp}\chi_i \subseteq U_i$ (@thm:pou-partition-exists). The section $\chi_ig_i$ is $0$ on $U_i \setminus \operatorname{supp}\chi_i$, so we can extend it by $0$ to $U$. The sum $g = \sum_i \chi_ig_i$ is locally finite. Since $\pi$ is linear over $\mathcal{C}^\infty$, $\pi(g) = \sum_i \chi_is = s$.

By @thm:drvf-flasque the groups $H^q(U, \mathcal{G})$ are $0$ for $q \ge 1$. So the long exact sequence @eq:drvf-sheaf-long gives $H^1(U, \mathcal{F}) = 0$ and $H^{q + 1}(U, \mathcal{F}) \cong H^q(U, \mathcal{Q})$ for $q \ge 1$. The sheaf $\mathcal{Q}$ is a $\mathcal{C}^\infty$-module too, so induction on $q$ ends the proof.
:::

::: theorem thm:stei-dolbeault (Dolbeault) {lean="none: Mathlib has no forms of type (p, q) on complex manifolds"}
Let $X$ be a complex manifold and $p, q \ge 0$. Then
$$ H^q(X, \Omega^p) \cong \frac{\{\omega \in \mathcal{E}^{p, q}(X) : \bar\partial\omega = 0\}}{\bar\partial\mathcal{E}^{p, q - 1}(X)} , $$ {#eq:stei-dolbeault}
where $\mathcal{E}^{p, -1} = 0$. In particular $H^q(X, \mathcal{O})$ is the space of the $\bar\partial$-closed forms of type $(0, q)$ modulo the exact ones.
:::

::: proof
Consider the sequence of sheaves $0 \to \Omega^p \to \mathcal{E}^{p, 0} \to \mathcal{E}^{p, 1} \to \dots$ with the maps $\bar\partial$. By definition $\Omega^p$ is the kernel of the first $\bar\partial$. Each point has a neighborhood that a chart maps onto a polydisc, and there each closed form of type $(p, q)$ with $q \ge 1$ is exact by @cor:hart-polydisc. So the sequence is exact on the stalks. By @lem:stei-fine the sheaves $\mathcal{E}^{p, q}$ are acyclic. By @thm:drvf-acyclic such a resolution computes $H^q(X, \Omega^p)$.
:::

The quotient in @eq:stei-dolbeault is the **Dolbeault cohomology** $H^{p, q}(X)$ of $X$. It gives $H^q(X, \Omega^p) = 0$ for $q > n$ at once, since there are no forms of type $(p, q)$. For a polydisc @cor:hart-polydisc shows that all $H^q$ with $q \ge 1$ are $0$. On a pseudoconvex open set we know how to solve $\bar\partial u = f$ from Chapter 5, but for $q \ge 2$ our solutions need not be smooth. A second resolution takes care of this.

::: corollary cor:stei-vanishing (Pseudoconvex open sets) {lean="none: rests on thm:dbar-higher"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex. Then $H^q(\Omega, \mathcal{O}) = 0$ for all $q \ge 1$.
:::

::: proof
For open $V \subseteq \Omega$ let $\mathcal{L}^q(V)$ be the space of the forms $u$ of type $(0, q)$ on $V$ such that the coefficients of $u$, and those of $\bar\partial u$ in the sense of distributions, are in $L^2_{\mathrm{loc}}(V)$. This is a sheaf. It is a $\mathcal{C}^\infty$-module, since
$$ \bar\partial(\chi u) = \bar\partial\chi \wedge u + \chi\,\bar\partial u . $$ {#eq:stei-product}
To prove this for distributions, let $v \in L^2_{\mathrm{loc}}(V)$ and let $\beta$ be a test function. Then
$$ -\int \chi v \, \bar\partial_j\beta \, d\lambda = -\int v \, \bar\partial_j(\chi\beta) \, d\lambda + \int v \, (\bar\partial_j\chi)\beta \, d\lambda = \langle \chi\,\bar\partial_jv + (\bar\partial_j\chi)v, \, \beta\rangle . $$

The sequence $0 \to \mathcal{O} \to \mathcal{L}^0 \to \mathcal{L}^1 \to \dots$ is exact. At $\mathcal{L}^0$ this is @lem:dbar-weyl: a function in $L^2_{\mathrm{loc}}$ with $\bar\partial u = 0$ is holomorphic. At $\mathcal{L}^q$ with $1 \le q \le n$ let $f$ be a closed section on a ball. The ball is pseudoconvex, so by @cor:dbar-local there is $u$ with coefficients in $L^2_{\mathrm{loc}}$ and $\bar\partial u = f$. Hence $u$ is a section of $\mathcal{L}^{q - 1}$. For $q > n$ the sheaf is $0$.

By @lem:stei-fine and @thm:drvf-acyclic $H^q(\Omega, \mathcal{O})$ is the space of the closed elements of $\mathcal{L}^q(\Omega)$ modulo $\bar\partial\mathcal{L}^{q - 1}(\Omega)$. Now we apply @cor:dbar-local on $\Omega$ itself. It says that this quotient is $0$.
:::

Both resolutions compute the same group. So @thm:stei-dolbeault now gives more than the corollary says at first sight: for a *smooth* closed form $f$ of type $(0, q)$ on $\Omega$ there is a *smooth* $u$ with $\bar\partial u = f$, for each $q \ge 1$.

## Two computations by Laurent series

By @thm:plsh-holomorphy each domain of holomorphy is pseudoconvex. In particular, products of open sets in $\mathbb{C}$ are pseudoconvex. If all sets of a cover and all their finite intersections are biholomorphic to pseudoconvex open sets, the complex of the cover computes $H^q$ by @cor:grss-leray-cover. For a cover by $U$ and $V$ this means that
$$ H^1(U \cup V, \mathcal{O}) \cong \mathcal{O}(U \cap V)/\bigl(\mathcal{O}(U) + \mathcal{O}(V)\bigr) , \qquad H^q(U \cup V, \mathcal{O}) = 0 \quad (q \ge 2) . $$ {#eq:stei-two-sets}

::: example ex:stei-projective-line (The projective line)
Cover $\mathbb{P}^1$ by $U = \mathbb{C}$ with the coordinate $z$ and $V = \mathbb{P}^1 \setminus \{0\}$ with the coordinate $1/z$. Both are copies of $\mathbb{C}$. A function on $U \cap V = \mathbb{C} \setminus \{0\}$ is a Laurent series $\sum_k c_kz^k$. The part with $k \ge 0$ is holomorphic on $U$, and the part with $k < 0$ on $V$. So $H^1(\mathbb{P}^1, \mathcal{O}) = 0$. Theorem B will say that such groups are $0$ on a Stein manifold. Here the group is $0$ although $\mathbb{P}^1$ is not Stein.
:::

::: example ex:stei-punctured (The plane without the origin)
Let $\Omega = \mathbb{C}^2 \setminus \{0\}$, $U = \{z \ne 0\}$ and $V = \{w \ne 0\}$. By @thm:hart-laurent each $f \in \mathcal{O}(U \cap V)$ is a series
$$ f = \sum_{(i, j) \in \mathbb{Z}^2} c_{ij}z^iw^j $$ {#eq:stei-laurent}
that converges normally on each compact subset of $\{zw \ne 0\}$. The terms with $j \ge 0$ converge normally on the compact subsets of $U$, because $|w|^j$ grows with $|w|$. So their sum is in $\mathcal{O}(U)$. In the same way the terms with $i \ge 0$ and $j < 0$ have their sum in $\mathcal{O}(V)$. Conversely functions of $\mathcal{O}(U)$ have only terms with $j \ge 0$, and those of $\mathcal{O}(V)$ only terms with $i \ge 0$. The coefficients are unique. So @eq:stei-two-sets gives
$$ H^1(\Omega, \mathcal{O}) \cong \Bigl\{\sum_{i, j \ge 1} c_{ij}z^{-i}w^{-j} \text{ that converge for all } z, w \ne 0\Bigr\} . $$ {#eq:stei-punctured}
The exponents are in @fig:stei-punctured. The classes of $z^{-i}w^{-j}$ with $i, j \ge 1$ are linearly independent, so the group has infinite dimension. Each class is given by a function that is a locally uniform limit of finite sums of them. In particular the class of $1/(zw)$ in @ex:stei-obstruction is not $0$. This proves again that $a_1z + a_2w = 1$ has no solution on $\Omega$.

Which form belongs to $1/(zw)$ in @thm:stei-dolbeault? With $N = |z|^2 + |w|^2$ we have
$$ \frac{1}{zw} = \frac{\bar w}{zN} + \frac{\bar z}{wN} , \qquad \bar\partial\Bigl(\frac{\bar w}{zN}\Bigr) = -\bar\partial\Bigl(\frac{\bar z}{wN}\Bigr) = \frac{\bar z \, d\bar w - \bar w \, d\bar z}{N^2} . $$ {#eq:stei-kernel}
The first summand is smooth on $U$ and the second one on $V$. So the class belongs to the form in @eq:hart-form, up to a sign that depends on conventions. There we saw in another way that this form is not $\bar\partial u$ for any $u$.
:::

::: figure fig:stei-punctured {fig=n15-stei-punctured width=0.7}
The exponents $(i, j)$ of the Laurent monomials $z^iw^j$. Those with $j \ge 0$ are holomorphic on $U = \{z \ne 0\}$, those with $i \ge 0$ on $V = \{w \ne 0\}$. The filled dots in the quarter $i, j \le -1$ are left. They give $H^1(\mathbb{C}^2 \setminus \{0\}, \mathcal{O})$.
:::

::: check chk:stei-dolbeault
1. Why does @lem:stei-fine not apply to $\mathcal{O}$ on a complex manifold?
2. Find the class in $H^1(\mathbb{C}^2 \setminus \{0\}, \mathcal{O})$ of the function $(z + w)^2/(z^2w^2)$ on $\{zw \ne 0\}$.
3. Compute $H^2(\mathbb{P}^1, \mathcal{O})$ and $H^2(\mathbb{C}^2 \setminus \{0\}, \mathcal{O})$.
:::
