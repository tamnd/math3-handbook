---
title: Deligne's theorem
---

Chapter 11 found a group from a functor to vector spaces. If the functor goes to super spaces, we expect a group in the world of super spaces. What is that?

An affine group scheme is a commutative Hopf algebra (@thm:tnag-hopf). A Hopf algebra is a Hopf monoid in the category of vector spaces, and Chapter 4 defines Hopf monoids in each symmetric category. So we replace the category. A *super algebra* is a monoid object in the category of all super spaces with its symmetry. It is commutative if $ab = (-1)^{\lvert a \rvert \lvert b \rvert} ba$ for homogeneous $a$ and $b$ (@eq:brcr-super-commutative).

::: definition def:dlgn-super-group (Affine super group scheme)
Let $K$ be a field of characteristic different from 2. An **affine super group scheme** $G$ over $K$ is given by a commutative Hopf monoid $\mathcal{O}(G)$ in the symmetric category of super spaces over $K$. For a commutative super algebra $R$ the *points* $G(R)$ are the homomorphisms $\mathcal{O}(G) \to R$ of super algebras, with the group law @eq:tnag-group-law. A *representation* of $G$ is a super space $V$ of finite dimension with a coaction $V \to V \otimes \mathcal{O}(G)$ that keeps the degrees.

The *parity automorphism* of a super space is $1$ on the even part and $-1$ on the odd part. Let $\varepsilon \in G(K)$ satisfy $\varepsilon^2 = 1$, and let the conjugation by $\varepsilon$ be the parity automorphism of $\mathcal{O}(G)$. Then $\operatorname{Rep}_K(G, \varepsilon)$ is the category of the representations of $G$ on which $\varepsilon$ acts as the parity automorphism.
:::

The element $\varepsilon$ ties the sign rule to the group. With the symmetry of super spaces, $\operatorname{Rep}_K(G, \varepsilon)$ is a symmetric monoidal category with duals.

::: example ex:dlgn-super-groups (Three kinds of super groups)
1. *Ordinary groups.* Let $\mathcal{O}(G)$ be even. Its parity automorphism is $1$, so $\varepsilon$ is a central element of order at most 2. A representation of $G$ gets a degree from $\varepsilon$: the even part is the eigenspace of $1$, the odd part that of $-1$. So $\operatorname{Rep}_K(G, \varepsilon)$ is $\operatorname{Rep}_K(G)$ with a new symmetry, which has the sign $-1$ between two odd vectors. For $\varepsilon = 1$ nothing changes. For $G = \mathbb{Z}/2$ and $\varepsilon \neq 1$ we get $\mathsf{sVect}_K$.
2. *A square root of zero.* Consider super spaces $V$ with a linear map $D$ of odd degree and $D^2 = 0$. Let $D$ act on $V \otimes W$ by $D(v \otimes w) = Dv \otimes w + (-1)^{\lvert v \rvert} v \otimes Dw$. This is $\operatorname{Rep}_K(G, \varepsilon)$ for the super group with $\mathcal{O}(G) = \Lambda(\xi) \otimes \mathcal{O}(\mathbb{Z}/2)$, where $\xi$ is odd and $\xi^2 = 0$.
3. *Exterior algebras.* With $q$ maps $D_1, \dots, D_q$ of this kind that satisfy $D_i D_j = - D_j D_i$, we get one super group for each $q$.
:::

In the second example there are only two simple objects, $K$ and $L$. But the space with an even $v$, an odd $w$ and $Dv = w$ is not a sum of simple objects. So the category has finitely many simple objects and is not semisimple. For an ordinary finite group in characteristic 0 this cannot happen, by @thm:rphf-maschke.

## The statement

We say that $X$ is a tensor generator of a rigid symmetric category if each object is a subquotient of a finite direct sum of objects $X^{\otimes m} \otimes (X^*)^{\otimes n}$, as in Chapter 11.

::: theorem thm:dlgn-deligne (Deligne)
Let $K$ be an algebraically closed field of characteristic 0. Let $\mathcal{C}$ be a $K$-linear abelian category with a rigid symmetric monoidal structure such that:

- the isomorphism classes of objects form a set, the functor $\otimes$ is $K$-bilinear on morphisms, and $\operatorname{End}(I) = K$;
- $\mathcal{C}$ has a [[tensor-generator|tensor generator]].

Then the following are equivalent.

1. There are an affine super group scheme $G$ over $K$ and an element $\varepsilon$ as in @def:dlgn-super-group such that $\mathcal{C}$ is equivalent to $\operatorname{Rep}_K(G, \varepsilon)$ as a $K$-linear symmetric monoidal category.
2. Each object of $\mathcal{C}$ has moderate growth.
3. For each object $X$ of $\mathcal{C}$ there is a partition $\lambda$ with $S_\lambda(X) = 0$.
:::

This is stated here without proof [@deligne2002, Proposition 0.5 and Theorem 0.6]. The functor $\otimes$ is exact by @prop:rgpv-exact, and condition 2 or 3 gives that the spaces of morphisms have finite dimension, so we do not ask for these two. Deligne writes that the theorem stays true without a tensor generator, but his proof is for this case.

We know two of the implications. If 1 holds, then the forgetful functor to super spaces gives condition 2, as we saw after @def:dlgn-growth. If 2 holds, then 3 holds by part 2 of @prop:dlgn-growth-schur. The real work is the way from 3 to 1. It has these steps.

1. *From growth to Schur functors.* If tensor powers of $X$ grow slowly, then some $S_\lambda$ kills $X$. The class of these objects is closed under sums, tensor products, duals, extensions and subquotients [@deligne2002, Proposition 0.5 and Section 1].
2. *A functor over a large algebra.* There is a commutative super algebra $R \neq 0$ and an exact symmetric strong monoidal functor from $\mathcal{C}$ to modules over $R$, such that the image of each $X$ is a free module with $p$ even and $q$ odd generators [@deligne2002, Section 2].
3. *A functor over the field.* The algebra $R$ can be replaced by a finitely generated one. Since $K$ is algebraically closed, this one has a homomorphism to $K$, and we get a functor to super spaces over $K$ [@deligne2002, Sections 3 and 4].
4. *Reconstruction.* The functor gives $G$, in the same way as in @thm:tnag-deligne-milne [@deligne1990, Section 8].

Step 2 is where the vanishing of one Schur functor enters: it bounds $p$ and $q$, as in @fig:dlgn-hook-shape. The hypothesis of characteristic 0 is used from the start, since the $S_\lambda$ need the idempotents $e_\lambda$.

## Semisimple categories

A *symmetric fusion category* over $K$ is a tensor category over $K$ (@def:rgpv-tensor-category) with a symmetry that is semisimple and has finitely many simple objects, up to isomorphism.

::: corollary cor:dlgn-fusion (Symmetric fusion categories)
Let $K$ be algebraically closed of characteristic 0. Each symmetric fusion category over $K$ is equivalent, as a $K$-linear symmetric monoidal category, to $\operatorname{Rep}_K(G, \varepsilon)$ for a finite group $G$ and a central element $\varepsilon$ with $\varepsilon^2 = 1$.
:::

We state it without proof [@deligne2002, Corollary 0.8], see also [@etingof2015, Section 9.9]. One part is easy: such a category has moderate growth. Let $X_1, \dots, X_r$ be the simple objects, and let $N$ be the largest length of an $X \otimes X_i$. Then $X^{\otimes n}$ has length at most $N^n$, by induction on $n$.

So in characteristic 0 a fusion category with a symmetry is nothing but a finite group with a chosen $\varepsilon$. Without a symmetry this is far from true (volume F25). Without semisimplicity it is false too: the second item of @ex:dlgn-super-groups has two simple objects, and its super group is not a finite group, since $\mathcal{O}(G)$ has odd elements.

::: check chk:dlgn-theorem
1. Which category is $\operatorname{Rep}_K(G, \varepsilon)$ for the trivial group? For $G = \mathbb{Z}/4$ with its element of order 2, which of the four lines are odd?
2. Check $D^2 = 0$ on $V \otimes W$ in @ex:dlgn-super-groups. Where do you need the sign?
3. Which conditions of @thm:dlgn-deligne does the category of all representations of $\mathbb{Z}$ on spaces of finite dimension satisfy?
:::
