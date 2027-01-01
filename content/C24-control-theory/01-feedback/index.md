---
title: "Feedback and the control problem"
---

A broom on a hand falls in about two seconds, and a child still holds it upright, because the child looks at it. @fig:fbck-loop shows this loop: a measurement takes the state back to the controller. This chapter makes the loop exact. It defines control systems with measurable controls, and it proves that their solutions exist and depend smoothly on the control. It shows why a law that uses the state can do what no plan made in advance can do. It then decides when all roots of a polynomial lie in the left half plane, and it ends with two things that no controller can do.

::: figure fig:fbck-loop {fig=c24-fbck-loop width=0.8}
A closed loop. The plant gets the control $u$ and the disturbance $d$, and gives the state $x$. The measurement takes $x$ back to the controller, which sets $u$.
:::

## Goals

After this chapter you can:

- write a mechanical or physical system as $x' = f(x, u)$, linearize it at a rest point and sample it with a step $h$;
- prove that a measurable bounded control gives exactly one maximal solution, and compute the derivative of the endpoint map;
- decide when proportional and integral feedback remove a constant disturbance;
- test whether a real polynomial is Hurwitz, by the step of Routh or by the minors of Hurwitz;
- show that a bound on the control or a delay in the loop limits what feedback can do.

## Prerequisites

From N4 you need linear systems and the matrix exponential (@prop:lsys-exp-derivative, @thm:lsys-order-n-basis), existence and uniqueness, and Grönwall's inequality (@thm:dep-gronwall). From N3 you need Banach's fixed point theorem (@thm:cmap-banach), derivatives in Banach spaces with the mean value theorem and the chain rule (@def:bder-c1, @thm:bder-mean-value, @thm:bder-chain-rule), and the implicit function theorem (@thm:bder-implicit-function). From N6 you need measurable functions (@prop:mfn-composition) and the fundamental theorem of calculus for the Lebesgue integral (@thm:ldiff-ftc). From A1 you need eigenvalues and the characteristic polynomial.

We write $|x|$ for the Euclidean norm of a vector and $\lVert M \rVert$ for the operator norm of a matrix.
