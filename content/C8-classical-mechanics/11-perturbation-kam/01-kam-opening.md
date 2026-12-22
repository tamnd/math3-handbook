---
title: Near an integrable system
---

Few systems of nature are integrable. But many are close to one that is. The planets disturb each other a little, and a clock swings on a support that trembles. This chapter asks what a small change does to the tori of Chapter 10.

## The problem

Let $T^n \times D$ be a set of action-angle variables as in @thm:larn-action-angle, with the angles $\varphi$ and the actions $I \in D \subseteq \mathbb{R}^n$. We study the Hamiltonian function
$$ H(\varphi, I) = H_0(I) + \varepsilon H_1(\varphi, I) , \qquad 0 < \varepsilon \ll 1 , $$ {#eq:kam-perturbed}
where $H_0$ and $H_1$ are smooth. The function $H_0$ is the integrable part, and $\varepsilon H_1$ is the perturbation. With the frequency map $\nu(I) = \partial H_0/\partial I$ of @def:larn-frequency-map, Hamilton's equations are
$$ \varphi' = \nu(I) + \varepsilon\frac{\partial H_1}{\partial I} , \qquad I' = -\varepsilon\frac{\partial H_1}{\partial\varphi} . $$ {#eq:kam-equations}
For $\varepsilon = 0$ the actions are constant, and each torus $I = \text{const}$ is invariant. For $\varepsilon > 0$ the actions move, but slowly. If $\lvert\partial H_1/\partial\varphi\rvert \le C$, then
$$ \lvert I(t) - I(0)\rvert \le C\varepsilon t . $$ {#eq:kam-trivial}
This bound says that nothing happens for times that are short against $1/\varepsilon$. At the time $1/\varepsilon$ it allows a change of the size $1$. So there are two questions.

1. What do the actions do up to the time $1/\varepsilon$? Averages answer this, in @sec:kam-averaging and @sec:kam-adiabatic.
2. What do they do for all time? The KAM theorem answers this for most tori, in @sec:kam-theorem.

## Two models

::: example ex:kam-planets (The planets)
Let two planets with the masses $\varepsilon m_1$ and $\varepsilon m_2$ move around a sun of mass $1$. If the planets did not act on each other, each one would move on a Kepler ellipse. This gives $H_0$, in the Delaunay variables of @prop:hjac-delaunay. The force between the planets is smaller than the force of the sun by the factor $\varepsilon$. For Jupiter this factor is about $1/1000$. The model has a difficulty: by @prop:hjac-delaunay the energy of a Kepler ellipse depends on $\Lambda$, but not on the other two actions. So $H_0$ is degenerate.
:::

::: example ex:kam-extended (A force with a period)
Let $H(q, p, t)$ have the period $2\pi$ in $t$. We add an angle $s$ and a momentum $P$, and put
$$ \hat H(q, s, p, P) = H(q, p, s) + P . $$ {#eq:kam-extended}
Hamilton's equations give $s' = 1$, and for $s(0) = 0$ the equations of $q$ and $p$ are the old ones. So one degree of freedom with a periodic force is a system with two degrees of freedom that does not depend on the time. The force shakes the pendulum in Section 11.2, and it kicks the rotor in Section 11.6.
:::

## Why power series fail

The first idea is to write the solution as a power series in $\varepsilon$. The following example shows that this can be right and useless at the same time.

::: example ex:kam-secular (A secular term)
The oscillator $x'' + (1 + \varepsilon)^2x = 0$ with $x(0) = 1$ and $x'(0) = 0$ has the solution
$$ x(t) = \cos\bigl( (1 + \varepsilon)t \bigr) = \cos t - \varepsilon t\sin t - \tfrac12\varepsilon^2t^2\cos t + \cdots $$ {#eq:kam-secular}
The series converges for all $t$ and $\varepsilon$. But the solution is bounded, and each finite sum after the first is not. At $t = \pi/\varepsilon$ the first two terms can have the size $\pi$. The factor $t$ comes from a small error in the frequency.
:::

A term that grows with $t$ in this way is called secular. The remedy is to correct the frequency together with the solution, and we do this in @sec:kam-small-divisors. With two or more frequencies a second difficulty appears. The series then has denominators $\langle z, \nu\rangle$ with $z \in \mathbb{Z}^n$. They are $0$ at a [[resonant-torus|resonant torus]], and for a nondegenerate $H_0$ the resonant tori are dense by @prop:larn-resonant-dense. So on each open set of actions some terms are infinite, unless their numerators vanish.

::: check chk:kam-opening
1. Solve @eq:kam-equations for $H_0 = \nu I$, $H_1 = \cos\varphi$ and $n = 1$. Is @eq:kam-trivial a good bound for large $t$?
2. Solve them for $H_0 = I_1$, $H_1 = \cos\varphi_2$ and $n = 2$. What does @eq:kam-trivial say now?
3. How many terms of @eq:kam-secular are enough for an error below $10^{-3}$ at $t = 1/\varepsilon$?
:::
