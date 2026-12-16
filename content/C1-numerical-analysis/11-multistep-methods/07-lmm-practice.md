---
title: Multistep methods in practice
---

The theory so far uses a fixed step. A program must also start the method, change the step and choose the order. This section describes how codes do this, and then tests fixed step Adams methods on the Kepler problem against the Dormand-Prince pair of @sec:osm-step-control.

## Starting, changing the step and the order

*Starting values.* The values $y_1, \dots, y_{k - 1}$ must have errors $O(h^{p})$ (@thm:lmm-order-convergence). Our programs compute them by the classical Runge-Kutta method. The Kepler runs below use 8 Runge-Kutta substeps for each start step, so that the start errors stay far below the errors of the method. Many codes avoid a second method: they start with the one-step Adams method of order 1 or 2 and a small step, and raise the order and the step as the past values pile up.

*Changing the step.* The past values lie on a grid with the old step. To change $h$, a code interpolates the past values to the new grid, or it uses coefficients that depend on the past step sizes. A third way stores the interpolating polynomial itself by its scaled derivatives $h^{j} y^{(j)}/j!$, the [Nordsieck vector]{.idx}. A change of $h$ then only rescales the entries. Each of these needs care: frequent changes of the step can spoil zero-stability [@hairer1993, Chapter III].

*Changing the order.* Adams methods of all orders use the same past values, so a code can estimate the local error for the orders $p - 1$, $p$ and $p + 1$ with Milne's device. It then takes the order that allows the largest next step. The codes of Gear [@gear1971] and their successors change the step and the order in this way. They start at order 1 and raise the order while the solution is smooth.

## The Kepler problem

A body moves around a fixed centre of attraction:
$$ q'' = -\frac{q}{\lvert q \rvert^{3}} , \qquad q(0) = (1 - e, 0) , \quad q'(0) = \Big( 0, \sqrt{\tfrac{1 + e}{1 - e}} \Big) , $$ {#eq:lmm-kepler}
with $q \in \mathbb{R}^{2}$ and the Euclidean length $\lvert q \rvert$. The orbit is an ellipse with the eccentricity $e$ and the period $2 \pi$. As a first order system it has $d = 4$. The exact solution follows from Kepler's equation, so the error can be measured at each step. Near the closest point, at $q(0)$, the body moves fastest, and a fixed step is too large there before it is too large anywhere else.

@fig:lmm-kepler shows AB4 and the PECE pair of order 4 over 10 periods with $e = 0.5$. With 400 steps per period, the largest error of AB4 grows from $2.8 \cdot 10^{-3}$ in the first period to $1.8 \cdot 10^{-2}$ in the tenth. Most of it is an error in the phase: the body is late or early on the right ellipse. The PECE pair stays between $1.9 \cdot 10^{-4}$ and $1.2 \cdot 10^{-3}$, more than ten times better for twice the evaluations. With 200 steps per period both are poor, and the PECE errors grow fast after the fourth period. Panel (a) shows how the AB4 orbit with 100 steps per period turns slowly about the centre.

::: figure fig:lmm-kepler {fig=c1-lmm-kepler width=0.95}
The Kepler problem with $e = 0.5$ over 10 periods. (a) The orbit of AB4 with 100 steps per period (black) against the exact ellipse (grey); the computed orbit turns slowly. (b) The largest error in each period, on a logarithmic scale, for AB4 and the PECE pair of order 4 with 200 and 400 steps per period. With 400 steps the PECE errors stay below $1.2 \cdot 10^{-3}$, and the AB4 errors grow to $1.8 \cdot 10^{-2}$.
:::

## Multistep against Runge-Kutta

The PECE pair of order $p$ costs two evaluations per step, the Dormand-Prince pair six per accepted step. @fig:lmm-work compares the error over 10 periods with the number of evaluations for PECE pairs of the orders 2, 4 and 6 with fixed steps. It also shows Dormand-Prince with step size control and the tolerances $10^{-5}$ to $10^{-12}$.

With $e = 0.2$ the orbit is close to a circle, and a fixed step suits it. The pair of order 6 reaches the error $10^{-8}$ with about 8,000 evaluations; Dormand-Prince needs more than 15,000. The pair of order 4 is behind Dormand-Prince, whose order is 5. With $e = 0.5$ the speed at the closest point is three times that at the farthest point, and a fixed step must be small enough for the fast part of the orbit. Now Dormand-Prince is the best of the four, since it takes large steps on the slow part. A real Adams code would vary the step and the order and win back much of this loss.

::: figure fig:lmm-work {fig=c1-lmm-work width=0.95}
The largest error over 10 periods of the Kepler problem against the number of evaluations of $f$. Both scales are logarithmic. The lines show the PECE pairs of the orders 2, 4 and 6 with 100 to 3,200 fixed steps per period. DoPri is Dormand-Prince with step size control. (a) Eccentricity 0.2: the pair of order 6 has the lowest line. (b) Eccentricity 0.5: Dormand-Prince is the lowest line.
:::

The figures support the common advice. Adams codes of high order are efficient for smooth problems with an expensive $f$ and a long time interval, like the orbits of the planets, where each evaluation sums the forces of many bodies. Runge-Kutta codes are simpler, start without help, and change the step for free, so they suit problems with sudden changes or cheap $f$. For stiff problems both are slow, and the BDF methods take over. That is the subject of Chapter 12.

::: pitfall pit:lmm-fixed-step
A fixed step multistep method has no way to react to a fast phase of the solution. On the Kepler problem with $e = 0.9$ the speed at the closest point is 19 times the speed at the farthest point. So a step that suits most of the orbit is far too large near the closest point. Use a code with step size control, or at least compare two runs with different steps.
:::

::: check chk:lmm-practice
1. AB4 is run with 400 steps per period on the Kepler problem. How many evaluations of $f$ does it make in 10 periods? And the PECE pair of order 4?
2. Why is it easy for a Runge-Kutta method to change the step, and hard for a multistep method?
3. Why must the starting values of a method of order 6 be computed with care?
:::
