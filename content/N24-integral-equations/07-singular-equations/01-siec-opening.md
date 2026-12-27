---
title: The thin wing
---

A long flat plate cuts the plane of the drawing in the segment from $-1$ to 1 on the $x$-axis. Air comes from the left with the speed $U$, and the direction of the stream makes a small angle $\alpha$ with the plate. So far away from the plate the velocity is $U(\cos\alpha, \sin\alpha)$, and for small $\alpha$ we take $U(1, \alpha)$. The air cannot go through the plate, so it must flow around it. We look for the flow and for the force on the plate.

The model has no viscosity. In such a flow the air can have one tangential velocity above the plate and another one below. The jump is like a layer of small vortices that lie side by side on the plate, a *vortex sheet* (@fig:siec-wing). Let $\gamma(t) \, dt$ be the strength of the vortices between $t$ and $t + dt$, positive if they turn clockwise. A clockwise vortex of strength $\kappa$ makes the air move on circles around it with the speed $\frac{\kappa}{2\pi r}$ at the distance $r$. So at a point $x$ of the plate to the right of $t$ the vortices at $t$ push the air down, with the speed $\frac{\gamma(t) \, dt}{2\pi (x - t)}$. For $x$ to the left of $t$ they push it up, and the same formula holds with its sign.

At the plate the velocity must be horizontal. The stream has the vertical part $\alpha U$, and the vortices must cancel it:
$$ \frac{1}{2\pi} \operatorname{PV} \int_{-1}^1 \frac{\gamma(t)}{x - t} \, dt = \alpha U \qquad (-1 < x < 1) . $$ {#eq:siec-airfoil}
This is the **airfoil equation** of the plate. The principal value has a reason in physics: the vortices close to $x$ on both sides push the air at $x$ with the same force in opposite directions.

::: figure fig:siec-wing {fig=n24-siec-wing width=0.95}
Left: the lines of the flow around the plate for the first solution of @ex:siec-plate and $\alpha = 0.2$. Right: the vortex sheet that makes this flow. The area of a circle shows the strength $\gamma$, which is large at the front edge and 0 at the rear edge.
:::

::: example ex:siec-plate (Two solutions)
We know two principal values from Section 6.8: by @eq:plem-inverse-root
$$ \operatorname{PV} \int_{-1}^1 \frac{1}{\sqrt{1 - t^2}} \cdot \frac{dt}{t - x} = 0 , \qquad \operatorname{PV} \int_{-1}^1 \frac{t}{\sqrt{1 - t^2}} \cdot \frac{dt}{t - x} = \int_{-1}^1 \frac{dt}{\sqrt{1 - t^2}} = \pi , $$ {#eq:siec-two-integrals}
where the second one follows from the first and $\frac{t}{t - x} = 1 + \frac{x}{t - x}$. So for all numbers $A$ and $C$ the function $\gamma(t) = \frac{A t + C}{\sqrt{1 - t^2}}$ gives $\frac{1}{2\pi} \operatorname{PV} \int \frac{\gamma(t)}{x - t} \, dt = -\frac A2$. Hence @eq:siec-airfoil holds for $A = -2\alpha U$ and each $C$. For $C = 2\alpha U$ and for $C = 0$ we get
$$ \gamma_1(x) = 2\alpha U \sqrt{\frac{1 - x}{1 + x}} , \qquad \gamma_2(x) = -2\alpha U \, \frac{x}{\sqrt{1 - x^2}} . $$ {#eq:siec-plate-solutions}
:::

Which solution does nature choose? The mathematics of @eq:siec-airfoil does not decide this, so we need one more fact. In experiments the air leaves the sharp rear edge smoothly, and the speed there is finite. This rule is the *Kutta condition*. The function $\frac{A t + C}{\sqrt{1 - t^2}}$ is bounded near $x = 1$ only for $C = -A$, so the condition picks $\gamma_1$. At the front edge $\gamma_1$ is not bounded. A real wing is round there, and the linear model is false near this point.

## The lift

The *circulation* of the flow around the plate is the sum of all vortices,
$$ \int_{-1}^1 \gamma_1(x) \, dx = 2\alpha U \int_{-1}^1 \frac{1 - x}{\sqrt{1 - x^2}} \, dx = 2\pi \alpha U . $$ {#eq:siec-circulation}
By the law of Kutta and Joukowski, a fact of physics that we take without proof, the lift on a piece of the wing with the length 1 is $\rho U$ times the circulation. Here $\rho$ is the density of the air. Engineers divide the lift by $\frac12 \rho U^2$ and by the width of the wing, which is 2 here. This number is the *lift coefficient*
$$ C_L = \frac{\rho U \cdot 2\pi\alpha U}{\frac12 \rho U^2 \cdot 2} = 2\pi\alpha . $$ {#eq:siec-lift}
For $\alpha = 5^\circ = 0.0873$ it is $0.548$. The number $2\pi$ does not depend on the size of the plate or on the speed. The formula holds only for small $\alpha$. At larger angles the air no longer follows the upper side of the plate, and the model is false. For the theory of wings see [@glauert1983].

The solution $\gamma_2$ is odd, so its circulation is 0, and it gives no lift. Without the condition at the rear edge the model has no answer to our question.

## What we have to understand

The equation @eq:siec-airfoil raises three questions.

1. *Which functions are allowed?* The solutions are not bounded, and $\gamma_1$ is not square-integrable near $-1$.
2. *How many solutions are there?* We have found a family with one parameter $C$. Are there others?
3. *Is there a solution for each right side?* For a curved wing the right side is a function of $x$.

On a closed curve the answers are easier, because there are no ends, and $S^2 = I$ is available. We start there. The answers for @eq:siec-airfoil follow in Section 7.5. There we also find the lift of curved wings.

::: check chk:siec-opening
1. Which $C$ in @ex:siec-plate gives a solution that is bounded near the front edge $x = -1$? What is its lift coefficient?
2. Is there a solution of the form $\frac{At + C}{\sqrt{1 - t^2}}$ that is bounded at both edges?
3. What happens to the solutions and to $C_L$ if the plate has the width $2h$ in place of 2?
:::
