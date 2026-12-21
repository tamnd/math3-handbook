---
title: Equations of order n
---

The linear equation of order $n$ with constant coefficients,
$$ y^{(n)} + a_{n-1} y^{(n-1)} + \dots + a_1 y' + a_0 y = g(t) , $$
is the system $\mathbf{x}' = C\mathbf{x} + g(t)\mathbf{e}_n$ with the companion matrix @eq:lsys-companion. So it has exactly one solution for each choice of $y(t_0), \dots, y^{(n-1)}(t_0)$, on the whole interval where $g$ is continuous, and its homogeneous solutions form a space of dimension $n$ by @cor:lsys-solution-space. The structure of the equation gives a quicker way to its solutions than the exponential of $C$.

## The characteristic equation

Write $D$ for the derivative $d/dt$, and for a polynomial $p(x) = x^n + a_{n-1}x^{n-1} + \dots + a_0$ write $p(D)y = y^{(n)} + a_{n-1}y^{(n-1)} + \dots + a_0 y$. The equation is $p(D)y = g$. The rules of algebra hold for these operators: $p(D)q(D) = (pq)(D)$, since the derivatives commute with each other and with constants.

Since $De^{\lambda t} = \lambda e^{\lambda t}$, we have $p(D)e^{\lambda t} = p(\lambda)e^{\lambda t}$. So $e^{\lambda t}$ solves the homogeneous equation exactly when $p(\lambda) = 0$. This is the **characteristic equation** of $p(D)y = 0$, and $p$ is the characteristic polynomial of the companion matrix (@exr:lsys-companion). When $\lambda$ is a multiple root we need more solutions, and they come from a rule that moves the exponential past the operator.

::: lemma lem:lsys-shift (The shift rule)
For each complex $\lambda$ and each function $u$ of class $C^n$, $p(D)(e^{\lambda t}u) = e^{\lambda t}\,p(D + \lambda)u$.
:::

::: proof
By the product rule, $D(e^{\lambda t}u) = e^{\lambda t}(Du + \lambda u) = e^{\lambda t}(D + \lambda)u$. Applying this $k$ times gives $D^k(e^{\lambda t}u) = e^{\lambda t}(D + \lambda)^k u$. Add these with the coefficients of $p$.
:::

::: theorem thm:lsys-order-n-basis (The solutions of $p(D)y = 0$)
Let $p(x) = (x - \lambda_1)^{m_1} \cdots (x - \lambda_r)^{m_r}$ with distinct complex numbers $\lambda_j$. The $n$ functions
$$ t^k e^{\lambda_j t} \qquad (j = 1, \dots, r, \quad 0 \le k < m_j) $$ {#eq:lsys-basis}
form a basis of the complex solutions of $p(D)y = 0$. If the coefficients of $p$ are real, we get a basis of the real solutions when we replace each pair $t^k e^{(a \pm ib)t}$ with $b > 0$ by $t^k e^{at}\cos bt$ and $t^k e^{at}\sin bt$.
:::

::: proof
The functions are solutions. Write $p(x + \lambda_j) = s(x)\,x^{m_j}$ with a polynomial $s$. By @lem:lsys-shift, $p(D)(t^k e^{\lambda_j t}) = e^{\lambda_j t} s(D) D^{m_j} t^k = 0$ for $k < m_j$.

The functions are independent. We prove by induction on $r$ that $\sum_{j=1}^{r} q_j(t)e^{\lambda_j t} = 0$ for all $t$, with polynomials $q_j$ and distinct $\lambda_j$, forces all $q_j = 0$. For $r = 1$ divide by $e^{\lambda_1 t}$. For the step, multiply by $e^{-\lambda_r t}$ and apply $D^{d + 1}$, where $d$ is the degree of $q_r$. This removes $q_r$, and by @lem:lsys-shift it leaves $\sum_{j < r} e^{(\lambda_j - \lambda_r)t} (D + \lambda_j - \lambda_r)^{d + 1} q_j = 0$. For $\mu \ne 0$, the polynomial $(D + \mu)^{d + 1}q$ has the same degree as $q$, with the leading coefficient multiplied by $\mu^{d + 1}$. The exponents $\lambda_j - \lambda_r$ with $j < r$ are distinct, so by the induction hypothesis $(D + \lambda_j - \lambda_r)^{d + 1}q_j = 0$, hence $q_j = 0$ for $j < r$. Then $q_r = 0$ as well.

So @eq:lsys-basis gives $n$ independent solutions. The space of complex solutions has dimension $n$, by the reduction to a system and @cor:lsys-solution-space with complex initial values, so they are a basis. For real coefficients, $p(a - ib) = \overline{p(a + ib)}$, so the roots $a \pm ib$ come in pairs with equal multiplicities. The function $t^k e^{at}\cos bt$ is half the sum of $t^k e^{(a + ib)t}$ and $t^k e^{(a - ib)t}$, and $t^k e^{at}\sin bt$ is $1/(2i)$ times their difference. So the two real functions span the same complex space as the pair, and the new list is again a basis of the complex solutions. Its members are real. A real solution $y$ is a complex combination of them, and $y = \operatorname{Re} y$ is then the combination with the real parts of the coefficients.
:::

::: example ex:lsys-three-springs (Three dampings)
For the spring $y'' + cy' + y = 0$ the characteristic equation is $\lambda^2 + c\lambda + 1 = 0$, with the roots $\lambda = -c/2 \pm \sqrt{c^2/4 - 1}$.

- For $c = 3$ the roots are real, $-0.382$ and $-2.618$, and $y = c_1 e^{-0.382t} + c_2 e^{-2.618t}$. The spring is [overdamped]{.idx}: it creeps back to rest and crosses $0$ at most once.
- For $c = 2$ the root $-1$ is double, and $y = (c_1 + c_2 t)e^{-t}$. The spring is [critically damped]{.idx}.
- For $c = 1$ the roots are $-\frac12 \pm \frac{\sqrt 3}{2}i$, and $y = e^{-t/2}(c_1 \cos \frac{\sqrt 3}{2}t + c_2 \sin \frac{\sqrt 3}{2}t)$. The spring is [underdamped]{.idx}: it swings with a decaying amplitude.

In the language of @sec:lsys-planar these are a node, a degenerate node and a focus.
:::

## Undetermined coefficients

For a forcing term $g$ that is a polynomial times an exponential, a particular solution of the same kind exists, and we find it by solving linear equations for its coefficients. This is the method of **undetermined coefficients**.

::: proposition prop:lsys-undetermined (Undetermined coefficients)
Let $g(t) = q(t)e^{\mu t}$ with a polynomial $q$ of degree $d$ and a complex number $\mu$, and let $m \ge 0$ be the multiplicity of $\mu$ as a root of $p$ ($m = 0$ if $p(\mu) \ne 0$). Then $p(D)y = g$ has exactly one solution of the form $y = t^m Q(t)e^{\mu t}$ with a polynomial $Q$ of degree at most $d$.
:::

::: proof
Write $p(x + \mu) = s(x)x^m$ with $s(0) \ne 0$. By @lem:lsys-shift we need $s(D)D^m(t^m Q) = q$. Let $V$ be the space of polynomials of degree at most $d$. The map $Q \mapsto D^m(t^m Q)$ sends $t^k$ to $\frac{(k + m)!}{k!}t^k$, so it maps $V$ onto $V$ one to one. The map $s(D)$ sends $t^k$ to $s(0)t^k$ plus terms of lower degree, so it is triangular on $V$ with the nonzero diagonal $s(0)$, and also invertible. The composite is invertible on $V$, and there is exactly one $Q$.
:::

A sine or cosine force is the real part of an exponential, $\cos \omega t = \operatorname{Re} e^{i\omega t}$, and the real part of the complex solution solves the real equation. @ex:lsys-forced-spring did this for the spring.

::: example ex:lsys-undetermined (Two forces)
1. For $y'' - y = e^t$, the number $\mu = 1$ is a simple root of $p(x) = x^2 - 1$, so we try $y = Ate^t$. Here $p(x + 1) = x^2 + 2x$, and $(D^2 + 2D)(At) = 2A = 1$. So $y = \frac12 te^t$, and the general solution is $\frac12 te^t + c_1 e^t + c_2 e^{-t}$.
2. For $y'' + y = \cos t$, the number $\mu = i$ is a simple root of $x^2 + 1$. Try $y = \operatorname{Re}(Ate^{it})$: $p(x + i) = x^2 + 2ix$ gives $2iA = 1$, $A = -\frac{i}{2}$, and $y = \operatorname{Re}(-\frac{i}{2}te^{it}) = \frac12 t\sin t$.
:::

The second solution grows without bound, although the force stays bounded. The force pushes at the natural frequency of the spring, and every swing adds to the last.

## Resonance

The amplitude of the steady state of the spring $y'' + cy' + \omega_0^2 y = \cos \omega t$ is @eq:lsys-amplitude,
$$ a(\omega) = \frac{1}{\sqrt{(\omega_0^2 - \omega^2)^2 + c^2\omega^2}} . $$
A large amplitude at a forcing frequency near the natural frequency of a system is **resonance**.

::: proposition prop:lsys-resonance (The resonance curve)
Let $\omega_0 > 0$ and $c > 0$. If $c^2 < 2\omega_0^2$, the amplitude $a(\omega)$ has its maximum over $\omega > 0$ at $\omega_r = \sqrt{\omega_0^2 - c^2/2}$, with
$$ a(\omega_r) = \frac{1}{c\sqrt{\omega_0^2 - c^2/4}} . $$ {#eq:lsys-resonance-peak}
If $c^2 \ge 2\omega_0^2$, then $a$ decreases on $(0, \infty)$. For $c = 0$ and $\omega = \omega_0$ the equation has the unbounded solution $t\sin(\omega_0 t)/(2\omega_0)$.
:::

::: proof
Put $u = \omega^2$ and $h(u) = (\omega_0^2 - u)^2 + c^2 u$, so that $a = h^{-1/2}$. Then $h'(u) = 2(u - \omega_0^2) + c^2$, which is zero at $u = \omega_0^2 - c^2/2$, negative before and positive after. If this point is positive, $h$ has its minimum there, with $h = c^4/4 + c^2(\omega_0^2 - c^2/2) = c^2(\omega_0^2 - c^2/4)$. Otherwise $h$ increases on $u > 0$. The case $c = 0$ is the second part of @ex:lsys-undetermined with $\omega_0$ in place of $1$.
:::

::: lean prop:lsys-resonance
:::

For small friction the peak sits close to $\omega_0$ and has the height about $1/(c\omega_0)$, so halving the friction doubles the peak. @fig:lsys-resonance shows the curves. Engineers design bridges, buildings and machines so that the frequencies of the forces they meet stay away from the peaks.

::: figure fig:lsys-resonance {fig=n4-lsys-resonance width=0.75}
The amplitude $a(\omega)$ of the steady state of $y'' + cy' + y = \cos \omega t$ for $c = 0.25$, $0.5$ and $1$. The peaks sit at $\omega_r = \sqrt{1 - c^2/2}$, marked by dots, with the heights $4.03$, $2.07$ and $1.15$. At $\omega = 0$ every curve starts at $1$, the static stretch.
:::

Without friction and with $\omega$ near $\omega_0$ but not equal to it, the solution from rest is a sum of two cosines with close frequencies. For $y'' + y = \cos 0.9t$ with $y(0) = y'(0) = 0$, undetermined coefficients give the particular solution $\cos(0.9t)/0.19$, and the initial values add $-\cos(t)/0.19$:
$$ y = \frac{\cos 0.9t - \cos t}{0.19} = \frac{2}{0.19}\sin(0.05t)\sin(0.95t) . $$
The fast oscillation $\sin 0.95t$ sits inside the slow envelope $\pm 10.5\sin 0.05t$. These are [beats]{.idx}, the same exchange that @fig:lsys-opening showed for two coupled masses. @fig:lsys-beats shows them.

::: figure fig:lsys-beats {fig=n4-lsys-beats width=0.9}
Beats: the solution of $y'' + y = \cos 0.9t$ from rest, and its envelope $\pm(2/0.19)\sin 0.05t$ (dashed). The amplitude grows to $10.5$ at $t = 10\pi$ and falls back to $0$ at $t = 20\pi$.
:::

::: check chk:lsys-order-n
1. Give a basis of the real solutions of $y''' - y = 0$.
2. Which form does undetermined coefficients use for $y'' - 2y' + y = te^t$?
3. For which $c$ does the spring $y'' + cy' + 4y = \cos \omega t$ have a resonance peak at some $\omega > 0$?
:::
