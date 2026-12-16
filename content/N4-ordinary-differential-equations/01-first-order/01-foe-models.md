---
title: Equations as models
---

A [[differential-equation]] connects an unknown function with its derivatives. Its [order]{.idx} is the order of the highest derivative in it. This chapter treats equations of first order in the normal form
$$ y' = f(t, y) , $$ {#eq:foe-normal-form}
where $f$ is a continuous function on an open set $U$ of the plane (@def:ode-first-order). A solution is a differentiable function $y$ on an interval $J$ with $(t, y(t)) \in U$ and $y'(t) = f(t, y(t))$ for all $t \in J$. The variable $t$ is often time. An [[initial-value-problem]] adds a condition $y(t_0) = y_0$ (@def:solution-ivp). In N1 the theorem of Picard and Lindelöf gave exactly one solution near $t_0$ when $f$ satisfies a [[lipschitz-condition]] in $y$ (@thm:picard-lindelof). Chapter 3 extends this to systems and finds the longest interval on which the solution exists.

A formula with a free constant $C$ that gives a solution for each value of $C$ is a [general solution]{.idx}. A solution for one value of $C$ is a [particular solution]{.idx}. The two methods of N1 give general solutions. A [[separable-equation]] $y' = g(t) h(y)$ is solved by $\int dy/h(y) = \int g(t) \, dt$ (@prop:ode-separable). A [[linear-differential-equation]] $y' + a(t) y = b(t)$ is solved with the [[integrating-factor]] $e^{A(t)}$, where $A' = a$ (@thm:linear-first-order):
$$ y(t) = e^{-A(t)} \Big( C + \int e^{A(s)} b(s) \, ds \Big) . $$ {#eq:foe-linear-solution}
This section sets up four models of first order. The first three are linear or separable, so these formulas solve them.

## Cooling

A cup of coffee at the temperature $T$ stands in a room at the temperature $A$. The law of cooling of Newton says that the temperature changes at a rate proportional to the difference $T - A$:
$$ T' = -k (T - A) , \qquad k > 0 . $$ {#eq:foe-cooling}
The equation is linear and separable. With $u = T - A$ it is $u' = -ku$, so $u = u_0 e^{-kt}$ (@thm:exp-ode-unique), and
$$ T(t) = A + (T_0 - A) e^{-kt} . $$
Each solution approaches the room temperature, from above or from below, as in @fig:foe-cooling. The constant $A$ is the only constant solution.

::: example ex:foe-coffee (A cup of coffee)
The coffee is at $90^\circ$ in a room at $20^\circ$, and after $5$ minutes it is at $70^\circ$. Then $50 = 70 e^{-5k}$, so $k = \tfrac15 \ln 1.4 = 0.0673$ per minute. The coffee reaches $40^\circ$ when $20 = 70 e^{-kt}$, that is, at $t = \ln 3.5 / k = 18.6$ minutes. The constant $k$ came from two measurements, and the model then predicts all later temperatures.
:::

::: figure fig:foe-cooling {fig=n4-foe-cooling width=0.8}
Newton's law of cooling @eq:foe-cooling with $A = 20$ and $k = 0.0673$, for the initial temperatures $90$, $50$ and $5$. The dashed line $T = 20$ is the constant solution. The point marks the time when the coffee of @ex:foe-coffee reaches $40^\circ$.
:::

## Mixing

A tank holds $100$ litres of water with $x(t)$ kilograms of salt in it. Brine with $0.2$ kilograms of salt in each litre flows in at $5$ litres a minute, and the well-mixed liquid flows out at the same rate. Salt enters at the rate $5 \cdot 0.2 = 1$ kilogram a minute. It leaves at the rate $5 \cdot x/100$, since each litre of the tank holds $x/100$ kilograms. So
$$ x' = 1 - \frac{x}{20} . $$
This is a law of cooling with $k = 1/20$ and $A = 20$. From $x(0) = 0$ the solution is $x(t) = 20 (1 - e^{-t/20})$. The amount of salt approaches $20$ kilograms, the amount at the concentration of the inflow, and reaches half of it at $t = 20 \ln 2 = 13.9$ minutes. If the outflow is slower than the inflow, say $4$ litres a minute, the volume $V(t) = 100 + t$ grows, and the equation has the coefficient $4/V(t)$ in place of $1/20$. It is then linear with a variable coefficient, and @eq:foe-linear-solution still solves it (@exr:foe-classify).

## Falling with drag

A body of mass $m$ falls through air. Gravity pulls it down with the force $mg$, and at high speed the air pushes back with a force $cv^2$, where $v$ is the speed downward. Newton's second law gives
$$ m v' = mg - c v^2 , \qquad\text{or}\qquad v' = g \Big( 1 - \frac{v^2}{v_T^2} \Big), \quad v_T = \sqrt{mg/c} . $$ {#eq:foe-drag}
The equation is separable, and not linear. For $0 \le v < v_T$, partial fractions give
$$ \int \frac{dv}{1 - v^2/v_T^2} = \frac{v_T}{2} \ln \frac{v_T + v}{v_T - v} = g t + C . $$
From $v(0) = 0$ we get $C = 0$, and solving for $v$ gives
$$ v(t) = v_T \tanh \frac{g t}{v_T} . $$
The check is direct: $v' = g \, (1 - \tanh^2(gt/v_T)) = g (1 - v^2/v_T^2)$. The speed increases to the [terminal velocity]{.idx} $v_T$ and never reaches it. The constant $v_T$ is again a constant solution. A constant solution of this kind is an equilibrium, and @sec:foe-phase-line studies equilibria in general.

## Growth of a population

A population of size $y$ with births and deaths in proportion to its size grows by $y' = ry$. With limited food the rate falls as the population grows, and the simplest model is the [[logistic-equation]]
$$ y' = r y \Big( 1 - \frac{y}{K} \Big) , $$ {#eq:foe-logistic}
with the growth rate $r > 0$ and the capacity $K > 0$ (@eq:ode-logistic). N1 solved it by separation of variables: the solution with $y(0) = y_0 > 0$ is $y(t) = K / \big(1 + (K/y_0 - 1) e^{-rt}\big)$ (@eq:ode-logistic-solution). @sec:foe-substitutions solves it a second time as a Bernoulli equation, and @sec:foe-phase-line reads its behaviour without a formula.

## What the formulas hide

A general solution can miss solutions. For $y' = y^2$ separation of variables gives $y = 1/(C - t)$, and no value of $C$ gives the solution $y = 0$. A general solution can also hide the interval of existence. The solution $1/(C - t)$ is a solution on $(-\infty, C)$ and, as a different solution, on $(C, \infty)$. A solution is always a function on one interval, and Chapter 3 makes this precise with the maximal solution.

::: pitfall pit:foe-general-solution (A formula is not the set of all solutions)
A general solution with one constant need not contain all solutions. Check the constant solutions $y = c$ with $f(t, c) = 0$ for all $t$ separately, and give each solution with its interval. Under a Lipschitz condition each solution is fixed by one value (@thm:picard-lindelof). So a formula that takes each initial value $y(t_0)$ exactly once, for a fixed $t_0$, does give all solutions near $t_0$.
:::

The four models share a form. The rate of change is a sum of a gain and a loss, and each depends on the present state. Only the falling body and the population need a nonlinear $f$. Most models of interest are nonlinear, and the rest of the chapter gives the methods for them.

::: check chk:foe-models
1. Which of the four models are linear, and which are separable?
2. In the model of the falling body, find $v(t)$ when the body starts with the speed $v(0) = 2 v_T$. Does the speed reach $v_T$?
3. Water at $10^\circ$ is put in an oven at $200^\circ$ and is at $50^\circ$ after $4$ minutes. Use the law of cooling to find its temperature after $8$ minutes.
:::
