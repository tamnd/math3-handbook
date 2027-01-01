---
title: "Lyapunov functions and LaSalle's principle"
---

Chapter 4 built laws from the linear part of a system, and they work near an equilibrium. This chapter builds laws from one function of the state. A rod hangs from a cart whose motor gives only a small push. The energy of the rod tells the motor in which direction to push, and the rod swings up to the top.

::: figure fig:lyct-swing-up {fig=c24-lyct-swing-up width=0.8}
The swing-up of Section 5.6 in the plane of the angle $\theta$ and the rate $\theta'$, with $\theta = 0$ at the top. The solution starts near rest at the bottom and spirals out, with a control of size at most $0.2$. The dashed curve is the set $E = 0$, which passes through the rest at the top, $\theta = 0$ and $\theta = 2\pi$.
:::

The chapter first gives Lyapunov's theorem and LaSalle's principle for all starts, with a counterexample when the function does not grow at infinity. It shows that a Lyapunov function exists for each exponentially stable equilibrium, and that such a function measures how large an error of the model the loop can take. Inputs enter with input-to-state stability. Then a function that asks for a control gives a law by a formula of Sontag, and backstepping builds such functions. The theorem of Brockett shows that some systems have no continuous stabilizing law. The chapter ends with laws that keep the state in a safe set.

## Goals

After this chapter you can:

- prove that an equilibrium attracts every start, with a radially unbounded Lyapunov function and LaSalle's principle, and explain why the growth at infinity is needed;
- build a quadratic Lyapunov function for an exponentially stable equilibrium, and use it to bound the effect of errors of the model;
- test input-to-state stability with a Lyapunov function, and combine two systems in a cascade;
- build a stabilizing law from a control Lyapunov function by Sontag's formula or by backstepping;
- decide with Brockett's condition that no continuous law can stabilize a system;
- keep the state in a set with Nagumo's theorem and a safety filter.

## Prerequisites

From N4 you need the flow and its continuity (@def:exu-flow, @thm:exu-flow, @prop:dep-flow-continuous), maximal solutions and blow-up (@thm:exu-maximal, @thm:exu-blowup), invariant sets (@def:exu-invariant), differentiable dependence (@thm:dep-differentiable), Grönwall's inequality (@thm:dep-gronwall), and the exponential of a matrix (@lem:lsys-exp-commute, @cor:jor-stability). From Chapter 10 of N4 you need the definitions (@def:lyap-stable, @def:lyap-asymptotic), Lyapunov functions and the theorems of Lyapunov (@def:lyap-function, @thm:lyap-stability, @thm:lyap-asymptotic, @cor:lyap-linearization), the Lyapunov equation (@thm:lyap-equation), LaSalle's principle (@lem:lyap-limit-set, @thm:lyap-lasalle) and the basin of @ex:lyap-basin. From N3 you need Brouwer's theorem (@thm:cmap-brouwer). From C4 you need the nearest point of a convex set (@thm:cvxs-projection). From Chapter 1 you need control systems, admissible controls and their solutions (@def:fbck-control-system, @def:fbck-admissible, @def:fbck-solution, @thm:fbck-caratheodory, @prop:fbck-linear, @lem:fbck-gronwall). You also need Hurwitz matrices (@def:fbck-hurwitz) and feedback (@def:fbck-feedback). From Chapter 4 you need stabilization by the linear part (@thm:stbz-linearization).
