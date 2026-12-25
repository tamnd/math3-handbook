---
title: Integrating a homomorphism
---

Let $G$ and $H$ be Lie groups, and let $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ be a homomorphism of their Lie algebras. We look for a homomorphism $F \colon G \to H$ with $dF_e = \varphi$. The idea is to look for the graph of $F$. The [[graph-of-function|graph]] of a homomorphism is a subgroup of $G \times H$, and Section 4.2 makes subgroups from subalgebras. @fig:lcor-graph shows two examples.

::: figure fig:lcor-graph {fig=g12-lcor-graph width=1.0}
Graphs in $\mathbb{R} \times U(1)$ and in $U(1) \times U(1)$, drawn as angles in units of a full turn. (a) The graph of $t \mapsto e^{2\pi ict}$ with $c = 3/2$ is a subgroup $K$ that has exactly one point over each $t \in \mathbb{R}$. (b) Over the circle the same subalgebra gives a closed curve with two points over each $e^{2\pi it}$. So it is not the graph of a map from the circle.
:::

::: theorem thm:lcor-integrate (Integration of homomorphisms) {lean="none: the proof needs the Frobenius theorem on integral manifolds, which Mathlib does not have"}
Let $G$ be a simply connected Lie group and $H$ a Lie group, with the Lie algebras $\mathfrak{g}$ and $\mathfrak{h}$. For each homomorphism $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ of Lie algebras there is exactly one homomorphism $F \colon G \to H$ of Lie groups with $dF_e = \varphi$.
:::

The step from $\varphi$ to $F$ is the **integration of a Lie algebra homomorphism**. We say that $\varphi$ integrates to $F$, and that $F$ is the integral of $\varphi$.

::: proof
The group $G$ is connected, so there is at most one $F$ (@thm:lgp-homomorphism).

The Lie algebra of $G \times H$ is $\mathfrak{g} \oplus \mathfrak{h}$ with the bracket @eq:gliea-product. The graph $\mathfrak{k} = \{ (X, \varphi(X)) : X \in \mathfrak{g} \}$ is a subalgebra, because
$$ [(X, \varphi(X)), (Y, \varphi(Y))] = ([X, Y], [\varphi(X), \varphi(Y)]) = ([X, Y], \varphi([X, Y])) . $$
Let $K$ be the connected Lie subgroup of $G \times H$ with the algebra $\mathfrak{k}$ (@thm:lcor-subgroup). The two projections restrict to homomorphisms of Lie groups $\pi_G \colon K \to G$ and $\pi_H \colon K \to H$, since the inclusion of $K$ is smooth. The differential of $\pi_G$ is $(X, \varphi(X)) \mapsto X$, which is bijective from $\mathfrak{k}$ to $\mathfrak{g}$. Since $K$ is connected and $G$ is simply connected, $\pi_G$ is an isomorphism (@lem:lcor-covering-hom). Put $F = \pi_H \circ \pi_G^{-1}$. This is a homomorphism of Lie groups, and its differential is $X \mapsto (X, \varphi(X)) \mapsto \varphi(X)$.
:::

@fig:lcor-graph shows the step that needs a simply connected $G$. The covering $\pi_G$ always exists, but over a circle it can have more than one sheet.

::: corollary cor:lcor-simply-connected-iso (Simply connected groups with the same algebra) {lean="none: the proof needs the Frobenius theorem on integral manifolds, which Mathlib does not have"}
Let $G$ and $H$ be simply connected Lie groups. Each isomorphism $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ integrates to an isomorphism $F \colon G \to H$.
:::

::: proof
Let $\varphi$ integrate to $F$, and $\varphi^{-1}$ to $F' \colon H \to G$. Then $F' \circ F$ has the differential $\varphi^{-1} \circ \varphi = \mathrm{id}$, so it is the identity of $G$ by uniqueness. In the same way $F \circ F'$ is the identity of $H$.
:::

::: example ex:lcor-integrate (Two integrals)
1\. Let $\lambda \colon \mathfrak{g} \to \mathbb{R}$ be linear and $0$ on all brackets. If $G$ is simply connected, then there is exactly one homomorphism $F \colon G \to \mathbb{R}$ with the differential $\lambda$. The group $SO(2)$ shows that this can fail for other groups: a homomorphism from a compact group to $\mathbb{R}$ has a compact subgroup as its image, and $\{0\}$ is the only one.

2\. By @thm:sltw-classification the algebra $\mathfrak{sl}(2, \mathbb{C})$ has an irreducible representation of each dimension $m + 1 \ge 1$. The group $SL(2, \mathbb{C})$ is simply connected: by @thm:gsub-polar it is diffeomorphic to $SU(2) \times \mathbb{R}^3$. So each of them is the differential of a representation of $SL(2, \mathbb{C})$. Section 4.8 looks at them again.
:::

## Groups that are not simply connected

Let $G$ be connected, with the universal covering group $p \colon \widetilde G \to G$. We identify the algebra of $\widetilde G$ with $\mathfrak{g}$ by $dp$. Then each $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ integrates to a homomorphism $\widetilde F \colon \widetilde G \to H$, and the question is whether $\widetilde F$ comes from $G$.

::: corollary cor:lcor-descend (When a homomorphism descends) {lean="none: the proof needs the Frobenius theorem on integral manifolds, which Mathlib does not have"}
Let $G$ be a connected Lie group, $H$ a Lie group and $\varphi \colon \mathfrak{g} \to \mathfrak{h}$ a homomorphism of Lie algebras. Let $\widetilde F \colon \widetilde G \to H$ be its integral. There is a homomorphism $F \colon G \to H$ with $dF_e = \varphi$ exactly if $\widetilde F(z) = e$ for each $z$ in a set of generators of $\ker p \cong \pi_1(G, e)$. Then $F$ is unique, and $F \circ p = \widetilde F$.
:::

::: proof
If $F$ exists, then $F \circ p$ has the differential $\varphi$ too, so $F \circ p = \widetilde F$, and $\widetilde F$ is $e$ on $\ker p$. Conversely let $\widetilde F$ be $e$ on generators of $\ker p$. Then it is $e$ on $\ker p$, and $F(p(x)) = \widetilde F(x)$ defines a homomorphism on $p(\widetilde G) = G$. It is smooth, because near each point it is a local inverse of $p$ followed by $\widetilde F$. The differential of $F \circ p$ gives $dF_e = \varphi$. The uniqueness is @thm:lgp-homomorphism.
:::

To use the corollary we need the value of $\widetilde F$ at the end of a lifted loop. We can find it without $\widetilde G$. Let $\gamma \colon [0, 1] \to G$ be a smooth path with $\gamma(0) = e$, and let $\tilde\gamma$ be its lift from $\tilde e$. Then $h(t) = \widetilde F(\tilde\gamma(t))$ is the solution of
$$ h^{-1}h' = \varphi(\gamma^{-1}\gamma') , \qquad h(0) = e . $$ {#eq:lcor-development}
Indeed a homomorphism takes the left velocity of a curve to the left velocity of its image, and $\tilde\gamma$ and $\gamma$ have the same left velocity in $\mathfrak{g}$. By @lem:gexp-left-velocity there is only one solution. So $\varphi$ integrates to $G$ exactly if @eq:lcor-development has a closed solution for each loop in a set of generators of $\pi_1(G, e)$.

::: example ex:lcor-descend-so3 (Two tests on $SO(3)$)
By @thm:gsub-pi1-classical the group $\pi_1(SO(3))$ has two elements, and the loop $\gamma(t) = R(\mathbf{n}, 2\pi t)$ of one full turn is the generator. Its left velocity is the constant $2\pi\hat{\mathbf{n}}$, where $\hat{\mathbf{n}}$ is the matrix of $v \mapsto \mathbf{n} \times v$. So the solution of @eq:lcor-development is $h(t) = \exp(2\pi t\varphi(\hat{\mathbf{n}}))$, and $\varphi$ integrates to $SO(3)$ exactly if $\exp(2\pi\varphi(\hat{\mathbf{n}})) = e$.

1\. Let $\varphi = (d\rho_1)^{-1}$. By @thm:lgp-su2-so3 it takes $\hat{\mathbf{n}}$ to $\mathbf{n}/2$, and $\exp(\pi\mathbf{n}) = \cos\pi + \sin\pi \, \mathbf{n} = -1$. So $\varphi$ does not integrate. This is @ex:lcor-no-inverse again.

2\. Let $\varphi \colon \mathfrak{so}(3) \to \mathfrak{gl}(V)$ be a representation on a complex space $V$ of finite dimension. For $\mathbf{n} = \mathbf{e}_3$ the operator $\varphi(\hat{\mathbf{e}}_3)$ is diagonalizable with the eigenvalues $-is$, where $2s$ is an integer: in $\mathfrak{sl}(2, \mathbb{C})$ the element $2i\varphi(\hat{\mathbf{e}}_3)$ plays the part of $h$ in @cor:ssla-integer-eigenvalues. So $\varphi$ integrates to $SO(3)$ exactly if all $s$ are integers.
:::

::: pitfall pit:lcor-connected (Two hypotheses on $G$)
@thm:lcor-integrate needs that $G$ is connected and that loops in $G$ can be shrunk. Without the second, $F$ may not exist. Without the first, $F$ may not be unique. The two homomorphisms $A \mapsto 1$ and $A \mapsto \det A$ from $O(3)$ to $\{1, -1\}$ have the same differential $0$.
:::

::: check chk:lcor-integrate
1. Let $G$ be simply connected and $H$ abelian and connected. Let $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$. Find all homomorphisms $G \to H$.
2. Why is the group $K$ in the proof of @thm:lcor-integrate not always closed in $G \times H$ if $G$ is a torus?
3. For which $c$ does the linear map $\varphi(ix) = icx$ on $i\mathbb{R}$ integrate to a homomorphism $U(1) \to U(1)$? Use @eq:lcor-development with the loop $\gamma(t) = e^{2\pi it}$.
:::
