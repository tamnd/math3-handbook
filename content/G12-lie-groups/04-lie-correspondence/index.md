---
title: The Lie correspondence
---

Hold a tray on your flat hand and turn it once about the vertical axis, by $360°$. The tray is back, but your arm is twisted. Turn it once more in the same sense, and the arm can be straight again. The loop of one full turn cannot be shrunk in $SO(3)$, and the loop of two full turns can. @fig:lcor-opening shows the two loops and the curves that lie over them in $SU(2)$.

::: figure fig:lcor-opening {fig=g12-lcor-opening width=1.0}
(a) A disc turns from $0°$ to $720°$ about its axis. The mark is up at $0°$, $360°$ and $720°$. (b) The unit quaternion $\cos(\theta/2) + \sin(\theta/2)k$ over the turn by $\theta$. After $360°$ it is at $-1$, and only after $720°$ is it back at $1$.
:::

The groups $SO(3)$ and $SU(2)$ have the same Lie algebra, and a Lie algebra knows nothing about such loops. How much of a group can we recover from its algebra? The answer has three parts. Each subalgebra comes from exactly one connected subgroup. Each homomorphism of algebras comes from a homomorphism of groups, if loops in the first group can be shrunk. And each Lie algebra comes from a group.

Section 4.1 looks at $SU(2)$ and $SO(3)$. Section 4.2 builds the connected subgroup of a subalgebra. Section 4.3 makes the universal cover of a group into a group, and Section 4.4 integrates homomorphisms. Section 4.5 is about Lie's third theorem, and it lists all connected groups with a given algebra. Section 4.6 finds the spin groups up to dimension $6$. The group of Section 4.7 is not a group of matrices. Section 4.8 passes between $SU(n)$ and $SL(n, \mathbb{C})$, and Section 4.9 computes lifts and winding numbers.

## Goals

After this chapter you can:

- describe the connected Lie subgroup that belongs to a subalgebra;
- compute the kernel of the universal covering of a Lie group, and find its fundamental group from it;
- decide if a homomorphism of Lie algebras comes from a homomorphism of Lie groups;
- list all connected Lie groups with a given Lie algebra;
- use the coverings of $SO(3)$, $SO(4)$, $SO(5)$, $SO(6)$ and $SO(1, 3)_0$;
- compute the lift of a path of rotations, and the winding number of a closed path in $SL(2, \mathbb{R})$.

## Prerequisites

From Chapters 1 and 2: the classical groups, constant rank, $\operatorname{Ad}$, semidirect products and the product $X * Y$. From Chapter 3: Lie subgroups, quotients, the polar decomposition and the fundamental groups of the classical groups. From G4: distributions in Chapter 11 and quaternions in Section 12.7. From G5: covering spaces in Chapter 4. From A9: semisimple and solvable Lie algebras.
