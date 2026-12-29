---
title: Sheafification
---

This section turns each presheaf into a sheaf in the best possible way, by the continuous sections of its étalé space. It computes the result on finite spaces, gives the skyscraper sheaves, and shows that sheaves of abelian groups form an abelian category.

## The sheaf of a presheaf

::: definition def:shv-sheafification (Sheafification)
A **sheafification** of a presheaf $F$ on $X$ is a sheaf $F^{\#}$ with a morphism $\eta \colon F \to F^{\#}$ such that each morphism $\varphi \colon F \to G$ to a sheaf $G$ is $\psi \circ \eta$ for exactly one morphism $\psi \colon F^{\#} \to G$.
:::

::: lean def:shv-sheafification
:::

Two sheafifications of $F$ are isomorphic by exactly one isomorphism that respects $\eta$, as for every universal property. The étalé space gives one.

::: theorem thm:shv-sheafification (Sheafification)
Let $F$ be a presheaf on $X$, let $F^{\#}(U)$ be the set of the continuous sections of $\pi \colon \operatorname{Et}(F) \to X$ over $U$, and let $\eta_U(s) = \hat{s}$. Then $(F^{\#}, \eta)$ is a sheafification of $F$, and $\eta_x \colon F_x \to F^{\#}_x$ is a bijection for each $x \in X$. So $\mathsf{Sh}(X)$ is a reflective subcategory of $\mathsf{PSh}(X)$ (@def:adj-reflective).
:::

::: proof
$F^{\#}$ is a sheaf by @prop:shv-continuous. A continuous section $\sigma$ agrees with some $\hat{s}$ near each point $x$, by the proof of @thm:shv-etale-equivalence, so $\eta_x$ is onto. If $\hat{s}$ and $\hat{t}$ have the same germ at $x$, then $[s]_x = \hat{s}(x) = \hat{t}(x) = [t]_x$, so $\eta_x$ is injective.

Let $\varphi \colon F \to G$ with $G$ a sheaf. The maps $\varphi_x$ form a map $\operatorname{Et}(F) \to \operatorname{Et}(G)$ over $X$, which is continuous, since it sends the basic set of $s$ into the basic set of $\varphi_U(s)$. Composing sections with it gives $F^{\#} \to G^{\#}$, and $G^{\#} \cong G$ by @thm:shv-etale-equivalence. This is a morphism $\psi$ with $\psi \circ \eta = \varphi$. If $\psi'$ is another one, then $\psi_x \circ \eta_x = \psi'_x \circ \eta_x$, so $\psi_x = \psi'_x$ for each $x$. So $\psi_U(\sigma)$ and $\psi'_U(\sigma)$ have the same germs, and they are equal by @prop:shv-germs-equal. By @thm:adj-universal-arrows, $F \mapsto F^{\#}$ is a left adjoint of the inclusion.
:::

::: lean thm:shv-sheafification
:::

In particular, $\eta$ is an isomorphism exactly when $F$ is a sheaf, and a presheaf and its sheafification have the same stalks.

## Sheafification on finite spaces

On a finite space, $F_x = F(U_x)$. A continuous section $\sigma$ over $U$ equals some $\hat{s}$ on an open set around $x$, which contains $U_x$. So $\sigma(y) = s|_{U_y}$ for $y \in U_x$, and the values $g_x = \sigma(x)$ satisfy $g_x|_{U_y} = g_y$. Conversely, a family with this property is $\hat{g}_x$ on each $U_x$, so it is continuous. Hence
$$ F^{\#}(U) = \{ (g_x)_{x \in U} : g_x \in F(U_x), \ g_x|_{U_y} = g_y \text{ for all } x \in U, \ y \in U_x \} , \qquad \eta_U(s) = (s|_{U_x})_{x \in U} . $$ {#eq:shv-finite-sheafify}
This is the sheaf of @prop:shv-finite with the values $F(U_x)$. The function `Sheafify` lists these families one point at a time, and also returns the map $\eta$.

::: algorithm alg:shv-sheafify (Sheafification on a finite space) {lean="none: its spec is the description of sheaves on a finite space by families on the least open sets, which has no Lean form yet"}
1. for each open set $U$
2. | for the points $x$ of $X$ in order, set $g_x = -1$ outside $U$, and try each $g_x \in F(U_x)$ inside $U$
3. | keep $g_x$ when $g_x|_{U_y} = g_y$ or $g_y|_{U_x} = g_x$ holds for each earlier point $y \in U$ that it applies to
4. | the complete families are the sections $F^{\#}(U)$, and restriction to $V$ sets the entries outside $V$ to $-1$
5. let $\eta_U$ send $s \in F(U)$ to the family $(s|_{U_x})_{x \in U}$
:::

```go file=examples/F6/sheaf/sheaf.go region=sheafify
g := make([]int, s.N)
var walk func(x int)
walk = func(x int) {
    if x == s.N {
        where[i][key(g)] = len(sections[i])
        sections[i] = append(sections[i], append([]int(nil), g...))
        return
    }
    if u>>x&1 == 0 {
        g[x] = -1
        walk(x + 1)
        return
    }
    for t := 0; t < p.Stalk(x); t++ {
        g[x] = t
        if p.compatible(g, u, x) {
            walk(x + 1)
        }
    }
}
walk(0)
```

The tests run the function on three presheaves for each of the $29$ topologies on $3$ points. In each case the result passes @alg:shv-check, the stalks do not change, and $\eta$ is a bijection on every open set when the presheaf is a sheaf.

::: example ex:shv-sheafify (Three sheafifications)
1. *The span space.* For the constant presheaf $P$ with the value $\{0, 1\}$, @eq:shv-finite-sheafify gives the sets of @fig:shv-sheafification. The only change is over $\{a, b\}$, where the $2$ constants become all $4$ pairs.
2. *A discrete space.* On the discrete space $\{p, q\}$, the constant presheaf $P$ with the value $\{0, 1\}$ has $P^{\#}(\{p, q\}) = \{0, 1\}^2$, with $4$ elements, as @prop:shv-discrete requires.
3. *Too many sections.* For the presheaf $F$ of @ex:shv-non-sheaves with $F(\{p, q\}) = \{0, 1\}$, all stalks are points. So $F^{\#}$ is a point on each open set, and $\eta$ is not injective on global sections.
:::

::: figure fig:shv-sheafification {fig=f6-shv-sheafification width=0.95}
The constant presheaf on the span space and its sheafification. Left: the constant presheaf $P$ with $P(U) = \{0, 1\}$ for $U \ne \varnothing$ and $P(\varnothing)$ a point, with the identity maps as restrictions between nonempty open sets. The sets have $1$, $2$, $2$, $2$ and $2$ elements, and gluing fails for the cover of $\{a, b\}$ by $\{a\}$ and $\{b\}$. Right: the sheafification $P^{\#}$ has $1$, $2$, $2$, $4$ and $2$ elements. Here $P^{\#}(\{a, b\})$ is the set of all $4$ pairs, while $P^{\#}(X) = \{0, 1\}$, since $X$ is the smallest open set that contains $c$. The unit $P \to P^{\#}$ is a bijection on each open set except $\{a, b\}$.
:::

The first two instances are cases of a fact that holds on every space.

::: proposition prop:shv-constant (The sheaf of the constant presheaf) {lean="none: identifying the sheafification of the constant presheaf with the sheaf of locally constant maps needs the universal property of sheafification for this pair, which is long"}
For each set $A$, the sheafification of the constant presheaf $P_A$ is the constant sheaf $\underline{A}$. If $U$ has $n$ components and each is open, then $\underline{A}(U) \cong A^n$.
:::

::: proof
By @sec:shv-etale, $\operatorname{Et}(P_A) = X \times A$ with $A$ discrete. Its continuous sections over $U$ are the continuous maps $U \to A$, the locally constant functions. Such a function is constant on each connected set, and the components are open, so it is a choice of one value on each component.
:::

On all $29$ topologies on $3$ points, the program finds $|\underline{\{0, 1\}}(U)| = 2^k$ for an open set $U$ with $k$ components.

## Skyscraper sheaves

::: definition def:shv-skyscraper (Skyscraper sheaf)
Let $x \in X$ and let $A$ be a set. The **skyscraper sheaf** $x_\ast A$ has $x_\ast A(U) = A$ when $x \in U$ and a one-point set when $x \notin U$. Its restriction maps are the identity of $A$ and the maps to a point.
:::

::: lean def:shv-skyscraper
:::

It is a sheaf: a cover of an open set $U$ with $x \in U$ has a member $U_i$ that contains $x$. Restriction to $U_i$ is the identity of $A$, so locality holds, and a compatible family glues to its entry there. Its stalk at $y$ is $A$ when every open set around $y$ contains $x$, that is, when $y$ lies in the closure of $\{x\}$, and a point otherwise. @fig:shv-skyscraper shows two instances, and on the Sierpiński space, where $\{1\}$ is open, $1_\ast A$ has the stalk $A$ at both points.

::: figure fig:shv-skyscraper {fig=f6-shv-skyscraper width=0.95}
Skyscraper sheaves. Left: the skyscraper sheaf at $0$ on $\mathbb{R}$ with the value $A$: $F(U) = A$ when $0 \in U$, and $F(U)$ is a point when $0 \notin U$. Its stalk is $A$ at $0$ and a point at each $x \ne 0$. Right: the skyscraper sheaf at $a$ on the span space, with $|A| = 3$. The sets $F(\varnothing)$, $F(\{a\})$, $F(\{b\})$, $F(\{a, b\})$, $F(X)$ have $1$, $3$, $1$, $3$ and $3$ elements. The stalks are $A$ at $a$ and at $c$, and a point at $b$, since the closure of $\{a\}$ is $\{a, c\}$.
:::

## Sheaves of abelian groups

Sheaves of abelian groups with the morphisms of presheaves of groups form a category $\mathsf{Sh}(X, \mathsf{Ab})$. The construction of $F^{\#}$ keeps the group structure, since the stalks are abelian groups and germs add pointwise.

::: theorem thm:shv-abelian (Sheaves of abelian groups form an abelian category)
The category $\mathsf{Sh}(X, \mathsf{Ab})$ is abelian (@def:abc-abelian). The kernel of $\varphi \colon F \to G$ is $U \mapsto \ker \varphi_U$, and its cokernel is the sheafification of the presheaf $U \mapsto G(U) / \varphi_U(F(U))$. Kernels, cokernels and images commute with taking stalks, and a sequence is exact exactly when it is exact on each stalk.
:::

::: proof
Sums of morphisms are taken sectionwise, and $U \mapsto F(U) \times G(U)$ is a sheaf, the direct sum. If $\varphi(s)$ is $0$ on each set of a cover, it is $0$ by locality, so the kernels $\ker \varphi_U$ form a sheaf, and it is the kernel in $\mathsf{Sh}(X, \mathsf{Ab})$. The presheaf quotient $Q$ is a cokernel among presheaves. Sheafification is a left adjoint, so it preserves colimits (@thm:adj-preserves-limits), and $Q^{\#}$ is the cokernel among sheaves. A stalk is a filtered colimit. Filtered colimits and finite limits of abelian groups are computed on the underlying sets, so they commute by @thm:lim-filtered-commute, and colimits commute with colimits. With $Q_x \cong Q^{\#}_x$, the kernel and the cokernel of $\varphi$ have the stalks $\ker \varphi_x$ and $G_x / \varphi_x(F_x)$.

Let $\varphi$ be a monomorphism, so that its kernel is $0$. The canonical morphism from $F$ to the kernel of $G \to \operatorname{coker} \varphi$ is a bijection on each stalk, since this holds for abelian groups. So it is an isomorphism by @thm:shv-stalks-iso. Dually, an epimorphism is the cokernel of its kernel. Exactness compares an image with a kernel, and both commute with stalks, so @thm:shv-stalks-iso decides it on stalks.
:::

::: lean thm:shv-abelian
:::

::: example ex:shv-abelian (Kernels and cokernels of sheaves)
1. *A kernel.* Let $S$ be the sheaf of smooth functions on the open sets of $\mathbb{R}$, and $\partial \colon S \to S$ the derivative, a morphism of sheaves of abelian groups. A smooth function with derivative $0$ is constant on each component, so $\ker \partial = \underline{\mathbb{R}}$.
2. *A cokernel without sheafification.* An open set of $\mathbb{R}$ is a disjoint union of open intervals, and on each interval a smooth function has a smooth antiderivative. So each $\partial_U$ is onto, the presheaf cokernel is $0$, and $0 \to \underline{\mathbb{R}} \to S \to S \to 0$ is exact on every open set.
3. *A cokernel with sheafification.* In @prop:shv-exponential, the presheaf cokernel of $\exp$ is $0$ on each small disk and not $0$ on $\mathbb{C} \setminus \{0\}$. The cokernel in $\mathsf{Sh}(X, \mathsf{Ab})$ is its sheafification, which is $0$.
:::

The cokernel needs the sheafification: the presheaf quotient need not be a sheaf, even when every stalk map is onto.

::: proposition prop:shv-exponential (The exponential is onto only locally) {lean="none: local logarithms give exactness on stalks, but the proof that the identity of the punctured complex plane has no continuous logarithm needs a winding argument, which is long"}
On $X = \mathbb{C} \setminus \{0\}$, the sequence of sheaves of abelian groups $0 \to \underline{2 \pi i \mathbb{Z}} \to C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times) \to 0$, with the inclusion and $f \mapsto \exp \circ f$, is exact. The map $C(X, \mathbb{C}) \to C(X, \mathbb{C}^\times)$ is not onto.
:::

::: proof
The map is a homomorphism from addition to multiplication. Its kernel consists of the continuous functions with values in $2 \pi i \mathbb{Z}$, which are the locally constant ones. On stalks it is onto: for $g \in C(U, \mathbb{C}^\times)$ and $x \in U$, $g$ maps a small disk around $x$ into the disk around $g(x)$ with radius $|g(x)|$. Choose $c \in \mathbb{C}$ with $e^c = g(x)$. On that disk $\ell(w) = c + \operatorname{Log}(w / g(x))$ is continuous, with the principal logarithm $\operatorname{Log}$ on the right half-plane, and $\exp \circ \ell$ is the identity. So $\ell \circ g$ is a continuous logarithm of $g$ near $x$. Suppose $\exp \circ f = z$ on $X$. Then $f(e^{it}) - it \in 2 \pi i \mathbb{Z}$ is continuous in $t \in [0, 2 \pi]$, so it is constant. At $t = 0$ and $t = 2 \pi$ it gives $f(1) = f(1) - 2 \pi i$, a contradiction.
:::

So the presheaf cokernel is $0$ on each small disk and not $0$ on $X$. Its sheafification is $0$, since its stalks are $0$, and the sequence is exact although $\exp$ is not onto on global sections.

::: check chk:shv-sheafification
1. What is the sheafification of the presheaf of bounded continuous functions on $\mathbb{R}$?
2. On the span space, what is $(a_\ast A)(\{b\})$, and what is the stalk of $a_\ast A$ at $c$?
3. Is a morphism of sheaves of abelian groups that is onto on each stalk an epimorphism in $\mathsf{Sh}(X, \mathsf{Ab})$?
:::
