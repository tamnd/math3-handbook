---
title: Equilibria of systems
---

In this chapter $W \subseteq \mathbb{R}^n$ is open and $\mathbf{f} : W \to \mathbb{R}^n$ is of class $C^1$. The system is
$$ \mathbf{x}' = \mathbf{f}(\mathbf{x}) , $$ {#eq:lzn-system}
and $\varphi_t$ is its flow (@def:exu-flow). A point $\mathbf{p} \in W$ with $\mathbf{f}(\mathbf{p}) = \mathbf{0}$ is an equilibrium, as in @def:foe-equilibrium for $n = 1$. The constant function $\mathbf{x}(t) = \mathbf{p}$ is then a solution for all $t$, so $\varphi_t(\mathbf{p}) = \mathbf{p}$ for all $t$, and the set $\{\mathbf{p}\}$ is invariant (@def:exu-invariant). Finding the equilibria means solving $n$ equations in $n$ unknowns, which is an algebra problem. The question of this chapter is what the solutions do near an equilibrium. We first look at four systems from mechanics, ecology and epidemiology.

## The pendulum

::: example ex:lzn-pendulum (The damped pendulum)
A pendulum with the angle $x_1$ from the lowest position, the angular velocity $x_2$, and friction proportional to the velocity, satisfies
$$ x_1' = x_2 , \qquad x_2' = -\sin x_1 - c \, x_2 $$ {#eq:lzn-pendulum}
with a constant $c \ge 0$, in units in which the length and the gravity give the factor $1$. The equilibria are the points with $x_2 = 0$ and $\sin x_1 = 0$, that is $(k\pi, 0)$ for integers $k$. For even $k$ the pendulum hangs down, and for odd $k$ it stands up.
:::

The angle is only defined modulo $2\pi$, so $(0, 0)$ and $(2\pi, 0)$ are the same position. In the plane they are different points, which keeps the count of turns. @fig:lzn-opening shows the orbits for $c = \frac12$. The equilibria with even $k$ attract their neighbours, and those with odd $k$ repel all orbits but two. Without friction, $c = 0$, the energy $E = \frac12 x_2^2 - \cos x_1$ is a first integral (@def:exu-first-integral, @ex:exu-pendulum-energy), and the orbits near $(0, 0)$ are closed curves. With $c > 0$ the energy decreases: $E' = x_2 x_2' + \sin x_1 \, x_1' = -c \, x_2^2$.

## Two species

Let $x$ and $y$ be the sizes of two populations, measured in suitable units. Each grows in proportion to its size when the other is absent, and the rate depends on both sizes. Two models of this kind are standard.

::: example ex:lzn-predator-prey (Predator and prey)
In the system of Lotka and Volterra
$$ x' = x (1 - y) , \qquad y' = y (x - 1) , $$
the prey $x$ grows without predators, and the predators $y$ die out without prey. Meetings, counted by the product $x y$, lower the prey and feed the predators. The equilibria solve $x (1 - y) = 0$ and $y (x - 1) = 0$. Either $x = 0$, and then $y = 0$, or $y = 1$, and then $x = 1$. So there are two equilibria: $(0, 0)$, where both are absent, and $(1, 1)$, where they coexist. Chapter 11 studies this system in the whole quadrant.
:::

::: example ex:lzn-competition (Two competing species)
Two species that compete for one resource follow
$$ x' = x (3 - x - 2y) , \qquad y' = y (2 - x - y) . $$ {#eq:lzn-competition}
Without the other species, $x$ grows logistically to $3$ and $y$ to $2$. Each species lowers the growth rate of the other. The equilibria solve $x = 0$ or $x + 2y = 3$, together with $y = 0$ or $x + y = 2$. This gives four points: $(0, 0)$, $(3, 0)$, $(0, 2)$, and the solution $(1, 1)$ of $x + 2y = 3$, $x + y = 2$.
:::

@fig:lzn-competition shows the orbits in the closed quadrant, which is invariant, since the axes are. Almost every orbit ends at $(3, 0)$ or at $(0, 2)$, so one species dies out. Which one depends on the start. A curve through $(1, 1)$ separates the two outcomes, and orbits on it tend to $(1, 1)$. @sec:lzn-stable-manifold shows that this curve is the stable manifold of the saddle $(1, 1)$.

::: figure fig:lzn-competition {fig=n4-lzn-competition width=0.62}
The competing species @eq:lzn-competition in the quadrant $0 \le x \le 3.6$, $0 \le y \le 2.5$. The open circles are the unstable node $(0, 0)$ and the saddle $(1, 1)$, and the dots are the stable nodes $(3, 0)$ and $(0, 2)$. The orbits that tend to the saddle (accent) separate the orbits that end at $(3, 0)$ from those that end at $(0, 2)$. The orbits that leave the saddle (dashed accent) end at the two nodes.
:::

## An epidemic

In an epidemic the population splits into the susceptible, the infected and the removed, with the fractions $S$, $I$ and $R$ and $S + I + R = 1$. An infected person meets others at a fixed rate and infects a susceptible one with a fixed probability. This gives new infections at the rate $\beta S I$. Infected people recover, or die, at the rate $\gamma I$. The **SIR model** is the system
$$ S' = -\beta S I , \qquad I' = \beta S I - \gamma I , \qquad R' = \gamma I $$ {#eq:lzn-sir}
with constants $\beta, \gamma > 0$. W. O. Kermack and A. G. McKendrick derived it in 1927 [@kermack1927]. The sum $S + I + R$ is constant, so $R = 1 - S - I$, and the first two equations form a planar system for $(S, I)$ in the triangle $S, I \ge 0$, $S + I \le 1$.

::: example ex:lzn-sir (The threshold of an epidemic)
The equilibria of the planar system are the points with $I = 0$: if there are no infected people, nothing changes. So each point of the segment $\{ (S, 0) : 0 \le S \le 1 \}$ is an equilibrium, and these equilibria are not isolated. Let $\rho = \gamma / \beta$. Since $I' = \beta I (S - \rho)$, the number of infected grows exactly while $S > \rho$. So an epidemic can start only if the fraction of susceptible people exceeds the threshold $\rho$. On an orbit with $I > 0$,
$$ \frac{dI}{dS} = \frac{\beta S I - \gamma I}{-\beta S I} = -1 + \frac{\rho}{S} , $$
so $I + S - \rho \ln S$ is a first integral for $S > 0$. With $\beta = 0.3$ and $\gamma = 0.1$, so $\rho = \frac13$, and the start $S = 0.99$, $I = 0.01$, the infected fraction has its peak where $S = \rho$, with the value
$$ I_{\max} = 1 - \rho \ln 0.99 - \rho + \rho \ln \rho = 0.3038 . $$
The epidemic ends on the line of equilibria at the value $S_\infty$ with $S_\infty - \rho \ln S_\infty = 1 - \rho \ln 0.99$, that is $S_\infty = 0.0588$. So about $94\%$ of the population is infected at some time. @fig:lzn-sir shows this solution and some others.
:::

::: figure fig:lzn-sir {fig=n4-lzn-sir width=1.0}
The SIR model @eq:lzn-sir with $\beta = 0.3$ and $\gamma = 0.1$. Left: $S$, $I$ and $R$ against $t$ from $S = 0.99$, $I = 0.01$. The infected fraction peaks at $0.3038$ near $t = 26.6$. Right: orbits in the plane of $S$ and $I$. Each rises while $S > \gamma/\beta = \frac13$ (dashed), has its top on that line, and ends on the axis $I = 0$, which consists of equilibria.
:::

The examples show the questions. Does an equilibrium attract the solutions near it, and how fast? Which solutions tend to it when it does not attract them all? Does a small change of the system change the answers? The next section linearizes the field at the equilibrium, which turns these questions into questions about a matrix.

::: check chk:lzn-equilibria
1. Find the equilibria of $x' = y$, $y' = x - x^3$.
2. For the pendulum @eq:lzn-pendulum with $c = 0$, check that $E = \frac12 x_2^2 - \cos x_1$ is constant along solutions.
3. In the SIR model with $\beta = 0.5$ and $\gamma = 0.2$, for which values of $S$ does $I$ grow?
:::
