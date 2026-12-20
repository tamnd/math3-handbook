---
title: Artinian rings and the Artin-Wedderburn theorem
---

The group algebra $\mathbb{C}[S_3]$ has dimension $6$. Each element $x$ acts on $\mathbb{C}[S_3]$ by left multiplication, and in a good basis the matrix of this action splits into blocks of sizes $1$, $1$, $2$ and $2$ (@fig:artw-opening). The two blocks of size $2$ are equal. So $x$ is known when you know two numbers and one $2 \times 2$ matrix, and $\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})$. The dimensions add up as $6 = 1^2 + 1^2 + 2^2$. This chapter proves that every semisimple ring has this form: it is a finite product of matrix rings over division rings. This is the Artin-Wedderburn theorem. It makes the semisimple rings of Chapter 10 as concrete as matrices.

::: figure fig:artw-opening {fig=a6-artw-opening width=0.9}
The matrix of left multiplication by $x \in \mathbb{C}[S_3]$ in a basis adapted to the three central idempotents. The blocks are $\varepsilon(x)$, $\operatorname{sgn}(x)$ and two copies of the $2 \times 2$ matrix $\rho(x)$. All other entries are $0$.
:::

## Goals

After this chapter you can:

- find the left and two-sided ideals of a matrix ring, and decide whether a ring is simple;
- prove that a simple left Artinian ring is a matrix ring over a division ring, in two ways;
- write a semisimple ring as a product of matrix rings, and read off its simple modules;
- decide whether a left Artinian ring is semisimple from its nilpotent left ideals;
- split $\mathbb{Q}[C_n]$, $\mathbb{R}[C_n]$, $\mathbb{C}[S_3]$ and $\mathbb{R}[Q_8]$ by hand, and use $|G| = \sum n_i^2$;
- write a commutative semisimple ring, such as $k[x]/(f)$, as a product of fields.

## Prerequisites

You need the semisimple modules and rings of Chapter 10: [[simple-module|simple modules]] and Schur's lemma (@def:ssm-simple-module, @thm:ssm-schur), the endomorphisms of a semisimple module (@thm:ssm-end-isotypic) and [[semisimple-ring|semisimple rings]] (@def:ssm-semisimple-ring, @cor:ssm-ring-finite). You also need [[artinian-module|Artinian modules]] and rings (@def:flen-artinian-module, @def:flen-left-artinian) from Chapter 9, and the [[opposite-ring|opposite ring]] with @thm:lmod-end-of-r from Chapter 1. The examples use [[group-algebra|group algebras]] (@def:lmod-group-algebra), the [[weyl-algebra|Weyl algebra]] (@def:lmod-weyl-algebra), the [[quaternion-group|quaternion group]] (@def:cos-quaternion), [[conjugacy-class|conjugacy classes]] (@def:act-conjugacy-class) and the Chinese remainder theorem (@thm:rcrt-crt).
