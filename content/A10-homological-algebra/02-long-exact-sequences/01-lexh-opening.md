---
title: What does homology modulo 2 know?
---

## A count that does not add up

A complex $C$ of free abelian groups has the homology groups
$$ H_0(C) = \mathbb{Z}, \qquad H_1(C) = \mathbb{Z}/2, \qquad H_2(C) = 0 , $$ {#eq:lexh-opening}
and all others are $0$. Let $C/2C$ be the complex with the terms $C_i/2C_i$. What is its homology?

A quick guess reduces the answer modulo $2$. The quotients $H_i(C)/2H_i(C)$ have the dimensions $1, 1, 0$ over $\mathbb{F}_2$. The guess is wrong. Take the smallest complex with the homology @eq:lexh-opening,
$$ C\colon \quad 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ 0\ } \mathbb{Z} \to 0 $$ {#eq:lexh-plane}
in the chain degrees $2, 1, 0$. Modulo $2$ both maps are $0$, so the homology of $C/2C$ has the dimensions $1, 1, 1$. There is a class in degree $2$, where $C$ has none. @fig:lexh-opening shows the two answers.

::: figure fig:lexh-opening {fig=a10-lexh-opening width=0.95}
The homology of $C$ and of $C/2C$ for the complex of @eq:lexh-plane. The group $\mathbb{Z}/2$ in degree $1$ leaves two traces modulo $2$: one in its own degree, and the colored one in the degree above.
:::

## Where the class comes from

Let $e$ be the generator of $C_2$. Its boundary is $2$ times the generator $u$ of $C_1$. In $C$ the element $e$ is not a cycle. In $C/2C$ it is one, since $2u = 0$ there. The boundary $de = 2u$ is a multiple of $2$, and we may divide it: $u = de/2$ is a cycle of $C$, and its class is the element of order $2$ in $H_1(C)$.

So the new class $[e]$ remembers an element of $H_1(C)$, one degree below its own. The recipe was: lift the cycle from $C/2C$ to $C$, apply $d$, divide by $2$, take the class. This is the recipe of the snake lemma for the short exact sequence of complexes
$$ 0 \to C \xrightarrow{\ 2\ } C \to C/2C \to 0 . $$ {#eq:lexh-two}
A6 has the resulting long exact sequence for complexes of modules (@thm:exsq-long-exact), and @exr:exsq-mod-two applies it to @eq:lexh-two.

## Three questions

1. Does the long exact sequence exist in every abelian category, and how do we compute with its connecting morphism there? @sec:lexh-sequence answers this. Then @sec:lexh-bockstein finds $H(C/nC)$ for every $n$.
2. The connecting morphism goes from the cohomology of $C$ to the cohomology of $A[1]$. Is there a morphism of complexes behind it? In general there is none from $C$ to $A[1]$. But there is one from a complex that is quasi-isomorphic to $C$: the cone, in @sec:lexh-cone and @sec:lexh-ses-cone.
3. Which of the three complexes in a short exact sequence is special? On cohomology, none. @sec:lexh-rotation makes this precise.

::: check chk:lexh-opening
1. Let $C$ be $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ in the chain degrees $1$ and $0$. Find the homology of $C$, of $C/2C$ and of $C/3C$.
2. For the complex of @eq:lexh-plane, compute the alternating sum of the ranks of the $H_i(C)$, and the alternating sum of the dimensions of the $H_i(C/2C)$. Why must they agree?
:::
