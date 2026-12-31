---
title: When the polynomial splits
---

The braid arrangement, the Shi arrangement and the Catalan arrangement all have characteristic polynomials with integer roots. For central arrangements, Chapter 9 gives one reason: a supersolvable lattice. This section transfers it to arrangements, names a second reason, and ends with an open question and a look ahead.

## Supersolvable arrangements

A central arrangement $\mathcal{A}$ is *supersolvable* if its intersection poset $L(\mathcal{A})$ is a supersolvable lattice (@def:glt-supersolvable). By @prop:har-geometric, part 1, $L(\mathcal{A})$ is a geometric lattice, so this makes sense.

::: theorem thm:har-supersolvable (Supersolvable arrangements) {lean="none: Mathlib has `IsModularLattice` but no modular elements and no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be a central arrangement in $\mathbb{K}^n$ of rank $r$, and let $x_0 \lessdot x_1 \lessdot \dots \lessdot x_r$ be a modular chain of $L(\mathcal{A})$. For $1 \le i \le r$ let $e_i$ be the number of hyperplanes $H \in \mathcal{A}$ with $x_i \subseteq H$ and $x_{i-1} \not\subseteq H$. Then
$$ \chi(\mathcal{A}, t) = t^{n - r} \, (t - e_1)(t - e_2) \cdots (t - e_r) . $$ {#eq:har-supersolvable}
:::

::: proof
By @prop:har-geometric, part 1, $L(\mathcal{A})$ is a geometric lattice of rank $r$ with $\rho(x) = n - \dim x$. Its atoms are the elements of rank $1$, which are the hyperplanes of $\mathcal{A}$. The order is reverse inclusion, so a hyperplane $H$ lies below $x_i$ exactly when $x_i \subseteq H$. So $e_i$ is the number of atoms below $x_i$ and not below $x_{i-1}$. By @eq:har-characteristic and @def:glt-characteristic,
$$ \chi(\mathcal{A}, t) = \sum_{x} \mu(x) \, t^{n - \rho(x)} = t^{n - r} \sum_{x} \mu(x) \, t^{r - \rho(x)} = t^{n - r} \, \chi(L(\mathcal{A}), t) , $$
with the sums over $x \in L(\mathcal{A})$. Now @cor:glt-supersolvable gives @eq:har-supersolvable.
:::

A geometric lattice of rank $2$ is always supersolvable. Each element $x$ of rank $1$ is modular: for $y = x$, $y = \hat{0}$ or $y = \hat{1}$ the rank equation of @eq:glt-modular is clear, and for every other atom $y$ both sides are $2$. So every central arrangement of rank $2$ is supersolvable. In @ex:har-four-lines, the chain $\hat{0} \lessdot \{x = 0\} \lessdot \{0\}$ gives $e_1 = 1$ and $e_2 = 3$, and $\chi = (t - 1)(t - 3)$ again.

For $n = 4$, Chapter 9 gives the modular chain $\hat{0} \lessdot 12|3|4 \lessdot 123|4 \lessdot 1234$ of $\Pi_4$, after @prop:glt-chordal. In $L(\mathcal{B}_4)$ it is the chain of the subspaces $\mathbb{K}^4$, $x_1 = x_2$, $x_1 = x_2 = x_3$ and $x_1 = x_2 = x_3 = x_4$. The new hyperplanes at the three steps are $x_1 = x_2$, then $x_1 = x_3$ and $x_2 = x_3$, then the three hyperplanes $x_j = x_4$. So $e = (1, 2, 3)$, and @eq:har-supersolvable with $r = 3$ gives $\chi(\mathcal{B}_4, t) = t(t - 1)(t - 2)(t - 3)$, as in @eq:har-braid.

Graphs give many more examples. Let $G$ be a chordal graph (@def:vcol-chordal). By @thm:vcol-chordal-peo it has a perfect elimination order. By @prop:glt-chordal, $L(M(G))$ is supersolvable, and so is $\mathcal{A}_G$ by @prop:har-graphical. The converse holds too: if $\mathcal{A}_G$ is supersolvable, then $G$ is chordal [@stanley2007, Corollary 4.10]. @exr:har-chordal proves it.

## Free arrangements

There is a second reason for integer roots, found by H. Terao. In this part all hyperplanes of $\mathcal{A}$ pass through $0$, so $b_H = 0$ for each $H$. Let $\mathbb{K}[x] = \mathbb{K}[x_1, \dots, x_n]$ be the ring of polynomials in $n$ variables, and let $\alpha_H = a_H \cdot x$ be the linear polynomial of $H$. Put
$$ D(\mathcal{A}) = \Bigl\{ (p_1, \dots, p_n) \in \mathbb{K}[x]^n : \alpha_H \text{ divides } \sum_{i=1}^{n} (a_H)_i \, p_i \text{ for each } H \in \mathcal{A} \Bigr\} . $$
Sums of elements of $D(\mathcal{A})$ and products with polynomials stay in $D(\mathcal{A})$. A polynomial is *homogeneous of degree $d$* when all its terms have the total degree $d$. The arrangement $\mathcal{A}$ is *free* if $D(\mathcal{A})$ contains elements $\theta_1, \dots, \theta_n$ with two properties. First, all coordinates of $\theta_k$ are homogeneous of one degree $d_k$, for each $k$. Second, each element of $D(\mathcal{A})$ is $q_1 \theta_1 + \dots + q_n \theta_n$ for exactly one choice of $q_1, \dots, q_n \in \mathbb{K}[x]$.

For an infinite field, $\alpha_H$ divides a polynomial exactly when the polynomial is $0$ at each point of $H$. Then the condition says that $(p_1, \dots, p_n)$ maps $H$ into $H$, and this is the form of the definition in Stanley's notes [@stanley2007, Lecture 4].

Two small cases show the definition at work. The empty arrangement has $D(\emptyset) = \mathbb{K}[x]^n$, with the basis $u_1, \dots, u_n$ of degree $0$. For the $n$ coordinate hyperplanes $x_i = 0$, the condition says that $x_i$ divides $p_i$ for each $i$. So $(p_1, \dots, p_n) = \sum_i (p_i / x_i) \, x_i u_i$ in exactly one way, and the basis $x_1 u_1, \dots, x_n u_n$ has the degrees $1, \dots, 1$. Compare the next theorem with $\chi = t^n$ and $\chi = (t - 1)^n$ in these two cases.

::: theorem thm:har-terao (Terao's factorization) {lean="none: Mathlib has `MvPolynomial` and `Module.Free` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathbb{K}$ be an infinite field, and let $\mathcal{A}$ be a free arrangement in $\mathbb{K}^n$ with a basis of degrees $d_1, \dots, d_n$. Then
$$ \chi(\mathcal{A}, t) = (t - d_1)(t - d_2) \cdots (t - d_n) . $$
:::

We do not prove this theorem. It is Theorem 4.14 of Stanley's notes, from Terao's paper of 1981 [@stanley2007, Theorem 4.14; @terao1981]. The notes also say that supersolvable arrangements are free, but not conversely.

## An open question

Is freeness determined by the intersection poset? In other words, for a fixed field $\mathbb{K}$, if $L(\mathcal{A}) \cong L(\mathcal{A}')$ and $\mathcal{A}$ is free, is $\mathcal{A}'$ free? Stanley's notes of 2007 call this unknown [@stanley2007, Lecture 4], and the claim that the answer is yes is known as Terao's conjecture. On 18 November 2026, S. Tsujie posted a preprint that claims a counterexample over the finite field with $121 = 11^2$ elements [@tsujie2026]. The preprint was not refereed when this chapter was written. Its abstract says nothing about fields of characteristic $0$, such as $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$.

## What comes next

In every real example of this chapter, $(-1)^n \chi(\mathcal{A}, -1)$ was the number of pieces of $\mathbb{R}^n$ off the hyperplanes. These pieces are the *regions* of $\mathcal{A}$. Zaslavsky's theorem states that this holds for every arrangement in $\mathbb{R}^n$, and it also counts the bounded regions [@stanley2007, Theorem 2.5; @zaslavsky1975]. Chapter 13 proves it.

::: check chk:har-supersolvable

1. Let $\mathcal{A}$ consist of $m \ge 2$ different lines through $0$ in $\mathbb{K}^2$. Find $\chi(\mathcal{A}, t)$ with @thm:har-supersolvable.
2. Let $G$ have the edges $12$, $13$, $23$ and $34$. Find a perfect elimination order and $\chi(\mathcal{A}_G, t)$.
3. Find a basis of $D(\mathcal{A})$ for the single line $x_1 = 0$ in $\mathbb{K}^2$, and compare its degrees with $\chi(\mathcal{A}, t)$.
:::
