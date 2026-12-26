---
title: Homomorphisms
---

Reduce the numbers $0, 1, \dots, 11$ modulo 4. The sum of two numbers modulo 12, reduced modulo 4, is the sum of the reduced numbers modulo 4, since 4 divides 12. So the reduction carries the addition of $\mathbb{Z}/12$ to the addition of $\mathbb{Z}/4$. It is not one to one: three numbers go to each class, and @fig:hom-fibres shows the four groups of three. A map between groups that carries products to products is a homomorphism, and the elements that it sends to the identity tell us how much it forgets.

::: figure fig:hom-fibres {fig=a3-hom-fibres width=0.75}
The reduction $\mathbb{Z}/12 \to \mathbb{Z}/4$, $a \mapsto a \bmod 4$. The twelve elements fall into four columns of three, one column over each element of $\mathbb{Z}/4$. The column over $0$ is the kernel $\{0, 4, 8\}$, and the other columns are its cosets.
:::

## Maps that respect products

::: definition def:hom-homomorphism (Homomorphism)
Let $G$ and $H$ be groups. A **homomorphism** from $G$ to $H$ is a map $\varphi : G \to H$ with
$$ \varphi(ab) = \varphi(a)\,\varphi(b) \quad \text{for all } a, b \in G . $$
The product $ab$ on the left is the product of $G$, and the product on the right is the product of $H$.
:::

::: lean def:hom-homomorphism
:::

A [[group-isomorphism|group isomorphism]] (@def:grp-isomorphism) is a homomorphism that is a bijection. A homomorphism need not be one to one or onto. In a group written with $+$, the rule reads $\varphi(a + b) = \varphi(a) + \varphi(b)$, and it can mix the two notations, as in $\varphi(a + b) = \varphi(a)\varphi(b)$.

::: example ex:hom-examples (Homomorphisms)
1. The [[determinant]] $\det : \mathrm{GL}_n(\mathbb{R}) \to \mathbb{R}^{\times}$ is a homomorphism to the nonzero reals under multiplication, since $\det(AB) = \det A \det B$ (@thm:det-product).
2. The sign $\operatorname{sgn} : S_n \to \{1, -1\}$ is a homomorphism. In @sec:grp-permutations we saw that the permutation matrices satisfy $M_\sigma M_\tau = M_{\sigma\tau}$, and A1 found $\det M_\sigma = \operatorname{sgn} \sigma$ (@thm:det-formula). So $\operatorname{sgn}(\sigma\tau) = \det(M_\sigma M_\tau) = \operatorname{sgn} \sigma \operatorname{sgn} \tau$.
3. The exponential $x \mapsto e^x$ is a homomorphism from $(\mathbb{R}, +)$ to the positive reals under multiplication, since $e^{x + y} = e^x e^y$.
4. Reduction $a \mapsto a \bmod n$ is a homomorphism from $\mathbb{Z}$ to $\mathbb{Z}/n$. If $m$ divides $n$, reduction modulo $m$ is a homomorphism from $\mathbb{Z}/n$ to $\mathbb{Z}/m$, as for $\mathbb{Z}/12 \to \mathbb{Z}/4$ above.
5. For an element $g$ of a group $G$, the map $k \mapsto g^k$ is a homomorphism from $(\mathbb{Z}, +)$ to $G$, since $g^{k + l} = g^k g^l$ (@prop:grp-exponent-laws).
6. The map that sends every element of $G$ to the identity of $H$ is the trivial homomorphism. If $K$ is a subgroup of $G$, the inclusion $K \to G$ is a homomorphism.
:::

Most maps are not homomorphisms. The map $x \mapsto x + 1$ on $\mathbb{Z}$ is not, since $(a + b) + 1 \neq (a + 1) + (b + 1)$. The map $x \mapsto x^2$ on $S_3$ is not: with $a = (1\ 2)$ and $b = (1\ 3)$ we get $(ab)^2 = (1\ 3\ 2)^2 = (1\ 2\ 3)$, but $a^2 b^2 = e$.

::: proposition prop:hom-basic (First properties)
Let $\varphi : G \to H$ be a homomorphism. Then:

1. $\varphi(e) = e$;
2. $\varphi(g^{-1}) = \varphi(g)^{-1}$, and $\varphi(g^k) = \varphi(g)^k$ for every integer $k$;
3. if $g$ has finite order $m$, then the order of $\varphi(g)$ divides $m$;
4. if $\psi : H \to K$ is another homomorphism, then $\psi \circ \varphi$ is a homomorphism.
:::

::: proof
1. $\varphi(e) = \varphi(ee) = \varphi(e)\varphi(e)$, and cancelling $\varphi(e)$ gives $e = \varphi(e)$.
2. $\varphi(g)\varphi(g^{-1}) = \varphi(gg^{-1}) = \varphi(e) = e$, so $\varphi(g^{-1})$ is the inverse of $\varphi(g)$. For $k \geq 0$ the rule $\varphi(g^k) = \varphi(g)^k$ follows by induction on $k$, and for $k < 0$ it follows from the case $-k$ and the rule for inverses.
3. $\varphi(g)^m = \varphi(g^m) = \varphi(e) = e$, so the order of $\varphi(g)$ divides $m$ (@prop:grp-order-divides).
4. $\psi(\varphi(ab)) = \psi(\varphi(a)\varphi(b)) = \psi(\varphi(a))\,\psi(\varphi(b))$.
:::

::: lean prop:hom-basic
:::

Part 3 rules out many maps at once. A homomorphism from $\mathbb{Z}/3$ to $\mathbb{Z}/4$ sends $1$ to an element whose order divides 3 and 4. So it sends $1$ to $0$, and it is trivial.

## The kernel and the image

::: definition def:hom-kernel (Kernel and image)
Let $\varphi : G \to H$ be a homomorphism. The **kernel** of $\varphi$ is the set
$$ \ker \varphi = \{ g \in G : \varphi(g) = e \} , $$
and the [image]{.idx} of $\varphi$ is the set $\operatorname{im} \varphi = \{ \varphi(g) : g \in G \}$.
:::

::: lean def:hom-kernel
:::

These are the [[kernel|kernel]] and the [[image|image]] of a linear map in A1, with the identity $e$ of $H$ in place of the zero vector.

::: proposition prop:hom-kernel-image (Kernel and image are subgroups)
The kernel of a homomorphism $\varphi : G \to H$ is a subgroup of $G$, and its image is a subgroup of $H$.
:::

::: proof
We use the test of @prop:cos-subgroup-test. Both sets contain $e$, by @prop:hom-basic. If $a$ and $b$ lie in the kernel, then $\varphi(ab^{-1}) = \varphi(a)\varphi(b)^{-1} = e$, so $ab^{-1}$ lies in the kernel. If $\varphi(a)$ and $\varphi(b)$ lie in the image, then $\varphi(a)\varphi(b)^{-1} = \varphi(ab^{-1})$ lies in the image.
:::

::: lean prop:hom-kernel-image
:::

::: proposition prop:hom-injective-kernel (Injective exactly when the kernel is trivial)
Let $\varphi : G \to H$ be a homomorphism and let $a, b \in G$. Then $\varphi(a) = \varphi(b)$ exactly when $a^{-1}b \in \ker \varphi$. So the fibre of $\varphi$ over $\varphi(a)$ is the left coset $a \ker \varphi$, and $\varphi$ is one to one exactly when $\ker \varphi = \{e\}$.
:::

::: proof
$\varphi(a) = \varphi(b)$ holds exactly when $e = \varphi(a)^{-1}\varphi(b) = \varphi(a^{-1}b)$. By @prop:cos-cosets-partition the elements $b$ with $a^{-1}b$ in $K = \ker \varphi$ are the elements of $aK$. If $K = \{e\}$, each fibre $aK = \{a\}$ has one element, so $\varphi$ is one to one. If $\varphi$ is one to one, only $e$ goes to $e$, so $K = \{e\}$.
:::

::: lean prop:hom-injective-kernel
:::

So a homomorphism glues together the elements of each coset of its kernel, and no others. For a finite group $G$ each fibre has $|\ker \varphi|$ elements (@prop:cos-coset-size), and there is one fibre for each element of the image. So
$$ |G| = |\ker \varphi| \cdot |\operatorname{im} \varphi| . $$ {#eq:hom-count}
In @fig:hom-fibres, $12 = 3 \cdot 4$.

::: example ex:hom-kernels (Kernels)
1. The kernel of $\det$ on $\mathrm{GL}_n(\mathbb{R})$ is $\mathrm{SL}_n(\mathbb{R})$, the matrices of determinant 1. The image is all of $\mathbb{R}^{\times}$, since $\det \operatorname{diag}(c, 1, \dots, 1) = c$.
2. The kernel of $\operatorname{sgn}$ is the set of even permutations, written $A_n$. Chapter 6 studies it. For $n \geq 2$ the image is $\{1, -1\}$, so by @eq:hom-count $|A_n| = n!/2$.
3. The kernel of $\exp$ is $\{0\}$, so $\exp$ is one to one; it is an isomorphism onto the positive reals.
4. The kernel of reduction $\mathbb{Z} \to \mathbb{Z}/n$ is $n\mathbb{Z}$.
5. The kernel of $k \mapsto g^k$ is $m\mathbb{Z}$ if $g$ has order $m$, and $\{0\}$ if $g$ has infinite order. Its image is $\langle g \rangle$.
:::

::: check chk:hom-homomorphisms
1. Is $x \mapsto 2x$ a homomorphism from $\mathbb{Z}$ to $\mathbb{Z}$? What are its kernel and its image?
2. Is $A \mapsto A^{\mathsf T}$ a homomorphism from $\mathrm{GL}_2(\mathbb{R})$ to itself?
3. Find the kernel of reduction $\mathbb{Z}/18 \to \mathbb{Z}/6$, and check @eq:hom-count.
4. Why is there no homomorphism from $\mathbb{Z}/6$ onto $\mathbb{Z}/4$?
:::
