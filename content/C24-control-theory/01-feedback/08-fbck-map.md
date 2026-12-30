---
title: The questions of this book
---

The broom of Section 1.1 asks one question: does a law exist that holds it upright? Behind it stand several questions, and each chapter of this book answers one of them. The table names, for each question, the systems, the thing that decides, and the chapters.

| Question | System | What decides | Chapters |
|---|---|---|---|
| Can the control steer each state to each state? | $x' = A x + B u$; $x' = \sum_i u_i f_i(x)$ | the rank of $[B, A B, \dots, A^{n - 1} B]$; Lie brackets of the $f_i$ | Two and Eleven |
| Can we find the state from the output? | $x' = A x$, $y = C x$ | a rank, dual to the one above | Three |
| Is there a law that holds the state at $0$? | $x' = A x + B u$, $u = K x$; $x' = f(x, u)$ | the eigenvalues of $A + B K$; a Lyapunov function | Four and Five |
| Which control costs least? | a cost $\int_0^T \ell(x, u) \, dt$ | a Riccati equation; the maximum principle; the value function | Six, Nine and Ten |
| What if the data have noise? | $x$ and $y$ with random errors | the Kalman gain | Seven |
| What if the model is wrong? | a family of plants | a norm of the closed loop | Eight |
| Can we do all this for a string and a heated rod? | the wave equation and the heat equation | an inequality of observation | Twelve |

The first three rows ask what a system can do at all. For linear systems their answers are tests of rank and of signs, as in Section 1.6. Section 1.7 adds two limits to these questions: a bound on the control and a delay already decide what feedback can do. The fourth row adds a price to each control. The fifth and sixth rows ask how much of the answer survives when the world differs from the equations. The last row moves to systems whose state is a function.

::: check chk:fbck-map
1. Which row of the table asks about the broom on a cart of Section 1.4, with the angle as the only measurement?
2. A model $x' = a x + u$ that leaves out the delay of Section 1.7 is wrong. Which row asks what such an error costs?
:::
