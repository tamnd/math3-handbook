---
title: "Eigenvalue problems"
---

Glue a strip of lead to one half of a drum and hit it. The tone is lower, that much is clear. But the drum has infinitely many tones. Do they still form a list that goes to infinity? Does each of them go down? And where is the membrane at rest?

N9 answered such questions for $-\Delta u = \lambda u$. This chapter answers them for general operators. The first part has no surprises: if the operator is symmetric, the theorems of N7 give a complete system of eigenfunctions, even if the coefficients jump.

::: figure fig:eei-opening {fig=n11-eei-opening width=0.95}
The square drum $(0, 1)^2$ with the density $1$ on the left half and $4$ on the right half. (a) Level lines of the first eigenfunction. The dashed line separates the halves. (b) Its section along $y = \frac12$, solid, and the section $\sin \pi x$ for a uniform drum, dashed. The largest value moves into the heavy half, to $x = 0.626$.
:::

Then we leave the symmetric case. A drop of ink in a river spreads and moves with the flow, and the operator has a term $b \cdot \nabla u$. The integral of $uv$ does not make it symmetric, in general no other inner product does, and most eigenvalues can be complex. But one of them is always real, its eigenfunction is positive, and it decides if the maximum principle holds. This is where the maximum principle of Chapter 5 and the estimates of Chapter 6 meet.

In the last part the equation itself is nonlinear, $-\Delta u = f(u)$. A minimum gives a positive solution, an integral identity shows that some equations have none, and in the plane we prove a case of a conjecture of De Giorgi.

## Goals

After this chapter you can:

- compare the eigenvalues of two problems by the min-max formula;
- find the principal eigenvalue of an operator with drift, and test the maximum principle with it;
- count the nodal domains of an eigenfunction, and bound their number;
- compute how an eigenvalue changes when the domain moves;
- find positive solutions of $-\Delta u = |u|^{p-2} u$, and show for which $p$ there are none;
- decide if a solution of $-\Delta u = f(u)$ is stable.

## Prerequisites

From Chapters 1 to 4: zero boundary values (@prop:esb-zero-rules), compactness (@thm:esm-rellich-kondrachov), weak solutions (@def:ewk-weak-solution) and smooth solutions (@cor:edq-smooth). From Chapter 5: Hopf's lemma (@lem:emx-hopf), the strong maximum principle in the form @cor:emx-positive, and positive supersolutions (@prop:emx-supersolution). From Chapter 6: @thm:esc-solvability, @cor:esc-fredholm and @prop:esc-semilinear. From Chapter 7: @thm:ecz-solvability. From N7: the spectral theorem (@thm:cst-spectral), the min-max principle (@thm:cst-min-max) and Schauder's fixed point theorem (@thm:fred-schauder-fixed-point). From N9, Chapter 7: the eigenfunctions of $-\Delta$ (@thm:psv-eigenfunctions).

The norm $\lVert \cdot \rVert$ without an index is the norm of $L^2(U)$. All functions are real, except where we say that they are complex.
