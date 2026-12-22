---
title: "Link: finite groups"
---

This section connects the chapter with A8, Representation Theory of Finite Groups. Nothing later in this volume depends on it. A representation of a group $G$ on $V$ is a homomorphism from $G$ to $\operatorname{GL}(V)$.

## Averaging over a finite group {#sec:ssla-link-a8 link=A8}

Maschke's theorem in A8 has the same form as @thm:ssla-weyl. Let $G$ be a finite group and let $V$ be a representation of $G$ of finite dimension over $\mathbb{C}$. Then every invariant subspace $W$ has an invariant complement. The proof starts with any linear projection $\pi$ of $V$ onto $W$, and it takes the average
$$ \bar\pi = \frac{1}{\lvert G \rvert} \sum_{g \in G} g\pi g^{-1} . $$ {#eq:ssla-average}
Each $g\pi g^{-1}$ maps $V$ into $W$ and is the identity on $W$, so $\bar\pi$ is a projection onto $W$ too. For $u \in G$, the elements $ug$ run through $G$ when $g$ does, so $u\bar\pi u^{-1} = \bar\pi$. So $\ker \bar\pi$ is an invariant complement. This is the step $V = W \oplus \ker \psi$ of @thm:ssla-weyl, but the invariant projection comes from a sum over the group (@fig:ssla-averaging).

::: figure fig:ssla-averaging {fig=a9-ssla-averaging width=0.95}
Two ways to an invariant complement of $W$. On the left, a group acts, and the average of the projections $g\pi g^{-1}$ is an invariant projection. On the right, a semisimple Lie algebra acts, and the Casimir element separates the invariant line from the rest of $\mathcal{V}$.
:::

## Averaging over a compact group {#sec:ssla-link-a8-compact link=A8}

A Lie algebra has no finite group to average over. Weyl's proof of 1925 uses a compact group instead [@weyl1925]. We describe it for $\mathfrak{sl}_2$ and state the facts without proof. They are in [@hall2015].

The group $\operatorname{SU}(2)$ consists of the matrices $\begin{bmatrix} a & -\bar b \\ b & \bar a \end{bmatrix}$ with $\lvert a \rvert^2 + \lvert b \rvert^2 = 1$. So it is a sphere of dimension $3$, which is compact, and the average of a continuous function over it is defined by an invariant integral. The formula @eq:ssla-average, with this integral in place of the sum, gives an invariant complement for each continuous representation of $\operatorname{SU}(2)$.

How do we pass from the group to the Lie algebra? The Lie algebra of $\operatorname{SU}(2)$ is the real algebra $\mathfrak{su}_2$ of the skew-hermitian matrices of trace $0$. Every matrix of $\mathfrak{sl}_2(\mathbb{C})$ is $x + iy$ with unique $x, y \in \mathfrak{su}_2$, that is,
$$ \mathfrak{sl}_2(\mathbb{C}) = \mathfrak{su}_2 \oplus i\,\mathfrak{su}_2 . $$ {#eq:ssla-su2}
On a complex module $V$, a complex subspace is invariant under $\mathfrak{sl}_2(\mathbb{C})$ exactly when it is invariant under $\mathfrak{su}_2$. Since $\operatorname{SU}(2)$ is simply connected, every module of $\mathfrak{su}_2$ of finite dimension comes from a representation of this group, with the same invariant subspaces. So the theorem for the compact group gives the theorem for $\mathfrak{sl}_2(\mathbb{C})$.

This passage from $\mathfrak{sl}_2(\mathbb{C})$ to a compact group is Weyl's unitary trick. It works for every semisimple algebra over $\mathbb{C}$, since each has a real form like $\mathfrak{su}_2$ that belongs to a compact group. The proof of that fact needs the structure theory of the later chapters.

## The two proofs side by side {#sec:ssla-link-a8-compare link=A8}

| | finite or compact group | semisimple Lie algebra |
| --- | --- | --- |
| invariant operator | the average of $g\pi g^{-1}$ | the Casimir element $\sum_i x_iy_i$ |
| why it is invariant | $ug$ runs through $G$ when $g$ does | the form $\beta_V$ is invariant |
| what must not be $0$ | $\lvert G \rvert$ in the field | $\dim L$ in the field |
| where it can fail | characteristic $p$ dividing $\lvert G \rvert$ | characteristic $p$ |

The averaging proof needs integration, and it gives more, such as an invariant inner product. The algebraic proof needs only traces and linear equations, so a computer can follow each step. In @exr:ssla-weyl-su2 you carry out the averaging for $\mathfrak{sl}_2$.

::: check chk:ssla-link-a8
1. Let the group of two elements act on $\mathbb{C}^2$ by exchanging $e_1$ and $e_2$. Average the projection onto $W = \mathbb{C}(e_1 + e_2)$ with kernel $\mathbb{C}e_2$.
2. Write $e$ as $x + iy$ with $x, y \in \mathfrak{su}_2$.
3. Where does @eq:ssla-average fail for a group of $p$ elements in characteristic $p$?
:::
