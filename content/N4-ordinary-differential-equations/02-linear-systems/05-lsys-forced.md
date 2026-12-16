---
title: Forced systems
---

A force that acts from outside adds a term $\mathbf{b}(t)$ to the system. By @sec:lsys-systems we need only one particular solution of $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$, and Chapter 1's method for one linear equation gives it. There, the solution of $x' = ax + b(t)$ came from the integrating factor $e^{-at}$. For systems the factor is the matrix $e^{-tA}$.

## Variation of constants

::: theorem thm:lsys-variation-constants (Variation of constants)
Let $A$ be a real $n \times n$ matrix, let $\mathbf{b}$ be continuous on an interval $J$, and let $t_0 \in J$ and $\mathbf{x}_0 \in \mathbb{R}^n$. The only solution of $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ on $J$ with $\mathbf{x}(t_0) = \mathbf{x}_0$ is
$$ \mathbf{x}(t) = e^{(t - t_0)A}\mathbf{x}_0 + \int_{t_0}^{t} e^{(t - s)A}\mathbf{b}(s) \, ds . $$ {#eq:lsys-variation}
:::

::: proof
The integral of a vector function is taken entry by entry. Let $\mathbf{x}$ be any solution and put $\mathbf{z}(t) = e^{-tA}\mathbf{x}(t)$. By the product rule and @prop:lsys-exp-derivative,
$$ \mathbf{z}'(t) = -Ae^{-tA}\mathbf{x}(t) + e^{-tA}\big(A\mathbf{x}(t) + \mathbf{b}(t)\big) = e^{-tA}\mathbf{b}(t) . $$
The right side is continuous, so by the fundamental theorem of calculus, entry by entry, $\mathbf{z}(t) = \mathbf{z}(t_0) + \int_{t_0}^{t} e^{-sA}\mathbf{b}(s) \, ds$. Multiply by $e^{tA}$, use $\mathbf{z}(t_0) = e^{-t_0 A}\mathbf{x}_0$ and @eq:lsys-group, and move the constant matrix $e^{tA}$ inside the integral: this is @eq:lsys-variation. So every solution has this form. Conversely, the function @eq:lsys-variation has $e^{-tA}\mathbf{x}(t) = e^{-t_0 A}\mathbf{x}_0 + \int_{t_0}^{t} e^{-sA}\mathbf{b}(s) \, ds$, whose derivative is $e^{-tA}\mathbf{b}(t)$; reading the computation above backward shows that $\mathbf{x}$ is a solution.
:::

The name comes from another way to find the formula. The solutions of the homogeneous system are $e^{tA}\mathbf{c}$ with a constant vector $\mathbf{c}$. Try $\mathbf{x}(t) = e^{tA}\mathbf{c}(t)$ with a vector $\mathbf{c}$ that varies. Then $\mathbf{x}' = A\mathbf{x} + e^{tA}\mathbf{c}'$, and $\mathbf{x}$ is a solution exactly when $\mathbf{c}' = e^{-tA}\mathbf{b}$. This is the method of **variation of constants**, and @eq:lsys-variation is its result. Chapter 5 uses the same idea for variable coefficients.

The formula has a reading as a sum of responses. Over a short time interval $[s, s + ds]$ the force adds the small vector $\mathbf{b}(s) \, ds$ to the state. After that the system runs freely, and by the time $t$ this small push has become $e^{(t - s)A}\mathbf{b}(s) \, ds$. The solution adds up the free motion from $\mathbf{x}_0$ and the effects of all the pushes.

## The response to a step

Let the force be a constant vector $\mathbf{b}$ from the time $0$ on, and let $A$ be invertible. Then the integral in @eq:lsys-variation with $t_0 = 0$ is
$$ \int_0^t e^{(t - s)A}\mathbf{b} \, ds = \int_0^t e^{uA} \, du \ \mathbf{b} = A^{-1}(e^{tA} - I)\mathbf{b} , $$
because the derivative of $A^{-1}e^{uA}$ is $e^{uA}$. So
$$ \mathbf{x}(t) = e^{tA}(\mathbf{x}_0 + A^{-1}\mathbf{b}) - A^{-1}\mathbf{b} . $$ {#eq:lsys-step}
The constant $\mathbf{x}_\ast = -A^{-1}\mathbf{b}$ is the equilibrium of the forced system, where $A\mathbf{x}_\ast + \mathbf{b} = \mathbf{0}$, and @eq:lsys-step says that $\mathbf{x} - \mathbf{x}_\ast$ solves the free system. If all eigenvalues of $A$ have negative real parts, then $e^{tA} \to 0$ and every solution tends to the new equilibrium. For a spring pulled by a constant force $f$, the equilibrium is the stretched position $y = f/k$, and the mass settles there, after some swings if the friction is small. @sec:lsys-laplace computes this response again for a circuit.

## Periodic forces

Now let the force be periodic, $\mathbf{b}(t) = \cos(\omega t)\mathbf{c}$ with a real vector $\mathbf{c}$ and $\omega > 0$. It is easier to work with $e^{i\omega t}\mathbf{c}$, whose real part is $\mathbf{b}$, and to look for a solution of the same form, $\mathbf{x}(t) = e^{i\omega t}\mathbf{p}$ with a complex vector $\mathbf{p}$. Since $\mathbf{x}' = i\omega e^{i\omega t}\mathbf{p}$, this is a solution of $\mathbf{x}' = A\mathbf{x} + e^{i\omega t}\mathbf{c}$ exactly when
$$ (i\omega I - A)\mathbf{p} = \mathbf{c} . $$
If $i\omega$ is not an eigenvalue of $A$, the matrix $i\omega I - A$ is invertible, and $\mathbf{p} = (i\omega I - A)^{-1}\mathbf{c}$. The real part of a complex solution of a real system is a real solution, with the real part of the force. So:

::: proposition prop:lsys-periodic (The periodic response)
If no eigenvalue of $A$ has the form $ik\omega$ with an integer $k$, then $\mathbf{x}' = A\mathbf{x} + \cos(\omega t)\mathbf{c}$ has exactly one solution of period $2\pi/\omega$, namely
$$ \mathbf{x}_p(t) = \operatorname{Re}\big( e^{i\omega t}(i\omega I - A)^{-1}\mathbf{c} \big) . $$ {#eq:lsys-periodic}
If all eigenvalues of $A$ have negative real parts, every solution approaches $\mathbf{x}_p$ as $t \to \infty$.
:::

::: proof
We showed that $\mathbf{x}_p$ is a solution, and it has the period $2\pi/\omega$. Any other solution is $\mathbf{x}_p + e^{tA}\mathbf{y}_0$. If it is periodic with the same period, then so is the difference $e^{tA}\mathbf{y}_0$, and $e^{(2\pi/\omega)A}\mathbf{y}_0 = \mathbf{y}_0$. Then $\mathbf{y}_0$ is zero or an eigenvector of $e^{(2\pi/\omega)A}$ with the eigenvalue $1$. The eigenvalues of $e^{TA}$ are the numbers $e^{T\lambda}$ for the eigenvalues $\lambda$ of $A$, since $e^{TJ}$ is triangular with these numbers on the diagonal for the Jordan form $J$ of $A$. With $T = 2\pi/\omega$, $e^{T\lambda} = 1$ means $\lambda = ik\omega$ for an integer $k$, which we excluded. So $\mathbf{y}_0 = \mathbf{0}$. For the last statement, $e^{tA}\mathbf{y}_0 \to \mathbf{0}$ when all eigenvalues have negative real parts, by @eq:lsys-jordan-exp.
:::

The formula @eq:lsys-periodic needs only that $i\omega$ is not an eigenvalue. The stronger condition serves the uniqueness: if $A$ has the eigenvalue $0$, for example, a constant solution of the free system can be added to $\mathbf{x}_p$.

When the system is stable, the solution thus splits into a [transient]{.idx}, the part $e^{tA}\mathbf{y}_0$ that dies out, and the [steady state]{.idx} $\mathbf{x}_p$ that the force keeps alive. The steady state does not depend on the initial value. After a long time the system forgets where it started and follows the force, at the frequency of the force, not at its own. @fig:lsys-forced shows this for a damped spring.

::: figure fig:lsys-forced {fig=n4-lsys-forced width=0.9}
The damped spring $y'' + 0.4y' + y = \cos 1.5t$ with $y(0) = 2$ and $y'(0) = 0$ (solid), and its steady state (dashed, accent). The difference, the transient, decays like $e^{-0.2t}$, and after $t \approx 25$ the solution follows the steady state, with the period $2\pi/1.5$ of the force.
:::

::: example ex:lsys-forced-spring (The steady state of a spring)
For $y'' + cy' + \omega_0^2 y = \cos \omega t$ we can skip the system and look for $y = \operatorname{Re}(Ye^{i\omega t})$ with a complex number $Y$. Substitution gives $(-\omega^2 + ic\omega + \omega_0^2)Y = 1$, so
$$ Y = \frac{1}{\omega_0^2 - \omega^2 + ic\omega}, \qquad |Y| = \frac{1}{\sqrt{(\omega_0^2 - \omega^2)^2 + c^2\omega^2}} . $$ {#eq:lsys-amplitude}
The steady state is $|Y|\cos(\omega t - \varphi)$, with the phase lag $\varphi$, the argument of $\omega_0^2 - \omega^2 + ic\omega$. For @fig:lsys-forced, $\omega_0 = 1$, $c = 0.4$ and $\omega = 1.5$ give $|Y| = 1/\sqrt{1.5625 + 0.36} = 0.721$. The amplitude @eq:lsys-amplitude is the subject of @sec:lsys-order-n.
:::

::: check chk:lsys-forced
1. Solve $x' = -x + 1$ with $x(0) = 0$ by @eq:lsys-variation, and compare with Chapter 1.
2. For $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$ with constant $\mathbf{b}$ and $A$ stable, what is the limit of $\mathbf{x}(t)$?
3. Why does @prop:lsys-periodic exclude the case that $i\omega$ is an eigenvalue? Give an example with $n = 2$ where no periodic solution exists.
:::
