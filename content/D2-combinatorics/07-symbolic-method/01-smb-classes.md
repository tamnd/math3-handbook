---
title: Combinatorial classes
---

The objects of a count come with a size: the number of nodes of a tree, the length of a word, the sum of a partition. This section fixes the language for such families. Then it gives the first two constructions, the sum and the product, and the rule that turns them into the sum and the product of generating functions.

## Classes and their generating functions

::: definition def:smb-class (Combinatorial class)
A **combinatorial class** is a set $\mathcal{A}$ with a size function $\alpha \mapsto \lvert \alpha \rvert$ from $\mathcal{A}$ to the integers $n \ge 0$ such that each set $\mathcal{A}_n = \{ \alpha \in \mathcal{A} : \lvert \alpha \rvert = n \}$ is finite. Its counting sequence is $a_n = \lvert \mathcal{A}_n \rvert$, and its generating function is
$$ A(x) = \sum_{\alpha \in \mathcal{A}} x^{\lvert \alpha \rvert} = \sum_{n \ge 0} a_n x^n . $$ {#eq:smb-class-gf}
:::

::: lean def:smb-class
:::

The two sums in @eq:smb-class-gf agree because the objects of size $n$ give $a_n$ terms $x^n$. The first sum is the point of view of this chapter: a generating function is a sum over objects, and an operation on objects becomes an operation on sums. Two classes are isomorphic, written $\mathcal{A} \cong \mathcal{B}$, if there is a bijection between them that keeps the size. Isomorphic classes have the same counting sequence, so for a count we may replace a class by an isomorphic one.

Two small classes are the building blocks. The neutral class $\mathcal{E}$ has one object of size 0, so $E(x) = 1$. The atomic class $\mathcal{Z}$ has one object of size 1, an atom, so $Z(x) = x$. An atom may be a node of a tree, a letter of a word or a unit of an integer. We draw atoms as dots or boxes.

## Sum and product

::: definition def:smb-sum-product (Sum and product of classes)
Let $\mathcal{A}$ and $\mathcal{B}$ be classes.

1. The sum $\mathcal{A} + \mathcal{B}$ is the union of a copy of $\mathcal{A}$ and a copy of $\mathcal{B}$ that do not meet, each object with its old size. We can take the copies $\{1\} \times \mathcal{A}$ and $\{2\} \times \mathcal{B}$.
2. The product $\mathcal{A} \times \mathcal{B}$ is the set of pairs $(\alpha, \beta)$ with $\alpha \in \mathcal{A}$ and $\beta \in \mathcal{B}$, with the size $\lvert (\alpha, \beta) \rvert = \lvert \alpha \rvert + \lvert \beta \rvert$.
:::

::: lean def:smb-sum-product
:::

The copies in the sum matter when the classes share objects. For example $\mathcal{Z} + \mathcal{Z}$ has two objects of size 1, and we can read it as the alphabet $\{0, 1\}$. @fig:smb-sum-product draws a product.

::: figure fig:smb-sum-product {fig=d2-smb-sum-product width=0.9}
A product of two classes. The class $\mathcal{A}$ has one object of size 1 and two of size 2, coloured in one colour, and $\mathcal{B}$ has one object of size 1 and one of size 3, in another colour. The grid shows all pairs, each with its size $\lvert \alpha \rvert + \lvert \beta \rvert$, and the pairs of size 4 are boxed.
:::

::: theorem thm:smb-sum-product (Sums and products) {lean="none: this library has the statement only for classes with finitely many objects, not for all classes"}
Let $\mathcal{A}$ and $\mathcal{B}$ be classes with the generating functions $A(x)$ and $B(x)$. Then $\mathcal{A} + \mathcal{B}$ and $\mathcal{A} \times \mathcal{B}$ are classes, and their generating functions are $A(x) + B(x)$ and $A(x) B(x)$.
:::

::: proof
An object of size $n$ of the sum is an object of size $n$ of one of the two copies, so there are $a_n + b_n$ of them, a finite number. A pair of size $n$ is a pair of objects of the sizes $k$ and $n - k$ for some $0 \le k \le n$, so there are $\sum_{k=0}^{n} a_k b_{n-k}$ of them. This is the coefficient of $x^n$ in $A(x) B(x)$, by the product rule @eq:gf-convolution. In the language of @eq:smb-class-gf,
$$ \sum_{(\alpha, \beta)} x^{\lvert \alpha \rvert + \lvert \beta \rvert} = \sum_{\alpha} x^{\lvert \alpha \rvert} \sum_{\beta} x^{\lvert \beta \rvert} = A(x) B(x) . $$
:::

In the grid of @fig:smb-sum-product, $A(x) = x + 2x^2$ and $B(x) = x + x^3$, so $A(x) B(x) = x^2 + 2x^3 + x^4 + 2x^5$, and the grid has exactly one pair of size 4.

A construction builds a new class from given ones. We call it an **admissible construction** if the counting sequence of the new class depends only on the counting sequences of the given classes. By @thm:smb-sum-product, the sum and the product are admissible, and the operations on generating functions are the sum and the product. Admissible constructions are the base of the [symbolic method]{.idx}. To count a class, describe it by admissible constructions from $\mathcal{E}$ and $\mathcal{Z}$, and then apply the operation of each construction to the generating functions. The next sections add the constructions of @fig:smb-opening one at a time.

## Words of a fixed length

The words of length $k$ over an alphabet of $m$ letters form the product $(\mathcal{Z} + \dots + \mathcal{Z})^k$ with $m$ terms in the sum, so their generating function is $(mx)^k$. This is the rule of product of D1. In the same way, the pairs of a binary tree and a word of length 2 over $\{0, 1\}$ have the generating function $4x^2 C(x)$, where $C(x)$ is the series of the Catalan numbers. Products are useful for objects with a fixed number of parts. The next section allows any number of parts.

::: check chk:smb-classes
1. The class $\mathcal{A}$ has the objects of size $n$ given by the subsets of $[n]$, for each $n \ge 0$. What is $A(x)$?
2. Find the number of objects of size 5 in $\mathcal{A} \times \mathcal{A}$ for the class of part 1.
3. Is the set of all finite words over $\{0, 1\}$, with the size 1 for each word, a combinatorial class?
:::
