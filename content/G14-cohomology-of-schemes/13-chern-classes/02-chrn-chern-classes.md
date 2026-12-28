---
title: Chern classes
---

## The space of lines in a bundle

Let $\mathcal{E}$ be a bundle of rank $e \geq 1$ on $X$. Its [[projective-bundle|projective bundle]] $\mathbb{P}(\mathcal{E})$ is the space of invertible quotients of $\mathcal{E}$. We want lines in $\mathcal{E}$, so we take $P = \mathbb{P}(\mathcal{E}^\vee)$ with the projection $p : P \to X$. By @def:fop-projective-bundle a morphism $T \to P$ over $t : T \to X$ is an invertible quotient of $t^\ast\mathcal{E}^\vee$. Its dual is an invertible subsheaf of $t^\ast\mathcal{E}$ that is locally a direct summand. On $P$ itself we get the exact sequence
$$ 0 \to \mathcal{O}(-1) \to p^\ast\mathcal{E} \to \mathcal{Q} \to 0 $$ {#eq:chrn-tautological}
with a bundle $\mathcal{Q}$ of rank $e - 1$. Over an open set on which $\mathcal{E}$ is free, $P$ is the product with $\mathbb{P}^{e-1}$. So $p$ is proper and flat of relative dimension $e - 1$. For a morphism $f : X' \to X$ the scheme $\mathbb{P}(f^\ast\mathcal{E}^\vee)$ is $P \times_X X'$, and the sheaves $\mathcal{O}(-1)$ agree. Let $\mathcal{O}(1)$ be the dual of $\mathcal{O}(-1)$. We write $\xi \cap {\cdot}$ for $c_1(\mathcal{O}(1)) \cap {\cdot}$ and $\xi^m$ for its $m$-th power.

::: definition def:chrn-segre (Segre classes) {lean="none: left to a later pass"}
For $i \in \mathbb{Z}$ and $\alpha \in A_k(X)$ the $i$-th **Segre class** of $\mathcal{E}$ gives
$$ s_i(\mathcal{E}) \cap \alpha = p_\ast(\xi^{e-1+i} \cap p^\ast\alpha) \in A_{k-i}(X) . $$ {#eq:chrn-segre}
For $e - 1 + i < 0$ it is $0$.
:::

::: proposition prop:chrn-segre (Rules for Segre classes) {lean="none: left to a later pass"}
Let $\mathcal{E}$ and $\mathcal{F}$ be bundles of positive rank on $X$, and $\alpha \in A_k(X)$.

1. If $f : X' \to X$ is proper and $\alpha' \in A_k(X')$, then $f_\ast(s_i(f^\ast\mathcal{E}) \cap \alpha') = s_i(\mathcal{E}) \cap f_\ast\alpha'$.
2. If $f : X' \to X$ is flat of a relative dimension, then $f^\ast(s_i(\mathcal{E}) \cap \alpha) = s_i(f^\ast\mathcal{E}) \cap f^\ast\alpha$.
3. $s_i(\mathcal{E}) \cap \alpha = 0$ for $i < 0$, and $s_0(\mathcal{E}) \cap \alpha = \alpha$.
4. The operators $s_i(\mathcal{E})$ and $s_j(\mathcal{F})$ commute, and they commute with $c_1(\mathcal{L})$ for an invertible sheaf $\mathcal{L}$.
5. For an invertible sheaf $\mathcal{L}$ we have $s_i(\mathcal{L}) \cap \alpha = (-1)^ic_1(\mathcal{L})^i \cap \alpha$ for $i \geq 0$.
:::

::: proof
We compute on the projective bundle and push the result down to $X$. Let $p' : P' \to X'$ and $f' : P' \to P$ be the projections of $P' = P \times_X X'$, and let $\xi'$ belong to $P'$.

1. By @prop:chgr-chern-rules and part 3 of @thm:chgr-pull-back
$$ f_\ast p'_\ast(\xi'^m \cap p'^\ast\alpha') = p_\ast f'_\ast(\xi'^m \cap p'^\ast\alpha') = p_\ast(\xi^m \cap f'_\ast p'^\ast\alpha') = p_\ast(\xi^m \cap p^\ast f_\ast\alpha') . $$

2. For the same reasons $f^\ast p_\ast(\xi^m \cap p^\ast\alpha) = p'_\ast f'^\ast(\xi^m \cap p^\ast\alpha) = p'_\ast(\xi'^m \cap p'^\ast f^\ast\alpha)$.

3. Let $\alpha = [V]$. By part 1 for the inclusion of $V$ we may take $X = V$, of dimension $k$. For $i < 0$ the class lies in $A_{k-i}(V) = 0$. For $i = 0$ it lies in $A_k(V) = \mathbb{Z}[V]$, so it is $m[V]$. By part 2 we may compute $m$ on a nonempty open set on which $\mathcal{E}$ is free. Then $P = V \times \mathbb{P}^{e-1}$, and $\mathcal{O}(1)$ comes from $\mathbb{P}^{e-1}$. The projection to $\mathbb{P}^{e-1}$ is flat, so $\xi^{e-1} \cap [P]$ is the pull-back of $c_1(\mathcal{O}(1))^{e-1} \cap [\mathbb{P}^{e-1}] = [L_0]$. This is $[V \times L_0]$ with a rational point $L_0$, and its push-forward is $[V]$. So $m = 1$.

4. Let $q : Q \to X$ be the space of lines in $\mathcal{F}$, with the class $\eta$, and $r : P \times_X Q \to X$. By the rules used in parts 1 and 2, $s_i(\mathcal{E}) \cap (s_j(\mathcal{F}) \cap \alpha) = r_\ast(\xi^a \cap \eta^b \cap r^\ast\alpha)$ with $a = \operatorname{rk}\mathcal{E} - 1 + i$ and $b = \operatorname{rk}\mathcal{F} - 1 + j$, and with the pull-backs of $\xi$ and $\eta$. By @thm:chgr-commute we may exchange them. In the same way $c_1(p^\ast\mathcal{L})$ commutes with $\xi$.

5. Here $P = X$ and $\mathcal{O}(-1) = \mathcal{L}$. So $\xi = c_1(\mathcal{L}^\vee) = -c_1(\mathcal{L})$.
:::

::: theorem thm:chrn-projective-bundle (Chow groups of a projective bundle) {lean="none: left to a later pass"}
Let $\mathcal{E}$ be a bundle of rank $e \geq 1$ on $X$ and $P = \mathbb{P}(\mathcal{E}^\vee)$. For each $k$ the map
$$ \theta : \bigoplus_{i=0}^{e-1} A_{k-e+1+i}(X) \to A_k(P), \qquad (\alpha_i) \mapsto \sum_{i=0}^{e-1}\xi^i \cap p^\ast\alpha_i , $$ {#eq:chrn-projective-bundle}
is an isomorphism.
:::

::: proof
*Injective.* Let $\beta = \theta(\alpha_i)$, and let $l$ be the largest index with $\alpha_l \neq 0$. Then
$$ p_\ast(\xi^{e-1-l} \cap \beta) = \sum_{i \leq l}s_{i-l}(\mathcal{E}) \cap \alpha_i = \alpha_l $$ {#eq:chrn-triangle}
by part 3 of @prop:chrn-segre. So $\beta \neq 0$.

*Onto, for free $\mathcal{E}$.* Let $P = X \times \mathbb{P}^{e-1}$. We use induction on $e$. For $e = 1$ we have $P = X$. Let $e > 1$ and let $j : H \to P$ be the divisor $x_{e-1} = 0$. It is $X \times \mathbb{P}^{e-2}$ with a projection $p_H$ to $X$. Its complement is $X \times \mathbb{A}^{e-1}$. Let $\beta \in A_k(P)$. By @prop:chgr-affine-bundle there is $\alpha_0 \in A_{k-e+1}(X)$ such that $\beta$ and $p^\ast\alpha_0$ agree on the complement. By @prop:chgr-excision and by induction
$$ \beta - p^\ast\alpha_0 = j_\ast\Bigl(\sum_{i=0}^{e-2}\xi^i \cap p_H^\ast\alpha'_i\Bigr) = \sum_{i=0}^{e-2}\xi^i \cap j_\ast p_H^\ast\alpha'_i . $$
For a subvariety $V$ of $X$ the scheme $p_H^{-1}(V)$ is the divisor $x_{e-1} = 0$ in $p^{-1}(V)$. So part 4 of @prop:chgr-chern-rules gives
$$ j_\ast p_H^\ast\alpha' = \xi \cap p^\ast\alpha' $$ {#eq:chrn-hyperplane}
for all $\alpha'$, and $\beta$ is in the image of $\theta$.

*Onto, in general.* The map $\theta$ is compatible with proper push-forward and with restriction to open sets. If the claim is false, there is a minimal closed subscheme of $X$ on which it is false for the restriction of $\mathcal{E}$. Let $X$ be this one. It is not empty. Let $U \subseteq X$ be open and nonempty with $\mathcal{E}|_U$ free, and $Z = X \setminus U$. Let $\beta \in A_k(P)$. Over $U$ it is $\theta_U(\alpha^U_i)$, and the $\alpha^U_i$ are restrictions of classes $\alpha_i$ on $X$ by excision. So $\beta - \theta(\alpha_i)$ comes from $A_k(p^{-1}(Z))$, and there from classes on $Z$.
:::

In particular $p^\ast$ is injective.

## From Segre to Chern

By @prop:chrn-segre the sum $s(\mathcal{E}) = 1 + s_1(\mathcal{E}) + s_2(\mathcal{E}) + \dots$ consists of commuting operators. The operator $s_i(\mathcal{E})$ lowers the dimension by $i$, so on a given class the sum is finite. Hence $s(\mathcal{E})$ has an inverse.

::: definition def:chrn-chern (Chern classes) {lean="none: left to a later pass"}
The *total Chern class* of $\mathcal{E}$ is $c(\mathcal{E}) = 1 + c_1(\mathcal{E}) + c_2(\mathcal{E}) + \dots = s(\mathcal{E})^{-1}$. The $i$-th **Chern class in Chow groups** is the homomorphism $c_i(\mathcal{E}) \cap {\cdot} : A_k(X) \to A_{k-i}(X)$. So $c_0 = 1$, $c_1 = -s_1$, $c_2 = s_1^2 - s_2$ and so on. For a bundle of rank $0$ we put $c = 1$.
:::

The operators $c_i(\mathcal{E})$ are polynomials in the $s_j(\mathcal{E})$. So they satisfy the rules 1, 2 and 4 of @prop:chrn-segre. For an invertible sheaf part 5 gives $c(\mathcal{L}) = 1 + c_1(\mathcal{L})$ with the old $c_1(\mathcal{L})$.

::: example ex:chrn-ruled (A ruled surface)
Let $X = \mathbb{P}^1$ and $\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(a)$. The surface $P = \mathbb{P}(\mathcal{E}^\vee)$ has a fibre $F$ over each point. The subbundle $\mathcal{O}(a)$ is a line in each fibre of $\mathcal{E}$ and gives a section $\sigma$ (@fig:chrn-projective-bundle). By @thm:chrn-projective-bundle $A_1(P)$ is free with the basis $\xi \cap [P]$, $[F]$. The projection $\mathcal{O}(-1) \to p^\ast\mathcal{E} \to \mathcal{O}$ is a section of $\mathcal{O}(1)$, and its zeros are $\sigma$. So $\xi \cap [P] = [\sigma]$, and $[\sigma]$ and $[F]$ are a basis.

On $\sigma$ the sheaf $\mathcal{O}(-1)$ is $\mathcal{O}(a)$. So $\xi^2 \cap [P]$ has the degree $-a$, as in @prop:rrsf-ruled with $\deg\mathcal{E}^\vee = -a$. Hence $\deg(s_1(\mathcal{E}) \cap [X]) = -a$ and $\deg(c_1(\mathcal{E}) \cap [X]) = a$.
:::

::: figure fig:chrn-projective-bundle {fig=g14-chrn-projective-bundle width=0.85}
A ruled surface over a line. The section $\sigma$ and a fibre $F$ are a basis of the group $A_1$. Each fibre meets $\sigma$ in one point.
:::

## The sum formula

::: lemma lem:chrn-nowhere-zero (A section without zeros) {lean="none: left to a later pass"}
Let $\mathcal{F}$ be a bundle on $Y$ with a filtration $0 = \mathcal{F}_0 \subset \mathcal{F}_1 \subset \dots \subset \mathcal{F}_e = \mathcal{F}$ whose quotients $\mathcal{M}_j = \mathcal{F}_j/\mathcal{F}_{j-1}$ are invertible. Let $s$ be a section of $\mathcal{F}$ that is zero at no point of $Y$. Then $c_1(\mathcal{M}_1) \cap \dots \cap c_1(\mathcal{M}_e) \cap \alpha = 0$ for each class $\alpha$ on $Y$.
:::

::: proof
We use induction on $e$. For $e = 0$ we have $\mathcal{F} = 0$. A section of $0$ is zero at each point, so $Y$ is empty. Let $e \geq 1$. By the projection formula we may take $\alpha = [Y]$ for a variety $Y$. Let $\bar s$ be the image of $s$ in $\mathcal{M}_e$.

If $\bar s = 0$, then $s$ is a section of $\mathcal{F}_{e-1}$ without zeros. By induction the product without $c_1(\mathcal{M}_e)$ is $0$ on $[Y]$, and $c_1(\mathcal{M}_e)$ commutes with it.

If $\bar s \neq 0$, let $i : Z \to Y$ be its scheme of zeros, an effective Cartier divisor or empty. Then $c_1(\mathcal{M}_e) \cap [Y] = i_\ast[Z]$. On $Z$ the section $s$ lies in $\mathcal{F}_{e-1}$ and has no zeros. So the projection formula for $i$ and induction give $0$.
:::

::: lemma lem:chrn-split (Bundles with a filtration) {lean="none: left to a later pass"}
Let $\mathcal{E}$ be a bundle on $X$ with a filtration by bundles whose quotients $\mathcal{L}_1, \dots, \mathcal{L}_e$ are invertible. Then $c(\mathcal{E}) = \prod_{j=1}^{e}(1 + c_1(\mathcal{L}_j))$.
:::

::: proof
Let $e \geq 1$. The inclusion $\mathcal{O}(-1) \to p^\ast\mathcal{E}$ on $P$ is a section of $p^\ast\mathcal{E} \otimes \mathcal{O}(1)$ without zeros. This bundle has a filtration with the quotients $p^\ast\mathcal{L}_j \otimes \mathcal{O}(1)$, whose first Chern class is $\xi + c_1(p^\ast\mathcal{L}_j)$. Let $\sigma_i$ be the $i$-th elementary symmetric polynomial in the $c_1(\mathcal{L}_j)$. By @lem:chrn-nowhere-zero $\sum_{i=0}^{e}\xi^{e-i} \cap p^\ast(\sigma_i \cap \alpha) = 0$ for all classes $\alpha$ on $X$. Let $m \geq 1$. We apply $\xi^{m-1}$ and $p_\ast$. Since $m - 1 + e - i = e - 1 + (m - i)$, we get $\sum_{i=0}^{e}s_{m-i}(\mathcal{E})\sigma_i = 0$. With $s_0 = 1$ and $s_i = 0$ for $i < 0$ this says $s(\mathcal{E}) \cdot \sum_i\sigma_i = 1$.
:::

::: lemma lem:chrn-flag (Pull-back to a filtration) {lean="none: left to a later pass"}
Let $\mathcal{E}_1, \dots, \mathcal{E}_r$ be bundles on $X$. There is a proper morphism $f : X' \to X$, flat of a relative dimension, such that $f^\ast$ is injective on all Chow groups and each $f^\ast\mathcal{E}_i$ has a filtration by bundles with invertible quotients.
:::

::: proof
We may leave out bundles of rank $0$. On $P = \mathbb{P}(\mathcal{E}_1^\vee)$ the bundle $p^\ast\mathcal{E}_1$ has the invertible subsheaf $\mathcal{O}(-1)$ with the quotient $\mathcal{Q}$ of rank one less, and $p^\ast$ is injective by @thm:chrn-projective-bundle. We repeat this with $\mathcal{Q}$, and then with the pull-back of $\mathcal{E}_2$, and so on. A filtration remains one under pull-back.
:::

::: theorem thm:chrn-whitney (Whitney sum formula) {lean="none: left to a later pass"}
Let $0 \to \mathcal{E}' \to \mathcal{E} \to \mathcal{E}'' \to 0$ be an exact sequence of bundles on $X$. Then
$$ c(\mathcal{E}) = c(\mathcal{E}')\,c(\mathcal{E}'') . $$ {#eq:chrn-whitney}
This is the **Whitney sum formula**. If $\mathcal{E}$ has rank $e$, then $c_i(\mathcal{E}) = 0$ for $i > e$.
:::

::: proof
Take $f : X' \to X$ as in @lem:chrn-flag for $\mathcal{E}'$ and $\mathcal{E}''$. Chern classes are compatible with $f^\ast$, and $f^\ast$ is injective. So we may assume that $\mathcal{E}'$ and $\mathcal{E}''$ have such filtrations. Together they give a filtration of $\mathcal{E}$ whose quotients are those of $\mathcal{E}'$ and those of $\mathcal{E}''$. By @lem:chrn-split both sides are the product of the $1 + c_1$ of these quotients. The product has no part of degree larger than $e$.
:::

The method of this proof is the splitting principle. To prove an identity between Chern classes, we may write $c(\mathcal{E}) = \prod_j(1 + x_j)$ with $x_j = c_1(\mathcal{L}_j)$. The $x_j$ are the *Chern roots*. The roots of $\mathcal{E}^\vee$ are the $-x_j$, so $c_i(\mathcal{E}^\vee) = (-1)^ic_i(\mathcal{E})$. And $c_1(\mathcal{E}) = c_1(\det\mathcal{E})$, since $\det\mathcal{E}$ is the product of the $\mathcal{L}_j$.

On $P$ the sum formula for @eq:chrn-tautological gives $c(\mathcal{Q})(1 - \xi) = c(p^\ast\mathcal{E})$. Since $\mathcal{Q}$ has rank $e - 1$, we get
$$ 0 = c_e(\mathcal{Q}) = \sum_{i=0}^{e}c_i(p^\ast\mathcal{E})\,\xi^{e-i} . $$ {#eq:chrn-grothendieck}
By @thm:chrn-projective-bundle this equation determines the $c_i(\mathcal{E}) \cap \alpha$. Grothendieck defined the Chern classes by it [@grothendieck1958b, Section 3].

::: example ex:chrn-tangent (The tangent sheaf of projective space)
Let $X$ be smooth over $K$. Its tangent sheaf is $\mathcal{T}_X = \Omega_{X/K}^\vee$. The dual of the Euler sequence (@thm:smo-euler) is $0 \to \mathcal{O} \to \mathcal{O}(1)^{n+1} \to \mathcal{T}_{\mathbb{P}^n} \to 0$. So $c(\mathcal{T}_{\mathbb{P}^n}) = (1 + h)^{n+1}$ with $h = c_1(\mathcal{O}(1))$. The degree of $c_n(\mathcal{T}_{\mathbb{P}^n}) \cap [\mathbb{P}^n]$ is $n + 1$. By @prop:chrn-zeros below this is the degree of the scheme of zeros of a regular section. So it is the number of zeros of a vector field with finitely many zeros. Each zero $P$ counts with its multiplicity and with the degree $[\kappa(P) : K]$. @fig:chrn-fields shows the case $n = 2$.
:::

## The total space

Let $\mathcal{E}$ have rank $e \geq 1$. The *total space* of $\mathcal{E}$ is $E = \operatorname{Spec}_X\operatorname{Sym}\mathcal{E}^\vee$ with $\pi : E \to X$ (@thm:qcoh-relative-spec). Its sections over $X$ are the sections of $\mathcal{E}$. Locally it is $U \times \mathbb{A}^e$.

::: corollary cor:chrn-vector-bundle (Vector bundles) {lean="none: left to a later pass"}
Let $E$ be the total space of a bundle of rank $e$ on $X$. The map $\pi^\ast : A_k(X) \to A_{k+e}(E)$ is an isomorphism for each $k$.
:::

::: proof
It is onto by @prop:chgr-affine-bundle. Let $q : \bar E \to X$ be the space of lines in $\mathcal{E} \oplus \mathcal{O}_X$. The projection $\mathcal{O}(-1) \to \mathcal{O}$ to the second summand is a section $t$ of $\mathcal{O}(1)$. Its zeros are the lines in $\mathcal{E}$, so they form the divisor $j : H = \mathbb{P}(\mathcal{E}^\vee) \to \bar E$. If $t$ has no zeros on $T$, then the line is the graph of a homomorphism $\mathcal{O}_T \to \mathcal{E}_T$. So $\bar E \setminus H = E$.

Let $\pi^\ast\alpha = 0$. By excision and @thm:chrn-projective-bundle for $H$ we have $q^\ast\alpha = j_\ast\sum_{i<e}\xi^i \cap p^\ast\alpha_i$. As in @eq:chrn-hyperplane this is $\sum_{i<e}\xi^{i+1} \cap q^\ast\alpha_i$. The rank of $\mathcal{E} \oplus \mathcal{O}_X$ is $e + 1$, so the theorem for $\bar E$ gives $\alpha = 0$.
:::

::: lemma lem:chrn-zero-section (The zero section) {lean="none: left to a later pass"}
Let $s_0 : X \to E$ be the zero section of a bundle $\mathcal{E}$ of rank $e$. For $\alpha \in A_k(X)$ we have $s_{0\ast}\alpha = \pi^\ast(c_e(\mathcal{E}) \cap \alpha)$ in $A_k(E)$.
:::

::: proof
Let $z : X \to \bar E$ be the zero section in $\bar E$. Let $\mathcal{Q}$ be the quotient of $q^\ast(\mathcal{E} \oplus \mathcal{O}_X)$ by $\mathcal{O}(-1)$, a bundle of rank $e$. As in @eq:chrn-grothendieck we have $c_e(\mathcal{Q}) = \sum_{i=0}^{e}c_i(q^\ast\mathcal{E})\,\xi^{e-i}$. We show $z_\ast\alpha = c_e(\mathcal{Q}) \cap q^\ast\alpha$ in $A_k(\bar E)$. By @eq:chrn-triangle a class $\beta$ in $A_k(\bar E)$ is $0$ if $q_\ast(\xi^m \cap \beta) = 0$ for $0 \leq m \leq e$. So we compare these push-forwards.

The line at a point of $z(X)$ is the summand $\mathcal{O}_X$. So $z^\ast\mathcal{O}(1)$ is trivial and $\xi \cap z_\ast\alpha = 0$. The values for $z_\ast\alpha$ are $\alpha$ for $m = 0$ and $0$ for $m > 0$. The other class has the values
$$ \sum_{i=0}^{e}q_\ast(\xi^{e+m-i} \cap q^\ast(c_i(\mathcal{E}) \cap \alpha)) = \sum_{i=0}^{e}s_{m-i}(\mathcal{E} \oplus \mathcal{O}_X)\,c_i(\mathcal{E}) \cap \alpha . $$
Since $c(\mathcal{E} \oplus \mathcal{O}_X) = c(\mathcal{E})$, this is the part of degree $m$ of $s(\mathcal{E})c(\mathcal{E}) = 1$, applied to $\alpha$. So the values agree.

Now we restrict to $E$. There $\mathcal{O}(1)$ is trivial, because $t$ has no zeros. So $c_e(\mathcal{Q})$ becomes $c_e(\pi^\ast\mathcal{E})$, and $z_\ast\alpha$ becomes $s_{0\ast}\alpha$.
:::

## Zeros of a section

Let $f_1, \dots, f_e$ be the coordinates of a section $s$ of $\mathcal{E}$ in a local basis. The section is *regular* if they are a regular sequence in $\mathcal{O}_{X,x}$ at each point $x$ of its scheme of zeros $Z(s)$. This does not depend on the basis, because $\mathcal{O}_{X,x}$ is Noetherian and local. For $e = 1$ this is the usual condition.

::: proposition prop:chrn-zeros (Class of the zeros) {lean="none: left to a later pass"}
Let $X$ be of pure dimension $k$, and $s$ a regular section of a bundle $\mathcal{E}$ of rank $e$. Then $Z(s)$ is empty or of pure dimension $k - e$, and $c_e(\mathcal{E}) \cap [X] = [Z(s)]$ in $A_{k-e}(X)$.
:::

For $e = 1$ this is part 4 of @prop:chgr-chern-rules. The proof for all $e$ is at the end of Section 13.3. No proof before that place uses the proposition. Only @ex:chrn-tangent and @ex:chrn-27 do. If $X$ is Cohen-Macaulay and $Z(s)$ is of pure dimension $k - e$, then $s$ is regular by part 3 of @prop:sdua-cm-rules.

## The lines on a cubic surface

::: example ex:chrn-27 (Twenty-seven)
Let $K$ be algebraically closed. On $G = \operatorname{Gr}(2, 4)$ let $\mathcal{S} \subset \mathcal{O}^4$ be the universal subbundle of rank $2$ and $c_i = c_i(\mathcal{S}^\vee)$. The cubic form $F$ gives a section $s_F$ of $\mathcal{E} = \operatorname{Sym}^3\mathcal{S}^\vee$. Its zeros are the planes $W \subset K^4$ with $F|_W = 0$, so they are the lines on the surface $S$.

*The class.* Let $a, b$ be the roots of $\mathcal{S}^\vee$. A filtration of $\mathcal{S}^\vee$ gives one of $\mathcal{E}$, and the roots of $\mathcal{E}$ are $3a, 2a + b, a + 2b, 3b$. So $c_4(\mathcal{E}) = 9ab(2a^2 + 5ab + 2b^2) = 9c_2(2c_1^2 + c_2)$.

*Two numbers.* A linear form $l \neq 0$ on $K^4$ is a section of $\mathcal{S}^\vee$. Its zeros are the lines in the plane $l = 0$, so they form a $\Pi = \operatorname{Gr}(2, 3)$ of codimension $2$. The smooth scheme $G$ is regular (@thm:smo-regular), so it is Cohen-Macaulay by the remark after @def:sdua-cohen-macaulay. Hence $c_2 \cap [G] = [\Pi]$ by @prop:chrn-zeros. A second linear form gives a section on $\Pi$ whose zeros are one reduced point, the common line of two planes. So $\deg(c_2^2 \cap [G]) = 1$. On $\Pi$ we have $0 \to \mathcal{S} \to \mathcal{O}^3 \to \mathcal{L} \to 0$ with $\mathcal{L}$ invertible. By @def:fop-projective-bundle $\Pi$ is $\mathbb{P}(\mathcal{O}^3) = \mathbb{P}^2$ with $\mathcal{L} = \mathcal{O}(1)$. So $c_1(\mathcal{S}^\vee) = c_1(\mathcal{L})$ on $\Pi$, and $\deg(c_1^2c_2 \cap [G]) = 1$. The number is $\deg(c_4(\mathcal{E}) \cap [G]) = 9(2 \cdot 1 + 1) = 27$.

*The lines.* Let $S$ be smooth and $L$ a line on $S$. A tangent vector of $Z(s_F)$ at $L$ is a family of lines on $S$ over $K[\varepsilon]$. It is a deformation of $L$ in $S$, and by @prop:cohb-hilbert-tangent these are the elements of $H^0(L, \mathcal{N}_{L/S})$. By @ex:cohb-line-on-cubic $\mathcal{N}_{L/S} \cong \mathcal{O}_L(-1)$, so this group is $0$. Hence $Z(s_F)$ consists of finitely many reduced points. Its codimension is $4$, so $s_F$ is regular, and $S$ contains exactly $27$ lines. This is @thm:cubs-27, in every characteristic.
:::

The Go package `examples/G14/chern` does such computations, here for all $d$ at once.

```go file=examples/G14/chern/chern.go region=sym
// Sym returns the total Chern class of Sym^d E for E of rank 2.
// The roots ua + vb and va + ub with u + v = d come in pairs.
func Sym(d int) Poly {
    c := Poly{{0, 0}: 1}
    for u := 0; 2*u <= d; u++ {
        v := d - u
        f := Poly{{0, 0}: 1, {1, 0}: int64(d), {2, 0}: int64(u * v), {0, 1}: int64((u - v) * (u - v))}
        if u == v {
            f = Poly{{0, 0}: 1, {1, 0}: int64(u)}
        }
        c = c.Mul(f)
    }
    return c
}
```

::: check chk:chrn-chern-classes

1. Express $s_2(\mathcal{E})$ and $s_3(\mathcal{E})$ by $c_1, c_2$ for $\mathcal{E}$ of rank $2$.
2. Which degree has $c_3(\mathcal{T}_{\mathbb{P}^3})$, and which class is $c_2(\mathcal{T}_{\mathbb{P}^3}) \cap [\mathbb{P}^3]$?
3. A quadratic form on $K^4$ gives a section of $\operatorname{Sym}^2\mathcal{S}^\vee$ on $\operatorname{Gr}(2, 4)$. Compute $c_3$, and the degree of $c_1c_3$. Compare with the lines on $x_0x_3 = x_1x_2$.
:::
