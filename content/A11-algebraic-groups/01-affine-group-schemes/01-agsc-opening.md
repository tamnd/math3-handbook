---
title: Equations that have no points
---

The group $\mathrm{SL}_2$ is not one group but a rule. For each commutative $k$-algebra $R$ it gives the group
$$ \mathrm{SL}_2(R) = \left\{ \begin{bmatrix} a & b \\ c & d \end{bmatrix} : a, b, c, d \in R, \ ad - bc = 1 \right\} . $$
A homomorphism of algebras $u \colon R \to R'$ applies to each entry. It sends a matrix of determinant $1$ to a matrix of determinant $1$, and it respects products. So it gives a homomorphism of groups $\mathrm{SL}_2(u) \colon \mathrm{SL}_2(R) \to \mathrm{SL}_2(R')$, and $\mathrm{SL}_2$ is a functor from algebras to groups (@fig:agsc-functor).

::: figure fig:agsc-functor {fig=a11-agsc-functor width=0.9}
An affine group scheme as a functor. On the left an algebra map $u \colon R \to R'$, on the right the group map $G(u) \colon G(R) \to G(R')$. A point $g \in G(R)$ is an algebra map $\mathcal{O}(G) \to R$, and $G(u)$ sends it to $u \circ g$.
:::

A point of $\mathrm{SL}_2$ over $R$ is a choice of four elements $a, b, c, d$ of $R$ with $ad - bc = 1$. This is the same as a homomorphism of algebras
$$ \mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1) \longrightarrow R , $$
since such a homomorphism is fixed by the images of the four generators. So $\mathrm{SL}_2(R) = \operatorname{Hom}(\mathcal{O}(\mathrm{SL}_2), R)$, and $\mathrm{SL}_2$ is an affine group scheme in the sense of F14 (@def:tnag-group-scheme).

## Why all algebras

Over $\mathbb{F}_p$ the group $\mathrm{SL}_2(\mathbb{F}_p)$ has $p(p^2 - 1)$ elements: $6$, $24$ and $120$ for $p = 2, 3, 5$. These numbers count points over one field. Over the ring $k[\varepsilon]$ with $\varepsilon^2 = 0$ we can ask for the points that map to the identity under $\varepsilon \mapsto 0$. They are the matrices $1 + \varepsilon X$ with $X \in M_2(k)$ and
$$ \det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X = 1 . $$
So they are the matrices $1 + \varepsilon X$ with $\operatorname{tr} X = 0$, a vector space of dimension $3$. This is the Lie algebra $\mathfrak{sl}_2$ of A9, and Section 1.5 builds it in this way for every group.

For $\mathrm{SL}_2$ the points over fields already tell a lot. For other groups they tell almost nothing. Let $k$ have characteristic $p > 0$ and let $\mu_p(R) = \{ x \in R : x^p = 1 \}$. In every field $K \supseteq k$ we have $x^p - 1 = (x - 1)^p$, so $\mu_p(K) = \{1\}$. The group with one point over every field looks trivial. But its algebra
$$ \mathcal{O}(\mu_p) = k[x]/(x^p - 1) = k[x]/\big((x - 1)^p\big) $$
has dimension $p$, and it is not reduced: $x - 1 \neq 0$ and $(x - 1)^p = 0$. The trivial group has the algebra $k$. So $\mu_p$ is not trivial, and its algebra sees something that its points over fields do not see. As in the opening of this chapter, $\mu_p(k[\varepsilon])$ contains all $1 + c\varepsilon$ with $c \in k$.

## The question of the chapter

What does the algebra see that the points do not see? This chapter gives three answers. The algebra sees a Lie algebra, a vector space of tangent directions at $e$ (Section 1.5). It sees whether the group is smooth, and $\mu_p$ is not (Section 1.6). And it sees the finite group schemes with one point, such as $\mu_p$, $\alpha_p$ and the Frobenius kernels (Sections 1.3 and 1.8). Over an algebraically closed field the smooth groups are exactly the groups that their points determine (Section 1.7).

## Two decisions of this book

Group schemes serve this book as a tool, and the book makes two decisions about them.

First, this chapter works with affine group schemes over any field. From Chapter 2 to Chapter 11 the field $k$ is algebraically closed, and the groups are linear algebraic groups: affine varieties with a group law by morphisms. @thm:agsc-points identifies them with the smooth affine group schemes of finite type. Group schemes that are not smooth come back only as $\mu_p$, $\alpha_p$ and the Frobenius kernels (Chapter 11), and in the forms of a group over a field (Chapter 12). The book builds no quotient of group schemes. Chapter 5 builds the quotient $G/H$ of linear algebraic groups.

Second, the book proves the classification of the connected reductive groups in full. Both the isomorphism theorem (Chapter 9) and the existence theorem (Chapter 10) have complete proofs, and the front matter names the one stated result on which the milestone rests.

::: check chk:agsc-opening
1. Which matrices $1 + \varepsilon X$ lie in $\mathrm{GL}_2(k[\varepsilon])$?
2. Find all $x \in \mathbb{F}_3[\varepsilon]$ with $x^3 = 1$.
3. Let $k$ have characteristic $0$ and $n \geq 1$. Is $k[x]/(x^n - 1)$ reduced?
:::
