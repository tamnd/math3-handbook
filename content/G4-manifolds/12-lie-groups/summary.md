---
title: Summary
---

- A Lie group is a smooth manifold with a group structure whose product and inverse are smooth (@def:lgp-lie-group). Examples are $\mathbb{R}^n$, $S^1$, $T^n$, $\mathrm{GL}_n(\mathbb{R})$, the affine group of the line and the unit quaternions $S^3$. Left translations give a global frame, so each Lie group is orientable (@prop:lgp-orientable).
- The closed subgroups of $\mathrm{GL}_n(\mathbb{R})$ cut out by equations are matrix Lie groups (@def:lgp-matrix-lie-group), with the dimensions of @prop:lgp-dimensions. $SU(2)$ is $S^3$ by @eq:lgp-quaternion-matrix, and $O(3)$ has two components. The image of $\exp$ generates a connected group (@lem:lgp-generated).
- Left-invariant fields are fixed by their value at $e$, and their brackets are left-invariant (@def:lgp-left-invariant, @thm:lgp-lie-algebra). So $\mathfrak{g} = T_eG$ is a Lie algebra (@def:lgp-lie-algebra). For a matrix group the bracket is $AB - BA$ (@prop:lgp-commutator), and $\mathfrak{so}(3)$ is $\mathbb{R}^3$ with the cross product (@prop:lgp-so3-cross).
- The integral curves of left-invariant fields through $e$ are the one-parameter subgroups, and the fields are complete (@thm:lgp-exponential). The exponential map $\exp(v) = \gamma_v(1)$ is smooth and a local diffeomorphism at $0$, and it is $e^A$ for matrix groups (@def:lgp-exponential, @prop:lgp-exp-local).
- In $SO(3)$, $\exp(\theta\hat{\mathbf{n}})$ is Rodrigues' formula @eq:lgp-rodrigues, and $\exp$ is onto (@prop:lgp-rodrigues). In $SL(2, \mathbb{R})$ each exponential has trace at least $-2$, so $\operatorname{diag}(-2, -\frac{1}{2})$ is not one (@prop:lgp-sl2-not-onto).
- A Lie group homomorphism satisfies $F \circ \exp = \exp \circ dF_e$, its derivative preserves brackets, and on a connected group it is determined by its derivative (@thm:lgp-homomorphism). So $\det e^A = e^{\operatorname{tr} A}$ (@prop:lgp-det-exp).
- A closed subgroup of $\mathrm{GL}_n(\mathbb{R})$ is an embedded submanifold, with Lie algebra @eq:lgp-closed-algebra (@thm:lgp-closed-subgroup). The proof uses the Lie product formula @eq:lgp-lie-product. The dense line in $T^2$ is a subgroup that is not closed, and each subalgebra gives an immersed subgroup by Frobenius (@prop:lgp-subalgebra).
- A transitive smooth action identifies $M$ with $G/G_x$, and the orbit map is a submersion (@def:lgp-smooth-action, @thm:lgp-homogeneous). Examples: $S^2 = SO(3)/SO(2)$ (@prop:lgp-sphere-quotient), $S^n$, $\mathbb{R}P^n$, the Grassmannians and $\mathbf{H}^2 = O^+(2, 1)/O(2)$. The generators of a left action reverse the bracket.
- $q \mapsto (v \mapsto q v \bar{q})$ is a homomorphism of $S^3$ onto $SO(3)$ with kernel $\{\pm 1\}$, and $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$ gives $R(\mathbf{n}, \theta)$ (@thm:lgp-su2-so3). By lifting (@lem:lgp-lifting), the loop of rotations by $2\pi$ does not shrink to a point, and twice it does (@prop:lgp-loop).
- $\mathfrak{so}(3)$ and $\mathfrak{so}(2, 1) \cong \mathfrak{sl}(2, \mathbb{R})$ differ in the sign of one bracket @eq:lgp-so21-brackets, the sign of the curvature of $S^2$ and $\mathbf{H}^2$.
- By computer, $e^A$ comes from scaling and squaring (@alg:lgp-exp), and the rotation of a quaternion from two Hamilton products per column (@alg:lgp-su2-so3).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L_g$ | the left translation $h \mapsto gh$ | @sec:lgp-lie-groups |
| $\mathbb{H}$ | the quaternions, with $i^2 = j^2 = k^2 = ijk = -1$ | @sec:lgp-lie-groups |
| $U(n)$ | the unitary group | @sec:lgp-matrix-groups |
| $SU(n)$ | the special unitary group | @sec:lgp-matrix-groups |
| $v^L$ | the left-invariant field with the value $v$ at $e$ | @sec:lgp-lie-algebra |
| $\mathfrak{g}$ | the Lie algebra of $G$ | @sec:lgp-lie-algebra |
| $\mathfrak{so}(n)$, $\mathfrak{su}(n)$, $\mathfrak{sl}(n, \mathbb{R})$ | the Lie algebras of $SO(n)$, $SU(n)$, $SL(n, \mathbb{R})$ | @sec:lgp-lie-algebra |
| $\exp X$ | the exponential map $\mathfrak{g} \to G$ at $X$ | @sec:lgp-exponential |
| $\operatorname{Ad}(g)$ | the derivative at $e$ of the conjugation by $g$ | @sec:lgp-closed-subgroups |
| $G_x$ | the stabilizer of $x$ under an action | @sec:lgp-actions |
| $V_v$ | the infinitesimal generator of $v$ for an action | @sec:lgp-actions |
| $\rho(q)$ | the rotation $v \mapsto q v \bar{q}$ of a unit quaternion | @sec:lgp-su2-so3 |
