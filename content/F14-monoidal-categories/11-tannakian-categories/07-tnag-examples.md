---
title: Three categories and their groups
---

Here are three categories: the graded spaces, the representations of the abstract group $\mathbb{Z}$, and the representations of a finite group. Each one has a forgetful functor, so each one has a group scheme. Which one is it?

## Graded spaces

::: proposition prop:tnag-graded (Graded spaces)
Let $\Gamma$ be an abelian group and $K$ any field. Let $\mathcal{C}$ be the category of the $\Gamma$-graded spaces $V = \bigoplus_\gamma V_\gamma$ of finite dimension, with $(V \otimes W)_\gamma = \bigoplus_{\alpha \beta = \gamma} V_\alpha \otimes W_\beta$ and the flip. Its group for the forgetful functor is the [[diagonalizable-group-scheme|diagonalizable group scheme]] $D(\Gamma)$. A point $\chi \in \operatorname{Hom}(\Gamma, R^\times)$ acts on $V_\gamma \otimes R$ by the scalar $\chi(\gamma)$.
:::

::: proof
By item 2 of @ex:rphf-comodules a comodule over $K[\Gamma]$ is a $\Gamma$-graded space, with $\rho(v) = v \otimes \gamma$ for $v \in V_\gamma$. The coaction @eq:rphf-comodule-tensor on $V \otimes W$ sends $v \otimes w$ to $v \otimes w \otimes \alpha \beta$ for $v \in V_\alpha$ and $w \in W_\beta$. So $\mathcal{C} = \operatorname{Rep}_K(D(\Gamma))$ with the same tensor product, flip and forgetful functor, and @thm:tnag-recover gives the group. The action is @eq:tnag-action.
:::

For $\Gamma = \mathbb{Z}$ the group is $\mathbb{G}_m$, and $t \in R^\times$ acts on $V_n$ by $t^n$. This is the family of @sec:tnag-opening. The flip matters. With the sign rule for odd degrees, in characteristic different from 2, the forgetful functor is not symmetric.

## Representations of the integers

A representation of the abstract group $\mathbb{Z}$ is a space with one invertible map $T$. How do we find a grading and a nilpotent map in $T$?

::: lemma lem:tnag-jordan (Multiplicative Jordan decomposition)
Let $K$ be an algebraically closed field and $T$ an invertible linear map of a space $V$ of finite dimension over $K$. There is exactly one pair $(T_s, T_u)$ of linear maps such that $T = T_s T_u = T_u T_s$, $T_s$ is diagonalizable and $T_u - 1$ is nilpotent. On $V_\lambda = \{ v : (T - \lambda)^n v = 0 \text{ for some } n \}$ the map $T_s$ is the scalar $\lambda$.
:::

::: proof
By @thm:minp-jordan-chevalley there is exactly one pair $(D, M)$ with $T = D + M$, $DM = MD$, $D$ diagonalizable and $M$ nilpotent. The space $V$ is the direct sum of the $V_\lambda$. The map $D'$ that is $\lambda$ on each $V_\lambda$ and the map $T - D'$ have these properties, so $D = D'$. Since $T$ is invertible, all $\lambda$ with $V_\lambda \neq 0$ are different from $0$, and $D$ is invertible. Put $T_s = D$ and $T_u = 1 + D^{-1} M$. Then $T_s T_u = D + M = T$, and $D^{-1} M$ is nilpotent since $D^{-1}$ and $M$ commute. Conversely let $(T_s, T_u)$ be as in the lemma. Then $T = T_s + T_s (T_u - 1)$, and the second term is nilpotent and commutes with $T_s$. So $T_s = D$ and $T_u = D^{-1} T$.
:::

::: example ex:tnag-jordan (One matrix)
Let $T = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$. The only eigenvalue is 2, so
$$ T_s = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} , \qquad T_u = \begin{pmatrix} 1 & \frac{1}{2} \\ 0 & 1 \end{pmatrix} , \qquad \log T_u = \begin{pmatrix} 0 & \frac{1}{2} \\ 0 & 0 \end{pmatrix} . $$
In @fig:tnag-jordan the map $T_u$ shears the unit square, and $T_s$ makes it larger.
:::

::: figure fig:tnag-jordan {fig=f14-tnag-jordan width=0.95}
The map $T$ of @ex:tnag-jordan in two steps on the unit square. The unipotent part $T_u$ shears it, and the area stays 1. The semisimple part $T_s$ multiplies all vectors by 2.
:::

::: theorem thm:tnag-integers (The group of the representations of $\mathbb{Z}$)
Let $K$ be an algebraically closed field of characteristic 0, and let $G = \mathbb{G}_a \times D(K^\times)$, where $K^\times$ is taken as an abstract group. Let $\mathcal{C}$ be the category of the finite-dimensional representations of the abstract group $\mathbb{Z}$, with the diagonal action on $\otimes$ and the flip.

1. There is an isomorphism of symmetric monoidal categories $\operatorname{Rep}_K(G) \to \mathcal{C}$ that keeps the spaces and the linear maps. So the group of $\mathcal{C}$ for the forgetful functor is $G$.
2. The generator of $\mathbb{Z}$ acts as the point $(1, \operatorname{id})$ of $G(K) = K \times \operatorname{Hom}(K^\times, K^\times)$.
:::

::: proof
*Step 1: representations of $G$.* The points $(r, \chi) = (r, 1)(0, \chi)$ of $G$ are products of commuting points of the two factors. So a representation of $G$ on $V$ is a representation of $\mathbb{G}_a$ and one of $D(K^\times)$ that commute. By @prop:tnag-graded the second one is a grading $V = \bigoplus_{\lambda \in K^\times} V_\lambda$.

For the first one write the coaction of $K[x]$ as $\rho(v) = \sum_i M_i(v) \otimes x^i$. For each $v$ the sum is finite, and $V$ has finite dimension, so $M_i = 0$ for large $i$. The laws of a comodule are
$$ M_0 = 1 , \qquad M_i M_j = \tbinom{i + j}{i} M_{i + j} . $$ {#eq:tnag-additive-comodule}
In characteristic 0 this says $M_i = M^i / i!$ for $M = M_1$, and $M$ is nilpotent. Conversely each nilpotent $M$ gives a coaction, by the binomial formula. So $r \in R$ acts as $\exp(rM)$. The two actions commute over all $R$ exactly if $M$ respects the grading. To see this take $R = K[x] \otimes K[K^\times]$, the point $x$ of $\mathbb{G}_a$ and the point $\lambda \mapsto \lambda$ of $D(K^\times)$. For $v \in V_\lambda$ and $M_i(v) = \sum_\mu w_\mu$ with $w_\mu \in V_\mu$ we compare $\sum_\mu w_\mu \otimes x^i \otimes \mu$ with $\sum_\mu w_\mu \otimes x^i \otimes \lambda$.

So a representation of $G$ is a graded space $V = \bigoplus_\lambda V_\lambda$ with a nilpotent map $M$ of degree $0$, and the maps of representations are the linear maps that respect the grading and commute with $M$.

*Step 2: the functor.* We send $(V, M)$ to $V$ with $T = \lambda \exp(M)$ on $V_\lambda$. This is the action of the point $(1, \operatorname{id})$, which is claim 2. The functor respects tensor products, since the points of $G(K)$ act on $V \otimes W$ by $T \otimes T$. It keeps the flip and the unit object.

*Step 3: the inverse.* Let $T$ be an invertible map of $V$. By @lem:tnag-jordan $T = T_s T_u$, and the spaces $V_\lambda$ on which $T_s = \lambda$ are a grading. The map
$$ M = \log T_u = \sum_{i \geq 1} \frac{(-1)^{i - 1}}{i} (T_u - 1)^i $$
is nilpotent, it respects the grading because $T_u$ commutes with $T_s$, and $\exp(M) = T_u$. In the other direction, if $T = \lambda \exp(M)$ on $V_\lambda$, then $T_s$ is $\lambda$ on $V_\lambda$ and $T_u = \exp(M)$ by the uniqueness in the lemma, and $\log \exp(M) = M$. So the two constructions are inverse to each other on objects.

*Step 4: morphisms.* Let $h \colon V \to W$ be linear with $hT = T'h$. Then $h$ maps $V_\lambda$ to $W_\lambda$, since $(T' - \lambda)^n h = h (T - \lambda)^n$. So $h T_s = T'_s h$, hence $h T_u = T'_u h$, and $h$ commutes with $M$ and $M'$, which are polynomials in $T_u$ and $T'_u$. Conversely a map that respects the gradings and commutes with $M$ and $M'$ satisfies $hT = T'h$. So the functor is an isomorphism of categories. By @thm:tnag-recover the group of $\mathcal{C}$ is $G$.
:::

The abstract group $\mathbb{Z}$ has one generator, and $G$ has a large algebra of functions $K[x] \otimes K[K^\times]$. The finite-dimensional representations of $\mathbb{Z}$ see all eigenvalues at once, and each homomorphism $\chi \colon K^\times \to K^\times$ gives a natural family that is $\chi(\lambda)$ on $V_\lambda$. Over a field that is not algebraically closed the group is different (@exr:tnag-integers-real).

## Finite groups

::: example ex:tnag-finite-groups (Tannaka's theorem for finite groups again)
Let $\Gamma$ be a finite group and $K$ any field. By item 1 of @ex:rphf-comodules the representations of $\Gamma$ are the comodules over $K^\Gamma$. So $\operatorname{Rep}_K(\Gamma)$ is the category of the constant group scheme $G$ with $\mathcal{O}(G) = K^\Gamma$. By @thm:tnag-recover the tensor automorphisms of $\omega$ over $K$ are the elements of $G(K)$, and by @ex:tnag-groups $G(K) = \Gamma$.
:::

::: check chk:tnag-examples
1. Find $T_s$, $T_u$ and $\log T_u$ for $T = \begin{pmatrix} 3 & 6 \\ 0 & 3 \end{pmatrix}$.
2. Where does the proof of @thm:tnag-integers use characteristic 0? Show that in characteristic $p$ each $T$ with $T - 1$ nilpotent satisfies $T^{p^k} = 1$ for some $k$.
3. Which group belongs to the $\mathbb{Z}/2$-graded spaces with the flip, in characteristic 2?
:::
