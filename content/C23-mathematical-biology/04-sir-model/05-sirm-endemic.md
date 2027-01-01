---
title: Births and an endemic level
---

In the SIR model the susceptible people run out, and the infection dies. Births bring new susceptible people. Can an infection then stay for good, and at which level?

## The model with births

Let people be born at the rate $\mu$ and die at the rate $\mu$, so the population stays constant, and let all newborns be susceptible. With the fractions $S$ and $I$ the model is
$$ S' = \mu - \beta S I - \mu S , \qquad I' = \beta S I - (\gamma + \mu) I , \qquad R_0 = \frac{\beta}{\gamma + \mu} . $$ {#eq:sirm-endemic}
An infected person stays infected for a mean time $1/(\gamma + \mu)$ and infects others at the rate $\beta$, so $R_0$ is again the mean number of cases from one case. The fraction removed is $1 - S - I$. The model lives on the triangle $D = \{ (S, I) : S \ge 0, I \ge 0, S + I \le 1 \}$. The point $(1, 0)$ is an equilibrium without infection. If $R_0 > 1$ there is a second equilibrium,
$$ S^* = \frac{1}{R_0} , \qquad I^* = \frac{\mu (R_0 - 1)}{\beta} , $$ {#eq:sirm-endemic-point}
the **endemic equilibrium**. It lies in $D$, since $I^* = \frac{\mu}{\gamma + \mu} (1 - S^*) < 1 - S^*$.

::: theorem thm:sirm-endemic (Global behaviour of the endemic model) {lean="none: the proof uses LaSalle's invariance principle of N4, which has no Lean form in this handbook"}
Let $\beta, \gamma, \mu > 0$. Every solution of @eq:sirm-endemic that starts in $D$ exists for all $t \ge 0$ and stays in $D$, and $S(t) > 0$ for $t > 0$.

1. If $R_0 \le 1$, every solution that starts in $D$ tends to $(1, 0)$.
2. If $R_0 > 1$, every solution that starts in $D_+ = \{ (S, I) \in D : I > 0 \}$ tends to $(S^*, I^*)$. Every solution that starts with $I = 0$ keeps $I = 0$ and tends to $(1, 0)$.
:::

::: proof
*Invariance.* The right side is a polynomial, so there is a unique maximal solution. On its interval, $I$ solves a linear equation, so $I(t) = I(0) e^{\int_0^t (\beta S - \gamma - \mu)}$. So $I(t) > 0$ if $I(0) > 0$, and $I = 0$ for all $t$ if $I(0) = 0$. Next, $S$ solves $S' = \mu - (\beta I + \mu) S$, so with $m(t) = e^{\int_0^t (\beta I + \mu)}$,
$$ S(t) = \frac{1}{m(t)} \Big( S(0) + \mu \int_0^t m \Big) > 0 \qquad (t > 0) . $$
Let $u = 1 - S - I$. Then $u' = -\mu u + \gamma I \ge -\mu u$ while $I \ge 0$, so $(e^{\mu t} u)' \ge 0$ and $u(t) \ge e^{-\mu t} u(0) \ge 0$. So the solution stays in the compact set $D$, and it exists for all $t \ge 0$ by @thm:exu-blowup.

Along a solution, $I' = (\gamma + \mu) I (R_0 S - 1)$.

1\. Let $R_0 \le 1$, $V(S, I) = I$ and $\Omega = D$. On $D$ we have $S \le 1$, so $\dot V = (\gamma + \mu) I (R_0 S - 1) \le 0$. If $\dot V = 0$ at a point of $D$, then $I = 0$ or $R_0 S = 1$. The second case needs $R_0 = 1$ and $S = 1$, and then $I = 0$ as $S + I \le 1$. So $E = \{ \dot V = 0 \} \cap D$ is the segment $I = 0$, $0 \le S \le 1$. On this segment $S' = \mu(1 - S)$, so $S(t) = 1 - (1 - S(0)) e^{-\mu t}$. If $S(0) < 1$, then $S(t) < 0$ for some $t < 0$, so the orbit through the point does not stay in $E$. The largest invariant subset of $E$ is $M = \{ (1, 0) \}$, and @thm:lyap-lasalle gives part 1.

2\. Let $R_0 > 1$. On $U = (0, \infty)^2$ let
$$ V(S, I) = S - S^* \ln S + I - I^* \ln I . $$
The equilibrium conditions give $\mu = \beta S^* I^* + \mu S^*$ and $\gamma + \mu = \beta S^*$. So $S' = \mu(S^* - S) + \beta(S^* I^* - S I)$ and $I' = \beta I (S - S^*)$. Then
$$ \dot V = \frac{S - S^*}{S} S' + (I - I^*) \beta (S - S^*) = -\frac{\mu (S - S^*)^2}{S} + \beta (S - S^*) \Big( \frac{S^* I^*}{S} - I^* \Big) , $$
and so
$$ \dot V = -(\mu + \beta I^*) \frac{(S - S^*)^2}{S} \le 0 . $$
Let $\boldsymbol\xi \in D_+$, and let $\boldsymbol\xi_1 = \varphi_1(\boldsymbol\xi)$. Then $\boldsymbol\xi_1$ has $S, I > 0$. Let $\Omega = \{ \mathbf{x} \in D : S > 0, I > 0, V(\mathbf{x}) \le V(\boldsymbol\xi_1) \}$. The function $x - c \ln x$ with $c > 0$ is bounded below on $(0, 1]$ and tends to $+\infty$ as $x \to 0$. So $\Omega$ keeps a positive distance from the axes, and it is closed and bounded, hence compact. It is positively invariant, since $D$ is, $S$ and $I$ stay positive, and $V$ does not increase. The set $E$ where $\dot V = 0$ is the part of $\Omega$ on the line $S = S^*$. A solution that stays on this line has $S' = 0$, so $\mu - \beta S^* I - \mu S^* = 0$ and $I = I^*$. So $M = \{ (S^*, I^*) \}$, and @thm:lyap-lasalle gives $\varphi_t(\boldsymbol\xi_1) \to (S^*, I^*)$. A start with $I(0) = 0$ keeps $I = 0$, and then $S \to 1$ as in part 1.
:::

By its title, a paper of Korobeinikov gives Lyapunov functions for the SEIR and SEIS models; we did not open it [@korobeinikov2004]. Up to constants, $V$ is the function @eq:lvco-volterra-function of Section 2.6 for competing species.

## The swings near the endemic level

::: proposition prop:sirm-period (The period of the swings) {lean="none: the eigenvalues are explicit, but the attraction uses the linearization theorem of N4, which has no Lean form in this handbook"}
Let $R_0 > 1$, and let $\omega^2 = \mu(\gamma + \mu)(R_0 - 1) - \mu^2 R_0^2 / 4$. If $\omega^2 > 0$, the Jacobian matrix of @eq:sirm-endemic at $(S^*, I^*)$ has the eigenvalues $-\mu R_0 / 2 \pm i \omega$. The solutions of the linearized system turn around the equilibrium with the period $T = 2\pi/\omega$, and they shrink by the factor $e^{-\mu R_0 t / 2}$. Let $T_0 = 2\pi / \sqrt{\mu(\gamma + \mu)(R_0 - 1)}$. If $\mu \to 0$ while $\gamma$ and $R_0$ stay fixed, then $\omega^2 > 0$ for small $\mu$, and $T / T_0 \to 1$.
:::

::: proof
At $(S^*, I^*)$ we have $\beta I^* = \mu(R_0 - 1)$ and $\beta S^* = \gamma + \mu$. So
$$ J = \begin{pmatrix} -\beta I^* - \mu & -\beta S^* \\ \beta I^* & \beta S^* - \gamma - \mu \end{pmatrix} = \begin{pmatrix} -\mu R_0 & -(\gamma + \mu) \\ \mu (R_0 - 1) & 0 \end{pmatrix} . $$
The trace is $-\mu R_0$ and the determinant is $\mu(\gamma + \mu)(R_0 - 1)$. The eigenvalues are $-\mu R_0/2 \pm \sqrt{\mu^2 R_0^2/4 - \mu(\gamma + \mu)(R_0 - 1)}$, which is $-\mu R_0/2 \pm i\omega$. The real solutions of $\mathbf{y}' = J \mathbf{y}$ are $e^{-\mu R_0 t/2}(\mathbf{a} \cos \omega t + \mathbf{b} \sin \omega t)$ with constant vectors $\mathbf{a}$, $\mathbf{b}$. Finally $\omega^2 / (\mu(\gamma + \mu)(R_0 - 1)) = 1 - \mu R_0^2 / (4(\gamma + \mu)(R_0 - 1))$, which tends to $1$ as $\mu \to 0$.
:::

The proposition is a statement on the linear system. By @thm:lzn-attracting, the solutions of @eq:sirm-endemic near $(S^*, I^*)$ approach it at least as fast as $e^{-\nu t}$, for each $\nu < \mu R_0 / 2$.

::: example ex:sirm-measles (Numbers of the size of measles)
Hethcote gives these numbers. The mean infectious time of measles is about one week, and the mean life in the United States is about 75 years [@hethcote2000, pages 603 and 608]. Estimates of $R_0$ for measles are about 16 [@hethcote2000, page 612]. Take $\gamma = 1/7$ and $\mu = 1/(75 \cdot 365)$ per day, and $R_0 = 16$. Then $S^* = 1/16$, and $\omega^2 = 7.830 \cdot 10^{-5} - 8.5 \cdot 10^{-8}$ per day squared. The period is $T = 710.5$ days, or $1.95$ years, and $T_0$ gives $1.945$ years. The swings shrink by one half in $2 \ln 2 / (\mu R_0)$, which is $6.5$ years. So the model gives swings of about two years that die out over a few decades. It does not explain swings that last.
:::

@fig:sirm-endemic shows a spiral for invented numbers with a short life, where the swings are easy to see.

::: figure fig:sirm-endemic {fig=c23-sirm-endemic panels=2 width=1.0}
The model @eq:sirm-endemic with the invented numbers $\gamma = 1$, $\mu = 0.05$ and $\beta = 4.2$, so $R_0 = 4$, from $S = 0.6$, $I = 0.01$. Panel (a) shows $I$ against $t$, with swings of the period $T = 16.36$ around $I^* = 0.0357$ (dashed). Panel (b) shows the orbit in the plane, a spiral into $(S^*, I^*) = (0.25, 0.0357)$.
:::

::: pitfall pit:sirm-axis (Starts on the axis)
The function $V$ of the proof is not defined where $S = 0$ or $I = 0$. A start with $S = 0$ is harmless, since $S > 0$ at once. A start with $I = 0$ stays without infection, so for $R_0 > 1$ the endemic equilibrium does not attract all of $D$.
:::

::: check chk:sirm-endemic
1. Find $S^*$ and $I^*$ for $\beta = 3$, $\gamma = 1$ and $\mu = 0.5$.
2. Show that $(1, 0)$ is unstable when $R_0 > 1$, from the theorem and from the Jacobian matrix at $(1, 0)$.
3. Why does the proof of part 2 start the set $\Omega$ at $\varphi_1(\boldsymbol\xi)$ and not at $\boldsymbol\xi$?
:::
