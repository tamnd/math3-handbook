---
title: Labelled classes
---

In Chapter 7 the atoms of an object were all alike: the nodes of an unlabelled tree, the units of an integer. Many objects of D1 have atoms that carry names. The vertices of a graph on $[n]$, the points that a permutation moves and the elements that a set partition splits are all different. Two objects with the same shape and different names count twice. This section fixes the language for such objects.

## Objects on labels

::: definition def:lbl-labelled-class (Labelled class)
A labelled object of size $n$ is an object built on the set $[n] = \{1, \dots, n\}$, with each label used once. A **labelled class** is a combinatorial class whose objects of size $n$ are labelled objects of size $n$. Its exponential generating function is
$$ A(x) = \sum_{\alpha \in \mathcal{A}} \frac{x^{\lvert \alpha \rvert}}{\lvert \alpha \rvert !} = \sum_{n \ge 0} a_n \frac{x^n}{n!} . $$ {#eq:lbl-class-egf}
:::

::: lean def:lbl-labelled-class
:::

Here "built on $[n]$" has the meaning of the examples: a graph with the vertex set $[n]$, a word that uses each of $1, \dots, n$ once, a partition of the set $[n]$. In this chapter each class is labelled and each series is exponential, so we write $A(x)$ with no hat. The [[exponential-generating-function|exponential generating function]] is the one of D1, and only the point of view is new. As in Chapter 7, it is a sum over objects, and each object of size $n$ gives the term $x^n/n!$.

The first labelled classes are these.

1. The atom $\mathcal{Z}$ has one object, the label 1, of size 1. So $Z(x) = x$.
2. The class $\mathcal{U}$ of the [urns]{.idx} has one object of each size $n \ge 0$, the set $[n]$ itself. So $U(x) = \sum_n x^n/n! = \exp x$.
3. The class $\mathcal{P}$ of the permutations has the $n!$ permutations of $[n]$ as its objects of size $n$, so $P(x) = \sum_n x^n = 1/(1 - x)$.
4. The class $\mathcal{K}$ of the cyclic permutations has the permutations of $[n]$ with one cycle. There are $(n - 1)!$ of them for $n \ge 1$, so $K(x) = \sum_{n \ge 1} x^n/n = \log \frac{1}{1 - x}$.
5. The class $\mathcal{G}$ of the graphs has the $2^{\binom{n}{2}}$ graphs on $[n]$ of @prop:graph-count-labelled, so $G(x) = \sum_n 2^{\binom{n}{2}} x^n/n!$.
6. The class $\mathcal{S}$ of the set partitions has the partitions of $[n]$ into nonempty blocks, so $S(x) = \sum_n B_n x^n/n!$ with the [[bell-number|Bell numbers]] $B_n$.

The $\exp$ and $\log$ are the formal series @eq:smb-exp-log of Chapter 7. The series $G(x)$ is a formal series only. Its terms grow so fast that it converges for no $x \ne 0$, and the formal point of view is the right one for it.

## Why the factorial

An unlabelled object of size $n$ has at most $n!$ labellings, one for each way to write $1, \dots, n$ on its atoms. Two labellings give the same labelled object when a relabelling of the atoms carries one to the other and keeps the shape. So if a shape has $s$ such [symmetries]{.idx}, it gives $n!/s$ labelled objects, and
$$ \frac{a_n}{n!} = \sum_{\text{shapes of size } n} \frac{1}{s} . $$ {#eq:lbl-shapes}
The graphs on 3 vertices have four shapes: no edge, one edge, a path and a triangle, with $s = 6, 2, 2, 6$. So @eq:lbl-shapes gives $\frac16 + \frac12 + \frac12 + \frac16 = \frac{8}{6}$, and indeed $2^3 = 8$. The coefficient of the exponential series counts the shapes, each with the weight $1/s$. In Chapter 7 a shape counted once, whatever its symmetries, and the multiset and cycle constructions needed the series $B(x^k)$ to correct for them. The labels remove the symmetries, and the labelled constructions of the next section need no correction.

## Relabelling

Each construction of this chapter puts an object on a set of labels other than $[n]$ and then brings it back. Let $S$ be a set of $n$ positive integers, and let $\iota_S \colon [n] \to S$ be the bijection that keeps the order, so that $\iota_S(1)$ is the least element of $S$. For an object $\alpha$ on $[n]$, the object $\iota_S(\alpha)$ on $S$ has the label $\iota_S(i)$ in place of each label $i$. Conversely, an object $\beta$ on $S$ has the reduced object $\iota_S^{-1}(\beta)$ on $[n]$.

For example, take $S = \{2, 5, 7\}$ and the permutation $\alpha = 3 1 2$ of $[3]$ in one-line notation. Then $\iota_S$ sends $1, 2, 3$ to $2, 5, 7$, and $\iota_S(\alpha)$ is the word $7 2 5$. Its reduction is $3 1 2$ again. Relabelling and reduction are inverse to each other, and both keep the shape of an object and the relative order of its labels.

Two labelled classes are isomorphic if a bijection between them keeps the size. As in Chapter 7, isomorphic classes have the same series. The sum $\mathcal{A} + \mathcal{B}$ of two labelled classes is the sum of Chapter 7. Its objects are on the same labels as before, so it is a labelled class, with the series $A(x) + B(x)$.

::: check chk:lbl-classes
1. Write the first four terms of the exponential generating function of the class of the involutions, the permutations $\sigma$ with $\sigma(\sigma(i)) = i$ for all $i$.
2. The graphs on 4 vertices with exactly one edge form one shape. What is its number $s$ of symmetries, and how many labelled graphs does it give?
3. Let $S = \{3, 4, 8, 9\}$. Relabel the permutation $2 4 1 3$ onto $S$, and reduce the word $9 3 8 4$.
:::
