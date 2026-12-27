---
title: Representations are comodules
---

The additive group acts on the plane $K^2$ by the matrices $\begin{pmatrix} 1 & r \\ 0 & 1 \end{pmatrix}$. For $r \in R$ this is a map of $R^2$, so the action needs all algebras $R$. How can we write it with one linear map over $K$?

Take the algebra $R = K[x] = \mathcal{O}(\mathbb{G}_a)$ and the point $r = x$. Then $e_1$ goes to $e_1$ and $e_2$ goes to $e_2 + x e_1$. All other matrices come from this one, if we put a value for $x$. So the action is stored in the linear map $\rho \colon K^2 \to K^2 \otimes K[x]$ with
$$ \rho(e_1) = e_1 \otimes 1 , \qquad \rho(e_2) = e_2 \otimes 1 + e_1 \otimes x . $$ {#eq:tnag-unipotent}

::: definition def:tnag-representation (Representation)
Let $G$ be an affine group scheme over $K$. A *representation* of $G$ on a vector space $V$ is an action of the group $G(R)$ on the $R$-module $V \otimes R$ by $R$-linear maps, for each $R$ in $\mathsf{CAlg}_K$, such that for each homomorphism $u \colon R \to R'$ the map $1 \otimes u \colon V \otimes R \to V \otimes R'$ satisfies $(1 \otimes u)(g z) = u(g) (1 \otimes u)(z)$. A map of representations is a linear map $f \colon V \to W$ such that all maps $f \otimes 1_R$ commute with $G(R)$. The category of the representations of finite dimension is $\operatorname{Rep}_K(G)$.
:::

Here $u(g) = u \circ g$ is the image of $g$ in $G(R')$. For a space $V$ of finite dimension a representation is a homomorphism $G \to \operatorname{GL}_V$.

::: theorem thm:tnag-comodules (Representations are comodules)
Let $G$ be an affine group scheme over a field $K$, $A = \mathcal{O}(G)$ and $V$ a vector space of any dimension.

1. The representations of $G$ on $V$ correspond to the structures of a right [[comodule]] over $A$ on $V$, by
$$ g(v \otimes 1) = \sum v_0 \otimes v_1(g) \qquad (g \in G(R), \ v \in V) . $$ {#eq:tnag-action}
2. A linear map is a map of representations exactly if it is a map of comodules.
3. The tensor product, the trivial representation and the dual of representations are those of @prop:rphf-comodule-tensor. So $\operatorname{Rep}_K(G)$ is an abelian, rigid, symmetric monoidal category with the flip, and its unit object has the endomorphisms $K$.
:::

::: proof
*Part 1.* Let a representation be given. The identity $1_A$ is a point of $G$ over $A$. Put $\rho(v) = 1_A (v \otimes 1) \in V \otimes A$. Each point $g \colon A \to R$ is the image of $1_A$ under the homomorphism $g$. So the condition on homomorphisms gives $g(v \otimes 1) = (1 \otimes g) \rho(v)$, which is @eq:tnag-action. Since $g$ acts $R$-linearly, $\rho$ determines the representation.

Conversely let $\rho \colon V \to V \otimes A$ be any linear map. For $g \in G(R)$ let $T_g$ be the $R$-linear map of $V \otimes R$ with $T_g(v \otimes 1) = (1 \otimes g) \rho(v)$. These maps satisfy the condition on homomorphisms. We compute
$$ T_g T_h (v \otimes 1) = \bigl( 1 \otimes [g, h] \bigr) (\rho \otimes 1) \rho(v) , \qquad T_{gh}(v \otimes 1) = \bigl( 1 \otimes [g, h] \bigr) (1 \otimes \Delta) \rho(v) . $$
In the first formula $h$ is applied to the last factor, since $T_h$ acts first. If $\rho$ is a coaction, then both agree. Conversely, let both agree for all $g$ and $h$, and take $g = i_1$ and $h = i_2$ in $G(A \otimes A)$. Then $[g, h]$ is the identity, and we get $(\rho \otimes 1) \rho = (1 \otimes \Delta) \rho$. The neutral element acts on $V \otimes R$ as the identity exactly if $(1 \otimes \varepsilon) \rho = 1_V$. In this case each $T_g$ is invertible with the inverse $T_{g^{-1}}$. So the representations are the coactions.

*Part 2.* If $f \otimes 1_A$ commutes with $1_A \in G(A)$, then $\rho_W \circ f = (f \otimes 1) \circ \rho_V$. Conversely this equation gives $(f \otimes 1) T_g = T_g (f \otimes 1)$ for all $g$ by the definition of $T_g$.

*Part 3.* The element $g$ acts on $(V \otimes R) \otimes_R (W \otimes R) = V \otimes W \otimes R$ by $g \otimes g$. By @eq:tnag-action this sends $v \otimes w \otimes 1$ to $\sum v_0 \otimes w_0 \otimes v_1(g) w_1(g)$, which is the coaction of @eq:rphf-comodule-tensor. On the dual $g$ acts by $(g \xi)(v) = \xi(g^{-1} v)$. With $\rho(e_j) = \sum_i e_i \otimes c_{ij}$ we get $(g e^i)(e_j) = c_{ij}(g^{-1}) = S(c_{ij})(g)$, as in that proposition. Since $S \circ S = 1$ and the category is symmetric, each object also has a right dual. Kernels and cokernels of maps of comodules are comodules, and an endomorphism of $K$ is a scalar.
:::

By @thm:rphf-finiteness each representation of $G$, of any dimension, is the union of its subrepresentations of finite dimension. The algebra $A = \mathcal{O}(G)$ with $\rho = \Delta$ is the *regular representation*. By @eq:tnag-action the point $g$ acts on a function $f$ by $(gf)(x) = f(xg)$.

::: example ex:tnag-additive-rep (Two representations of $\mathbb{G}_a$)
@eq:tnag-unipotent is a coaction: both sides of the first law send $e_2$ to $e_2 \otimes 1 \otimes 1 + e_1 \otimes x \otimes 1 + e_1 \otimes 1 \otimes x$. In characteristic $p$ also $x^p$ is primitive. So $\rho(e_2) = e_2 \otimes 1 + e_1 \otimes x^p$ is another representation on $K^2$, by the matrices $\begin{pmatrix} 1 & r^p \\ 0 & 1 \end{pmatrix}$.
:::

## Faithful representations

Let $V$ be a representation of finite dimension with a basis $e_1, \dots, e_n$ and $\rho(e_j) = \sum_i e_i \otimes c_{ij}$. The $c_{ij} \in \mathcal{O}(G)$ are the matrix coefficients of @eq:rphf-coefficients. Let $C(V) \subseteq \mathcal{O}(G)$ be their span. It does not depend on the basis, since it is spanned by the elements $\sum \xi(v_0) v_1$ for $v \in V$ and $\xi \in V^*$. It is a subcoalgebra, since $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$.

::: definition def:tnag-faithful (Faithful representation)
A representation of $G$ on a space $V$ of finite dimension is *faithful* if $G \to \operatorname{GL}_V$ is a closed embedding, that is, if $\mathcal{O}(\operatorname{GL}_V) \to \mathcal{O}(G)$ is surjective.
:::

::: lemma lem:tnag-faithful (Faithfulness and coefficients)
The image of $\mathcal{O}(\operatorname{GL}_V) \to \mathcal{O}(G)$ is the subalgebra generated by $C(V)$ and $S(C(V))$. So $V$ is faithful exactly if the elements $c_{ij}$ and $S(c_{ij})$ generate the algebra $\mathcal{O}(G)$.
:::

::: proof
The map sends $x_{ij}$ to $c_{ij}$, and it is a homomorphism of Hopf algebras, so it sends $S(x_{ij})$ to $S(c_{ij})$. The algebra $K[x_{ij}, 1/\det]$ is generated by the $x_{ij}$ and the $S(x_{ij})$: these are the entries of the inverse matrix, and the determinant of the inverse matrix is $1/\det$.
:::

::: pitfall pit:tnag-kernel (A trivial kernel)
Many books call a representation faithful if the kernel of $G \to \operatorname{GL}_V$ is trivial as a functor, that is, if $G(R) \to \operatorname{GL}_V(R)$ is injective for all $R$. A closed embedding has this property. The converse is also true, but its proof needs a theorem on faithful flatness that this volume does not have. We always use @def:tnag-faithful. It is not enough to look at the points over fields. The representation of $\mathbb{G}_a$ by $x^p$ in @ex:tnag-additive-rep is injective on the points over each field. Its kernel is $\alpha_p$, and its coefficients generate only $K[x^p]$. So it is not faithful.
:::

::: theorem thm:tnag-algebraic (Algebraic groups and limits)
Let $G$ be an affine group scheme over any field $K$, and $A = \mathcal{O}(G)$.

1. $G$ is algebraic exactly if it has a faithful representation of finite dimension.
2. Each finite subset of $A$ lies in a finitely generated Hopf subalgebra of $A$. So $A$ is the directed union of its finitely generated Hopf subalgebras $A_i$, and $G(R)$ is the limit of the groups $G_i(R)$ of the algebraic groups $G_i$ with $\mathcal{O}(G_i) = A_i$.
:::

::: proof
*Part 1.* If $V$ is faithful, then $A$ is a quotient of the finitely generated algebra $\mathcal{O}(\operatorname{GL}_V)$. Conversely let $f_1, \dots, f_r$ generate the algebra $A$. By @thm:rphf-finiteness they lie in a subcomodule $V \subseteq A$ of finite dimension for $\rho = \Delta$. Let $e_1, \dots, e_n$ be a basis of $V$ and $\Delta(e_j) = \sum_i e_i \otimes c_{ij}$. We apply $\varepsilon \otimes 1$ and get
$$ e_j = \sum_i \varepsilon(e_i) \, c_{ij} . $$ {#eq:tnag-regular-coefficients}
So $V \subseteq C(V)$, and the $c_{ij}$ generate $A$. By @lem:tnag-faithful $V$ is faithful.

*Part 2.* A finite subset of $A$ lies in a subcomodule $V$ as in part 1. Let $A_V$ be the subalgebra generated by the $c_{ij}$ and the $S(c_{ij})$. It contains $V$ by @eq:tnag-regular-coefficients. We have $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$, and $\Delta(S(c_{ij})) = \sum_k S(c_{kj}) \otimes S(c_{ik})$ by @thm:hpfm-antipode. Also $S \circ S = 1$. So $\Delta(A_V) \subseteq A_V \otimes A_V$ and $S(A_V) \subseteq A_V$, and $A_V$ is a Hopf subalgebra. Two finitely generated Hopf subalgebras have finite sets of generators, and the union of these sets lies in a third one. So the union is directed. A homomorphism $A \to R$ is a compatible family of homomorphisms $A_i \to R$, and by @eq:tnag-group-law the product is taken in each $A_i$. This is the limit.
:::

::: example ex:tnag-limit (A group that is not algebraic)
Let $\Gamma$ be the group of all roots of unity in $\mathbb{C}$ whose order is a power of 2. It is the union of the groups $\Gamma_k$ of the roots of order dividing $2^k$. So $K[\Gamma]$ is the union of the Hopf subalgebras $K[\Gamma_k]$, and $D(\Gamma)$ is the limit of the groups $D(\Gamma_k) \cong \mu_{2^k}$. The inclusion $\mathbb{Z}/2^k \cong \Gamma_k \subset \Gamma_{k + 1} \cong \mathbb{Z}/2^{k + 1}$ is multiplication by 2, so the map $\mu_{2^{k + 1}} \to \mu_{2^k}$ is $t \mapsto t^2$. A point of $D(\Gamma)$ is a sequence $(t_0, t_1, t_2, \dots)$ with $t_0 = 1$ and $t_{k + 1}^2 = t_k$, as in @fig:tnag-limit. The group $\Gamma$ is not finitely generated, so $D(\Gamma)$ is not algebraic, and it has no faithful representation of finite dimension.
:::

::: figure fig:tnag-limit {fig=f14-tnag-limit width=0.95}
The points of $\mu_1$, $\mu_2$, $\mu_4$ and $\mu_8$ over $\mathbb{C}$. Each arrow is the squaring map. One point of the limit is marked: a sequence in which each entry is the square of the next one.
:::

::: check chk:tnag-representations
1. A representation of $\mathbb{G}_m$ on $K^2$ has $\rho(e_1) = e_1 \otimes x^2$ and $\rho(e_2) = e_2 \otimes x^{-3}$. Is it faithful? What if we leave out $e_2$?
2. In which algebra do you find the point that determines the whole representation?
3. Which step of the proof of @thm:tnag-algebraic uses that $K$ is a field?
:::
