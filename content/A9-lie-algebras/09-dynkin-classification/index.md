---
title: Dynkin diagrams and the classification
---

How many simple Lie algebras are there? Infinitely many, but their list is short. It has four infinite series, and we know them already: matrices of trace $0$, and matrices that preserve a symmetric or an alternating form. Besides these there are exactly five more algebras. Each algebra on the list is described by a small graph, and @fig:dynk-opening shows all the graphs.

::: figure fig:dynk-opening {fig=a9-dynk-opening width=1}
The connected Dynkin diagrams: four series on the left and five single diagrams on the right. The vertices are numbered as in Bourbaki. An arrow points toward the shorter root.
:::

This chapter proves that the list is complete. First a base of a root system becomes a matrix of integers, and the matrix becomes a graph. Then plane geometry and one inequality leave only nine types of graphs. At the end we return from the graphs to the algebras. For that step we need one theorem of Serre, which we state without proof. The result is the milestone of this volume.

## Goals

After this chapter you can:

- write down the Cartan matrix and the Dynkin diagram of a base, and read one from the other;
- prove that the Cartan matrix determines the root system;
- prove that every connected Dynkin diagram is of one of the types $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$ and $G_2$;
- construct the root systems $F_4$, $E_8$, $E_7$ and $E_6$ in coordinates, and find highest roots;
- write down the Serre relations of a Cartan matrix, and say what Serre's theorem asserts;
- state the classification of simple Lie algebras, and say which steps of its proof this book leaves out;
- explain the isomorphisms between classical algebras of small rank;
- recognize the diagrams of the types A, D and E in a problem about quivers.

## Prerequisites

From Chapter 7 you need [[root-system|root systems]], [[root-system-base|bases]], root strings (@prop:rsys-strings), the construction of positive roots (@prop:rsys-add-simple), [[irreducible-root-system|irreducible root systems]] and the classical examples (@prop:rsys-classical). From Chapter 6 you need the root spaces, the copies of $\mathfrak{sl}_2$ in them and the theorem on [[cartan-subalgebra|Cartan subalgebras]] (@thm:rtsp-conjugacy). Section 9.7 uses the [[free-lie-algebra|free Lie algebra]] of Chapter 10, which does not depend on this chapter. From A1 you need [[positive-definite|positive definite]] matrices (Chapter 12). Section 9.9 mentions [[quiver|quivers]] from A6 (Chapter 1).

## Conventions

As in Chapter 7, $\Phi$ is a root system in a Euclidean space $E$, and $\langle v, \alpha \rangle = 2(v, \alpha)/(\alpha, \alpha)$ is linear in $v$. A base $\Delta$ comes with an order $\alpha_1, \dots, \alpha_n$ of its elements, and $n$ is the rank. All Lie algebras have finite dimension, except where the text says otherwise. We number the simple roots of each type as Bourbaki does [@bourbaki1968]. In $B_n$, $C_n$, $D_n$ this is the order of @prop:rsys-classical, and in $G_2$ the root $\alpha_1$ is short.
