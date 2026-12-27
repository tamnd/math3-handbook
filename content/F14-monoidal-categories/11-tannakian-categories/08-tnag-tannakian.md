---
title: Without a fibre functor over the field
---

The quaternions $\mathbb{H}$ are an algebra over $\mathbb{R}$ of dimension 4 in which each nonzero element has an inverse. Suppose that an object $X$ of a category over $\mathbb{R}$ has $\operatorname{End}(X) = \mathbb{H}$. Then $\mathbb{H}$ acts on $\omega(X)$ for each functor $\omega$ to real spaces, so $\dim \omega(X)$ is a multiple of 4. What if the category says that $X$ has dimension 2?

## A real category

Let $\mathcal{T}$ be the following category. An object is a $\mathbb{Z}$-graded complex vector space $V = \bigoplus_n V^n$ of finite dimension with a map $J \colon V \to V$ such that $J(V^n) \subseteq V^n$ and
$$ J(v + w) = J(v) + J(w) , \qquad J(zv) = \bar{z} J(v) \quad (z \in \mathbb{C}) , \qquad J^2 = (-1)^n \text{ on } V^n . $$ {#eq:tnag-real-structure}
A morphism is a complex linear map that respects the degrees and commutes with $J$. The tensor product is taken over $\mathbb{C}$, with $J(v \otimes w) = J(v) \otimes J(w)$, and the symmetry is the flip without signs. This is an object, since $J \otimes J$ has the square $(-1)^m (-1)^n = (-1)^{m + n}$ on $V^m \otimes W^n$.

In degree 0 such a $J$ is a complex conjugation: $V^0$ is the complex form of the real space $\{ v : Jv = v \}$. In degree 1 there is no nonzero vector with $Jv = zv$, since $J^2 v = \bar{z} z v$ is not $-v$. So the smallest object of degree 1 has complex dimension 2. It is
$$ X = \mathbb{C}^2 , \qquad J(a, b) = (-\bar{b}, \bar{a}) . $$ {#eq:tnag-quaternion-object}

::: figure fig:tnag-real {fig=f14-tnag-real width=0.95}
The map $J$ on two degrees. Left: in degree 0 it is a reflection of the complex line, and $J^2 = 1$. Right: in degree 1 a vector $v$ and its images $Jv$, $-v$, $-Jv$ form a cycle of length 4. The vectors $v$ and $Jv$ are independent over $\mathbb{C}$.
:::

::: definition def:tnag-tannakian (Tannakian category)
Let $K$ be a field. A **Tannakian category** over $K$ is a $K$-linear abelian category $\mathcal{C}$ with a rigid symmetric monoidal structure that satisfies the first item of @def:tnag-neutral, and for which there are a field $L \supseteq K$ and an exact, faithful, $K$-linear, strong monoidal and symmetric functor $\mathcal{C} \to \mathsf{Vect}_L$. Such a functor is a *fibre functor over $L$*.
:::

So the category is neutral if we can take $L = K$.

::: proposition prop:tnag-real (A Tannakian category that is not neutral)
The category $\mathcal{T}$ is a Tannakian category over $\mathbb{R}$ with a fibre functor over $\mathbb{C}$. It has no fibre functor over $\mathbb{R}$.
:::

::: proof
*Step 1: $\mathcal{T}$ is Tannakian.* The complex linear maps that commute with $J$ form a real vector space, so $\mathcal{T}$ is $\mathbb{R}$-linear. Kernels and images of morphisms are graded and stable under $J$, so $\mathcal{T}$ is abelian. The unit is $\mathbb{C}$ in degree 0 with $J(z) = \bar{z}$, and its endomorphisms are the $z$ with $\bar{z} = z$, that is, $\mathbb{R}$. The dual of $V$ is the complex dual space $V^*$ with $(V^*)^{-n} = (V^n)^*$ and
$$ (J \xi)(v) = \overline{\xi(J^{-1} v)} . $$
This $J$ is semilinear, and $(J^2 \xi)(v) = \xi(J^{-2} v) = (-1)^n \xi(v)$. The evaluation commutes with $J$, since $(J \xi)(J v) = \overline{\xi(v)}$. If $e_i$ is a basis of $V$ with the dual basis $e^i$, then $J e_i$ is a basis with the dual basis $J e^i$. So $\sum_i J e_i \otimes J e^i = \sum_i e_i \otimes e^i$, and the coevaluation commutes with $J$. The functor $\mathcal{T} \to \mathsf{Vect}_{\mathbb{C}}$ that forgets the grading and $J$ is exact, faithful, $\mathbb{R}$-linear, strong monoidal and symmetric.

*Step 2: the endomorphisms of $X$.* A complex matrix that commutes with $J$ is determined by the image $(a, b)$ of $e_1$, because $e_2 = J e_1$ goes to $J(a, b)$. So
$$ \operatorname{End}(X) = \left\{ \begin{pmatrix} a & -\bar{b} \\ b & \bar{a} \end{pmatrix} : a, b \in \mathbb{C} \right\} = \mathbb{H} . $$ {#eq:tnag-quaternions}
Indeed such a matrix commutes with $J$ on $e_1$ and on $e_2$. This algebra has dimension 4 over $\mathbb{R}$. A nonzero matrix in it has the determinant $\lvert a \rvert^2 + \lvert b \rvert^2 \neq 0$, and its inverse is again of this form. So it is a division algebra.

*Step 3: the dimension of $X$.* In a rigid symmetric monoidal category let $\dim X = \operatorname{ev}_X \circ \sigma_{X, X^*} \circ \operatorname{coev}_X \in \operatorname{End}(I)$, the [[categorical-dimension|categorical dimension]]. A strong monoidal functor sends $\operatorname{ev}$ and $\operatorname{coev}$ to an evaluation and a coevaluation by @prop:rgpv-functor-dual, and a symmetric one sends $\sigma$ to the symmetry. For spaces $\dim$ is the usual dimension. So the fibre functor over $\mathbb{C}$ shows that $\dim X = 2$ in $\operatorname{End}(I) = \mathbb{R}$.

*Step 4: no real fibre functor.* Suppose that $\omega' \colon \mathcal{T} \to \mathsf{Vect}_{\mathbb{R}}$ is a fibre functor. By step 3 the real space $\omega'(X)$ has dimension 2. The functor gives a homomorphism of real algebras $\mathbb{H} \to \operatorname{End}(\omega'(X))$, so $\omega'(X)$ is a vector space over the division algebra $\mathbb{H}$. Then $\dim_{\mathbb{R}} \omega'(X)$ is a multiple of 4. This is a contradiction.
:::

The object $X \otimes X$ has degree 2 and complex dimension 4. The vector $e_1 \otimes e_2 - e_2 \otimes e_1$ in it is fixed by $J$. It spans a line of degree 2 with $J^2 = 1$, and this is the exterior square of $X$.

## All fibre functors together

If there is no fibre functor over $K$, then one takes all fibre functors at once: for each commutative algebra $R \neq 0$ over $K$ the exact symmetric functors to finitely generated projective $R$-modules. Two of them need not be isomorphic. The theorem is that they become isomorphic after a faithfully flat extension of $R$. A system of this kind is called an *affine gerbe*, and the Tannakian category is the category of representations of its gerbe. This is due to Deligne [@deligne1990]; see also Section 3 of [@delignemilne1982]. A neutral category is the case of a gerbe with an object over $K$, and then one group $G$ is enough. Gerbes belong to F10, and we do not use them.

## When is there a fibre functor?

Let $K$ have characteristic 0, and let $\mathcal{C}$ be as in the first item of @def:tnag-neutral. We are given no functor. The symmetry gives an action of $S_n$ on $X^{\otimes n}$. The *exterior power* $\Lambda^n X$ is the image of the antisymmetrizer
$$ \frac{1}{n!} \sum_{w \in S_n} \operatorname{sgn}(w) \, w \colon X^{\otimes n} \to X^{\otimes n} . $$ {#eq:tnag-antisymmetrizer}
A fibre functor $\omega$ over a field $L$ keeps this image, so $\omega(\Lambda^n X) = \Lambda^n \omega(X)$. This is $0$ for $n > \dim \omega(X)$. So in a Tannakian category of characteristic 0 each object has an exterior power that is $0$. Deligne proved the converse [@deligne1990].

::: theorem thm:tnag-exterior (Deligne's criterion)
Let $K$ be a field of characteristic 0. Let $\mathcal{C}$ be a $K$-linear abelian category with a rigid symmetric monoidal structure that satisfies the first item of @def:tnag-neutral. Then $\mathcal{C}$ is Tannakian if and only if for each object $X$ there is an $n \geq 1$ with $\Lambda^n X = 0$.
:::

We state this without proof.

::: example ex:tnag-super-line (An odd line)
Let $\mathcal{C}$ be the category of [[super-vector-space|super vector spaces]] of finite dimension over $K$, and $L$ the line of odd degree. The symmetry on $L \otimes L$ is $-1$. So $w \in S_n$ acts on $L^{\otimes n}$ by $\operatorname{sgn}(w)$, the antisymmetrizer is the identity, and $\Lambda^n L = L^{\otimes n} \neq 0$ for all $n$. This category is not Tannakian. Chapter 12 has the theorem of Deligne for such categories.
:::

::: check chk:tnag-tannakian
1. Let $V$ be an object of $\mathcal{T}$. Show that the complex dimension of $V^n$ is even for odd $n$.
2. What is $\Lambda^3 X$ for the object $X$ of @eq:tnag-quaternion-object?
3. Find the categorical dimension of the odd line $L$ in @ex:tnag-super-line. Which second proof do you get that the category has no fibre functor?
:::
