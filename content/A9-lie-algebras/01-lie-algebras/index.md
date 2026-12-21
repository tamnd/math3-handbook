---
title: Lie algebras and examples
---

Turn a cube by a small angle $t$ about the $x$ axis and then about the $y$ axis. Then do the two turns in the other order. The cube does not come back to the same place. The two results differ by a turn about the $z$ axis, through an angle close to $t^2$ (@fig:lalg-opening). So the failure of two small rotations to commute is itself a small rotation, and it pairs the $x$ and $y$ axes to the $z$ axis as the cross product pairs $\mathbf{e}_1$ and $\mathbf{e}_2$ to $\mathbf{e}_3$. What rules does this product of small motions obey, and which spaces of matrices carry it?

::: figure fig:lalg-opening {fig=a9-lalg-opening width=0.9}
A cube turned by $t = 0.5$ about the $x$ axis and then about the $y$ axis (left), and in the other order (middle). On the right the two cubes are drawn together, seen from above. The second cube is the first one turned through $0.245$ about an axis near the $z$ axis, and $0.245$ is close to $t^2 = 0.25$.
:::

The answer of this chapter is the Lie algebra. It is a vector space with a product $[x, y]$ that is bilinear, gives $[x, x] = 0$, and satisfies the Jacobi identity. The cross product on $\mathbb{R}^3$ is one, and every space of matrices that is closed under $xy - yx$ is another. The classical algebras $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ and $\mathfrak{sp}_{2n}$ come from the matrix groups $GL_n$, $SL_n$, $O_n$ and $Sp_{2n}$, as the tangent vectors at the identity. Ideals, quotients, homomorphisms and modules work as for rings, and the simple algebras are those that cannot be cut into smaller ones. The smallest simple algebra is $\mathfrak{sl}_2$, with three basis vectors, and the rest of the volume grows out of it.

## Goals

After this chapter you can:

- check the axioms of a Lie algebra from a table of structure constants, with the Jacobi identity on the triples of a basis;
- write down the classical algebras $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$, $\mathfrak{sp}_{2n}$, $\mathfrak{b}_n$ and $\mathfrak{n}_n$, with their dimensions and the bracket table of $\mathfrak{sl}_2$;
- find the ideals, the center and the derived algebra of a small Lie algebra, and prove that $\mathfrak{sl}_2$ is simple outside characteristic $2$;
- build isomorphisms such as $\mathfrak{so}_3 \cong \mathbb{R}^3$ with the cross product and $\mathfrak{so}_4(\mathbb{C}) \cong \mathfrak{sl}_2(\mathbb{C}) \times \mathfrak{sl}_2(\mathbb{C})$;
- compute the derivations of a Lie algebra as the solutions of a linear system, and write down the adjoint representation;
- pass from a matrix group to its Lie algebra by the matrix exponential.

## Prerequisites

From A1 you need the [[cross-product|cross product]] (Chapter 1), [[transpose|transposes]] and [[symmetric-matrix|symmetric matrices]] (Chapter 3), [[field|fields]] other than $\mathbb{R}$ (Chapter 4), the [[trace|trace]] and [[eigenvalue|eigenvalues]] (Chapter 8), and the [[matrix-exponential|matrix exponential]] (Chapter 9). From A2 you need the [[characteristic|characteristic]] of a field (Chapter 1), [[quotient-space|quotient spaces]] with the first isomorphism theorem (Chapter 2), [[triangularizable|triangularizable]] operators (Chapter 4), [[bilinear-form|bilinear forms]] and [[alternating-form|alternating forms]] (Chapter 10), and the [[tensor-product|tensor product]] with [[complexification|complexification]] (Chapter 11). From A6 you need [[left-module|left modules]] (Chapter 1) and [[algebra-over-ring|algebras over a ring]] (Chapter 5).
