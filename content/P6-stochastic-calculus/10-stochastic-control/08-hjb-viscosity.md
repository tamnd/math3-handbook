---
title: "Viscosity solutions"
---

A value function need not be smooth. Steer the point $X_s = x + \int_0^s u_r \, dr$, with $\lvert u \rvert \le 1$, out of the interval $(-1, 1)$ as fast as possible. Every control has $\lvert X_s - x \rvert \le s$, so the exit takes at least the time $1 - \lvert x \rvert$, and the control $u = \operatorname{sgn}(x)$ (with $u = 1$ at $x = 0$) attains it. So the least exit time is
$$ v(x) = 1 - \lvert x \rvert , $$
which has a corner at $0$. The dynamic programming principle with the running cost $1$, $v(x) = \inf_u (h + v(X_h))$ for small $h$, leads formally to $\min_{\lvert u \rvert \le 1} u v'(x) + 1 = 0$, that is,
$$ \lvert v'(x) \rvert - 1 = 0 \quad \text{on } (-1, 1) , \qquad v(\pm 1) = 0 . $$ {#eq:hjb-eikonal}
The function $1 - \lvert x \rvert$ satisfies the equation except at $0$. So do many others, such as $\lvert x \rvert - 1$ and every zigzag function with the slopes $\pm 1$ and the value $0$ at $\pm 1$. No $C^1$ function solves it at every point: its derivative would be continuous with values in $\{-1, 1\}$, hence constant, and a linear function with the slope $\pm 1$ cannot vanish at both ends. Chapter N9 meets the same problem for the eikonal equation (@ex:phj-zigzag). A notion of solution that picks out the value must allow corners, but not all corners. The idea of Crandall and Lions [@crandalllions1983] is to test the function with smooth functions that touch it.

Let $O \subseteq \mathbb{R}^N$ be open, and let $\mathbb{S}^N$ be the set of symmetric $N \times N$ matrices, ordered by $A \le A'$ when $A' - A$ is positive semidefinite. Let $F : O \times \mathbb{R} \times \mathbb{R}^N \times \mathbb{S}^N \to \mathbb{R}$ be continuous and *degenerate elliptic*: $F(z, s, p, A) \le F(z, s, p, A')$ whenever $A \ge A'$. The equation is $F(z, w, Dw, D^2 w) = 0$.

::: definition def:hjb-viscosity-solution (Viscosity solution)
A continuous function $w : O \to \mathbb{R}$ is a *viscosity subsolution* of $F = 0$ if, for every $z_0 \in O$ and every $\varphi \in C^2(O)$ such that $w - \varphi$ has a local maximum at $z_0$,
$$ F\big( z_0, w(z_0), D\varphi(z_0), D^2 \varphi(z_0) \big) \le 0 . $$
It is a *viscosity supersolution* if, for every $z_0$ and $\varphi$ such that $w - \varphi$ has a local minimum at $z_0$, the same expression is $\ge 0$. A **viscosity solution** is a function that is both.
:::

Adding a constant to $\varphi$ changes nothing, so we may take $\varphi(z_0) = w(z_0)$. Then $w - \varphi$ has a local maximum at $z_0$ when the graph of $\varphi$ touches the graph of $w$ from above at $z_0$. The derivatives of $w$, which may not exist, are replaced by those of the test function.

The sign of $F$ matters: $w$ may solve $F = 0$ but not $-F = 0$. The equation @eq:hjb-hjb is written with the sign that makes it degenerate elliptic: with $z = (t, x)$, $N = n + 1$ and the Hamiltonian $H$ of Section 10.3,
$$ -\partial_t w - H(x, \nabla w, D^2 w) = 0 . $$ {#eq:hjb-hjb-viscosity}
Here $F(z, s, p, A) = -p_0 - H(x, p', A')$, where $p_0$ is the component of $p$ in the time, $p'$ the rest, and $A'$ the block of $A$ in the space variables. The trace $\operatorname{tr}(\sigma \sigma^{\top} A')$ grows with $A'$, so $H$ grows with $A'$, and $F$ is degenerate elliptic. Under @eq:hjb-bounded, $H$ is continuous, since $U$ is compact. Since this $F$ does not use the second derivatives in the time, for @eq:hjb-hjb-viscosity we take the test functions in $C^{1, 2}((0, T) \times \mathbb{R}^n)$; the definition is otherwise the same. For the exit problem, the same rule gives $F(x, s, p) = -\min_{\lvert u \rvert \le 1} u p - 1 = \lvert p \rvert - 1$, which is @eq:hjb-eikonal.

::: proposition prop:hjb-consistency (Classical solutions are viscosity solutions)
Let $w \in C^2(O)$ satisfy $F(z, w(z), Dw(z), D^2 w(z)) = 0$ for all $z \in O$. Then $w$ is a viscosity solution. The same holds for @eq:hjb-hjb-viscosity on $(0, T) \times \mathbb{R}^n$, with $w$ and the test functions in $C^{1, 2}$.
:::

::: proof
Let $w - \varphi$ have a local maximum at $z_0$. The function $w - \varphi$ is $C^2$, so $Dw(z_0) = D\varphi(z_0)$ and $D^2 w(z_0) - D^2 \varphi(z_0) \le 0$, by the conditions of the first and the second order for a maximum. So $D^2 \varphi(z_0) \ge D^2 w(z_0)$, and degenerate ellipticity gives
$$ F\big( z_0, w(z_0), D\varphi(z_0), D^2 \varphi(z_0) \big) \le F\big( z_0, w(z_0), Dw(z_0), D^2 w(z_0) \big) = 0 . $$
At a local minimum the inequalities are reversed. For @eq:hjb-hjb-viscosity, let $w - \varphi$ have a local maximum at $(t_0, x_0)$. The function $s \mapsto (w - \varphi)(s, x_0)$ is $C^1$ with a local maximum at $t_0$, so $\partial_t w = \partial_t \varphi$ there, and $x \mapsto (w - \varphi)(t_0, x)$ is $C^2$ with a local maximum at $x_0$, so $\nabla w = \nabla \varphi$ and $D^2 w \le D^2 \varphi$ there. Since $H$ grows with its matrix argument, $F$ at the derivatives of $\varphi$ is at most $F$ at those of $w$, which is $0$.
:::

Conversely, a viscosity solution that is $C^{1, 2}$ is a classical solution (@exr:hjb-classical). So the new notion extends the old one.

::: example ex:hjb-kink (A corner that passes and a corner that fails)
The function $w(x) = 1 - \lvert x \rvert$ is a viscosity solution of $\lvert w' \rvert - 1 = 0$ on $(-1, 1)$. Away from $0$ it is smooth and solves the equation, so the proof of @prop:hjb-consistency applies near such points. At $0$, let $\varphi \in C^2$ with $w - \varphi$ having a local maximum at $0$ and $\varphi(0) = w(0) = 1$. Then $-\lvert x \rvert \le \varphi(x) - \varphi(0)$ near $0$. Dividing by $x > 0$ and by $x < 0$ and letting $x \to 0$ gives $-1 \le \varphi'(0) \le 1$. So $\lvert \varphi'(0) \rvert - 1 \le 0$, as a subsolution needs. If $w - \varphi$ had a local minimum at $0$, the same steps would give $\varphi'(0) \le -1$ and $\varphi'(0) \ge 1$, which is impossible. So no test function touches from below at $0$, and the condition for a supersolution holds there with nothing to check.

The function $\lvert x \rvert - 1$ solves the equation away from $0$ as well, but it is not a viscosity solution. The test function $\varphi(x) = -1 - x^2$ touches it from below at $0$, since $(\lvert x \rvert - 1) - \varphi(x) = \lvert x \rvert + x^2 \ge 0$, and $\lvert \varphi'(0) \rvert - 1 = -1 < 0$.
:::

@fig:hjb-viscosity shows both cases. A corner that points up, like the peak of $1 - \lvert x \rvert$, can be touched from above by functions of many slopes, and none touches it from below. A corner that points down, like the bottom of $\lvert x \rvert - 1$, can be touched from below by functions of many slopes, and the equation fails for them.

::: figure fig:hjb-viscosity {fig=p6-hjb-viscosity width=0.95 panels=2}
(a) The function $1 - \lvert x \rvert$ (thick) on $[-1, 1]$ with the test functions $1 + p x + x^2$ for $p = -0.5$, $0$ and $0.75$ (thin), which touch it from above at $0$; their slopes at $0$ lie in $[-1, 1]$. (b) The function $\lvert x \rvert - 1$ (thick) with the test function $-1 - x^2$ (thin), which touches it from below at $0$ with the slope $0$, where the equation would need the slope $\pm 1$.
:::

The name comes from a second way to pick out the value. Add a small noise to the exit problem: $dX = u \, ds + \sqrt{\varepsilon} \, dB$. The value $v_\varepsilon$ is then smooth and solves $\frac{\varepsilon}{2} v_\varepsilon'' - \lvert v_\varepsilon' \rvert + 1 = 0$, an equation with the small second order term $\frac{\varepsilon}{2} v''$, which in fluid mechanics is the viscosity. As $\varepsilon \to 0$, $v_\varepsilon \to 1 - \lvert x \rvert$ uniformly (@exr:hjb-noisy-exit), and not to any other zigzag. Crandall and Lions showed that limits of this kind are viscosity solutions [@crandalllions1983]; this is the origin of the name.

For the problems of Section 10.3 the value is always a viscosity solution, and it is the only one. We state the two results; Fleming and Soner [@flemingsoner2006, Chapter V] and Pham [@pham2009, Chapter 4] prove them.

::: theorem thm:hjb-value-viscosity (The value is a viscosity solution, stated)
Assume @eq:hjb-bounded. Then $v$ is bounded and uniformly continuous on $[0, T] \times \mathbb{R}^n$, and it is a viscosity solution of @eq:hjb-hjb-viscosity on $(0, T) \times \mathbb{R}^n$.
:::

::: theorem thm:hjb-comparison (Comparison, stated)
Assume @eq:hjb-bounded. Let $w_1$ be a viscosity subsolution and $w_2$ a viscosity supersolution of @eq:hjb-hjb-viscosity on $(0, T) \times \mathbb{R}^n$, both bounded and uniformly continuous on $[0, T] \times \mathbb{R}^n$, with $w_1(T, \cdot) \le w_2(T, \cdot)$. Then $w_1 \le w_2$. In particular, $v$ is the only bounded and uniformly continuous viscosity solution with $v(T, \cdot) = g$.
:::

The proof of @thm:hjb-value-viscosity follows the proof of @prop:hjb-derivation, with the test function in the place of $v$ and the principle @eq:hjb-dpp applied at the point of contact. The proof of @thm:hjb-comparison doubles the variables: it studies the maximum of $w_1(t, x) - w_2(s, y) - \lvert x - y \rvert^2/(2 \delta)$, and the hard part, the theorem of Crandall and Ishii on second derivatives, is in the survey of Crandall, Ishii and Lions [@crandallishiilions1992]. Together, the two results make the equation of Hamilton, Jacobi and Bellman a complete description of the value: compute any viscosity solution, by a convergent scheme on a grid for instance, and it is the value.

The same equation, coupled to an equation for a density of players, describes mean field games, introduced by Huang, Malhamé and Caines [@huangmalhamecaines2006] and by Lasry and Lions [@lasrylions2007]. Each of many small players solves a control problem in which the costs depend on the law of all the states, and in an equilibrium this law is the law that the optimal controls produce. Under the monotonicity condition of Lasry and Lions the equilibrium is unique, and Cardaliaguet, Delarue, Lasry and Lions [@cardaliaguetdelaruelasrylions2019] prove, under further conditions of smoothness, that the Nash equilibria of the games with $N$ players converge to it. When the monotonicity condition of Lasry and Lions fails, a mean field game can have several equilibria, and which of them the Nash equilibria of the games with $N$ players select as $N$ grows was still open in general on 2026-12-29; it is settled only in special classes, such as some linear quadratic and some potential games.

::: check chk:hjb-viscosity
1. Is $w(x) = 1 - \lvert x \rvert$ a viscosity solution of $1 - \lvert w' \rvert = 0$ on $(-1, 1)$? Test it at $0$.
2. Show that $w(x) = -\lvert x \rvert$ is a viscosity solution of $\lvert w' \rvert - 1 = 0$ on $\mathbb{R}$, and $w(x) = \lvert x \rvert$ is not.
:::
