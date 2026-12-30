---
title: A broom on a hand
---

Stand a broom of length $\ell = 1$ m on your hand. Take its mass as a point at the top, and let $\theta$ be its angle from the vertical. While the hand is at rest and $\theta$ is small, the angle obeys
$$ \theta'' = \lambda^2 \theta , \qquad \lambda = \sqrt{g / \ell} , \quad g = 9.81 \text{ m/s}^2 . $$ {#eq:fbck-broom}
Here $\lambda = 3.132$ per second. From $\theta(0) = \theta_0$ and $\theta'(0) = 0$ the solution is $\theta(t) = \theta_0 \cosh \lambda t$. Once the fall has begun, $\cosh \lambda t$ is close to $\frac12 e^{\lambda t}$, so the angle is multiplied by $e$ in each $1 / \lambda = 0.319$ s.

## How fast an error grows

An error of $\theta_0 = 0.001$ rad, one millimetre at the top, reaches $1$ rad when $\cosh \lambda t = 1000$, that is at
$$ t = \frac{\operatorname{arccosh} 1000}{\lambda} = \frac{7.601}{3.132} \text{ s} = 2.43 \text{ s} . $$
For a pencil of $\ell = 0.15$ m we get $\lambda = 8.087$ per second and $t = 0.94$ s. A short stick falls faster, so it is harder to hold. @fig:fbck-broom shows both angles on a logarithmic scale. There $\ln \theta$ soon follows a straight line of the slope $\lambda$.

::: figure fig:fbck-broom {fig=c24-fbck-broom}
The angle $\theta(t) = 0.001 \cosh \lambda t$ of a broom of $1$ m and of a pencil of $0.15$ m, with the hand at rest, on a logarithmic scale. The pencil reaches $1$ rad at $0.94$ s and the broom at $2.43$ s.
:::

The angle $1$ rad lies outside the range of @eq:fbck-broom. The full pendulum $\theta'' = \lambda^2 \sin \theta$ falls a little slower, but a numerical solution gives $2.434$ s and $0.943$ s, the same times to two decimals.

## Why a plan made in advance fails

Let the hand move with the acceleration $a(t)$ to the side. For small angles the broom then obeys $\theta'' = \lambda^2 \theta - a / \ell$. Suppose that we compute a motion $a(t)$ in advance for the start $\theta_0$ that we believe. If the true start is $\theta_0 + \delta$, the difference $e$ of the two angles solves $e'' = \lambda^2 e$, whatever $a$ is. So $e(t) = \delta \cosh \lambda t$, and after $2.43$ s an error of $\delta = 0.001$ rad in our belief has grown to $1$ rad. No plan that ignores the broom during the motion can hold it.

A child holds the broom because it looks at it. Let the hand use the angle and its rate, with $a = \ell \bigl( (\lambda^2 + 4) \theta + 4 \theta' \bigr)$. Then
$$ \theta'' + 4 \theta' + 4 \theta = 0 , $$
with the double root $-2$, and $\theta(t) = \theta_0 (1 + 2 t) e^{-2 t}$ for $\theta'(0) = 0$. Now the same error $\delta$ decays like $(1 + 2t) e^{-2t}$, for each start. This is feedback: the control is a function of the state that we measure.

The rate matters. With only the term $a = \ell (\lambda^2 + 4) \theta$ we get $\theta'' = -4 \theta$ and $\theta(t) = \theta_0 \cos 2 t$. The broom swings for ever and never settles, and each disturbance adds to the swing. With $a = \ell k \theta$ and $k < \lambda^2$ the root $\sqrt{\lambda^2 - k}$ is positive, and the broom falls.

This chapter asks what looking gives, and how much of it is enough. Section 1.2 makes "system", "control" and "solution" exact, and Section 1.3 shows how the end of a motion depends on the control. Sections 1.4 and 1.5 bring linear models and feedback laws, and Section 1.6 decides when all roots lie in the left half plane. Section 1.7 shows two things that no controller can do, and Section 1.8 lists the questions of the book.

::: check chk:fbck-opening
1. Find $1 / \lambda$ and the time from $0.001$ rad to $1$ rad for a stick of $\ell = 2$ m.
2. With $a = \ell \bigl( (\lambda^2 + 1) \theta + 2 \theta' \bigr)$, solve the closed loop for $\theta(0) = \theta_0$ and $\theta'(0) = 0$.
3. Why does the error $e$ of a plan made in advance not depend on $a$?
:::
