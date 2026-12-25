---
title: Enough injectives
---

## Sheaves

Let $X$ be a topological space, and let $\mathsf{Sh}(X, \mathsf{Ab})$ be the category of the sheaves of abelian groups on $X$. At each point a sheaf has one group, the stalk, and we can embed each stalk in a divisible group.

Let $x \in X$ and let $E$ be an abelian group. The skyscraper sheaf $x_\ast E$ (@def:shv-skyscraper) has the sections $E$ on the open sets that contain $x$, and $0$ on the others. For a sheaf $\mathcal{F}$ there is a natural isomorphism
$$ \operatorname{Hom}(\mathcal{F}, x_\ast E) \cong \operatorname{Hom}(\mathcal{F}_x, E) . $$ {#eq:resl-skyscraper-adjoint}
Indeed, a morphism $\mathcal{F} \to x_\ast E$ is a family of homomorphisms $\mathcal{F}(U) \to E$, one for each open $U \ni x$, that agree with the restrictions. Such a family is one homomorphism from the stalk $\mathcal{F}_x$, by the universal property of the stalk (@def:shv-stalk). So $x_\ast$ is right adjoint to the stalk functor, and the stalk functor is exact (@thm:shv-abelian).

::: theorem thm:resl-sheaves (Sheaves have enough injectives) {lean="none: the statement uses the category of sheaves of abelian groups on a space as an abelian category with its derived functors, which Mathlib does not have"}
Let $X$ be a topological space. Every sheaf of abelian groups on $X$ has a mono into an injective sheaf of the form $\prod_{x \in X} x_\ast E_x$ with divisible groups $E_x$.
:::

::: proof
Let $\mathcal{F}$ be a sheaf. For each $x$ choose a mono $j_x\colon \mathcal{F}_x \to E_x$ into a divisible group (@thm:injf-enough-injectives, for $R = \mathbb{Z}$, and @thm:injf-pid-divisible). The sheaf $x_\ast E_x$ is injective by @prop:resl-adjoint. Limits of sheaves are taken on sections, so the product $\mathcal{I} = \prod_x x_\ast E_x$ is the sheaf with $\mathcal{I}(U) = \prod_{x \in U} E_x$, and it is injective as a product of injective objects (@exr:resl-product). By @eq:resl-skyscraper-adjoint the $j_x$ give a morphism $\mathcal{F} \to \mathcal{I}$. It sends a section $s \in \mathcal{F}(U)$ to the family of the $j_x(s_x)$ with $x \in U$. If all $j_x(s_x)$ are $0$, all germs of $s$ are $0$, and $s = 0$ (@prop:shv-germs-equal). So the morphism is one to one on sections, and it is mono.
:::

A section of $\mathcal{I}$ is any choice of one element for each point, as in @fig:resl-skyscrapers. In this chapter we write $\mathbb{Z}$ for the constant sheaf $\underline{\mathbb{Z}}$ (@def:shv-constant).

::: figure fig:resl-skyscrapers {fig=a10-resl-skyscrapers width=0.95}
The constant sheaf $\mathbb{Z}$ on a line inside the product of the skyscraper sheaves $x_\ast\mathbb{Q}$. Left: a section of $\mathbb{Z}$ on an open interval has the same value at all points. Right: a section of the product has any rational value at each point.
:::

::: example ex:resl-sierpinski (The Sierpiński space)
Let $S = \{0, 1\}$, where the open sets are $\varnothing$, $\{1\}$ and $S$. A sheaf of abelian groups on $S$ is a homomorphism $\mathcal{F}(S) \to \mathcal{F}(\{1\})$ (@prop:shv-sierpinski). The stalk at $0$ is $\mathcal{F}(S)$ and the stalk at $1$ is $\mathcal{F}(\{1\})$. The skyscrapers are $0_\ast E = (E \to 0)$ and $1_\ast E = (E \xrightarrow{1} E)$, and the constant sheaf is $\mathbb{Z} = (\mathbb{Z} \xrightarrow{1} \mathbb{Z})$. Hence $0 \to \mathbb{Z} \to 1_\ast\mathbb{Q} \to 1_\ast(\mathbb{Q}/\mathbb{Z}) \to 0$ is an injective resolution: on each stalk it is the sequence of @ex:resl-z-injective.

The proof of @thm:resl-sheaves with $E_0 = E_1 = \mathbb{Q}$ gives the larger sheaf $\mathcal{I} = 0_\ast\mathbb{Q} \times 1_\ast\mathbb{Q}$, which is $(\mathbb{Q}^2 \to \mathbb{Q})$ with $(a, b) \mapsto b$. An integer $n$ goes to $(n, n)$ on $S$ and to $n$ on $\{1\}$. The map $(a, b) \mapsto (a - b,\ b + \mathbb{Z})$ shows that the quotient $\mathcal{I}/\mathbb{Z}$ is $0_\ast\mathbb{Q} \times 1_\ast(\mathbb{Q}/\mathbb{Z})$. It is injective, so we have a second resolution of length $1$. By @cor:resl-unique the two are homotopy equivalent. The second one has one more summand $0_\ast\mathbb{Q}$ in both terms.
:::

## Too few projectives

::: proposition prop:resl-no-projectives (Too few projective sheaves) {lean="none: the statement uses the category of sheaves of abelian groups on a space as an abelian category with its derived functors, which Mathlib does not have"}
The constant sheaf $\mathbb{Z}$ on the space $\mathbb{R}$ is not a quotient of a projective sheaf. So $\mathsf{Sh}(\mathbb{R}, \mathsf{Ab})$ does not have enough projectives.
:::

For an open set $U \subseteq \mathbb{R}$ let $\mathbb{Z}_U$ be the subsheaf of $\mathbb{Z}$ whose sections on $W$ are the $s \in \mathbb{Z}(W)$ with $s_x = 0$ for all $x \in W \setminus U$. This is a condition on germs, so $\mathbb{Z}_U$ is a sheaf. Its stalk is $\mathbb{Z}$ at the points of $U$. At a point $x \notin U$ every germ of $\mathbb{Z}_U$ is $0$, so the stalk is $0$. @fig:resl-no-projective shows the open sets that we need.

::: figure fig:resl-no-projective {fig=a10-resl-no-projective width=0.95}
The sets $V$ and $\mathbb{R} \setminus \{0\}$ cover the line. The interval $W$ contains $0$, which is not in the second set, and a point $w$, which is not in $V$.
:::

::: proof
Let $\pi\colon \mathcal{P} \to \mathbb{Z}$ be a morphism from a projective sheaf. We show that the stalk $\pi_0$ at the point $0$ is $0$. Then $\pi$ is not epi, since the stalk of $\mathbb{Z}$ at $0$ is $\mathbb{Z}$.

Let $W$ be an open interval with $0 \in W$. Choose $w \in W$ with $w \neq 0$, and an open interval $V$ with $0 \in V$ and $w \notin V$. Every point of $\mathbb{R}$ is in $V$ or in $U = \mathbb{R} \setminus \{0\}$. So the morphism $\mathbb{Z}_V \oplus \mathbb{Z}_U \to \mathbb{Z}$ with $(s, t) \mapsto s + t$ is onto on each stalk, and it is epi. Since $\mathcal{P}$ is projective, $\pi = \alpha + \beta$ with $\alpha\colon \mathcal{P} \to \mathbb{Z}_V$ and $\beta\colon \mathcal{P} \to \mathbb{Z}_U$.

Let $q \in \mathcal{P}(W)$. The sections of $\mathbb{Z}$ on the connected set $W$ are the constant functions. The section $\alpha(q)$ is $0$ at $w$, so $\alpha(q) = 0$. The section $\beta(q)$ is $0$ at the point $0$, so $\beta(q) = 0$. Hence $\pi(q) = 0$ for each $q \in \mathcal{P}(W)$. The open intervals around $0$ are a basis of neighborhoods of $0$, so $\pi_0 = 0$.
:::

On a finite space each point has a smallest neighborhood, and there are enough projectives (@exr:resl-finite-space).

## One theorem for all

Modules and sheaves have enough injectives for a common reason. A *generator* of a category $\mathcal{A}$ is an object $G$ that separates morphisms: for $f \neq g$ from $A$ to $B$ there is $h\colon G \to A$ with $fh \neq gh$.

::: definition def:resl-grothendieck-category (Grothendieck category)
A **Grothendieck category** is an abelian category that has all coproducts, in which filtered colimits are exact, and that has a generator.
:::

::: lean def:resl-grothendieck-category
:::

For modules over a ring $R$, the module $R$ is a generator. For sheaves on $X$, the direct sum of the sheaves $\mathbb{Z}_U$ over all open $U$ is a generator, because $\operatorname{Hom}(\mathbb{Z}_U, \mathcal{F}) \cong \mathcal{F}(U)$. This holds for every open $U$ of every space: a morphism is given by the image of the section $1$ over $U$, as in the solution of @exr:resl-finite-space. Filtered colimits of sheaves are exact, since they commute with stalks and are exact for abelian groups.

::: theorem thm:resl-grothendieck (Grothendieck, stated)
Every Grothendieck category has enough injectives [@grothendieck1957].
:::

::: lean thm:resl-grothendieck
:::

::: check chk:resl-enough-injectives
1. Let $X$ have one point. What do @thm:resl-sheaves and its proof say?
2. Which step of the proof of @prop:resl-no-projectives fails on a discrete space?
3. Find an injective resolution of the sheaf $(0 \to \mathbb{Z})$ on the Sierpiński space.
:::
