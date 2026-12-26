---
title: The first isomorphism theorem
---

In @fig:hom-fibres the reduction $\mathbb{Z}/12 \to \mathbb{Z}/4$ glues the cosets of its kernel, and each coset goes to one element of $\mathbb{Z}/4$. So the cosets of the kernel are in bijection with the image, and the bijection respects sums. This is true for every homomorphism, and it is the main tool of the chapter.

## Maps out of a quotient

::: proposition prop:hom-universal (Maps out of a quotient)
Let $N$ be a normal subgroup of $G$, and let $\varphi : G \to H$ be a homomorphism with $N \subseteq \ker \varphi$. Then there is exactly one homomorphism $\bar\varphi : G/N \to H$ with $\bar\varphi(aN) = \varphi(a)$ for all $a$, that is, with $\bar\varphi \circ \pi = \varphi$. Its image is $\operatorname{im} \varphi$, and its kernel is $\{aN : a \in \ker \varphi\}$.
:::

::: proof
If $aN = bN$, then $a^{-1}b \in N \subseteq \ker \varphi$, so $\varphi(a) = \varphi(b)$ by @prop:hom-injective-kernel. By @prop:well-defined-quotient-map there is exactly one function $\bar\varphi$ with $\bar\varphi(aN) = \varphi(a)$. It is a homomorphism: $\bar\varphi((aN)(bN)) = \bar\varphi(abN) = \varphi(ab) = \varphi(a)\varphi(b)$. Its values are the values of $\varphi$, and $\bar\varphi(aN) = e$ exactly when $a \in \ker \varphi$.
:::

::: lean prop:hom-universal
:::

## The theorem

::: theorem thm:hom-first-isomorphism (First isomorphism theorem)
Let $\varphi : G \to H$ be a homomorphism. Then
$$ G/\ker \varphi \cong \operatorname{im} \varphi , $$
by the isomorphism $\bar\varphi(a \ker \varphi) = \varphi(a)$.
:::

::: proof
Take $N = \ker \varphi$, which is normal by @prop:hom-kernel-normal, in @prop:hom-universal. The map $\bar\varphi$ is a homomorphism onto $\operatorname{im} \varphi$. Its kernel is $\{aN : a \in N\} = \{N\}$, which holds only the identity of $G/N$, so $\bar\varphi$ is one to one by @prop:hom-injective-kernel.
:::

::: lean thm:hom-first-isomorphism
:::

@fig:hom-first-isomorphism draws the theorem as a triangle. The map $\varphi$ is the quotient map $\pi$, which glues each coset of the kernel to a point, followed by the isomorphism $\bar\varphi$. For finite $G$ the theorem contains @eq:hom-count, since $|G|/|\ker \varphi| = |\operatorname{im} \varphi|$.

::: figure fig:hom-first-isomorphism {fig=a3-hom-first-isomorphism width=0.9}
The first isomorphism theorem. Left: a homomorphism $\varphi$ factors as the quotient map $\pi : G \to G/\ker \varphi$ followed by the isomorphism $\bar\varphi$. Right: the case of $\det$ on $\mathrm{GL}_n(\mathbb{R})$, with kernel $\mathrm{SL}_n(\mathbb{R})$ and image $\mathbb{R}^{\times}$.
:::

To prove that a quotient $G/N$ is isomorphic to a known group $H$, find a homomorphism from $G$ onto $H$ with kernel $N$. Then the theorem does the rest, and we never compute with cosets.

::: example ex:hom-first-isomorphism (Quotients identified)
1. The map $x \mapsto (\cos 2\pi x, \sin 2\pi x)$, written as $x \mapsto e^{2\pi i x}$ in complex numbers, is a homomorphism from $(\mathbb{R}, +)$ onto the circle group, the complex numbers of absolute value 1 under multiplication. Its kernel is $\mathbb{Z}$. So $\mathbb{R}/\mathbb{Z}$ is isomorphic to the circle group, as @fig:hom-circle-quotient suggests.
2. $\det : \mathrm{GL}_n(\mathbb{R}) \to \mathbb{R}^{\times}$ is onto with kernel $\mathrm{SL}_n(\mathbb{R})$, so $\mathrm{GL}_n(\mathbb{R})/\mathrm{SL}_n(\mathbb{R}) \cong \mathbb{R}^{\times}$. Two matrices lie in one coset of $\mathrm{SL}_n(\mathbb{R})$ exactly when they have the same determinant. @fig:hom-det-level-sets draws these cosets on the diagonal matrices.
3. For $n \geq 2$, $\operatorname{sgn} : S_n \to \{1, -1\}$ is onto with kernel $A_n$, so $S_n/A_n$ has order 2.
4. For an element $g$ of order $m$, the map $k \mapsto g^k$ from $\mathbb{Z}$ onto $\langle g \rangle$ has kernel $m\mathbb{Z}$. So $\langle g \rangle \cong \mathbb{Z}/m$. If $g$ has infinite order, the kernel is $\{0\}$ and $\langle g \rangle \cong \mathbb{Z}$. Every cyclic group is isomorphic to $\mathbb{Z}$ or to some $\mathbb{Z}/m$.
5. The reduction $\mathbb{Z}/12 \to \mathbb{Z}/4$ is onto with kernel $\{0, 4, 8\}$, so the quotient of @ex:hom-quotients is isomorphic to $\mathbb{Z}/4$.
:::

::: figure fig:hom-det-level-sets {fig=a3-hom-det-level-sets width=0.55}
The cosets of $\mathrm{SL}_2(\mathbb{R})$ met with the invertible diagonal matrices $\operatorname{diag}(a, b)$. The coset of determinant $c$ meets them in the hyperbola $ab = c$. The thick blue pair is $c = 1$, the diagonal matrices in $\mathrm{SL}_2(\mathbb{R})$. The two dots $\operatorname{diag}(2, 1)$ and $\operatorname{diag}(1, 2)$ lie in one coset.
:::

## Counting homomorphisms

The theorem limits the homomorphisms between finite groups. If $\varphi : G \to H$ is a homomorphism, $|\operatorname{im} \varphi|$ divides $|G|$, since it equals $[G : \ker \varphi]$, and it divides $|H|$ by Lagrange's theorem. For instance, a homomorphism from $S_3$ to $\mathbb{Z}/4$ has an image of order 1 or 2. An image of order 2 needs a kernel of order 3, which is $A_3$, and then the map is fixed: it sends $A_3$ to $0$ and the transpositions to $2$. So there are exactly two homomorphisms from $S_3$ to $\mathbb{Z}/4$.

::: check chk:hom-first-isomorphism
1. Use the first isomorphism theorem to show that $\mathbb{C}^{\times}/\{z : |z| = 1\}$ is isomorphic to the positive reals under multiplication.
2. Is there a homomorphism from $\mathbb{Z}/6$ onto $S_3$?
3. What is the kernel of the map $\mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$, $(a, b) \mapsto a + b$, and what does the theorem give?
:::
