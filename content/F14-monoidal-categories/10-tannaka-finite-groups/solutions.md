---
title: Solutions
---

## Check yourself

::: answer chk:tnfg-opening
1. On $K$ the element acts by $3 + 5 = 8$, and on $L$ by $3 - 5 = -2$. So it is the pair $(8, -2)$.
2. For the trivial group, where there is no nontrivial irreducible representation, and for $\mathbb{Z}/2$, where the family is the action of $g$. For the other groups it is not an element of $G$. If it were a tensor automorphism, by @thm:tnfg-tannaka it would be a central $g$ with $g^2 = 1$ that is $-1$ on all nontrivial irreducible $V$. Then $\chi(g) = -\chi(1)$ for these $\chi$, and $0 = \sum_\chi \chi(1) \chi(g) = 1 - (\lvert G \rvert - 1)$ for the regular representation. Hence $\lvert G \rvert = 2$.
:::

::: answer chk:tnfg-endomorphisms
1. The family $\theta_V \otimes \theta_W$ belongs to $(g_1 + g_2) \otimes (g_1 + g_2)$, and $\theta_{V \otimes W}$ to $g_1 \otimes g_1 + g_2 \otimes g_2$. They are different, so @eq:tnfg-tensor fails.
2. It is $\dim K[S_3] = 6$. Over $\mathbb{C}$ a natural family is any choice of a number for $K$, a number for $L$ and a $2 \times 2$ matrix for $V$, and $1 + 1 + 4 = 6$.
:::

::: answer chk:tnfg-theorem
1. $\Delta(a) = \sum_g a_g \, g \otimes g$ and $a \otimes a = \sum_{g, h} a_g a_h \, g \otimes h$. So $a_g a_h = 0$ for $g \neq h$ and $a_g^2 = a_g$, and $\sum_g a_g = 1$. Each $a_g$ is $0$ or $1$, at most one is $1$, and by the sum exactly one is.
2. It is the action of $g$ on $K^G$: the function $f$ goes to $x \mapsto f(xg)$.
:::

::: answer chk:tnfg-homomorphisms
1. $\eta_V(v) = gv$. This is a map of representations $V \to f^* V$, since $g(xv) = (g x g^{-1})(gv)$. It is natural and monoidal because it is the action of an element.
2. The elements that act as the identity on the line with $-1$ are $0$ and $2$. So $N = \{0, 2\}$.
:::

::: answer chk:tnfg-recognition
1. We have $\omega(V) = V \otimes K^2 = \operatorname{Hom}(K^2, V)$ up to isomorphism. By the Yoneda lemma the natural endomorphisms are the $2 \times 2$ matrices, so $\operatorname{End}(\omega) \cong M_2(K)$. This functor cannot be strong monoidal: the space $\omega(K)$ has dimension 2 and is not isomorphic to the unit $K$.
2. Algebraically closed: in step 4, where the quotient of $eA$ is $K$. Characteristic 0: in step 1, through @lem:tnfg-primitive.
:::

::: answer chk:tnfg-fibre-functors
1. For $d > 0$, since $d = c^2$ has a solution. There are two up to isomorphism, $\omega_1$ and $\omega_{-1}$.
2. For the commutativity of $B$. An algebra $B \neq 0$ that is not commutative need not have a homomorphism to $K$, as the matrix algebra $M_2(K)$ shows.
:::

::: answer chk:tnfg-link-compact
1. $\theta$ is $t^n$ on $L_n$ with $t^2 = 1$. So $t = \pm 1$, and the value on $L_3$ is $t^3 = t = \pm 1$.
2. The group of the $t$ with $t^n = 1$, which is $\mathbb{Z}/n$ again. Here $L_n$ is isomorphic to the trivial line $L_0$.
:::

## Exercises

::: solution exr:tnfg-cyclic-three
Let $g$ be the generator and $\zeta = e^{2 \pi i / 3}$. Each representation is a sum of the lines $L_0, L_1, L_2$, where $g$ acts by $1, \zeta, \zeta^2$. A natural family is a triple $(t_0, t_1, t_2)$ of numbers, and the composition is the product in each place. So $\operatorname{End}(\omega) \cong \mathbb{C}^3$. The triple $(1, 0, 0)$ is the projection to the invariant vectors, the element $\frac{1}{3}(1 + g + g^2)$. By $L_1 \otimes L_1 \cong L_2$ and $L_1 \otimes L_2 \cong L_0$ the tensor automorphisms are the triples $(1, t, t^2)$ with $t^3 = 1$, three in all.
:::

::: solution exr:tnfg-klein
The irreducible representations are four lines $K, L, L', L \otimes L'$, by the signs of the two generators. Let $\theta$ be $b$ on $L$ and $b'$ on $L'$. Then it is $b b'$ on $L \otimes L'$ and $1$ on $K$. Since $L \otimes L \cong K$ and $L' \otimes L' \cong K$, we get $b^2 = b'^2 = 1$. These conditions are enough, since each tensor product of two of the lines follows from them. The four solutions $(\pm 1, \pm 1)$ are the actions of the four elements.
:::

::: solution exr:tnfg-trivial
The functor $f^*$ sends $V$ to the space $V$ with the trivial action of $H$. It is full exactly if $f$ is surjective, so exactly if $G = 1$. This does not depend on $H$. Each $W$ is a quotient of some $f^* V$ exactly if $H = 1$: a quotient of a trivial representation is trivial, and $K[H]$ is trivial only for $H = 1$.
:::

::: solution exr:tnfg-modular
1. We have $K[G] = K[g]/(g^p - 1)$ and $g^p - 1 = (g - 1)^p$ in characteristic $p$. With $g = 1 + x$ we get $\Delta(x) = g \otimes g - 1 \otimes 1 = (1 + x) \otimes (1 + x) - 1 \otimes 1 = x \otimes 1 + 1 \otimes x + x \otimes x$.
2. The condition $\varepsilon(a) = 1$ gives $\alpha = 1$, since $\varepsilon(x) = 0$. Then $\Delta(a) = 1 \otimes 1 + \beta (x \otimes 1 + 1 \otimes x + x \otimes x)$ and $a \otimes a = 1 \otimes 1 + \beta (x \otimes 1 + 1 \otimes x) + \beta^2 \, x \otimes x$. So $\beta^2 = \beta$, and $\beta = 0$ or $\beta = 1$. These are $a = 1$ and $a = 1 + x = g$.
:::

::: solution exr:tnfg-not-natural
We have $\theta_K = 1$, and $\theta_V \otimes \theta_W$ is the number $\dim(V) \dim(W) = \dim(V \otimes W)$. So @eq:tnfg-tensor holds. For the map $f \colon K \to K \oplus K$ with $f(1) = (1, 0)$ the map $\theta_{K \oplus K} \circ f$ is $2f$, and $f \circ \theta_K$ is $f$. So @eq:tnfg-natural fails.
:::

::: solution exr:tnfg-center
A natural endomorphism $\theta$ of the identity functor is a natural endomorphism of $\omega$ for which each $\theta_V$ is a map of representations. By @thm:tnfg-end it is the action of some $a \in K[G]$. If $\theta_{K[G]}$ is a map of representations, then $ga = g \, \theta_{K[G]}(1) = \theta_{K[G]}(g) = ag$ for all $g$, so $a$ is in the center of $K[G]$. Conversely the action of a central element commutes with $G$. So the natural endomorphisms are the center of $K[G]$. The monoidal ones are the group-like elements in the center by @thm:tnfg-tannaka, and these are the $g \in G$ that commute with $G$.
:::

::: solution exr:tnfg-minus-one
By part 3 of @prop:tnfg-twisted it is $K[y]/(y^2 + 1)$. For $K = \mathbb{Q}$ this is the field $\mathbb{Q}(i)$. For $K = \mathbb{C}$ it is $\mathbb{C} \times \mathbb{C}$, by $y \mapsto (i, -i)$. Over $\mathbb{C}$ we have $-1 = i^2$, so $\omega_{-1} \cong \omega$ by part 2. Over $\mathbb{Q}$ the number $-1$ is no square, so the two are not isomorphic.
:::

::: solution exr:tnfg-abelianization
A line is a homomorphism $G \to \mathbb{C}^\times$, and $\otimes$ multiplies the homomorphisms. Two lines are isomorphic exactly if the homomorphisms are equal. The dual line is the inverse. So the classes form the group $\operatorname{Hom}(G, \mathbb{C}^\times)$, which is $\operatorname{Hom}(A, \mathbb{C}^\times)$ for the finite abelian group $A = G/[G, G]$. For $A = \mathbb{Z}/n_1 \times \dots \times \mathbb{Z}/n_r$ a homomorphism is a choice of an $n_i$-th root of unity for each $i$, so this group is isomorphic to $A$. For $S_3$ the lines are $K$ and $L$, and we get $\mathbb{Z}/2$.
:::

::: solution exr:tnfg-count
By part 2 of @thm:tnfg-homomorphisms these functors are the homomorphisms $f \colon \mathbb{Z}/2 \to S_3$. The image of the generator is an element $s$ with $s^2 = 1$: the neutral element or one of the three transpositions. So there are 4. By part 3 two of them are isomorphic exactly if the elements are conjugate. The three transpositions are conjugate, so there are 2 up to isomorphism.
:::

::: solution exr:tnfg-alpha-p
Let $a$ be group-like. Since $y^p = 0$, the $p$-th power of $\sum_i a_i y^i$ is $a_0^p$, and $a_0 = \varepsilon(a) = 1$. So $a^p = 1$. Suppose $a \neq 1$. Then $1, a, \dots, a^{p - 1}$ are $p$ different group-like elements, and they are linearly independent (@prop:hpfm-grouplike). So they are a basis, and $H = K[\mathbb{Z}/p]$ as a Hopf algebra. Now $y = \sum_i c_i a^i$ is primitive, so $\sum_i c_i \, a^i \otimes a^i = \sum_i c_i (a^i \otimes 1 + 1 \otimes a^i)$. For $i \neq 0$ the term $a^i \otimes 1$ is only on the right side, so $c_i = 0$. Then $c_0 = 2 c_0$, hence $c_0 = 0$ and $y = 0$. This is false, so $a = 1$.
:::

::: solution exr:tnfg-infinite
Let $f \colon V \to W$ be a map of representations. If $(T - \lambda)^n v = 0$, then $(T - \lambda)^n f(v) = 0$, so $f(V_\lambda) \subseteq W_\lambda$ and $\theta$ is natural. On $V_\lambda \otimes W_\mu$ we have
$$ T \otimes T - \lambda \mu = (T - \lambda) \otimes T + \lambda \otimes (T - \mu) . $$
The two terms are nilpotent and commute, so their sum is nilpotent. Hence $V_\lambda \otimes W_\mu \subseteq (V \otimes W)_{\lambda \mu}$, and $\theta_{V \otimes W} = \theta_V \otimes \theta_W$. Also $\theta_K = 1$, and $\theta_V$ is invertible since $\lambda \neq 0$.

Let $\theta$ be the action $T^n$ of $n$. On the lines with $T = \lambda$ this says $\lambda^n = \lambda$ for all $\lambda \in K^\times$. The field $K$ is infinite, so $n = 1$. But for a Jordan block $T$ of size 2 we have $\theta_V = \lambda \neq T$.
:::

::: solution exr:tnfg-determines
The functor $\omega_H \circ F$ is $K$-linear, exact and strong monoidal, and it respects the flips. So it is a symmetric fibre functor, and by @thm:tnfg-unique there is a monoidal isomorphism $\omega_H \circ F \cong \omega_G$. By @thm:tnfg-homomorphisms we get $F \cong f^*$ for a homomorphism $f \colon H \to G$. Since $F$ is an equivalence, $f^*$ is full, and each $W$ is isomorphic to some $f^* V$. By @prop:tnfg-injective-surjective $f$ is surjective and injective.
:::

::: solution exr:tnfg-lean
The first theorem says that the group-like elements are the range of `MonoidAlgebra.of`. The second gap is a composite of three isomorphisms.

```lean
import Mathlib.RepresentationTheory.Tannaka
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra

open CategoryTheory TannakaDuality
universe u

example {K G : Type*} [Field K] [Group G] (a : MonoidAlgebra K G)
    (h : IsGroupLikeElem K a) : ∃ g, MonoidAlgebra.of K G g = a :=
  MonoidAlgebra.isGroupLikeElem_iff_mem_range_of.1 h

noncomputable example {K G H : Type u} [Field K]
    [Group G] [Finite G] [Group H] [Finite H]
    (e : Aut (FiniteGroup.forget K G) ≃* Aut (FiniteGroup.forget K H)) :
    G ≃* H :=
  ((FiniteGroup.equiv K G).trans e).trans (FiniteGroup.equiv K H).symm
```
:::

::: solution exr:tnfg-subcategories
A representation is in both categories exactly if $N$ and $N'$ act as the identity, so exactly if the subgroup $N N'$ does. Hence $\mathcal{D}_N \cap \mathcal{D}_{N'} = \mathcal{D}_{N N'}$.

The smallest category that contains both is $\mathcal{D}_M$ for some normal subgroup $M$. Since $\mathcal{D}_N \subseteq \mathcal{D}_M$, the group $M$ acts as the identity on $K[G/N]$, so $M \subseteq N$. In the same way $M \subseteq N'$. So $M \subseteq N \cap N'$. The category $\mathcal{D}_{N \cap N'}$ contains both categories, so $\mathcal{D}_M \subseteq \mathcal{D}_{N \cap N'}$, and hence $N \cap N' \subseteq M$. So $M = N \cap N'$.
:::

::: solution exr:tnfg-faithful
Let $\mathcal{D}$ be the full subcategory of the representations that are isomorphic to a subrepresentation of a finite direct sum of powers $V^{\otimes n}$, $n \geq 0$. It contains $V^{\otimes 0} = K$ and is closed under subobjects and finite direct sums. It is closed under tensor products, since a tensor product of two subspaces is a subspace of the tensor product, and $V^{\otimes m} \otimes V^{\otimes n} = V^{\otimes (m + n)}$. Only $1$ acts as the identity on $V$, so $\mathcal{D} = \operatorname{Rep}_K(G)$ by @prop:tnfg-normal.

Let $W$ be irreducible, and let $W \to \bigoplus_i V^{\otimes n_i}$ be an injective map of representations. One of its components $W \to V^{\otimes n_i}$ is not zero. Its kernel is a subrepresentation of $W$ and not $W$, so it is $0$.
:::

::: solution exr:tnfg-g-sets
The algebra $K^X$ is a product of copies of $K$. Conversely let $B$ be isomorphic to $K^n$ as an algebra. Let $X$ be the set of the homomorphisms of algebras $B \to K$. There are $n$ of them, and $b \mapsto (x(b))_{x \in X}$ is an isomorphism $B \to K^X$. The group acts on $X$ by $(gx)(b) = x(g^{-1} b)$, and then $b \mapsto (x(b))_x$ respects the action. So the algebras $K^X$ are, up to isomorphism, those $B$ that are isomorphic to some $K^n$ as algebras. Since $K$ is algebraically closed, these are the commutative algebras of finite dimension with no nilpotent element except 0.

A homomorphism $K^Y \to K^X$ of algebras in $\operatorname{Rep}_K(G)$ sends a point $x$ of $K^X$ to a point of $K^Y$. So it is $f \mapsto f \circ u$ for one map $u \colon X \to Y$, and $u$ respects the action. The finite $G$-sets form the opposite category of these algebras.
:::

::: solution exr:tnfg-sweedler
The algebra $H$ has the basis $1, g, x, gx$ with $g^2 = 1$, $x^2 = 0$ and $gx = -xg$. Let $e_\pm = \frac{1}{2}(1 \pm g)$. These are idempotents with $e_+ + e_- = 1$, so $H = H e_+ \oplus H e_-$. Since $g e_\pm = \pm e_\pm$, the module $P_\pm = H e_\pm$ has the basis $e_\pm$, $x e_\pm$. The element $g$ acts on $e_\pm$ by $\pm 1$ and on $x e_\pm$ by $\mp 1$. Let $U \neq 0$ be a submodule of $P_\pm$. If $U$ contains a vector with a nonzero part in $e_\pm$, then $x$ gives $x e_\pm \in U$. Otherwise $U$ is the line of $x e_\pm$. So $x e_\pm$ is in each nonzero submodule, and $P_\pm$ is indecomposable.

By @cor:tnfg-end-algebra a natural endomorphism of $\omega$ is an element $a \in H$, and it is monoidal exactly if $a$ is group-like, as in the proof of @thm:tnfg-tannaka. Let $a = \alpha + \beta g + \gamma x + \delta gx$. The span of $1, g$ and the span of $x, gx$ give a grading of $H$ that $\Delta$ respects. The part of $a \otimes a$ in the product of the second span with itself is $(\gamma x + \delta gx) \otimes (\gamma x + \delta gx)$, and $\Delta(a)$ has no such part, since $\Delta(x)$ and $\Delta(gx)$ have degree 1. So $\gamma = \delta = 0$, and $a$ is group-like in $K[\mathbb{Z}/2]$. Hence $a = 1$ or $a = g$.

An equivalence that respects the forgetful functors gives an isomorphism of the algebras $\operatorname{End}(\omega)$, and these are $H$ and $K[G]$. If it is monoidal, then the isomorphism respects the coproducts by @eq:tnfg-coproduct. This is impossible, since $K[G]$ is cocommutative and $H$ is not.
:::

::: solution exr:tnfg-all-fibre
Let $\omega'$ be a fibre functor with the structure $\varphi'$, $\varphi'_0$, and let $w_0 = \varphi'_0(1)$. Let $\mu \colon L \otimes L \to K$ be the isomorphism with $1 \otimes 1 \mapsto 1$. Then $\omega'(L) \otimes \omega'(L) \cong \omega'(K) \cong K$, so $\omega'(L)$ is a line. Let $l \neq 0$ be in this line. Then $\omega'(\mu) \varphi'(l \otimes l) = d \, w_0$ for some $d \in K^\times$. A vector $v \in V_+$ gives a map $c_v \colon K \to V$, $1 \mapsto v$, and a vector $v \in V_-$ gives $c_v \colon L \to V$, $1 \mapsto v$. Let $\eta_V \colon V \to \omega'(V)$ be the linear map that sends $v$ to $\omega'(c_v)(w_0)$ for $v \in V_+$ and to $\omega'(c_v)(l)$ for $v \in V_-$. It is natural in $V$. It is bijective for $K$ and $L$, hence for all $V$. Let $v \in V_-$ and $w \in W_-$. Then $c_v \otimes c_w = c_{v \otimes w} \circ \mu$, so
$$ \varphi'(\eta(v) \otimes \eta(w)) = \omega'(c_v \otimes c_w) \varphi'(l \otimes l) = \omega'(c_{v \otimes w})(d \, w_0) = \eta(d \, v \otimes w) . $$
If $v$ or $w$ is in a plus part, then we use $\lambda$ or $\rho$ in place of $\mu$, and @eq:mnct-lax-unit gives the factor $1$. So $\eta \colon \omega_d \Rightarrow \omega'$ is a monoidal isomorphism.
:::

::: solution exr:tnfg-quaternions
The factor $b(i, j; k, l) = (-1)^{jk}$ is multiplicative in $(i, j)$ and in $(k, l)$. So both sides of @eq:mnct-lax-assoc have the factor $(-1)^{jk + jm + lm}$ for vectors with the indices $(i, j)$, $(k, l)$, $(m, n)$. If one of the vectors has the index $(0, 0)$, then the factor is $1$. So $\omega'$ is strong monoidal. It is $K$-linear and exact as $\omega$ is.

Let $x, y \in K^G$ be the characters with the indices $(1, 0)$ and $(0, 1)$. The four characters $1, x, y, xy$ are a basis of $K^G$. In $\omega'(K^G)$ the products are $x \cdot x = 1$, $y \cdot y = 1$, $x \cdot y = xy$ and $y \cdot x = -xy$. The matrices
$$ x \mapsto \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \qquad y \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
satisfy the same rules, and together with $1$ and $xy$ they are a basis of $M_2(K)$. So $\omega'(K^G) \cong M_2(K)$. A homomorphism from this algebra to $K$ would send $xy = -yx$ to $\chi(x) \chi(y) = -\chi(x) \chi(y)$. So $\chi(x) \chi(y) = 0$, but $\chi(x)^2 = \chi(y)^2 = 1$. There is none, and $\omega' \not\cong \omega$ by @prop:tnfg-points.
:::

::: solution exr:tnfg-cyclic-fibre
Let $\zeta$ be the root of unity. Then $n$ is not divisible by the characteristic, and each representation $V$ is the sum of the parts $V_i$ on which the generator acts by $\zeta^i$, for $i \in \{0, \dots, n - 1\}$. Let $L$ be the line with $\zeta$. The equation $1^{\otimes n} \mapsto 1$ gives an isomorphism $\mu \colon L^{\otimes n} \to K$. Below, $\varphi'$ for several factors is a composite of maps $\varphi'$, and the brackets play no role by @eq:mnct-lax-assoc.

*From $\omega'$ to a class.* Let $\omega'$ be a fibre functor and $w_0 = \varphi'_0(1)$. As in @exr:tnfg-all-fibre the space $\omega'(L)$ is a line. For $l \neq 0$ in it we have $\omega'(\mu) \varphi'(l \otimes \dots \otimes l) = d \, w_0$ with $d \in K^\times$. Another vector $cl$ gives $c^n d$. So the class of $d$ modulo $(K^\times)^n$ depends only on $\omega'$. A monoidal isomorphism $\omega' \cong \omega''$ sends $l$ to a vector of $\omega''(L)$ with the same $d$. So isomorphic functors have the same class.

*Each class occurs.* For $d \in K^\times$ let $\omega_d$ be the forgetful functor with $\varphi(v \otimes w) = v \otimes w$ for $v \in V_i$, $w \in W_j$ with $i + j < n$, and $\varphi(v \otimes w) = d \, v \otimes w$ for $i + j \geq n$. In a product of three vectors with the indices $i, j, k$ both brackets give $d^m$, where $m$ is the number of times that $n$ fits into $i + j + k$. So $\omega_d$ is a fibre functor. In the product of $n$ factors $l = 1 \in L$ only the last step has a factor $d$. So its class is that of $d$.

*The class decides.* Let $\omega'$ have the class of $d$, and choose $l$ with this $d$. A vector $v \in V_i$ gives a map $c_v \colon L^{\otimes i} \to V$ with $1 \mapsto v$. Let $\eta_V(v) = \omega'(c_v) \varphi'(l \otimes \dots \otimes l)$ with $i$ factors, and $\omega'(c_v) w_0$ for $i = 0$. This is natural in $V$, and it is an isomorphism for each line $L^{\otimes i}$, hence for all $V$. Let $v \in V_i$ and $w \in W_j$. If $i + j < n$, then $c_v \otimes c_w = c_{v \otimes w}$, and $\varphi'(\eta(v) \otimes \eta(w)) = \eta(v \otimes w)$. If $i + j \geq n$, then $c_v \otimes c_w = c_{v \otimes w} \circ (\mu \otimes 1)$, and we get the factor $d$. So $\eta \colon \omega_d \Rightarrow \omega'$ is a monoidal isomorphism.

*The algebra.* Let $y \in K^{\mathbb{Z}/n}$ be the function $y(a) = \zeta^a$. Then $1, y, \dots, y^{n - 1}$ is a basis, and in $\omega_d(K^{\mathbb{Z}/n})$ the $n$-th power of $y$ is $d$. So the algebra is $K[y]/(y^n - d)$. This agrees with Section 3 of [@delignemilne1982], where fibre functors belong to torsors.
:::
