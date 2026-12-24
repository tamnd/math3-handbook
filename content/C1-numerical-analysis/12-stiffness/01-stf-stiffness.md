---
title: What stiffness is
---

Chapter 10 ended with a warning. On the equation @eq:osm-stiff-example, $y' = -50 (y - \cos t)$, explicit Euler with a step a little above $2/50$ produced oscillations that grew without bound, while implicit Euler with a far larger step followed the solution (@fig:osm-implicit). This section explains the warning and shows that it is the normal case for a large class of problems.

## A pull towards a slow solution

Let $y$ and $\tilde{y}$ be two solutions of @eq:osm-stiff-example. Their difference $e = \tilde{y} - y$ solves $e' = -50 e$, so $e(t) = e(0) e^{-50 t}$: every solution is pulled onto one slow solution, close to $\cos t$, within a time of about $0.1$. The values of explicit Euler satisfy the same kind of recursion. With $e_n = \tilde{y}_n - y_n$ for two runs of the method,
$$ e_{n + 1} = e_n + h \, (-50 e_n) = (1 - 50 h) \, e_n . $$ {#eq:stf-euler-factor}
The factor $1 - 50 h$ has size at most 1 only when $h \le 2/50 = 0.04$. For a larger step every error, from the start value, from rounding or from the local error of a step, is multiplied by a number below $-1$ at each step, and it grows. Implicit Euler has the factor $1/(1 + 50 h)$, which lies in $(0, 1)$ for every $h > 0$. Both methods have order 1, and for $h < 0.04$ their errors are of the same size. The difference is stability, not accuracy.

The same happens for a system $y' = f(t, y)$. Two close solutions differ by $e$ with
$$ e' = f(t, y + e) - f(t, y) \approx J(t) \, e , \qquad J(t) = \frac{\partial f}{\partial y} (t, y(t)) , $$ {#eq:stf-linearized}
where $J$ is the [[jacobian-matrix|Jacobian matrix]] of $f$. If $J$ has eigenvalues with large negative real parts, the solutions near $y$ approach it fast, and an explicit method must resolve this fast approach with small steps, even long after it is over.

## Robertson's problem

H. H. Robertson posed a model of three chemical species $A$, $B$ and $C$ with the reactions $A \to B$ at the rate $0.04$, $B + B \to C + B$ at the rate $3 \cdot 10^{7}$ and $B + C \to A + C$ at the rate $10^{4}$ [@robertson1966]. The concentrations satisfy
$$ \begin{aligned} y_1' &= -0.04 \, y_1 + 10^{4} y_2 y_3 , \\ y_2' &= 0.04 \, y_1 - 10^{4} y_2 y_3 - 3 \cdot 10^{7} y_2^{2} , \\ y_3' &= 3 \cdot 10^{7} y_2^{2} , \end{aligned} \qquad y(0) = (1, 0, 0) . $$ {#eq:stf-robertson}
The three right sides add up to 0, so $y_1 + y_2 + y_3 = 1$ for all $t$. The program writes the right side as it stands.

```go file=examples/C1/stiff/stiff.go region=robertson
return []float64{
    -0.04*y[0] + 1e4*y[1]*y[2],
    0.04*y[0] - 1e4*y[1]*y[2] - 3e7*y[1]*y[1],
    3e7 * y[1] * y[1],
}
```

The rate constants range over nine orders of magnitude. The species $B$ is made slowly and destroyed fast, so $y_2$ rises to a small value, $3.65 \cdot 10^{-5}$, which it reaches by $t = 10^{-2}$ and keeps up to $t = 0.1$. After that the slow reaction drives $A$ into $C$, and $y_1$ decays over a time of order $10^{5}$. @fig:stf-robertson (a) shows the three curves on a logarithmic time axis. At $t = 40$ the eigenvalues of the Jacobian are $-3393$, $-0.0214$ and $0$; the zero comes from the conserved sum. The solution changes on the time scale $1/0.0214 \approx 47$, but the eigenvalue $-3393$ limits an explicit method to steps of about $3.3/3393 \approx 10^{-3}$, as @sec:stf-regions shows. Panel (b) shows the effect: on $[0, 40]$ the Dormand-Prince pair at the tolerance $10^{-6}$ needs about $36{,}100$ steps, all near this limit, and the Radau IIA method of @sec:stf-implicit-rk needs 23.

::: figure fig:stf-robertson {fig=c1-stf-robertson width=0.95}
Robertson's problem @eq:stf-robertson. (a) The concentrations $y_1$, $10^{4} y_2$ and $y_3$ for $10^{-5} \le t \le 10^{5}$, logarithmic time axis. (b) The accepted steps on $[0, 40]$ at the relative tolerance $10^{-6}$: 23 steps of Radau IIA (dots) and about $36{,}100$ steps of Dormand-Prince, whose step stays between $10^{-3}$ and $2 \cdot 10^{-3}$.
:::

## The step is set by stability

On the smooth part of a stiff problem the step size control of @sec:osm-step-control behaves in a typical way. The local error estimate is small, so the controller increases $h$. Then $h \lambda$ leaves the stable set for the fastest eigenvalue $\lambda$, the errors in the fast component begin to grow, the estimate becomes large, and the controller reduces $h$ again. The step oscillates near the stability limit, as in @fig:stf-robertson (b), and many steps are rejected. The code still produces a correct answer, since the controller keeps the error small. Only the cost is wrong: in @fig:stf-opening it grows linearly in $\lambda$, while the accuracy that the user asked for needs a fixed number of steps.

## Working definitions

There is no single exact definition of stiffness. The name comes from C. F. Curtiss and J. O. Hirschfelder [@curtiss1952], who found that implicit methods solved certain problems of chemical kinetics far more cheaply than explicit ones. These working definitions are in use.

1. A problem is **stiff** on an interval if explicit methods need steps far smaller than the accuracy of the solution requires, because larger steps are unstable [@hairer1996, Section IV.1].
2. A linear system $y' = J y + g(t)$ with eigenvalues $\lambda_i$ of negative real part is stiff when the stiffness ratio $\max_i \lvert \operatorname{Re} \lambda_i \rvert / \min_i \lvert \operatorname{Re} \lambda_i \rvert$ is large.
3. A problem is stiff when $(t_1 - t_0) \max_i \lvert \operatorname{Re} \lambda_i \rvert$ is large, with the eigenvalues of the Jacobian along the solution.

The first definition is the useful one, but it describes a symptom. The second fails for a scalar equation such as @eq:stf-opening, which has one eigenvalue $-\lambda$ and the ratio 1, and which is still stiff on $[0, 10]$ for $\lambda = 10^{4}$. The third is closer, but the eigenvalues of $J(t)$ do not decide stability by themselves when $J$ changes with $t$ or is far from normal. Stiffness also depends on the interval and on the accuracy that we ask for. On $[0, 10^{-3}]$, the problem @eq:stf-opening with $\lambda = 10^{4}$ is not stiff, since its solution changes fast there if $y(0) \ne 1$, and small steps are needed for accuracy. In practice we call a problem stiff when an implicit method solves it with much less work.

::: check chk:stf-stiffness
1. For which steps $h$ is explicit Euler stable on $y' = -1000 \, (y - \sin t)$? And implicit Euler?
2. Check that the three right sides of @eq:stf-robertson add up to 0.
3. The Jacobian of a problem has the eigenvalues $-1$ and $-10^{6}$ on $[0, 100]$. What step does an explicit method with the stability interval $[-2.8, 0]$ need, and how many steps is that?
:::
