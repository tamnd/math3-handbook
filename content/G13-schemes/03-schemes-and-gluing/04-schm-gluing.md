---
title: Gluing
---

## The theorem

**Gluing data for schemes** are gluing data for locally ringed spaces in which each piece is a scheme (@sec:lrs-open). They consist of schemes $X_i$, open sets $U_{ij} \subseteq X_i$ with $U_{ii} = X_i$, and isomorphisms $\varphi_{ij} : U_{ij} \to U_{ji}$ with $\varphi_{ii} = \mathrm{id}$ and $\varphi_{ji} = \varphi_{ij}^{-1}$. For all $i, j, l$ they satisfy the *cocycle condition*
$$ \varphi_{ij}(U_{ij} \cap U_{il}) = U_{ji} \cap U_{jl} \quad \text{and} \quad \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \ \text{ on } U_{ij} \cap U_{il} . $$ {#eq:schm-cocycle}
Some $U_{ij}$ may be empty. For two pieces the condition holds by itself: in each triple two indices are equal, and then it says only that $\varphi_{ji} = \varphi_{ij}^{-1}$.

::: theorem thm:schm-glue (Gluing of schemes)
Let gluing data $(X_i, U_{ij}, \varphi_{ij})$ for schemes be given.

1. There are a scheme $X$ and morphisms $\psi_i : X_i \to X$ with the following properties. Each $\psi_i$ is an isomorphism from $X_i$ to an open subscheme of $X$, and the sets $\psi_i(X_i)$ cover $X$. For all $i, j$ we have $\psi_i(U_{ij}) = \psi_i(X_i) \cap \psi_j(X_j)$, and $\psi_i = \psi_j \circ \varphi_{ij}$ on $U_{ij}$. The scheme $X$ with the $\psi_i$ is unique up to a unique isomorphism that respects the $\psi_i$.
2. For every scheme $Y$ the map $f \mapsto (f \circ \psi_i)_i$ is a bijection from the morphisms $X \to Y$ to the families of morphisms $f_i : X_i \to Y$ with $f_i = f_j \circ \varphi_{ij}$ on $U_{ij}$ for all $i, j$.
3. The map $a \mapsto (\psi_i^\flat(a))_i$ is an isomorphism from $\Gamma(X, \mathcal{O}_X)$ to the ring of the families $a_i \in \Gamma(X_i, \mathcal{O}_{X_i})$ with $a_i|_{U_{ij}} = \varphi_{ij}^\flat(a_j|_{U_{ji}})$ for all $i, j$.
4. Let $A$ be a ring and let each $X_i$ have a morphism $\pi_i$ to $\operatorname{Spec} A$. If $\pi_i = \pi_j \circ \varphi_{ij}$ on $U_{ij}$ for all $i, j$, then there is exactly one morphism $\pi : X \to \operatorname{Spec} A$ with $\pi \circ \psi_i = \pi_i$ for all $i$.
:::

::: proof
1. @thm:lrs-glue-spaces gives a locally ringed space $X$ with the $\psi_i$ and its uniqueness. We show that $X$ is a scheme. Let $x \in X$. Then $x = \psi_i(y)$ for some $i$ and some $y \in X_i$. Since $X_i$ is a scheme, $y$ has an affine open neighbourhood $U \subseteq X_i$. Its image $\psi_i(U)$ is open in $\psi_i(X_i)$, so it is open in $X$. It is isomorphic to $U$ as a locally ringed space, so it is an affine open neighbourhood of $x$.
2. This is part 2 of @thm:lrs-glue-spaces, since the morphisms of schemes are all morphisms of locally ringed spaces.
3. Take $Y = \operatorname{Spec}\mathbb{Z}[t]$ in part 2. By @thm:aff-adjunction a morphism $X \to Y$ is an element of $\Gamma(X, \mathcal{O}_X)$, and composition with $\psi_i$ is the pullback of functions. The condition $f_i = f_j \circ \varphi_{ij}$ becomes $a_i|_{U_{ij}} = \varphi_{ij}^\flat(a_j|_{U_{ji}})$. The map is a homomorphism of rings, since each $\psi_i^\flat$ is one.
4. This is part 2 for $Y = \operatorname{Spec} A$.
:::

::: lean thm:schm-glue
:::

By @thm:aff-adjunction the $\pi_i$ in part 4 are ring homomorphisms $A \to \Gamma(X_i, \mathcal{O}_{X_i})$. So the condition says that the transition maps are $A$-linear.

## Two gluings of two lines

Let $k$ be a field. Take two lines $X_1 = \operatorname{Spec} k[t]$ and $X_2 = \operatorname{Spec} k[u]$, with $U_{12} = D(t)$ and $U_{21} = D(u)$. There are two natural ways to glue them: by $u = t$ and by $u = 1/t$ (@fig:schm-two-gluings).

::: figure fig:schm-two-gluings {fig=g13-schm-two-gluings width=0.95}
Two lines glued outside their origins. Left: the rule $u = t$ puts each point on the point below it, and the two origins stay apart at the same place. Right: the rule $u = 1/t$ turns the second line around, and its origin closes the first line.
:::

::: example ex:schm-two-origins (The line and the plane with two origins)
1. *The line.* Glue by $u = t$, and call the result $X$. By @thm:schm-glue a global function is a pair $a(t)$, $b(u)$ with $a(t) = b(t)$ in $k[t, t^{-1}]$. So $\Gamma(X, \mathcal{O}_X) = k[t]$. The morphism $u_X : X \to \operatorname{Spec} k[t]$ of @cor:aff-canonical-map sends both origins to the point $(t)$. It is not injective, so $X$ is not affine. The two affine lines in $X$ meet in $D(t)$, which is affine.
2. *The plane.* Glue two copies of $\operatorname{Spec} k[x, y]$ along the complements of the origins by the identity. The two planes are affine open sets in the result, and they meet in the punctured plane, which is not affine (@prop:aff-punctured). So an intersection of two affine open sets of a scheme need not be affine.
:::

By @thm:schm-glue the gluing by $u = 1/t$ gives the projective line over $k$. The two schemes have the same affine pieces and the same overlaps. Only the rule on the overlap is different. Chapter 6 excludes the first kind by the condition *separated*.

## Projective space

In G7, $\mathbb{P}^n$ is covered by $n + 1$ [[standard-affine-piece|standard affine pieces]] $U_i$, and the coordinates on $U_i$ are the quotients $x_j/x_i$ (@def:pvar-piece). We take these pieces, with coefficients in any ring $A$. To see that the cocycle condition holds, we put all rings into one large ring. Let
$$ L = A[x_0^{\pm 1}, \dots, x_n^{\pm 1}] , \qquad A_i = A\Bigl[ \frac{x_0}{x_i}, \dots, \frac{x_n}{x_i} \Bigr] \subseteq L . $$ {#eq:schm-pieces}
The $n$ quotients $x_j/x_i$ with $j \ne i$ are algebraically independent over $A$, so $A_i$ is a polynomial ring in $n$ variables. For $i \ne j$ we have $x_l/x_j = (x_l/x_i)(x_j/x_i)^{-1}$. So
$$ A_i\Bigl[\Bigl( \frac{x_j}{x_i} \Bigr)^{-1}\Bigr] = A_j\Bigl[\Bigl( \frac{x_i}{x_j} \Bigr)^{-1}\Bigr] =: A_{ij} \qquad \text{as subrings of } L . $$ {#eq:schm-overlap}

::: definition def:schm-projective-space (Projective space over a ring) {lean="none: Mathlib has no projective space over a ring as a scheme"}
Let $A$ be a ring and $n \ge 0$. Let $U_i = \operatorname{Spec} A_i$ for $i = 0, \dots, n$, let $U_{ij} = D(x_j/x_i) = \operatorname{Spec} A_{ij} \subseteq U_i$, and let $\varphi_{ij} : U_{ij} \to U_{ji}$ be the morphism of the identity of $A_{ij}$. The **projective n-space over a ring** $A$ is the scheme $\mathbb{P}^n_A$ that is glued from these data. It has a morphism $\mathbb{P}^n_A \to \operatorname{Spec} A$.
:::

The *cocycle condition* holds for this reason. The set $U_{ij} \cap U_{il}$ is the spectrum of the subring $A_{ijl} \subseteq L$ that is generated by $A_{ij}$ and $A_{il}$. This ring is symmetric in $i$, $j$ and $l$, and all three morphisms on it are given by the identity of $A_{ijl}$. The rings $A_{ij}$ contain $A$, and the transition maps are $A$-linear, so part 4 of @thm:schm-glue gives the morphism to $\operatorname{Spec} A$. @fig:schm-p2 shows the three pieces for $n = 2$.

::: figure fig:schm-p2 {fig=g13-schm-p2 width=0.95}
The projective plane from three affine planes. Left: the points of $\mathbb{P}^2(\mathbb{F}_2)$, with the four points of $U_0$ and the three points outside it. Right: the rings of the pieces, of the overlaps and of the triple overlap, all as subrings of $L$.
:::

If $A = k$ is a field, then the set $\mathbb{P}^n_k(k)$ of the $k$-morphisms $\operatorname{Spec} k \to \mathbb{P}^n_k$ is the projective space of G7. If $A = 0$, then all $U_i$ are empty, and $\mathbb{P}^n_0 = \varnothing$. For $n = 0$ there is one piece $\operatorname{Spec} A$. A homomorphism $A \to B$ gives a morphism $\mathbb{P}^n_B \to \mathbb{P}^n_A$, glued from the morphisms $\operatorname{Spec} B_i \to \operatorname{Spec} A_i$.

::: proposition prop:schm-projective-functions (Functions on projective space) {lean="none: the statement uses projective space over a ring as a scheme, which Mathlib does not have"}
Let $A$ be a ring and $n \ge 0$. Then $\Gamma(\mathbb{P}^n_A, \mathcal{O}) = A$. If $n \ge 1$ and $A \ne 0$, then $\mathbb{P}^n_A$ is not affine.
:::

::: proof
By part 3 of @thm:schm-glue a global function is a family of $a_i \in A_i$ with $a_i = a_j$ in $A_{ij} \subseteq L$. So it is one element of $\bigcap_i A_i$. The ring $L$ is a free $A$-module with the basis of the monomials $x^e = x_0^{e_0} \cdots x_n^{e_n}$ for $e \in \mathbb{Z}^{n+1}$. The submodule $A_i$ is spanned by those with $e_0 + \dots + e_n = 0$ and $e_j \ge 0$ for all $j \ne i$. For $n \ge 1$ an element of $A_0 \cap A_1$ has only monomials with all $e_j \ge 0$ and sum $0$, so only the monomial $1$. For $n = 0$ we have $A_0 = A$.

Let $n \ge 1$, let $\mathfrak{m}$ be a maximal ideal of $A$, and suppose that $\mathbb{P}^n_A$ is affine. Then $\mathbb{P}^n_A \to \operatorname{Spec} A$ is an isomorphism (@cor:aff-canonical-map). But $U_0 = \operatorname{Spec} A[t_1, \dots, t_n]$ has the two different points $(\mathfrak{m}, t_1, t_2, \dots, t_n)$ and $(\mathfrak{m}, t_1 - 1, t_2, \dots, t_n)$ over $\mathfrak{m}$.
:::

G7 proved over an algebraically closed field that a regular function on an irreducible projective variety is constant (@cor:mrat-constant). Here we compared monomials, and the ring of coefficients played no part. Chapter 7 constructs $\mathbb{P}^n_A$ in one step from the graded ring $A[x_0, \dots, x_n]$.

::: check chk:schm-gluing
1. Glue two copies of $\operatorname{Spec} k[t]$ along $U_{12} = U_{21} = \varnothing$. What do you get? Is it affine?
2. Let $A \ne 0$. Which of $x_1/x_0$, $x_0/x_1$ and $x_2/x_1$ lie in $A_{12}$, and which are units there?
3. What is $\Gamma(\mathbb{P}^2_{\mathbb{Z}/6}, \mathcal{O})$? Is $\mathbb{P}^2_{\mathbb{Z}/6}$ connected?
4. Three pieces $X_1 = X_2 = X_3 = \operatorname{Spec} k[t]$ are glued along $D(t)$ in each pair, with $\varphi_{12}$ and $\varphi_{23}$ given by $t \mapsto t^{-1}$. What must $\varphi_{13}$ be?
:::
