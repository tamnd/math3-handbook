---
title: Equivalences
---

An isomorphism of categories asks for $G \circ F = 1$ and $F \circ G = 1$. An equivalence asks for these equations only up to natural isomorphism.

## The definition

::: definition def:eqv-equivalence (Equivalence of categories)
An **equivalence of categories** from $\mathcal{C}$ to $\mathcal{D}$ is a functor $F \colon \mathcal{C} \to \mathcal{D}$ with a functor $G \colon \mathcal{D} \to \mathcal{C}$ and natural isomorphisms
$$ \eta \colon 1_{\mathcal{C}} \Rightarrow G \circ F , \qquad \varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}} . $$
Then $G$ is an inverse equivalence of $F$. When such data exist, $\mathcal{C}$ and $\mathcal{D}$ are **equivalent categories**, and we write $\mathcal{C} \simeq \mathcal{D}$.
:::

::: lean def:eqv-equivalence
:::

So for each object $X$ of $\mathcal{C}$ there is an isomorphism $\eta_X \colon X \to G(F(X))$, and for each morphism $f \colon X \to X'$ the square $G(F(f)) \circ \eta_X = \eta_{X'} \circ f$ commutes. In the same way $\varepsilon_Y \colon F(G(Y)) \to Y$ is an isomorphism for each $Y$ of $\mathcal{D}$, natural in $Y$. An isomorphism of categories is an equivalence with $\eta$ and $\varepsilon$ the identities.

The groupoids give the first example. For $n \ge 0$, let $\mathcal{B}_n$ be the category whose objects are the sets with $n$ elements and whose morphisms are the bijections. It is a groupoid (@ex:cat-groupoids). Let $[n] = \{1, \dots, n\}$, and let $\mathsf{B}S_n$ be the category with one object $\ast$ of the symmetric group. @fig:eqv-equivalence shows the case $n = 2$.

::: example ex:eqv-bijections (Sets with n elements and the symmetric group)
The categories $\mathcal{B}_n$ and $\mathsf{B}S_n$ are equivalent. Let $F \colon \mathsf{B}S_n \to \mathcal{B}_n$ send $\ast$ to $[n]$ and a permutation $\sigma$ to itself. For the other direction, choose for each set $X$ with $n$ elements a bijection $\varphi_X \colon X \to [n]$, a numbering of $X$, with $\varphi_{[n]} = 1_{[n]}$. Let $G(X) = \ast$ and $G(f) = \varphi_Y \circ f \circ \varphi_X^{-1}$ for $f \colon X \to Y$. Then $G$ keeps identities and composites, since the factors $\varphi_Y^{-1} \circ \varphi_Y$ in the middle cancel.

Here $G \circ F = 1$, since $\varphi_{[n]}$ is the identity, so $\eta$ is the identity. Next, $F(G(X)) = [n]$. Let $\varepsilon_X = \varphi_X^{-1} \colon [n] \to X$. For $f \colon X \to Y$,
$$ \varepsilon_Y \circ F(G(f)) = \varphi_Y^{-1} \circ \varphi_Y \circ f \circ \varphi_X^{-1} = f \circ \varepsilon_X , $$
so $\varepsilon$ is natural, and each component is a bijection.
:::

::: figure fig:eqv-equivalence {fig=f6-eqv-equivalence width=0.85}
The equivalence of $\mathsf{B}S_2$ and the sets with two elements, on the three sets $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$. Left: the one object $\ast$ with the swap $s$. Right: the three sets and some of the bijections between them. The dashed arrow is $F$, which sends $s$ to the swap $F(s)$ of $\{1, 2\}$. The grey arrows are the components $\varepsilon_X$. The program builds all $18$ bijections between the three sets, and checks that $G$ is a functor and that each naturality square of $\varepsilon$ commutes.
:::

The functor $F$ is not an isomorphism of categories when $n \ge 1$, since $\mathcal{B}_n$ has many objects. The same proof shows that a nonempty groupoid in which all objects are isomorphic is known up to equivalence by the group of automorphisms of one of its objects (@exr:eqv-groupoid-connected).

## Matrices and spaces

::: theorem thm:eqv-mat-vect (Matrices and spaces are equivalent)
The functor $M \colon \mathrm{Mat}_K \to \mathsf{FinVect}_K$ that sends $n$ to $K^n$ and $A$ to $x \mapsto Ax$ is an equivalence of categories. So $\mathrm{Mat}_K \simeq \mathsf{FinVect}_K$.
:::

::: proof
Choose an ordered basis $b^V = (b_1, \dots, b_n)$ of each space $V$ of finite dimension, with the standard basis for each $K^n$. Let $G(V) = \dim V$. For a linear map $T \colon V \to W$, let $G(T)$ be the matrix of $T$ in the chosen bases: its column $j$ holds the coordinates of $T(b^V_j)$ in the basis $b^W$. The matrix of a composite is the product of the matrices, and the matrix of $1_V$ is the identity matrix (A1, @thm:composition-matrix, whose proof works for any bases over any field). So $G$ is a functor.

The bases of the spaces $K^n$ are the standard ones, so $G(M(A)) = A$ and $G \circ M = 1$. Next, $M(G(V)) = K^n$ with $n = \dim V$. Let $\varepsilon_V \colon K^n \to V$ be the map $x \mapsto x_1 b^V_1 + \dots + x_n b^V_n$, an isomorphism. For $T \colon V \to W$ with matrix $A = G(T)$, both maps $\varepsilon_W \circ M(A)$ and $T \circ \varepsilon_V$ send the standard vector $e_j$ to $T(b^V_j) = \sum_i A_{ij} b^W_i$. So they are equal, $\varepsilon$ is natural, and it is a natural isomorphism $M \circ G \Rightarrow 1$.
:::

::: lean thm:eqv-mat-vect
:::

The proof chooses a basis of every space of finite dimension at once. These spaces form a proper class, so this is a choice over a class, which ZFC does not provide. As most books on categories do, this book allows it. One way is the axiom of global choice. Another is to work in a universe $U$ (@sec:cat-size), where the class becomes a set and the ordinary axiom of choice applies. In practice the choice is the familiar one: to compute with a linear map, pick bases and work with the matrix.

## Preorders and posets

A preorder $P$ is a category with at most one morphism from $x$ to $y$ (@ex:cat-preorder-category). Two elements are isomorphic when $x \le y$ and $y \le x$ (@prop:cat-poset-iso). Write $x \sim y$ for this. It is an equivalence relation, and the order passes to the quotient set $P/{\sim}$: let $[x] \le [y]$ when $x \le y$. This is well defined, since $x' \le x \le y \le y'$ for $x' \sim x$ and $y \sim y'$. It is a partial order, since $[x] \le [y] \le [x]$ gives $x \sim y$. @fig:eqv-preorder shows an example.

::: example ex:eqv-preorder (A preorder is equivalent to a poset)
Let $F \colon P \to P/{\sim}$ be the quotient map $x \mapsto [x]$. It is monotone, so it is a functor. Choose a representative $r(c)$ in each class $c$, and let $G \colon P/{\sim} \to P$ be $c \mapsto r(c)$. It is monotone, since $[x] \le [y]$ gives $r[x] \sim x \le y \sim r[y]$. Then $F \circ G$ is the identity of $P/{\sim}$. And $G(F(x)) = r[x] \sim x$, so there is an isomorphism $\eta_x \colon x \to r[x]$. All squares commute in a preorder, since each hom-set has at most one element. So $\eta$ is natural, and $P \simeq P/{\sim}$.
:::

::: figure fig:eqv-preorder {fig=f6-eqv-preorder width=0.8}
The preorder on $\{-2, -1, 0, 1, 2\}$ with $x \le y$ when $|x| \le |y|$. Left: its classes of isomorphic elements, $\{0\}$, $\{-1, 1\}$ and $\{-2, 2\}$, with arrows both ways inside a class. Right: the poset of the classes, the chain $0 < 1 < 2$. The program checks that the relation is a preorder, computes the classes, and checks that the order of the classes is well defined and is a chain.
:::

## Equivalence is an equivalence relation

::: proposition prop:eqv-inverse (Inverse equivalences)
If $(F, G, \eta, \varepsilon)$ is an equivalence from $\mathcal{C}$ to $\mathcal{D}$, then $(G, F, \varepsilon^{-1}, \eta^{-1})$ is an equivalence from $\mathcal{D}$ to $\mathcal{C}$. Each identity functor is an equivalence.
:::

::: proof
The inverse of a natural isomorphism is natural (@thm:fnt-componentwise-iso). So $\varepsilon^{-1} \colon 1_{\mathcal{D}} \Rightarrow F \circ G$ and $\eta^{-1} \colon G \circ F \Rightarrow 1_{\mathcal{C}}$ are natural isomorphisms, as the definition asks with the roles of $F$ and $G$ exchanged. For the identity functor take $G = 1$ and identities for $\eta$ and $\varepsilon$.
:::

::: lean prop:eqv-inverse
:::

::: proposition prop:eqv-compose (Composites of equivalences)
Let $(F, G, \eta, \varepsilon)$ be an equivalence from $\mathcal{C}$ to $\mathcal{D}$ and $(F', G', \eta', \varepsilon')$ an equivalence from $\mathcal{D}$ to $\mathcal{E}$. Then $F' \circ F$ is an equivalence from $\mathcal{C}$ to $\mathcal{E}$, with inverse equivalence $G \circ G'$.
:::

::: proof
For $X$ in $\mathcal{C}$, let $\theta_X = G(\eta'_{F(X)}) \circ \eta_X \colon X \to G G' F' F (X)$. It is a composite of isomorphisms, since $G$ keeps isomorphisms (@prop:fnt-preserves-iso). For $f \colon X \to Y$, the naturality of $\eta'$ at $F(f)$ and of $\eta$ at $f$ give
$$ G G' F' F(f) \circ G(\eta'_{F(X)}) \circ \eta_X = G(\eta'_{F(Y)}) \circ G F(f) \circ \eta_X = G(\eta'_{F(Y)}) \circ \eta_Y \circ f . $$
So $\theta$ is a natural isomorphism $1_{\mathcal{C}} \Rightarrow (G \circ G') \circ (F' \circ F)$. In the same way $\varepsilon'_Z \circ F'(\varepsilon_{G'(Z)})$ is a natural isomorphism $(F' \circ F) \circ (G \circ G') \Rightarrow 1_{\mathcal{E}}$.
:::

::: lean prop:eqv-compose
:::

So $\simeq$ is reflexive, symmetric and transitive. The proposition also says that the equivalence $\mathrm{Mat}_K \simeq \mathsf{FinVect}_K$ and the equivalence of a preorder with its poset of classes can be combined with any other equivalence.

::: check chk:eqv-equivalence
1. In @ex:eqv-preorder, let $P$ be the integers with $x \le y$ when $|x| \le |y|$. What is $P/{\sim}$? What are the two possible choices of $G$ on the class of $5$?
2. In the proof of @thm:eqv-mat-vect, let $V$ be the polynomials of degree less than $2$ over $\mathbb{R}$ with the basis $(1, t)$, and $T$ the derivative $V \to V$. What is $G(T)$?
3. Show that a category equivalent to a groupoid is a groupoid.
:::
