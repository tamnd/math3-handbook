---
title: Coherence and monoidal functors
---

This section states the coherence theorem of Mac Lane: in a monoidal category, all the diagrams built from the associators and the unitors commute. Then it defines the functors that keep a monoidal structure.

## The coherence theorem

Four objects have five bracketings, the five corners of the pentagon, and $n + 1$ objects have the Catalan number $\frac{1}{n + 1} \binom{2n}{n}$ of them. Between two bracketings there are many composites of associators and unitors. The coherence theorem says that the pentagon and the triangle make all of them agree.

To state it, fix variables $x_1, x_2, \dots$. A word is an expression built from the variables and a constant $I$ by $\otimes$, such as $(x_1 \otimes I) \otimes (x_2 \otimes x_3)$. A formal morphism between two words is a composite of the morphisms that $\otimes$ builds from identities and from the components of $\alpha$, $\lambda$, $\rho$ and their inverses. In a monoidal category $\mathcal{C}$, a choice of objects for the variables turns each word into an object and each formal morphism into a morphism of $\mathcal{C}$.

::: theorem thm:mcc-coherence (Coherence theorem)
Let $\mathcal{C}$ be a monoidal category. For two words $W$ and $W'$ and each choice of objects of $\mathcal{C}$ for the variables, any two formal morphisms from $W$ to $W'$ give the same morphism of $\mathcal{C}$. Moreover, $\mathcal{C}$ is equivalent to a strict monoidal category by a strong monoidal functor (@def:mcc-monoidal-functor).
:::

::: lean thm:mcc-coherence
:::

This is the **coherence theorem**. Mac Lane proved it in 1963, together with a version for a symmetry [@maclane1963natural], and Kelly later showed that some of his axioms follow from the others. We give the idea for words without $I$. Call a word right bracketed when it has the form $x_1 \otimes (x_2 \otimes (x_3 \otimes \cdots))$. A step that applies one associator $\alpha$, not its inverse, moves the brackets to the right, and a finite number of such steps takes each word to the right bracketed word. Two different first steps may act on separate parts of the word, and then they commute because $\otimes$ is a functor and $\alpha$ is natural. Otherwise they overlap on four factors, and the pentagon closes the gap. By induction on the length of the longest path, any two paths of such steps from $W$ to the right bracketed word agree. A formal morphism $W \to W'$ then equals the path from $W$ to the right bracketed word followed by the inverse of the path from $W'$. The units need the triangle and two equations that follow from the pentagon and the triangle, $\lambda_{A \otimes B} \circ \alpha_{I, A, B} = \lambda_A \otimes 1_B$ and $\lambda_I = \rho_I$. @exr:mcc-coherence asks for the details of the first part.

The theorem lets us write $A \otimes B \otimes C$ without brackets and $A$ for $I \otimes A$. It speaks only of formal morphisms: when two different words give the same object, a diagram that mixes an associator with an identity need not commute.

## The pentagon and the triangle in sets

In $(\mathsf{Set}, \times, 1)$ the five corners of the pentagon are sets of nested pairs. Follow an element $(((a, b), c), d)$ of $((A \times B) \times C) \times D$ along the two sides of @eq:mcc-pentagon. The short path applies $\alpha_{A \times B, C, D}$ and then $\alpha_{A, B, C \times D}$:
$$ (((a, b), c), d) \mapsto ((a, b), (c, d)) \mapsto (a, (b, (c, d))) . $$
The long path applies $\alpha_{A, B, C} \times 1_D$, then $\alpha_{A, B \times C, D}$, then $1_A \times \alpha_{B, C, D}$:
$$ (((a, b), c), d) \mapsto ((a, (b, c)), d) \mapsto (a, ((b, c), d)) \mapsto (a, (b, (c, d))) . $$
Both paths give the same element, so the pentagon commutes. @fig:mcc-triangle follows the triangle in the same way.

::: figure fig:mcc-triangle {fig=f6-mcc-triangle width=0.9}
The triangle of a monoidal category, and the triangle in $(\mathsf{Set}, \times, 1)$. Left: the associator $\alpha_{A, I, B}$ followed by $1_A \otimes \lambda_B$ equals $\rho_A \otimes 1_B$, as maps $(A \otimes I) \otimes B \to A \otimes B$. Right: in $\mathsf{Set}$ with the product and the point $1 = \{\ast\}$, both paths send $((a, \ast), b)$ to $(a, b)$. The program checks the triangle on all six elements for $A = \{0, 1\}$ and $B = \{0, 1, 2\}$. It also checks the pentagon for the associator $((a, b), c) \mapsto (a, (b, c))$ on all $12$ elements of four sets of sizes $2$, $1$, $3$ and $2$.
:::

For vector spaces, the package checks the pentagon by matrices.

::: algorithm alg:mcc-pentagon (The pentagon for four spaces)
1. let $U$, $V$, $W$ and $X$ be spaces with chosen bases, given by their dimensions
2. let $P = \alpha_{U, V, W \otimes X} \, \alpha_{U \otimes V, W, X}$
3. let $Q = (1_U \otimes \alpha_{V, W, X}) \, \alpha_{U, V \otimes W, X} \, (\alpha_{U, V, W} \otimes 1_X)$, with $\otimes$ by @alg:mcc-kronecker
4. return whether $P = Q$
:::

::: lean alg:mcc-pentagon
:::

For $N$ the product of the four dimensions, the three matrix products cost $O(N^3)$ operations. The answer is "yes" for all dimensions, by @sec:mcc-monoidal, and the function `Pentagon` confirms this for @fig:mcc-pentagon and for the graded spaces of @sec:mcc-braided.

```go file=examples/F6/monoidal/monoidal.go region=pentagon
uv, vw, wx := Tensor(u, v), Tensor(v, w), Tensor(w, x)
top := Mul(Assoc(u, v, wx), Assoc(uv, w, x))
bottom := Mul(Kron(Identity(u.Dim()), Assoc(v, w, x)),
    Mul(Assoc(u, vw, x), Kron(Assoc(u, v, w), Identity(x.Dim()))))
```

## Monoidal functors

A functor between monoidal categories can keep the product up to a morphism, up to an isomorphism, or exactly.

::: definition def:mcc-monoidal-functor (Monoidal functor)
Let $\mathcal{C}$ and $\mathcal{D}$ be monoidal categories. A **lax monoidal functor** $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ is a functor $F \colon \mathcal{C} \to \mathcal{D}$ with a morphism $\varphi_0 \colon I \to F(I)$ and a natural transformation $\varphi_{A, B} \colon F(A) \otimes F(B) \to F(A \otimes B)$, such that
$$ F(\alpha_{A, B, C}) \circ \varphi_{A \otimes B, C} \circ (\varphi_{A, B} \otimes 1_{F(C)}) = \varphi_{A, B \otimes C} \circ (1_{F(A)} \otimes \varphi_{B, C}) \circ \alpha_{F(A), F(B), F(C)} , $$
$$ F(\lambda_A) \circ \varphi_{I, A} \circ (\varphi_0 \otimes 1_{F(A)}) = \lambda_{F(A)} , \qquad F(\rho_A) \circ \varphi_{A, I} \circ (1_{F(A)} \otimes \varphi_0) = \rho_{F(A)} $$
for all objects $A$, $B$ and $C$. It is a **strong monoidal functor** when $\varphi_0$ and each $\varphi_{A, B}$ are isomorphisms, and strict when they are identities. Mathlib and many texts say **monoidal functor** for a strong monoidal functor, and we follow them.
:::

::: lean def:mcc-monoidal-functor
:::

Three instances follow.

1. *The forgetful functor.* Let $U \colon \mathsf{Vect}_K \to \mathsf{Set}$ forget the linear structure. With $\varphi(v, w) = v \otimes w$ and $\varphi_0(\ast) = 1$, it is lax monoidal from $(\mathsf{Vect}_K, \otimes, K)$ to $(\mathsf{Set}, \times, 1)$: both sides of the first equation send $((u, v), w)$ to $u \otimes (v \otimes w)$. It is not strong: the tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ of $K^2 \otimes K^2$ is not a pure tensor, so it is not a value of $\varphi$.
2. *Free vector spaces.* The free vector space functor is strong monoidal, by @prop:mcc-free-strong below.
3. *Products with a set.* The functor $M \mapsto M \times -$ from $(\mathsf{Set}, \times, 1)$ to the endofunctors $([\mathsf{Set}, \mathsf{Set}], \circ, 1_{\mathsf{Set}})$ is strong monoidal. The map $\varphi_{L, M}$ at a set $X$ is $(l, (m, x)) \mapsto ((l, m), x)$, and $\varphi_0$ at $X$ is $x \mapsto (\ast, x)$. Both sides of the first equation send $(l, (m, (n, x)))$ to $((l, (m, n)), x)$.

::: proposition prop:mcc-free-strong (Free vector spaces are strong monoidal)
For a set $X$ let $K^{(X)}$ be the free vector space with the basis $e_x$, $x \in X$ (@ex:fnt-free). The linear maps
$$ \varphi_{X, Y} \colon K^{(X)} \otimes K^{(Y)} \to K^{(X \times Y)} , \quad e_x \otimes e_y \mapsto e_{(x, y)} , \qquad \varphi_0 \colon K \to K^{(1)} , \quad c \mapsto c e_\ast , $$
make $X \mapsto K^{(X)}$ a strong monoidal functor from $(\mathsf{Set}, \times, 1)$ to $(\mathsf{Vect}_K, \otimes, K)$.
:::

::: proof
The map $(u, v) \mapsto \sum_{x, y} u_x v_y e_{(x, y)}$ is bilinear, so by @thm:tp-universal it gives a linear $\varphi_{X, Y}$ with $\varphi(e_x \otimes e_y) = e_{(x, y)}$. The linear map $\psi$ with $\psi(e_{(x, y)}) = e_x \otimes e_y$ is defined on a basis. Then $\varphi \psi$ fixes each $e_{(x, y)}$, and $\psi \varphi$ fixes each $e_x \otimes e_y$, and these tensors span $K^{(X)} \otimes K^{(Y)}$, since $u \otimes v = \sum_{x, y} u_x v_y \, e_x \otimes e_y$. So $\varphi$ is an isomorphism, and so is $\varphi_0$.

For maps $f \colon X \to X'$ and $g \colon Y \to Y'$, both $\varphi \circ (K^{(f)} \otimes K^{(g)})$ and $K^{(f \times g)} \circ \varphi$ send $e_x \otimes e_y$ to $e_{(f(x), g(y))}$, so $\varphi$ is natural. In the first equation of @def:mcc-monoidal-functor both sides send $(e_x \otimes e_y) \otimes e_z$ to $e_{(x, (y, z))}$. In the second, both sides send $c \otimes e_x$ to $c e_x$, and the third is the same. These vectors span the sources, so the equations hold.
:::

::: lean prop:mcc-free-strong
:::

For finite sets the proposition gives $|X \times Y| = |X| \cdot |Y|$ as an equation of dimensions.

::: check chk:mcc-coherence
1. How many bracketings do five objects have? Write the four corners of the pentagon of $W \otimes X \otimes Y \otimes Z$ that the long path passes through.
2. Check the triangle in $(\mathsf{Vect}_K, \otimes, K)$ on the vector $(a \otimes c) \otimes b$ with $c \in K$.
3. Show that a composite of two lax monoidal functors is lax monoidal, with $\varphi$ the composite of the two maps $\varphi$.
:::
