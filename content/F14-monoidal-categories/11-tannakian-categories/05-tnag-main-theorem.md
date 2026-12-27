---
title: The main theorem
---

We continue with the pairs $(V, N)$ of a space of finite dimension and a nilpotent map. Give $V \otimes W$ the map $N \otimes 1 + 1 \otimes N$. What does this do to the coalgebra $B$ of @ex:tnag-nilpotent?

The binomial formula gives $(N \otimes 1 + 1 \otimes N)^k = \sum_{i + j = k} \binom{k}{i} N^i \otimes N^j$. So by @eq:tnag-nilpotent-coaction
$$ \rho(v \otimes w) = \sum_{i, j} N^i v \otimes N^j w \otimes \tbinom{i + j}{i} d_{i + j} . $$
If $B$ is an algebra with $d_i d_j = \binom{i + j}{i} d_{i + j}$, then this is $\sum v_0 \otimes w_0 \otimes v_1 w_1$. So the tensor product of the category gives a product on $B$. In characteristic 0 we have $d_i = d_1^i / i!$, so $B = K[d_1]$ with $d_1$ primitive. This is $\mathcal{O}(\mathbb{G}_a)$, and $r \in R$ acts on $V \otimes R$ by $\sum_i r^i N^i / i! = \exp(rN)$. We have found the group.

::: definition def:tnag-neutral (Neutral Tannakian category)
Let $K$ be a field. A **neutral Tannakian category** over $K$ is a $K$-linear abelian category $\mathcal{C}$ with a rigid symmetric monoidal structure such that:

- the isomorphism classes of objects form a set, the functor $\otimes$ is $K$-bilinear on morphisms, and $\operatorname{End}(I) = K$;
- there is an exact, faithful, $K$-linear functor $\omega \colon \mathcal{C} \to \mathsf{Vect}_K$ that is strong monoidal and *symmetric*: with the flip $\tau$ of spaces, $\omega(\sigma_{X, Y}) \circ \varphi_{X, Y} = \varphi_{Y, X} \circ \tau$ for all $X$ and $Y$.
:::

The functor $\omega$ is a [[fibre-functor|fibre functor]]. Its values have finite dimension, and it is automatically faithful, by @cor:rgpv-faithful. The category $\operatorname{Rep}_K(G)$ of an affine group scheme is an example, by @thm:tnag-comodules.

For $R$ in $\mathsf{CAlg}_K$ let $\omega_R$ be the functor $X \mapsto \omega(X) \otimes R$ to the category $\mathsf{Mod}_R$ of $R$-modules. It is strong monoidal for $\otimes_R$. Let $\operatorname{Aut}^{\otimes}(\omega)(R)$ be the group of the monoidal natural isomorphisms $\omega_R \Rightarrow \omega_R$. An element is a family of $R$-linear automorphisms $\theta_X$ of $\omega(X) \otimes R$ that is natural and satisfies $\theta_{X \otimes Y} = \theta_X \otimes_R \theta_Y$ and $\theta_I = 1$, where we identify by $\varphi$ and $\varphi_0$. A homomorphism $R \to R'$ gives $\operatorname{Aut}^{\otimes}(\omega)(R) \to \operatorname{Aut}^{\otimes}(\omega)(R')$ by $- \otimes_R R'$.

::: theorem thm:tnag-deligne-milne (Reconstruction of a group from its category)
Let $\mathcal{C}$ be a neutral Tannakian category over a field $K$ with the functor $\omega$ of @def:tnag-neutral.

1. The functor $G = \operatorname{Aut}^{\otimes}(\omega) \colon \mathsf{CAlg}_K \to \mathsf{Grp}$ is an affine group scheme over $K$.
2. $G(R)$ acts on $\omega(X) \otimes R$ for each $X$, and with these actions $\omega$ becomes an equivalence $\mathcal{C} \to \operatorname{Rep}_K(G)$ of symmetric monoidal categories.
:::

*Plan of the proof.* The coalgebra $B$ of @thm:tnag-coalgebra is universal for natural transformations $\omega \to \omega \otimes V$. The tensor product of $\mathcal{C}$ gives a product on $B$, and the symmetry makes it commutative. A homomorphism of algebras $B \to R$ is a monoidal family over $R$. The duals make each such family invertible, and this gives the antipode. @fig:tnag-main shows which data give which part.

::: figure fig:tnag-main {fig=f14-tnag-main width=0.95}
The steps of the main theorem. Above: the structure of the category that is used. Below: what it gives for $B$. The last box is the group scheme $G$ with $\mathcal{O}(G) = B$.
:::

::: lemma lem:tnag-two-variables (Two and three objects)
Let $\mathcal{C}$, $\omega$, $B$ and $\rho$ be as in @thm:tnag-coalgebra. For each vector space $V$ each family of linear maps $\theta_{X, Y} \colon \omega(X) \otimes \omega(Y) \to \omega(X) \otimes \omega(Y) \otimes V$ that is natural in $X$ and in $Y$ has the form
$$ v \otimes w \mapsto \sum v_0 \otimes w_0 \otimes u(v_1 \otimes w_1) $$ {#eq:tnag-two-variables}
for exactly one linear map $u \colon B \otimes B \to V$. The same holds for three objects and linear maps $B \otimes B \otimes B \to V$.
:::

::: proof
Fix $Y$ and put $E_Y = \operatorname{Hom}_K(\omega(Y), \omega(Y) \otimes V)$. Since $\omega(Y)$ has finite dimension, $\operatorname{Hom}_K(\omega(Y), \omega(X) \otimes \omega(Y) \otimes V) = \omega(X) \otimes E_Y$. So $\theta_{-, Y}$ is a natural transformation $\omega \to \omega \otimes E_Y$. By @eq:tnag-universal it is given by exactly one linear map $u_Y \colon B \to E_Y$. Let $t \colon Y \to Y'$ be a morphism. Since $\theta$ is natural in $Y$, the two linear maps $b \mapsto (\omega(t) \otimes 1) \circ u_Y(b)$ and $b \mapsto u_{Y'}(b) \circ \omega(t)$ define the same natural transformation in $X$. By the uniqueness in @eq:tnag-universal they are equal. So for each $b \in B$ the maps $u_Y(b)$ are natural in $Y$. So the family $u_Y(b)$ is given by exactly one element of $\operatorname{Hom}_K(B, V)$. It depends linearly on $b$, and we get one linear map $B \to \operatorname{Hom}_K(B, V)$, that is, $u \colon B \otimes B \to V$. For three objects we fix the third one and repeat the step. This is the exchange of ends of @thm:cody-fubini, done by hand.
:::

*Proof of @thm:tnag-deligne-milne.* Let $B$ and $\rho$ be as in @thm:tnag-coalgebra. We identify $\omega(X) \otimes \omega(Y)$ with $\omega(X \otimes Y)$ by $\varphi$.

*Step 1: the product.* The coaction $\rho_{X \otimes Y}$ is a family of maps $\omega(X) \otimes \omega(Y) \to \omega(X) \otimes \omega(Y) \otimes B$ that is natural in $X$ and $Y$. By @lem:tnag-two-variables there is exactly one linear map $B \otimes B \to B$, written as a product, with
$$ \rho_{X \otimes Y}(v \otimes w) = \sum v_0 \otimes w_0 \otimes v_1 w_1 . $$ {#eq:tnag-product}
The isomorphism $\varphi_0$ identifies $\omega(I)$ with $K$. So there is an element $e \in B$ with $\rho_I(1) = 1 \otimes e$.

*Step 2: $B$ is a commutative bialgebra.* Each law is an equation between two natural families, and we use the uniqueness in @lem:tnag-two-variables.

- *Associative.* The morphism $\alpha \colon (X \otimes Y) \otimes Z \to X \otimes (Y \otimes Z)$ is a morphism of $\mathcal{C}$, and by @eq:mnct-lax-assoc $\omega(\alpha)$ is the associator of spaces. Since $\rho$ is natural, $\sum v_0 \otimes w_0 \otimes z_0 \otimes (v_1 w_1) z_1 = \sum v_0 \otimes w_0 \otimes z_0 \otimes v_1 (w_1 z_1)$. So $(ab)c = a(bc)$ in $B$.
- *Unit.* The morphism $\lambda_X \colon I \otimes X \to X$ and @eq:mnct-lax-unit give $\sum v_0 \otimes e v_1 = \sum v_0 \otimes v_1$. By @eq:tnag-universal, $eb = b$. In the same way $be = b$. So $e$ is the unit of $B$, and from now on we write $1$ for it.
- *Commutative.* The symmetry $\sigma_{X, Y}$ is a morphism of $\mathcal{C}$, and $\omega(\sigma_{X, Y})$ is the flip. So $\sum w_0 \otimes v_0 \otimes v_1 w_1 = \sum w_0 \otimes v_0 \otimes w_1 v_1$, and $ab = ba$.
- *Coproduct.* The map $\rho_{X \otimes Y}$ is a coaction. We insert @eq:tnag-product in both sides of the law $(1 \otimes \Delta) \rho = (\rho \otimes 1) \rho$ and get
$$ \sum v_0 \otimes w_0 \otimes \Delta(v_1 w_1) = \sum v_0 \otimes w_0 \otimes v_1 w_1 \otimes v_2 w_2 . $$
So $\Delta(ab) = \Delta(a) \Delta(b)$. The law $(1 \otimes \varepsilon) \rho = 1$ gives $\varepsilon(ab) = \varepsilon(a) \varepsilon(b)$. The coaction on $\omega(I) = K$ gives $\Delta(1) = 1 \otimes 1$ and $\varepsilon(1) = 1$.

*Step 3: points are monoidal families.* Let $R$ be a commutative algebra. An $R$-linear map of $\omega(X) \otimes R$ is given by a $K$-linear map $\omega(X) \to \omega(X) \otimes R$. So by @eq:tnag-universal for $V = R$ the natural transformations $\omega_R \Rightarrow \omega_R$ are the families
$$ \theta^u_X(v \otimes 1) = \sum v_0 \otimes u(v_1) , \qquad u \in \operatorname{Hom}_K(B, R) . $$
We have $\theta^u \theta^{u'}(v \otimes 1) = \sum v_0 \otimes u(v_1) u'(v_2)$. So the composition is the convolution $u * u'$, and $\theta^u = 1$ for $u = \eta_R \circ \varepsilon$. By @eq:tnag-product
$$ \theta^u_{X \otimes Y}(v \otimes w) = \sum v_0 \otimes w_0 \otimes u(v_1 w_1) , \qquad (\theta^u_X \otimes_R \theta^u_Y)(v \otimes w) = \sum v_0 \otimes w_0 \otimes u(v_1) u(w_1) . $$
By @lem:tnag-two-variables these are equal for all $X$ and $Y$ exactly if $u(ab) = u(a) u(b)$ for all $a, b \in B$. The condition $\theta^u_I = 1$ is $u(1) = 1$. So the monoid of the monoidal natural transformations $\omega_R \Rightarrow \omega_R$ is the set $\operatorname{Hom}(B, R)$ of homomorphisms of algebras with the convolution.

*Step 4: the antipode.* Each object of $\mathcal{C}$ has a left dual, and $\omega_R$ is strong monoidal. By @thm:rgpv-transformation-iso each monoidal natural transformation $\omega_R \Rightarrow \omega_R$ is an isomorphism. So $\operatorname{Hom}(B, R)$ is a group for each $R$, and it is $\operatorname{Aut}^{\otimes}(\omega)(R)$. For $R = B$ the identity map $1_B$ has an inverse $S$ in this group. This says $S * 1_B = \eta \circ \varepsilon = 1_B * S$, so $S$ is an antipode. Hence $B$ is a commutative Hopf algebra. By @thm:tnag-hopf the functor $G = \operatorname{Aut}^{\otimes}(\omega)$ is an affine group scheme with $\mathcal{O}(G) = B$. This is claim 1.

*Step 5: the equivalence.* By @thm:tnag-comodules the $B$-comodules of finite dimension are the objects of $\operatorname{Rep}_K(G)$, and by step 3 the action of $G(R)$ on $\omega(X) \otimes R$ is the given one. So @thm:tnag-coalgebra says that $\omega$ gives an equivalence $\mathcal{C} \to \operatorname{Rep}_K(G)$. By @eq:tnag-product and $\rho_I(1) = 1 \otimes 1$ the maps $\varphi$ and $\varphi_0$ are isomorphisms of representations. So the equivalence is strong monoidal, and it is symmetric because $\omega$ is. By @thm:mnct-equivalence a quasi-inverse is also strong monoidal.

Each hypothesis has its own task. Without the symmetry, steps 1 and 2 still give a bialgebra $B$, and it need not be commutative. Without duals we get a commutative bialgebra, and $\operatorname{Hom}(B, R)$ is only a monoid. For example, the spaces that are graded by the degrees $0, 1, 2, \dots$ give $B = K[x]$ with $\Delta(x) = x \otimes x$. Here $\operatorname{Hom}(B, R)$ is the set $R$ with its multiplication, and a line of degree 1 has no dual in the category.

## The other direction

We start with a group, take its category, and forget the group. Do we get the same group back?

::: theorem thm:tnag-recover (A group scheme is recovered from its representations)
Let $G$ be an affine group scheme over any field $K$, and $\omega$ the forgetful functor of $\operatorname{Rep}_K(G)$. The map $G(R) \to \operatorname{Aut}^{\otimes}(\omega)(R)$ that sends $g$ to the family of its actions on the spaces $V \otimes R$ is an isomorphism of groups for each $R$. So $G \cong \operatorname{Aut}^{\otimes}(\omega)$.
:::

::: proof
Let $A = \mathcal{O}(G)$. We show that $A$ with the coactions $\rho_X \colon X \to X \otimes A$ has the property @eq:tnag-universal.

*Surjective.* Let $\theta \colon \omega \to \omega \otimes V$ be natural. The regular comodule $A$ is the union of its subcomodules $U$ of finite dimension. By naturality for inclusions the maps $\theta_U$ fit together to one linear map $\theta_A \colon A \to A \otimes V$. If $h \colon X \to A$ is a map of comodules and $X$ has finite dimension, then $\theta_A \circ h = (h \otimes 1) \circ \theta_X$, since $h(X)$ is one of the $U$. Put $u = (\varepsilon \otimes 1) \circ \theta_A \colon A \to V$. For a linear form $\xi$ on $X$ let $h_\xi = (\xi \otimes 1) \circ \rho_X \colon X \to A$. This is a map of comodules, because
$$ \Delta \circ h_\xi = (\xi \otimes 1 \otimes 1) (1 \otimes \Delta) \rho_X = (\xi \otimes 1 \otimes 1) (\rho_X \otimes 1) \rho_X = (h_\xi \otimes 1) \circ \rho_X . $$
Also $\varepsilon \circ h_\xi = \xi$. So
$$ (\xi \otimes 1) \circ \theta_X = (\varepsilon \otimes 1)(h_\xi \otimes 1) \, \theta_X = (\varepsilon \otimes 1) \, \theta_A \, h_\xi = u \circ h_\xi = (\xi \otimes 1) (1 \otimes u) \rho_X . $$
This holds for all $\xi$, hence $\theta_X = (1 \otimes u) \circ \rho_X$.

*Injective.* Let $(1 \otimes u) \circ \rho_X = 0$ for all $X$, and let $a \in A$. Take a subcomodule $U$ of finite dimension with $a \in U$. For $X = U$ and $\xi = \varepsilon$ we have $h_\varepsilon(a) = (\varepsilon \otimes 1) \Delta(a) = a$. So $u(a) = u(h_\varepsilon(a)) = 0$, and $u = 0$.

So the pair $(A, \rho)$ is the pair $(B, \rho)$ of @thm:tnag-coalgebra for $\operatorname{Rep}_K(G)$. The product of $A$ satisfies @eq:tnag-product by the definition of the tensor product of comodules, and $\rho_I(1) = 1 \otimes 1$. So it is the product of $B$. By step 3 above, the monoidal families over $R$ are the homomorphisms $g \colon A \to R$, acting by $v \otimes 1 \mapsto \sum v_0 \otimes v_1(g)$. These are the actions of the elements $g \in G(R)$.
:::

The two theorems together say: affine group schemes over $K$ and neutral Tannakian categories over $K$ with a chosen $\omega$ are the same information. For a finite group this contains the theorem of Tannaka for finite groups (@ex:tnag-finite-groups).

::: check chk:tnag-main-theorem
1. In characteristic $p$ the product at the start of this section gives $d_1^p = 0$. Show this. Why is the group in this case not $\mathbb{G}_a$?
2. Which step of the proof fails if $\omega$ is strong monoidal but not symmetric? Which one if objects have no duals?
3. In the proof of @thm:tnag-recover, why is $h(X)$ a subcomodule?
:::
