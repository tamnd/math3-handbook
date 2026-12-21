---
title: "Link: Lie groups"
---

Section 1.8 found the classical algebras as the tangent vectors of matrix groups, with curves and the matrix exponential. G4 does the same for every Lie group, with the tools of smooth manifolds. A reader who knows G4 Chapter 12 can place this chapter there, and read the rest of this volume as the algebra behind the Lie groups of G4. The later chapters do not depend on this section.

## The Lie algebra of a Lie group {#sec:lalg-link-g4-groups link=G4}

G4 defines a [[lie-group|Lie group]] as a smooth manifold with a group law whose product and inverse are smooth maps (@def:lgp-lie-group). A [[left-invariant-vector-field|left-invariant vector field]] is a vector field that every left translation carries to itself (@def:lgp-left-invariant). The [[lie-bracket-vector-fields|bracket]] of two such fields is again left-invariant. So the tangent space $T_eG$ at the identity gets a bracket, and @thm:lgp-lie-algebra proves that it satisfies the axioms. With this bracket $T_eG$ is the [[lie-algebra-of-group|Lie algebra of the Lie group]] $G$.

G4 states the axioms for real vector spaces, with antisymmetry in the place of $[x, x] = 0$ (@def:lgp-lie-algebra). Over $\mathbb{R}$ the two rules are equivalent, by Section 1.2. So a Lie algebra in the sense of G4 is a real Lie algebra in the sense of @def:lalg-lie-algebra, of finite dimension when it comes from a Lie group.

For the [[matrix-lie-group|matrix Lie groups]] of G4, @prop:lgp-commutator shows that the bracket of left-invariant fields is the commutator $AB - BA$ at the identity. So the algebras $\mathfrak{so}_n$, $\mathfrak{sl}_n(\mathbb{R})$ and $\mathfrak{sp}_{2n}(\mathbb{R})$ of Section 1.8 are the Lie algebras of $O_n$, $SL_n(\mathbb{R})$ and $Sp_{2n}(\mathbb{R})$ in the sense of G4. Several results of this chapter appear in G4 with proofs from geometry. @prop:lgp-so3-cross is @prop:lalg-so3-cross, and @prop:lgp-det-exp is @prop:lalg-det-exp. The affine group of the line, the half-plane of maps $x \mapsto ax + b$ with $a > 0$, has the Lie algebra with $[v_1, v_2] = v_2$. This is the algebra of @prop:lalg-dim-two that is not abelian.

## Homomorphisms and subgroups {#sec:lalg-link-g4-subgroups link=G4}

A smooth homomorphism of Lie groups has a derivative at the identity, and @thm:lgp-homomorphism shows that this derivative is a homomorphism of Lie algebras. In the other direction, @prop:lgp-subalgebra builds from each Lie subalgebra of the Lie algebra of $G$ a connected subgroup of $G$ with that Lie algebra. So the subalgebras of Section 1.4 match the connected subgroups.

The match is not perfect, since different groups can have the same Lie algebra. G4 builds a homomorphism from $SU(2)$, the unit quaternions, onto $SO(3)$ with kernel $\{\pm 1\}$ (@thm:lgp-su2-so3). Its derivative is an isomorphism of Lie algebras, and exercise @exr:lalg-su2 finds it by matrices. The two groups differ in their centers and in their fundamental groups. The exercise finds the first difference by matrices, and neither difference shows in the Lie algebras.

## Lie's third theorem {#sec:lalg-link-g4-third link=G4}

The last question is whether every Lie algebra comes from a group. Lie's third theorem says yes. We state it without proof.

Every real Lie algebra $L$ of finite dimension is the Lie algebra of a connected Lie group $G$ with trivial fundamental group. Such a $G$ is unique up to isomorphism [@hall2015, Section 5.10].

One proof starts from Ado's theorem, which Chapter 5 states. It embeds $L$ in some $\mathfrak{gl}_n(\mathbb{R})$. Then @prop:lgp-subalgebra gives a connected subgroup of $GL_n(\mathbb{R})$ with the Lie algebra $L$, and its universal cover has trivial fundamental group and the same Lie algebra. With the theorem, the connected Lie groups with trivial fundamental group and the real Lie algebras of finite dimension determine each other. The groups $SU(2)$ and $SO(3)$ share the Lie algebra $\mathfrak{so}_3$, and $SU(2)$, the sphere $S^3$, is the one with trivial fundamental group. So the classification of Lie algebras in this volume is, through G4, a classification of these groups.
