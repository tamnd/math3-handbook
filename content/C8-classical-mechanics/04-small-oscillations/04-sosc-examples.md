---
title: Pendulums, chains and a molecule
---

In each of four systems we write down $T_0$ and $U_0$, solve $U_0s = \lambda T_0s$, and read off the motion.

## The double pendulum

::: example ex:sosc-double-pendulum (The two modes of the double pendulum)
In the units of @ex:lagm-double-pendulum the energies are
$$ T = \theta_1'^2 + \tfrac12\theta_2'^2 + \theta_1'\theta_2'\cos(\theta_1 - \theta_2) , \qquad U = -2\cos\theta_1 - \cos\theta_2 . $$
At $\theta_1 = \theta_2 = 0$ we put $\cos(\theta_1 - \theta_2) = 1$ in $T$, and take the second derivatives of $U$:
$$ T_0 = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad U_0 = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix} . $$ {#eq:sosc-double-matrices}
The equation @eq:sosc-secular is $(2 - 2\lambda)(1 - \lambda) - \lambda^2 = \lambda^2 - 4\lambda + 2 = 0$. So $\lambda = 2 \mp \sqrt2$, which gives $\nu_1 = \sqrt{2 - \sqrt2} = 0.765367$ and $\nu_2 = \sqrt{2 + \sqrt2} = 1.847759$.

For $s = (u, w)$ the second row of $U_0s = \lambda T_0s$ says $w = \lambda(u + w)$. It gives $w/u = \lambda/(1 - \lambda)$, which is $\sqrt2$ for $\lambda = 2 - \sqrt2$ and $-\sqrt2$ for $\lambda = 2 + \sqrt2$. These are the patterns of @fig:sosc-opening.

The ratio of the frequencies is $\nu_2/\nu_1 = 1 + \sqrt2$, an irrational number. So a linear motion with both modes in it never repeats.
:::

## Two pendulums and a weak spring

Systems whose parts act on each other are **coupled oscillators**. The coupling shows as entries of $T_0$ or $U_0$ off the diagonal.

::: example ex:sosc-beats (Two pendulums joined by a weak spring)
Two equal pendulums of length $\ell$ and mass $m$ hang side by side in one plane. A spring of stiffness $k$ joins the bobs, and it has its natural length when both hang down. For small angles $q_1, q_2$ it is stretched by $\ell(q_2 - q_1)$ to first order, so $U_2 = \frac12mg\ell(q_1^2 + q_2^2) + \frac12k\ell^2(q_2 - q_1)^2$. We divide by $m\ell^2$ and write $\eta = k/m$. Then $T_0 = I$ and
$$ U_0 = \begin{pmatrix} g/\ell + \eta & -\eta \\ -\eta & g/\ell + \eta \end{pmatrix} , \qquad \nu_1 = \sqrt{g/\ell} , \qquad \nu_2 = \sqrt{g/\ell + 2\eta} , $$
with the shapes $(1, 1)$ and $(1, -1)$.

Now pull only the first pendulum to the angle $A$ and let go. Then $q = \frac{A}{2}(1, 1)\cos\nu_1t + \frac{A}{2}(1, -1)\cos\nu_2t$. The sums of cosines become products:
$$ q_1 = A\cos\frac{(\nu_2 - \nu_1)t}{2}\cos\frac{(\nu_1 + \nu_2)t}{2} , \qquad q_2 = A\sin\frac{(\nu_2 - \nu_1)t}{2}\sin\frac{(\nu_1 + \nu_2)t}{2} . $$ {#eq:sosc-beats}
For a weak spring $\nu_2 - \nu_1$ is small. So each pendulum swings with the frequency $\frac12(\nu_1 + \nu_2)$, and its amplitude changes slowly.
:::

These slow changes of the amplitude are **beats**. At the time $\pi/(\nu_2 - \nu_1)$ the first pendulum is almost at rest and the second one has taken over its motion. After the time $2\pi/(\nu_2 - \nu_1)$, the period of the beat, the motion is back in the first pendulum. For $g/\ell = 1$ and $\eta = 0.1$ we have $\nu_2 = \sqrt{1.2} = 1.095445$. One swing takes about $6.00$ units of time, and one beat takes $65.83$. @fig:sosc-beats shows how the energy moves.

::: figure fig:sosc-beats {fig=c8-sosc-beats width=0.95}
Two pendulums with a weak spring, $g/\ell = 1$ and $\eta = 0.1$. Only the first one starts, with $A = 1$. (a) The angle $q_1$ and its slow envelope. (b) The energies $\frac12(q_i'^2 + q_i^2)$ of the two pendulums, without the energy of the spring. The beat period is $65.83$.
:::

The energy moves between the pendulums, but not between the modes. Each mode keeps its energy, as Section 4.3 showed.

## A chain of masses

Put $n$ equal masses $m$ on a line between two walls. Springs of stiffness $k$ join neighbors, and also join the first and the last mass to the walls. Let $q_j$ be the displacement of the mass $j$, and set $q_0 = q_{n+1} = 0$. Then
$$ U = \tfrac12k\sum_{j=0}^{n}(q_{j+1} - q_j)^2 , \qquad mq_j'' = k(q_{j-1} - 2q_j + q_{j+1}) . $$ {#eq:sosc-chain}

::: proposition prop:sosc-chain (The chain with fixed ends)
The normal frequencies of the chain are
$$ \nu_j = 2\sqrt{\frac{k}{m}}\,\sin\frac{j\pi}{2(n + 1)} , \qquad j = 1, \dots, n , $$ {#eq:sosc-chain-frequencies}
and the shape of the mode $j$ has the entries $\sin\frac{ij\pi}{n + 1}$, $i = 1, \dots, n$.
:::

::: lean prop:sosc-chain
:::

You prove this in @exr:sosc-chain. The shapes are sine waves, sampled at the masses. All frequencies lie below $2\sqrt{k/m}$. For fixed $j$ and large $n$ they are close to $\sqrt{k/m}\,j\pi/(n + 1)$, as for a string.

::: example ex:sosc-chain-five (Five masses)
For $n = 5$ and $k/m = 1$ the angles are multiples of $\pi/12$, and $\nu_j = 2\sin(j\pi/12)$:

| $j$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $\nu_j$ | $0.517638$ | $1$ | $1.414214$ | $1.732051$ | $1.931852$ |

In the mode $2$ the entries are proportional to $1, 1, 0, -1, -1$, so the middle mass is at rest. @fig:sosc-chain shows the frequencies for $5$ and for $20$ masses.
:::

::: figure fig:sosc-chain {fig=c8-sosc-chain width=0.85}
The normal frequencies of the chain with fixed ends for $k/m = 1$, computed with @alg:sosc-normal-modes (dots), against $j/(n + 1)$. For $n = 5$ and $n = 20$ the dots lie on the curve $2\sin(\pi x/2)$ (line).
:::

## A molecule on a line

::: example ex:sosc-co2 (Carbon dioxide)
In the molecule of carbon dioxide the three atoms lie on a line, with the carbon atom in the middle. We allow only motions along the line. Let the oxygen atoms have the mass $m$ and the carbon atom the mass $rm$, with $r = \frac{12}{16}$ from the mass numbers. Two equal springs of stiffness $k$ stand for the bonds. In the displacements $q_1, q_2, q_3$ and with $k/m = 1$,
$$ T_0 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & r & 0 \\ 0 & 0 & 1 \end{pmatrix} , \qquad U_0 = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix} . $$ {#eq:sosc-co2}
The equation $\det(U_0 - \lambda T_0) = 0$ is $\lambda(1 - \lambda)(r\lambda - r - 2) = 0$. So $\lambda_1 = 0$, $\lambda_2 = 1$ and $\lambda_3 = 1 + \frac2r = \frac{11}{3}$. The shapes are $(1, 1, 1)$, $(1, 0, -1)$ and $(1, -\frac2r, 1) = (1, -\frac83, 1)$. The ratio of the two frequencies is $\nu_3/\nu_2 = \sqrt{1 + 2 \cdot 16/12} = 1.914854$. @fig:sosc-co2 shows the modes.
:::

::: figure fig:sosc-co2 {fig=c8-sosc-co2 width=0.8}
The three modes of the model of carbon dioxide on a line, with the square $\lambda$ of the frequency for $k/m = 1$. The large disks are the oxygen atoms and the small disk is the carbon atom. Arrows show the shapes, all with the same energy scale $s \cdot T_0s = 1$. The first one is the zero mode.
:::

The zero mode in @fig:sosc-co2 is the motion of the whole molecule along the line. Nothing pulls it back, since $U$ depends only on differences of the $q_i$. In the other two modes the center of mass rests: $s \cdot T_0(1, 1, 1) = 0$ by @eq:sosc-orthogonal, and for $s = (u_1, u_2, u_3)$ this says $u_1 + ru_2 + u_3 = 0$. Chapter 5 connects such motions with constants of the motion.

::: check chk:sosc-examples
1. In the slow mode of the double pendulum the lower rod leans farther than the upper one. How long is one period in seconds if $\ell = 1$ m and $g = 9.81$ m/s$^2$?
2. In @ex:sosc-beats start both pendulums at rest at the same angle $A$. Do you see beats?
3. Why does the chain with fixed ends have no zero mode?
:::
