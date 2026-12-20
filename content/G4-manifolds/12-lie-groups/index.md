---
title: A first look at Lie groups
---

The unit circle $S^1 \subset \mathbb{C}$ is a smooth manifold and a group, and the product $e^{is} e^{it} = e^{i(s + t)}$ is smooth in both factors. The unit quaternions form the sphere $S^3$, again a manifold and a group. The rotations of space form $SO(3)$, which Chapter 1 drew as a ball with opposite boundary points glued (@fig:lgp-opening). A group that is a manifold, with smooth operations, is a Lie group. Its tangent space at the identity carries a bracket, and this small linear object controls much of the group.

::: figure fig:lgp-opening {fig=g4-lgp-opening width=1.0}
Three Lie groups. (a) The circle $S^1$ of unit complex numbers, with the points $e^{2\pi i k/12}$, a subgroup of order $12$. (b) The sphere $S^3$ of unit quaternions in the stereographic image from $-1$, drawn by Hopf circles: each circle is a coset $q \, S^1$ of the circle subgroup $\{ \cos t + \sin t \, i \}$. (c) The rotation group $SO(3)$ as the ball of radius $\pi$, with a pair of opposite boundary points that stand for the same rotation.
:::

Section 12.1 defines Lie groups, gives the first examples, and proves that each Lie group is orientable with a trivial tangent bundle. Section 12.2 collects the matrix groups of Chapter 3 with their dimensions and components, and shows that $SU(2)$ is $S^3$. Section 12.3 builds the Lie algebra from the left-invariant vector fields and computes it for the matrix groups, where the bracket is the commutator. It ends with the invariant forms, which compute the de Rham groups of $T^n$ and $S^3$.

Section 12.4 integrates the left-invariant fields into one-parameter subgroups and defines the exponential map. For $SO(3)$ it is Rodrigues' formula, and for $SL(2, \mathbb{R})$ it is not onto. Section 12.5 turns to homomorphisms, proves $\det e^A = e^{\operatorname{tr} A}$, and proves the closed subgroup theorem for matrix groups. Section 12.6 studies smooth actions and writes spheres, projective spaces, Grassmannians and the hyperbolic plane as quotients of groups. Section 12.7 constructs the double cover $S^3 \to SO(3)$ and shows that the loop of rotations by $2\pi$ cannot be shrunk, while twice that loop can. Section 12.8 compares the isometry groups of the sphere and of the hyperbolic plane from G2.

## Goals

After this chapter you can:

- check that a group of matrices or of maps is a Lie group, and find its dimension;
- compute the left-invariant fields of a small group and the Lie algebra of a matrix group, with its brackets;
- compute exponentials in $\mathfrak{so}(3)$, $\mathfrak{su}(2)$ and $\mathfrak{sl}(2, \mathbb{R})$, and decide whether an element of $SL(2, \mathbb{R})$ is an exponential;
- use the derivative of a homomorphism, and find the Lie algebra of a closed subgroup;
- write a homogeneous space as a quotient $G/H$ and compute its dimension;
- turn a unit quaternion into a rotation and back, and explain why $q$ and $-q$ give the same rotation;
- compute matrix exponentials and quaternion rotations by computer, and test them against the formulas.

## Prerequisites

Chapter 1: the rotation group as a ball and Rodrigues' formula. Chapter 3: submersions, slice charts and the matrix groups as level sets. Chapter 5: integral curves, flows, related fields and the Lie bracket. Chapter 6: trivial tangent bundles. Chapter 11: the global Frobenius theorem, used in one sketch. From G1, topological groups and connectedness. From G2, the hyperboloid model and the isometry groups of the three planes. From A1, the matrix exponential. From A3, group actions, orbits and stabilizers.
