---
title: The Weyl group
---

The root system $A_2$ has three mirrors, and they cut the plane into six chambers. Start in the shaded chamber of @fig:wgrp-opening and use the reflections in the three mirrors one after the other, as often as you like. Which chambers can you reach, and in how many ways? You reach all six. The products of the reflections are only six different maps of the plane, one for each chamber.

::: figure fig:wgrp-opening {fig=a9-wgrp-opening width=0.62}
The hexagon of the roots of $A_2$ with its three mirrors, dashed. The shaded chamber $C$ is labeled $e$. Every other chamber is $wC$ for one permutation $w$ of three letters, and this $w$ is its label.
:::

Chapter 7 found that $B_2$ has $8$ chambers, $G_2$ has $12$ and $A_3$ has $24$. In this chapter we study the group that the reflections of a root system generate. We prove that it has one element for each chamber. We find its order, a way to measure the length of its elements, and a list of relations that determines it.

## Goals

After this chapter you can:

- compute in the Weyl group of a root system, and describe it for the types $A_n$, $B_n$, $C_n$ and $D_n$;
- write elements as products of simple reflections, and find the length of an element by counting roots;
- shorten a word that is not of smallest length;
- prove that the Weyl group acts freely and transitively on the chambers;
- find the point of an orbit in the closed fundamental chamber, and the stabilizer of this point;
- find the longest element, and decide whether it is $-1$;
- write down a presentation of the Weyl group and prove that it is one;
- compute the order of the Weyl group and the Coxeter number, also for $F_4$, $E_6$, $E_7$ and $E_8$.

## Prerequisites

From Chapter 7 you need the axioms of a [[root-system|root system]], bases, [[weyl-chamber|Weyl chambers]] and @prop:rsys-add-simple. From A3 you need [[dihedral-group|dihedral groups]] and permutations (Chapters 1 and 4), and [[group-action|group actions]] with the orbit-stabilizer theorem (Chapter 6). You also need signed permutations (Chapter 7) and [[group-presentation|presentations]] (Chapter 11). No Lie algebra occurs in the proofs.

## Conventions

$\Phi$ is a root system in the Euclidean space $E \neq 0$. We fix a base $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ with the positive roots $\Phi^+$. The letter $\ell$ is the rank, and $N = \lvert\Phi^+\rvert$. The fundamental chamber is $C = C(\Delta)$. As in Chapter 7, $\langle v, \alpha\rangle = 2(v, \alpha)/(\alpha, \alpha)$ is linear in $v$, and $\alpha_1$ is the short simple root of $G_2$.

Maps act on the left. So in a product $s_1s_2$ the reflection $s_2$ acts first, and $s_1s_2v = s_1(s_2v)$. We multiply permutations in the same way. The identity map is $e$, and $-1$ is the map $v \mapsto -v$.
