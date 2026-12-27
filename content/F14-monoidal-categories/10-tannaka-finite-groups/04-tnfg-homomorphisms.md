---
title: Homomorphisms
---

What do the representations know about the inclusion $\mathbb{Z}/3 \to S_3$ of the rotations, or about the sign $S_3 \to \mathbb{Z}/2$?

Let $f \colon H \to G$ be a homomorphism of finite groups. Each representation $V$ of $G$ becomes a representation $f^* V$ of $H$, in which $h$ acts as $f(h)$. This is a functor $f^* \colon \operatorname{Rep}_K(G) \to \operatorname{Rep}_K(H)$, in the other direction than $f$. It is $K$-linear and strict monoidal, it respects the flips, and $\omega_H \circ f^* = \omega_G$ for the two forgetful functors.

::: example ex:tnfg-functors (Two functors for the triangle group)
Let $K = \mathbb{C}$, and let $K$, $L$, $V$ be as in @ex:tnfg-s3.

- For the inclusion $\mathbb{Z}/3 \to S_3$ let $M$ be the line on which the generator $c$ acts by $\zeta$. Then $V$ becomes $M \oplus M^*$, and $L$ becomes the trivial line.
- For the sign $S_3 \to \mathbb{Z}/2$ the nontrivial line $L'$ of $\mathbb{Z}/2$ becomes $L$. The plane $V$ is not in the image (@fig:tnfg-functors).
:::

::: figure fig:tnfg-functors {fig=f14-tnfg-functors width=0.95}
Above: the inclusion of the rotations and the sign. Below: the functors have the opposite direction. The arrows show the images of the irreducible representations.
:::

Do all functors that respect the tensor product and the spaces come from homomorphisms?

::: theorem thm:tnfg-homomorphisms (Functors over the forgetful functor)
Let $G$ and $H$ be finite groups and $K$ a field. Let $F \colon \operatorname{Rep}_K(G) \to \operatorname{Rep}_K(H)$ be a strong monoidal functor, and $\eta \colon \omega_H \circ F \Rightarrow \omega_G$ a monoidal natural isomorphism.

1. There is exactly one homomorphism $f \colon H \to G$ such that each $\eta_V \colon F(V) \to f^* V$ is a map of representations of $H$. Then $\eta$ is a monoidal natural isomorphism $F \cong f^*$. In particular $F$ is $K$-linear and respects the flips.
2. If $\omega_H \circ F = \omega_G$ as monoidal functors and $\eta = 1$, then $F = f^*$. So $f \mapsto f^*$ is a bijection from the homomorphisms $H \to G$ to the monoidal functors $F$ with $\omega_H \circ F = \omega_G$.
3. Let $f$ and $f'$ be homomorphisms $H \to G$. The functors $f^*$ and $f'^*$ are isomorphic as monoidal functors exactly if $f'(h) = g f(h) g^{-1}$ for some $g \in G$ and all $h \in H$.
:::

::: proof
1. Let $h \in H$. It acts on each $F(V)$, and this family is natural in $V$, since each $F(j)$ is a map of representations. It is monoidal for $\omega_H \circ F$, since $\varphi_{V, W} \colon F(V) \otimes F(W) \to F(V \otimes W)$ and $\varphi_0$ are maps of representations. So $V \mapsto \eta_V \circ h \circ \eta_V^{-1}$ is a tensor automorphism of $\omega_G$. By @thm:tnfg-tannaka it is the action of exactly one element $f(h) \in G$. The equation $\eta_V \circ h = f(h) \circ \eta_V$ says that $\eta_V \colon F(V) \to f^* V$ is a map of representations. It determines $f(h)$, so $f$ is unique. The product $h h'$ gives the composite of the families, so $f$ is a homomorphism. Finally $f^*$ is $K$-linear and respects the flips, and $\eta$ carries this to $F$.
2. For $\eta = 1$ the space of $F(V)$ is $V$, and $h$ acts on it as $f(h)$. So $F(V) = f^* V$. Also $F(j) = j$ for each map $j$, and the structure maps of $F$ are identities. Conversely $f$ is found from $f^*$ by the action on $f^* K[G]$.
3. An isomorphism $f^* \cong f'^*$ of monoidal functors gives a tensor automorphism of $\omega_G$, so it is the action of some $g \in G$. It is a map of representations of $H$ exactly if $g f(h) = f'(h) g$ on all $V$.
:::

## Injective and surjective homomorphisms

::: proposition prop:tnfg-injective-surjective (Properties of the homomorphism and of the functor)
Let $f \colon H \to G$ be a homomorphism of finite groups and $K$ a field.

1. $f$ is surjective exactly if the functor $f^*$ is full.
2. $f$ is injective exactly if each $W$ in $\operatorname{Rep}_K(H)$ is a quotient of $f^* V$ for some $V$ in $\operatorname{Rep}_K(G)$.
:::

::: proof
1. Let $f$ be surjective. If a linear map commutes with all $f(h)$, then it commutes with $G$. So $f^*$ is full. Conversely let $f^*$ be full, and let $V$ be the space with the basis $G/f(H)$, on which $G$ permutes the cosets. The coset $f(H)$ is a vector of $V$ that is fixed by $H$, so $1 \mapsto f(H)$ is a map $K \to f^* V$ of representations of $H$. Since $f^*$ is full, all of $G$ fixes the coset. Hence $f(H) = G$.
2. Let $f$ be injective. Then $H$ acts freely on the set $G$ by $h \cdot x = f(h) x$, so $f^* K[G]$ is a sum of copies of $K[H]$. Each $W$ is a quotient of some $K[H]^n$, hence of $f^*(K[G]^n)$. Conversely let $K[H]$ be a quotient of $f^* V$, and let $f(h) = 1$. Then $h$ acts as $1$ on $f^* V$ and on $K[H]$, so $h = 1$.
:::

## Normal subgroups

For a normal subgroup $N$ the functor of $G \to G/N$ identifies $\operatorname{Rep}_K(G/N)$ with a full subcategory of $\operatorname{Rep}_K(G)$: the representations on which $N$ acts as the identity. Which full subcategories do we get in this way?

::: proposition prop:tnfg-normal (Normal subgroups in the category)
Let $G$ be a finite group and $K$ a field. For a normal subgroup $N$ let $\mathcal{D}_N$ be the full subcategory of the $V$ in $\operatorname{Rep}_K(G)$ on which $N$ acts as the identity. Then $N \mapsto \mathcal{D}_N$ is a bijection from the normal subgroups to the full subcategories $\mathcal{D}$ that contain the unit $K$ and are closed under isomorphisms, finite direct sums, subobjects and tensor products. The inverse sends $\mathcal{D}$ to the subgroup of the elements that act as the identity on all $V$ in $\mathcal{D}$.
:::

::: proof
The category $\mathcal{D}_N$ has these properties. It contains $K[G/N]$, on which exactly the elements of $N$ act as the identity. So $N$ is found from $\mathcal{D}_N$.

Now let $\mathcal{D}$ be given, and let $N$ be the normal subgroup of the elements that act as the identity on all $V$ in $\mathcal{D}$. Then $\mathcal{D} \subseteq \mathcal{D}_N$, and we show equality. We replace $G$ by $G/N$. So we may assume that only $1$ acts as the identity on all $V$ in $\mathcal{D}$, and we have to show $\mathcal{D} = \operatorname{Rep}_K(G)$.

*Step 1: each function on $G$ is a coefficient.* Let $B \subseteq K^G$ be the set of all functions $c_\xi(v)$ of @eq:tnfg-coefficient with $V$ in $\mathcal{D}$. It is closed under sums, since $c_\xi(v) + c_\zeta(w) = c_{(\xi, \zeta)}(v, w)$ for $V \oplus W$. It is closed under products by part 3 of @lem:tnfg-coefficients, and the unit $K$ gives $1 \in B$. So $B$ is a subalgebra. It separates the points: for $x \neq y$ the element $x^{-1} y$ moves some $v \in V$ with $V$ in $\mathcal{D}$, and then $\xi(xv) \neq \xi(yv)$ for some $\xi$. For each $x$ and each $y \neq x$ choose $b_y \in B$ with $b_y(x) = 1$ and $b_y(y) = 0$. The product of the $b_y$ is $\delta_x$, so $B = K^G$.

*Step 2: $K^G$ is in $\mathcal{D}$.* By step 1 there are $V$ in $\mathcal{D}$, $v \in V$ and $\xi \in V^*$ with $c_\xi(v) = \delta_1$. The image of $c_\xi \colon V \to K^G$ contains all $g \delta_1 = \delta_{g^{-1}}$, so $c_\xi$ is surjective. The representation $K^G$ is isomorphic to $K[G]$, by $x \mapsto \delta_{x^{-1}}$. This is a free module, so $c_\xi$ has a section, and $K^G$ is isomorphic to a subobject of $V$.

*Step 3: each $W$ is in $\mathcal{D}$.* Let $\xi_1, \dots, \xi_m$ be a basis of $W^*$. The map $(c_{\xi_1}, \dots, c_{\xi_m}) \colon W \to (K^G)^m$ is injective, since $c_{\xi_i}(w)(1) = \xi_i(w)$. So $W$ is isomorphic to a subobject of an object of $\mathcal{D}$.
:::

So for a finite group such a $\mathcal{D}$ is also closed under duals and quotients. For example, for $S_3$ and $K = \mathbb{C}$ the sums of copies of $K$ and of the sign $L$ form the category $\mathcal{D}_N$ for $N = A_3$.

The direct sums cannot be left out: the trivial representations of dimension at most $1$ contain the unit and are closed under subobjects, tensor products and duals. The representations of dimension $0$ show that the unit cannot be left out.

::: check chk:tnfg-homomorphisms
1. Let $f(x) = g x g^{-1}$ on $G$. Give a monoidal isomorphism from the identity functor of $\operatorname{Rep}_K(G)$ to $f^*$.
2. Which normal subgroup of $\mathbb{Z}/4$ belongs to the full subcategory of the sums of lines over $\mathbb{C}$ on which the generator acts by $1$ or $-1$?
:::
