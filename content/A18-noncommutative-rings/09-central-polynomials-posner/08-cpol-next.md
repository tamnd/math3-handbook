---
title: What comes next
---

Posner's theorem inverts central elements. A stronger theorem asks when no inversion is needed: the algebra itself is then a form of a matrix algebra over its center.

## Azumaya algebras

The ring $B$ of @ex:cpol-posner-b is a subring of $M_2(k[s])$, so it satisfies every identity of $M_2(k[s])$. But it has a commutative quotient: at $s = 0$ the matrices of $B$ become the matrices $\begin{bmatrix} a & 0 \\ c & a \end{bmatrix}$ with $a, c \in k$, and these commute. The theorem below says that such quotients are the only obstruction to being a form of $M_2$.

Procesi defines an Azumaya algebra of rank $n^2$ over its center $Z$ by an extension of the center. It is an algebra $R$ with a faithfully flat extension $Z \to W$ of commutative rings such that $W \otimes_Z R \cong M_n(W)$ [@procesi2020, Definition 6.3.1]. Faithfully flat extensions belong to commutative algebra (A7), and we do not use them. The identity map $C \to C$ is one of them, so $M_n(C)$ is an Azumaya algebra of rank $n^2$ over its center.

::: theorem thm:cpol-artin-procesi (Artin and Procesi) {lean="none: stated without proof; Mathlib has IsAzumaya but no polynomial identities"}
Let $S$ be a ring with $1$, and let $n \geq 1$. The following are equivalent [@procesi2020, Theorem 6.3.3].

1. The ring $S$ is an Azumaya algebra of rank $n^2$ over its center.
2. The ring $S$ satisfies all polynomial identities of $n \times n$ matrices, and no nonzero quotient of $S$ satisfies the polynomial identities of $(n - 1) \times (n - 1)$ matrices.
:::

Procesi calls it a theorem of M. Artin, as generalized by Procesi [@procesi2020, Section 6.3]. The works he cites are Artin's paper of 1969 and Procesi's paper of 1972 [@procesi2020, References 2 and 13]. He adds that no hypothesis on the center is needed [@procesi2020, Section 6.3]. His statement says "no quotient". The zero quotient satisfies every identity, so the word "nonzero" is needed. We read the identities in the theorem as polynomials with integer coefficients that vanish on $M_n(C)$ for every commutative ring $C$. For $n = 1$ we read $M_0(C)$ as the zero ring, so no nonzero quotient satisfies its identities. We do not prove the theorem. Applied to $B$, it shows that $B$ is not an Azumaya algebra of rank $4$ over its center, since its commutative quotient satisfies the identities of $1 \times 1$ matrices.

## The least degree of a central polynomial

@sec:plyi-next records that the least degree of a central polynomial of $M_n(k)$ is not known in general. The polynomial $G_n$ has degree $n^2$. Over a field of characteristic $0$, Drensky and Kostadinov report the known values [@drenskykostadinov2026, Section 1]:

- the least degree is $n^2$ for $n \leq 2$, as for $[x, y]^2$;
- for $n = 3$ it is $8$, by work of Drensky and Kasparian of 1984, so $G_3$ of degree $9$ is not the shortest;
- for $n = 4$ there are central polynomials of degree $13$, and no answer is known to us (January 2027) to the question whether there are any of degree $12$.

Formanek conjectured that, in characteristic $0$, the least degree is $(n^2 + 3n - 2)/2$ [@drenskykostadinov2026, Conjecture 1.3]. With a computer, Drensky and Kostadinov show in the same preprint that, in characteristic $0$, $M_4(k)$ has no central polynomial of degree at most $12$ in two variables [@drenskykostadinov2026, Section 1]. This leaves the polynomials in more variables.

## Tensor products

Regev proved that the tensor product of two PI-algebras satisfies a polynomial identity [@procesi2014b, Section 2.0.5]. For two central simple algebras this follows from @prop:plyi-standard, part 2, since their tensor product has finite dimension. Procesi names the theorem as important for the study of the growth of identities [@procesi2014b, Section 2.0.5].

## The next chapter

Chapter 10 measures the growth of an algebra by its Gelfand-Kirillov dimension. The Weyl algebras and the quantum planes are among its examples.

::: check chk:cpol-next

1. Show that the commutative quotient of $B$ at $s = 0$ in the first paragraph is isomorphic to $k[\varepsilon]$ with $\varepsilon^2 = 0$.
2. Show that $0$ is the only commutative quotient of $M_2(k)$.
3. Let $A$ and $A'$ be central simple over $k$ of dimensions $4$ and $9$. Which standard polynomial does $A \otimes_k A'$ satisfy by @prop:plyi-standard?
:::
