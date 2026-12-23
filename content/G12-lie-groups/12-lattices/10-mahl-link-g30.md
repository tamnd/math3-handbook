---
title: Lattices in semisimple groups
---

This section looks ahead to the general theory of lattices, which is the subject of G30 Lattices and Rigidity. The other sections do not use it. It states three theorems without proof.

## Three theorems about all lattices {#sec:mahl-link-g30-theorems}

We proved that some groups are lattices. The converse direction asks what is true for an unknown lattice $\Gamma$ in a semisimple Lie group $G$. The answer is that $\Gamma$ knows much of $G$, and that $\Gamma$ often comes from arithmetic.

**Density.** Let $G$ be a connected semisimple Lie group without compact factors, let $\Gamma$ be a lattice in $G$, and let $\rho$ be a representation of $G$ on a real vector space of finite dimension. Borel's *density theorem* says that each matrix $\rho(g)$ is a linear combination of the matrices $\rho(\gamma)$ with $\gamma \in \Gamma$ [@borel1960]. So a subspace that is invariant under $\Gamma$ is invariant under $G$. For $SL(n, \mathbb{Z})$ we can see it in the standard representation: the matrices $I$ and $I + E_{ij}$ with $i \ne j$, with their products, span all matrices.

**Rigidity.** In $\mathbb{R}^n$ each small change of a basis gives a new lattice. In a semisimple group a small change of a lattice usually gives only a conjugate lattice. This *local rigidity* is a theorem for cocompact lattices that are irreducible, which means that they are not products of lattices in two factors up to finite index. Here $G$ is connected and has no compact factors, and it is not locally the group $SL(2, \mathbb{R})$. The books [@raghunathan1972; @margulis1991] treat such theorems. The exception is real: the shapes of hyperbolic surfaces of genus $2$ or more form families with many parameters, and each surface gives a cocompact lattice in $PSL(2, \mathbb{R})$.

**Arithmeticity.** The lattices $SL(n, \mathbb{Z})$ and $H_{\mathbb{Z}}$ of this chapter are integer points of matrix groups. Suppose that $G$ is connected with finite center and without compact factors, and that $\Gamma$ is irreducible. Suppose also that $G$ contains a closed subgroup isomorphic to $\mathbb{R}^2$ whose adjoint matrices are diagonalizable over $\mathbb{R}$ (the *real rank* is at least $2$). A theorem of Margulis says that then $\Gamma$ is an *arithmetic* group. This means that $\Gamma$ is, up to finite index and compact factors, the group of the integer points of a matrix group that is defined by polynomials with rational coefficients [@margulis1991]. The group $SL(n, \mathbb{R})$ has real rank $n - 1$, so all lattices in $SL(3, \mathbb{R})$ are arithmetic. In $SL(2, \mathbb{R})$ this is false. There are uncountably many cocompact lattices in it that are not conjugate, but only countably many arithmetic ones up to conjugation.
