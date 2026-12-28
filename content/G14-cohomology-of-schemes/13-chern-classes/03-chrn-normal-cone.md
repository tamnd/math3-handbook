---
title: The normal cone
---

## Cones and regular embeddings

We want to cut the cycles of $X$ with a closed subscheme $Z$. First we replace $X$ by a cone over $Z$. A cone in a vector bundle has a class on $Z$ by @cor:chrn-vector-bundle.

::: definition def:chrn-normal-cone (Normal cone) {lean="none: Mathlib has regular sequences as RingTheory.Sequence.IsRegular, but no normal cone"}
Let $Z$ be a closed subscheme of $X$ with the ideal sheaf $\mathcal{I}$. The **normal cone of a closed subscheme** $Z$ is the scheme $C_ZX = \operatorname{Spec}_Z\bigoplus_{n \geq 0}\mathcal{I}^n/\mathcal{I}^{n+1}$ over $Z$. The immersion $Z \to X$ is a **regular embedding** of codimension $d \geq 0$ if for each $z \in Z$ a regular sequence of length $d$ in $\mathcal{O}_{X,z}$ generates $\mathcal{I}_z$.
:::

::: lemma lem:chrn-regular (The cone of a regular embedding) {lean="none: left to a later pass"}
Let $\mathcal{I}$ be the ideal sheaf of a regular embedding $Z \to X$ of codimension $d$. Then $\mathcal{I}/\mathcal{I}^2$ is locally free of rank $d$, and $\bigoplus_n\mathcal{I}^n/\mathcal{I}^{n+1} = \operatorname{Sym}(\mathcal{I}/\mathcal{I}^2)$. So $C_ZX$ is the total space of the normal sheaf $\mathcal{N}_{Z/X} = (\mathcal{I}/\mathcal{I}^2)^\vee$ (@def:cohb-normal).
:::

::: proof
Let $B$ be a Noetherian local ring and $I$ an ideal with a regular sequence $f_1, \dots, f_d$ of generators. We put $I^n = B$ for $n \leq 0$ and
$$ R = \bigoplus_{n \in \mathbb{Z}}I^n\lambda^{-n} \subseteq B[\lambda, \lambda^{-1}] . $$ {#eq:chrn-rees}
Then $R/\lambda R = \bigoplus_{n \geq 0}I^n/I^{n+1}$. Let $A = B[\lambda, T_1, \dots, T_d]$ and $g_j = \lambda T_j - f_j$. The map $A/(g) \to R$ with $T_j \mapsto f_j\lambda^{-1}$ is onto. We show that $\lambda$ is not a zero divisor on $A/(g)$. Then $A/(g)$ lies in its localization $B[\lambda, \lambda^{-1}]$, and $A/(g) = R$. Modulo $\lambda$ this gives $(B/I)[T_1, \dots, T_d] = \bigoplus_nI^n/I^{n+1}$, where $T_j$ is the class of $f_j$.

It is enough to look at the localization $A_{\mathfrak{m}}$ at a prime ideal $\mathfrak{m}$ that contains $\lambda$ and all $g_j$. It contains the $f_j$. The ring $(A/\lambda A)_{\mathfrak{m}}$ is a localization of $B[T_1, \dots, T_d]$, so it is flat over $B$, and $g_j = -f_j$ in it. Hence $\lambda, g_1, \dots, g_d$ is a regular sequence in $A_{\mathfrak{m}}$. We move $\lambda$ to the end with the following fact, applied $d$ times.

*Let $M$ be a finitely generated module over a Noetherian local ring. If $x, y$ in the maximal ideal is regular on $M$, then so is $y, x$.* Let $M[y] = \{u \in M : yu = 0\}$. If $u \in M[y]$, then $u \in xM$, say $u = xu'$, and $xyu' = 0$ gives $u' \in M[y]$. So $M[y] = xM[y]$, and this is $0$ by Nakayama. If $xu = yv$, then $v = xv'$, so $x(u - yv') = 0$ and $u \in yM$.
:::

::: example ex:chrn-node (The cone of a node)
Let $\operatorname{char}K \neq 2$ and let $X$ be the curve $y^2 = x^2(x + 1)$, with the origin $Z$. By @lem:hsam-lowest-form the lowest form of the equation defines the cone. So $C_ZX$ is $y^2 = x^2$, a pair of lines. The embedding is not regular: the cone is no line.
:::

## The deformation

Let $\lambda$ be the coordinate of $\mathbb{A}^1$. For a closed subscheme $Z \subseteq X$ with the ideal sheaf $\mathcal{I}$ let
$$ M = M_ZX = \operatorname{Spec}_X\bigoplus_{n \in \mathbb{Z}}\mathcal{I}^n\lambda^{-n} , \qquad \mathcal{I}^n = \mathcal{O}_X \text{ for } n \leq 0 . $$ {#eq:chrn-space}
This is the **deformation to the normal cone** of $Z$ in $X$ (@fig:chrn-deformation). It is a scheme over $X \times \mathbb{A}^1$.

::: theorem thm:chrn-deformation (Deformation to the normal cone) {lean="none: left to a later pass"}

1. The function $\lambda$ is not a zero divisor on $M$, and $M \to \mathbb{A}^1$ is flat. Over $\mathbb{A}^1 \setminus \{0\}$ the scheme $M$ is $X \times (\mathbb{A}^1 \setminus \{0\})$. Its fibre at $0$ is $C_ZX$.
2. $M$ is the complement of the strict transform $\operatorname{Bl}_ZX$ of $X \times \{0\}$ in the blow-up of $X \times \mathbb{A}^1$ along $Z \times \{0\}$.
3. If $X$ is of pure dimension $k$, then $M$ is of pure dimension $k + 1$, and $C_ZX$ is empty or of pure dimension $k$.
:::

::: proof
Let $X = \operatorname{Spec}B$ and $R$ as in @eq:chrn-rees.

1. The ring $B[\lambda, \lambda^{-1}]$ is free over $K[\lambda, \lambda^{-1}]$. So no nonzero element of $K[\lambda]$ is a zero divisor on $R$, and $M$ is flat over $\mathbb{A}^1$ (@prop:flm-curve). The other claims are $R_\lambda = B[\lambda, \lambda^{-1}]$ and $R/\lambda R = \bigoplus_{n \geq 0}I^n/I^{n+1}$.

2. Let $J = (I, \lambda) \subset B[\lambda]$. We use the pieces $D_+(gt)$ of $\operatorname{Bl}_J$ from @prop:prj-blow-up-pieces, for $g = \lambda$ and for generators $g = f$ of $I$, and @prop:prj-strict for the strict transform of $\lambda = 0$. The piece of $\lambda$ is $\operatorname{Spec}B[\lambda, I\lambda^{-1}] = \operatorname{Spec}R$. The strict transform does not meet it, because $\lambda$ is $0$ on $X \times \{0\}$. The piece of $f$ has the ring $B[\lambda][J/f] = B[I/f][\lambda/f]$, a polynomial ring in $\lambda/f$ over $B[I/f]$, since $\lambda$ is a variable. The strict transform is the kernel of $\lambda \mapsto 0$, so its equation is $\lambda/f = 0$. This is the complement of the piece of $\lambda$.

3. By part 1 the open set $\lambda \neq 0$ meets each component of $M$, and it has pure dimension $k + 1$. The scheme $C_ZX$ is the divisor $\lambda = 0$ in $M$. So part 4 of @prop:chgr-chern-rules applies.
:::

::: example ex:chrn-parabola (A parabola and its tangent line)
Let $X$ be the parabola $y = x^2$ and $Z$ the origin. With $x = \lambda u$ and $y = \lambda v$ the equation is $v = \lambda u^2$. For $\lambda \neq 0$ this is a parabola, and for $\lambda = 0$ it is the tangent line $v = 0$. For the node of @ex:chrn-node we get $v^2 = u^2(1 + \lambda u)$, and at $\lambda = 0$ the two lines.
:::

::: figure fig:chrn-deformation {fig=g14-chrn-deformation width=0.98}
Fibres of $M \to \mathbb{A}^1$ for the parabola (top) and for the node (bottom). At $\lambda = 0$ we see the normal cone of the origin.
:::

## Restriction to a divisor

We want to take the fibre at $0$ of a class on $M$. Let $i : D \to X$ be an effective Cartier divisor. For a $k$-cycle $\alpha$ on $X$ let $i^\ast\alpha$ be the class $D \cdot \alpha$ in $A_{k-1}(D)$ of @def:chgr-divisor-product.

::: proposition prop:chrn-restriction (Restriction to a divisor) {lean="none: left to a later pass"}

1. If $\alpha \sim 0$, then $i^\ast\alpha = 0$. So $i^\ast : A_k(X) \to A_{k-1}(D)$ is defined.
2. For $\beta \in A_k(D)$ we have $i^\ast i_\ast\beta = c_1(\mathcal{O}_X(D)|_D) \cap \beta$.
3. Let $W$ be a closed subscheme of $X$ of pure dimension $k$ such that $D \cap W$ is an effective Cartier divisor on $W$. Then $i^\ast[W] = [D \cap W]$.
4. Let $f : X' \to X$ be a morphism such that $D' = f^{-1}(D)$ is an effective Cartier divisor on $X'$, with $i' : D' \to X'$ and $g : D' \to D$. If $f$ is proper, then $g_\ast i'^\ast = i^\ast f_\ast$. If $f$ is flat of a relative dimension, then $i'^\ast f^\ast = g^\ast i^\ast$.
5. For an invertible sheaf $\mathcal{L}$ on $X$ we have $i^\ast(c_1(\mathcal{L}) \cap \alpha) = c_1(\mathcal{L}|_D) \cap i^\ast\alpha$.
:::

::: proof
In parts 1 and 5, and in the flat case of part 4, we treat one subvariety and separate the case that it lies in $D$. Part 3 compares lengths.

1. Let $\alpha = \operatorname{div}_W(r)$ with $\dim W = k + 1$. If $W \subseteq D$, then $i^\ast\alpha = c_1(\mathcal{O}_X(D)|_D) \cap \alpha$ is $0$ by part 2 of @thm:chgr-commute. If not, then $D_W = D \cap W$ is an effective Cartier divisor on $W$. Let $D'$ be the principal divisor of $r$. By part 1 of that theorem $D_W \cdot [D'] = c_1(\mathcal{O}_W(D')|_{D_W}) \cap [D_W]$ in $A_{k-1}(D_W)$. This is $0$ because $\mathcal{O}_W(D') \cong \mathcal{O}_W$.

2. This is the definition for subvarieties of $D$.

3. Let $V_j$ be the components of $W$, and $[W] = \sum_jm_j[V_j]$. No $V_j$ lies in $D$. Let $T \subseteq D \cap W$ be a subvariety of dimension $k - 1$, and let $a$ be an equation of $D$ in $\mathcal{O} = \mathcal{O}_{W,T}$. The coefficient of $T$ in $[D \cap W]$ is $\ell(\mathcal{O}/a\mathcal{O})$. By @lem:chgr-length it is $\sum_jm_j\operatorname{ord}_{V_j,T}(a)$, where $\operatorname{ord}_{V_j,T}$ is the order along $T$ on $V_j$. This is the coefficient in $\sum_jm_j[D \cap V_j]$.

4. The proper case is part 3 of @lem:chgr-divisor-product. In the flat case let $\alpha = [V]$. If $V \subseteq D$, both sides are $c_1(\mathcal{O}_{X'}(D')|_{D'}) \cap [f^{-1}(V)]$. If not, then $D' \cap f^{-1}(V)$ is an effective Cartier divisor on $f^{-1}(V)$, since $f$ is flat. By part 3 the left side is $[D' \cap f^{-1}(V)] = [g^{-1}(D \cap V)]$. This is the right side by @thm:chgr-pull-back.

5. Let $\alpha = [V]$. If $V \subseteq D$, two first Chern classes commute on $D$. If not, let $\mathcal{L}|_V \cong \mathcal{O}_V(D')$ for a Cartier divisor $D'$ on $V$. Then the claim is part 1 of @thm:chgr-commute for $D \cap V$ and $D'$ on $V$.
:::

::: proposition prop:chrn-specialization (Specialization) {lean="none: left to a later pass"}
Let $Z \subseteq X$ be a closed subscheme. There is exactly one homomorphism $\sigma : A_k(X) \to A_k(C_ZX)$ with $\sigma[W] = [C_{Z \cap W}W]$ for each closed subscheme $W$ of $X$ of pure dimension $k$.
:::

::: proof
The classes of subvarieties generate, so there is at most one. Let $\operatorname{pr} : X \times (\mathbb{A}^1 \setminus \{0\}) \to X$, and let $i : C \to M$ be the divisor $\lambda = 0$ in $M$, so $C = C_ZX$. For $\alpha \in A_k(X)$ there is $\gamma \in A_{k+1}(M)$ that restricts to $\operatorname{pr}^\ast\alpha$ on $\lambda \neq 0$ (@prop:chgr-excision). We call it a *lift* of $\alpha$ and put $\sigma(\alpha) = i^\ast\gamma$. Two lifts differ by $i_\ast\beta$ with $\beta \in A_{k+1}(C)$. The sheaf $\mathcal{O}_M(C)$ is trivial, so $i^\ast i_\ast\beta = 0$ by part 2 of @prop:chrn-restriction. Hence $\sigma$ is defined, and it is a homomorphism.

For $W$ the space $M_{Z \cap W}W$ is a closed subscheme of $M$, because $\bigoplus\mathcal{I}^n\lambda^{-n}$ maps onto the same algebra for $W$. By @thm:chrn-deformation its class is a lift of $[W]$. It meets $C$ in $C_{Z \cap W}W$, so part 3 of @prop:chrn-restriction gives the value.
:::

## The Gysin homomorphism

Let $i : Z \to X$ be a regular embedding of codimension $d$ with the normal sheaf $\mathcal{N}$. Let $f : X' \to X$ be any morphism and $Z' = f^{-1}(Z)$, with the ideal sheaf $\mathcal{I}'$. Let $\pi' : N' \to Z'$ be the total space of the pull-back of $\mathcal{N}$ to $Z'$. For $d = 0$ the morphism $\pi'$ is an isomorphism. The pull-back of $\mathcal{I}/\mathcal{I}^2$ maps onto $\mathcal{I}'/\mathcal{I}'^2$. So $C_{Z'}X'$ is a closed subscheme of $N'$.

::: theorem thm:chrn-gysin (Gysin homomorphism) {lean="none: left to a later pass"}
There is exactly one homomorphism $i^! : A_k(X') \to A_{k-d}(Z')$ such that
$$ \pi'^\ast(i^![W]) = [C_{Z' \cap W}W] \quad\text{in } A_k(N') $$ {#eq:chrn-gysin}
for each closed subscheme $W \subseteq X'$ of pure dimension $k$. It is the **Gysin homomorphism** of $i$. For $X' = X$ we write $i^\ast$.

1. Let $g : X'' \to X'$ be a morphism and $g' : g^{-1}(Z') \to Z'$ its restriction. If $g$ is proper, then $g'_\ast i^! = i^!g_\ast$. If $g$ is flat of a relative dimension, then $g'^\ast i^! = i^!g^\ast$.
2. If $i' : Z' \to X'$ is a regular embedding of codimension $d$ too, then $i^! = i'^\ast$. If moreover $X'$ is of pure dimension, then $i^![X'] = [Z']$.
3. For $d = 1$ the map $i^\ast$ is the restriction to the divisor $Z$ of @prop:chrn-restriction.
4. For a bundle $\mathcal{E}$ on $X'$ we have $i^!(c_j(\mathcal{E}) \cap \alpha) = c_j(\mathcal{E}|_{Z'}) \cap i^!\alpha$.
:::

::: proof
The map $\pi'^\ast : A_{k-d}(Z') \to A_k(N')$ is an isomorphism by @cor:chrn-vector-bundle. So $i^!$ is $\sigma$, followed by the push-forward to $N'$ and the inverse of $\pi'^\ast$.

1. Let $Z'' = g^{-1}(Z')$, $M' = M_{Z'}X'$ and $M'' = M_{Z''}X''$. The ideal sheaf of $Z''$ is generated by the pull-back of $\mathcal{I}'$. So $M''$ is a closed subscheme of $M' \times_{X'} X''$, and it has a morphism $G$ to $M'$. The preimage of the divisor $\lambda = 0$ is $\lambda = 0$.

If $g$ is proper, so is $G$. For a lift $\gamma$ of $\alpha$ the class $G_\ast\gamma$ is a lift of $g_\ast\alpha$, by part 3 of @thm:chgr-pull-back. So $\sigma$ commutes with push-forward by part 4 of @prop:chrn-restriction. By the same part 3 the maps $\pi'^\ast$ and $\pi''^\ast$ are compatible with push-forward too, and the claim follows.

If $g$ is flat, let $\alpha = [W]$ and $W'' = g^{-1}(W)$. By flatness $C_{Z'' \cap W''}W''$ is the preimage of $C_{Z' \cap W}W$ under $N'' \to N'$. So both sides have the same image under $\pi''^\ast$ by @eq:chrn-gysin.

2. The pull-back of $\mathcal{I}/\mathcal{I}^2$ maps onto $\mathcal{I}'/\mathcal{I}'^2$, and both are locally free of rank $d$. A surjective map between such sheaves is an isomorphism. So $N'$ is the total space for $i'$, and $C_{Z'}X' = N' = \pi'^{-1}(Z')$. If $X'$ is of pure dimension $k$, so is $N'$ by @thm:chrn-deformation. Hence $Z'$ is of pure dimension $k - d$, and $i^![X'] = [Z']$ by @eq:chrn-gysin.

3. Let $V \subseteq X$ be a subvariety of dimension $k$. By part 1 for the inclusion of $V$, the class $i^\ast[V]$ is the image of $i^![V]$ for $X' = V$. By @def:chgr-divisor-product the class $Z \cdot [V]$ is the image of a class on $Z \cap V$ too. We compare the two classes in $A_{k-1}(Z \cap V)$. If $V \not\subseteq Z$, both are $[Z \cap V]$ by part 2. If $V \subseteq Z$, then $Z' = V$ and $C_VV = V$ is the zero section of $N'$. By @lem:chrn-zero-section its class is $\pi'^\ast(c_1(\mathcal{N}|_V) \cap [V])$. So $i^![V] = c_1(\mathcal{N}|_V) \cap [V]$. This is $Z \cdot [V]$ by the definition, because $\mathcal{N} = \mathcal{O}_X(Z)|_Z$.

4. Let $\mathcal{L}$ be invertible. If $\gamma$ is a lift of $\alpha$, then $c_1$ of the pull-back of $\mathcal{L}$ gives a lift of $c_1(\mathcal{L}) \cap \alpha$. So part 5 of @prop:chrn-restriction gives the claim for $c_1(\mathcal{L})$. The Segre classes of $\mathcal{E}$ are made of a flat pull-back, some $c_1$ and a proper push-forward, so part 1 gives the claim for them. The $c_j$ are polynomials in them.
:::

::: proposition prop:chrn-self-intersection (Self-intersection formula) {lean="none: left to a later pass"}
Let $i : Z \to X$ be a regular embedding of codimension $d$ with the normal sheaf $\mathcal{N}$. For $\alpha \in A_k(Z)$ we have $i^\ast i_\ast\alpha = c_d(\mathcal{N}) \cap \alpha$.
:::

::: proof
Let $\alpha = [V]$ with $V \subseteq Z$. Then $Z \cap V = V$, and the cone $C_VV = V$ lies in $N$ as the image of $V$ under the zero section $s_0$. So $\pi^\ast(i^\ast i_\ast[V]) = s_{0\ast}[V] = \pi^\ast(c_d(\mathcal{N}) \cap [V])$ by @lem:chrn-zero-section.
:::

::: example ex:chrn-line (A line on a cubic surface)
For a line $L$ on a smooth cubic surface $S$ the normal sheaf is $\mathcal{O}_L(-1)$. So $\deg i^\ast i_\ast[L] = -1$. This is the self-intersection number $L^2$. Curves $C \neq L$ on $S$ have $L \cdot C \geq 0$, so $[L]$ is not equivalent to a sum of such curves.
:::

## The class of the zeros

::: proof
*Proof of @prop:chrn-zeros.* Let $Z = Z(s)$ and let $\pi : E \to X$ be the total space of $\mathcal{E}$. The section $s$ is a surjection $\mathcal{E}^\vee \to \mathcal{I}$. With $v \mapsto s(v)\lambda^{-1}$ for $v \in \mathcal{E}^\vee$ the algebra $\operatorname{Sym}(\mathcal{E}^\vee)[\lambda]$ maps onto $\bigoplus\mathcal{I}^n\lambda^{-n}$. So $M = M_ZX$ is a closed subscheme of $E \times \mathbb{A}^1$. Its fibre at $\lambda = 1$ is $s(X)$, and its fibre at $0$ is $C_ZX$. Since $s$ is regular, $\mathcal{I}/\mathcal{I}^2$ has rank $e$ by @lem:chrn-regular. So the surjection $\mathcal{E}^\vee|_Z \to \mathcal{I}/\mathcal{I}^2$ is an isomorphism, and $C_ZX = \pi^{-1}(Z)$. This has pure dimension $k$, so $Z$ has pure dimension $k - e$.

Let $W \subseteq E \times \mathbb{A}^1$ be a closed subscheme of pure dimension $k + 1$ and flat over $\mathbb{A}^1$, with the fibres $W_0$ and $W_1$. *Then $[W_0] = [W_1]$ in $A_k(E)$.* For by @prop:chgr-affine-bundle $[W]$ is the pull-back of some $\gamma \in A_k(E)$, and by part 3 of @prop:chrn-restriction the restriction to each fibre is $\gamma$.

For $W = M$ we get $[s(X)] = [\pi^{-1}(Z)] = \pi^\ast[Z]$. For the image $W$ of $X \times \mathbb{A}^1$ under $(x, \lambda) \mapsto (\lambda s(x), \lambda)$ we get $[s(X)] = [s_0(X)]$. This is $\pi^\ast(c_e(\mathcal{E}) \cap [X])$ by @lem:chrn-zero-section. Since $\pi^\ast$ is injective, the claim follows.
:::

::: check chk:chrn-normal-cone

1. Find the normal cone of the cusp $y^2 = x^3$ at the origin and its cycle.
2. Let $i : Z \to X$ be a rational point of a smooth variety $X$ of dimension $d$. Which map is $i^\ast : A_k(X) \to A_{k-d}(Z)$ for each $k$?
3. Let $L$ be a line on a smooth surface $S$ of degree $d$ in $\mathbb{P}^3$. Compute $\deg i^\ast i_\ast[L]$.
:::
