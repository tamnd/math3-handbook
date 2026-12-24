---
title: "Kazhdan's property (T)"
---

A group can act on a Hilbert space such that some vectors move by little and no vector $\neq 0$ stays fixed. For $\mathbb{Z}$ this is easy to do (@fig:kazh-opening). For a group with property (T) it is impossible: if a finite set of its elements moves a vector by little, then the whole group fixes a vector near it. This is a condition on all actions of the group on Hilbert spaces, and yet a finite computation can prove it. Such a group fixes a point in each action on a tree. Its finite quotients give graphs with few edges that are hard to cut into two large parts.

::: figure fig:kazh-opening {fig=g17-kazh-opening width=0.9}
The function $f_{25}$ on $\mathbb{Z}$ with the value $\frac15$ at $0, 1, \dots, 24$ (filled dots) has length $1$. Its translate $\pi(2)f_{25}$ (circles) differs from it at four points, two at each end. So $\| \pi(2)f_{25} - f_{25} \|^2 = \frac{4}{25}$.
:::

## Goals

After this chapter you can:

- test a pair $(S, \varepsilon)$ on the representations of a group;
- exclude property (T) with a quotient, a tree or an amenable subgroup of finite index;
- pass from almost invariant vectors to actions with a fixed point and back;
- prove property (T) with the eigenvalues of a finite graph;
- explain why $SL(3, \mathbb{Z})$ has property (T) and why its finite quotients form an expander family;
- check a sum of squares in a group ring with exact fractions.

## Prerequisites

You need Cayley graphs (@def:wmet-word-metric), property FA (@def:bsth-fa) and the averaging operator and amenable groups of Chapter 7 (@def:amen-group, @thm:amen-kesten). From analysis you need Hilbert spaces (@thm:hilb-decomposition), self-adjoint operators (@thm:sptr-self-adjoint), commutative C*-algebras (@thm:gelf-naimark) and the representation of functionals by measures (@thm:rmk-riesz).

Edges of a Cayley graph go from $x$ to $xs$. All inner products are linear in the first place. A *symmetric* set contains the inverse of each of its elements.
