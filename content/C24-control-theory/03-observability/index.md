---
title: "Observability and duality"
---

Chapter 2 asked which states a control can reach. This chapter asks the opposite question: what can we learn about the state when we see only an output $y = Cx + Du$? For the linear system $x' = Ax + Bu$ the answer again depends on the rank of one matrix, now with the blocks $C, CA, \dots, CA^{n-1}$. The opening example is a satellite that a station follows from the ground. A station that measures the angle sees the whole state, and a station that measures the distance does not.

::: figure fig:obsv-satellite {fig=c24-obsv-satellite width=0.5}
The planned position $P$ moves on the circle of radius $1$. The satellite $Q$ has the error $r$ of the radius and the error $s$ of the angle. One station measures the angle $s$, the other station measures the distance $r$.
:::

The chapter first proves the rank test of Kalman for observability, with a Gramian that recovers the start from the output. Then it shows that observability is controllability of a dual pair, and it gives the test with eigenvectors and the weaker property of detectability. After that it splits each system into four parts, and it proves that the input-output behaviour fixes the reached and seen part up to a change of coordinates. The chapter ends with models from data, with samples of the output, and with a test for nonlinear systems.

## Goals

After this chapter you can:

- decide observability by the rank of the matrix with the blocks $C, CA, \dots, CA^{n-1}$, and recover the start from the output with the observability Gramian;
- turn each statement on observability into a statement on controllability and back;
- decide detectability with the eigenvalues of $A$ and the rank of the matrix with the blocks $\lambda I - A$ and $C$;
- compute the rational matrix $G(s) = C(sI - A)^{-1} B + D$ of a system, and find a realization of the least dimension;
- build a model from the numbers $CA^{k-1} B$ with the block Hankel matrices, and decide when samples of the output are enough.

## Prerequisites

From Chapter 1 you need admissible controls and linear equations with the formula of the variation of constants (@def:fbck-admissible, @prop:fbck-linear). From Chapter 2 you need the Gramian and the reachable space (@def:ctrb-gramian, @thm:ctrb-image), the least energy (@thm:ctrb-energy) and the rank condition (@thm:ctrb-kalman). You also need the decomposition and the test of Hautus (@thm:ctrb-decomposition, @thm:ctrb-hautus) and the controller form (@thm:ctrb-companion). From A1 and A2 you need the rank, the theorem of Rayleigh (@thm:rayleigh), the singular value decomposition (@thm:svd) and the theorem of Cayley and Hamilton (@thm:minp-cayley-hamilton). You also need the generalized eigenspaces and the stability test (@thm:jor-decomposition, @cor:jor-stability) and the Neumann series (@prop:man-neumann). From N1, N2 and N4 you need power series (@cor:ps-uniqueness), the inverse function theorem (@thm:inverse-function) and the matrix exponential (@prop:lsys-exp-derivative). @sec:obsv-duality uses the space $L^2$ of N6 (@thm:lsp-holder).
