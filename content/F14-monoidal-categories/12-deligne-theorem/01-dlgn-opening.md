---
title: A dimension of −1 and a dimension of 1/2
---

A vector space of dimension $d$ has a symmetric square of dimension $\frac{1}{2} d(d + 1)$ and an exterior square of dimension $\frac{1}{2} d(d - 1)$. What do these formulas say for $d = -1$? They say $0$ and $1$. Is there an object with this behaviour?

There is, and it is in Chapter 11. Let $K$ be a field of characteristic 0, and $L$ the odd line of $\mathsf{sVect}_K$ (@ex:tnag-super-line). The [[categorical-dimension|dimension]] of a super space with $p$ even and $q$ odd basis vectors is $p - q$ (@eq:rgpv-super), so $\dim L = -1$. The symmetry of $L \otimes L$ is $-1$. So the symmetric square of $L$, the part where the symmetry is $1$, is $0$. The exterior square is all of $L \otimes L$, and this is a line of even degree. Its dimension is $1$.

So the formulas for symmetric and exterior powers hold for $d = -1$ also. The dimension is not a number of basis vectors. It is a scalar that knows how the symmetric groups act.

## A permutation representation of half a point

Now take $d = \frac{1}{2}$. No super space has this dimension. Is there any symmetric category that has such an object?

Let $S_n$ act on $X = K^n$ by permuting the basis $v_1, \dots, v_n$. There are maps of representations
$$ u \colon K \to X , \quad 1 \mapsto \sum_i v_i , \qquad c \colon X \to K , \quad v_i \mapsto 1 , \qquad m \colon X \otimes X \to X , \quad v_i \otimes v_j \mapsto \delta_{ij} v_i . $$
We compose them and look for the number $n$. The composite $c \circ u$ is $n$. Let $m^* \colon X \to X \otimes X$ be the map $v_i \mapsto v_i \otimes v_i$. Then $m \circ m^* = 1$, and $c \circ m \circ m^* \circ u = n$. So $n$ enters the rules only as the value of a closed piece. All other coefficients are 0 and 1. In these rules we can write a scalar $t \in K$ for $n$, and nothing forces $t$ to be a natural number.

Deligne made a category from this observation. It has an object $X$ of dimension $t$ for each $t \in K$, and it is the subject of @sec:dlgn-partitions. For $t = \frac{1}{2}$ the exterior powers of $X$ have the dimensions
$$ t = \tfrac{1}{2} , \qquad \tfrac{1}{2} t(t - 1) = -\tfrac{1}{8} , \qquad \tfrac{1}{6} t(t - 1)(t - 2) = \tfrac{1}{16} , \qquad \dots $$ {#eq:dlgn-half-powers}
No one is $0$, since $t - k \neq 0$ for each integer $k$. For the odd line no exterior power vanishes, but the symmetric square does. For $t = \frac{1}{2}$ no symmetric power vanishes either.

## The question of the chapter

By @thm:tnag-exterior, a category in characteristic 0 is close to the representations of a group if for each object some exterior power is $0$. The odd line fails this test, and its category is still easy to describe. The object with $t = \frac{1}{2}$ fails it too, and we will see that it has no functor to super spaces at all. What separates the two?

Exterior and symmetric powers are the two simplest cases of a family of constructions, the Schur functors. There is one for each Young diagram. The answer of Deligne is: the category comes from a super group exactly if for each object at least one Schur functor gives $0$. The next three sections define these functors, compute their dimensions, and link them to the growth of the tensor powers.

In this chapter $K$ is a field. We write $t = \dim X$ for the dimension of an object, and $S_n$ for the symmetric group with the product $vw$, first $w$ and then $v$.

::: check chk:dlgn-opening
1. An object has the dimension $-2$. Which dimensions do its symmetric square and its exterior square have? Name a super space with these numbers.
2. For which $k$ is the $k$-th exterior power of $K^3$ equal to $0$? For which $k$ is $\frac{1}{k!} t(t - 1) \cdots (t - k + 1) = 0$ if $t = 3$?
3. Compute $(1_X \otimes c) \circ m^*$ and $m \circ (u \otimes 1_X)$.
:::
