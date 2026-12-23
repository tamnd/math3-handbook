---
title: Characters of SU(2)
---

By @eq:sutw-torus-action the character $\chi_m$ of $V_m$ on the diagonal matrix $d(t) = \operatorname{diag}(e^{it}, e^{-it})$ is a geometric sum:
$$ \chi_m(d(t)) = \sum_{j=0}^m e^{i(m - 2j)t} = \frac{\sin((m + 1)t)}{\sin t} , $$ {#eq:sutw-character}
where the fraction needs $\sin t \ne 0$. At $t = 0$ the value is $m + 1$, and at $t = \pi$ it is $(-1)^m(m + 1)$. The first ones are $1$, $2\cos t$, $4\cos^2 t - 1$ (@fig:sutw-characters). The matrix $d(t)$ is the turn by $\theta = 2t$. So the character of $V_{2l}$ at a turn by $\theta$ is
$$ \chi_{2l} = \frac{\sin\big( (2l + 1)\theta/2 \big)}{\sin(\theta/2)} = 1 + 2\cos\theta + 2\cos 2\theta + \dots + 2\cos l\theta . $$ {#eq:sutw-character-so3}

::: figure fig:sutw-characters {fig=g12-sutw-characters width=0.95}
The characters $\chi_0, \dots, \chi_5$ on $d(t)$ for $0 \le t \le \pi$. At $t = 0$ the value is the dimension $m + 1$, and $\chi_m$ has $m$ zeros.
:::

::: example ex:sutw-dimension-seven (The turn by $90^\circ$)
On the space $V_6$ of dimension $7$ the turn by $\theta = 90^\circ$ has $t = 45^\circ$. Its character is $1 + 2 \cdot 0 + 2 \cdot (-1) + 2 \cdot 0 = -1$. The first formula gives the same: $\sin 315^\circ/\sin 45^\circ = -1$.
:::

## The integral of a class function

::: theorem thm:sutw-integration (Integration of class functions)
Each element of $SU(2)$ is conjugate to $d(t)$ for exactly one $t \in [0, \pi]$. Let $F$ be a continuous class function on $SU(2)$, and let $f(t) = F(d(t))$. Then
$$ \int_{SU(2)} F(g) \, dg = \frac2\pi \int_0^\pi f(t)\sin^2 t \, dt . $$ {#eq:sutw-integration}
:::

::: proof
As a unit quaternion an element of $SU(2)$ is $q = \cos t + \sin t\,\mathbf{n}$ with $t \in [0, \pi]$ and a unit vector $\mathbf{n}$. Conjugation by $SU(2)$ gives all rotations of $\mathbf{n}$, so $q$ is conjugate to $\cos t + \sin t\,i$, and this is $d(t)$. The trace of $d(t)$ is $2\cos t$. So different $t \in [0, \pi]$ give elements that are not conjugate.

The Haar measure is $\sigma/(2\pi^2)$ with the surface measure $\sigma$ of $S^3$ (@ex:lhaa-three-groups). Let $0 = t_0 < t_1 < \dots < t_k = \pi$. The part $P_i$ of $S^3$ with $t_{i-1} \le t \le t_i$ has the measure $4\pi\int_{t_{i-1}}^{t_i}\sin^2 t \, dt$ (@ex:lhaa-angle), because the points with the parameter $t$ form a sphere of radius $\sin t$ and area $4\pi\sin^2 t$. On $P_i$ the function $F$ takes only the values $f(t)$ with $t_{i-1} \le t \le t_i$. Let the largest step go to $0$. As $f$ is uniformly continuous, both $\int_{P_i} F \, d\sigma$ and $4\pi\int_{t_{i-1}}^{t_i} f(t)\sin^2 t \, dt$ differ from $f(t_i)\sigma(P_i)$ by at most $\varepsilon\,\sigma(P_i)$. So the sums over $i$ have the same limit, and
$$ \int_{SU(2)} F \, dg = \frac{1}{2\pi^2} \int_0^\pi f(t) \, 4\pi\sin^2 t \, dt . $$
For $F = 1$ we get $\frac2\pi \cdot \frac\pi2 = 1$, as it must be.
:::

The weight $\sin^2 t$ matters. An element with $t$ near $0$ is rare, because it is near $1$. A class function on $SO(3)$ is a function $f(\theta)$ of the angle $\theta \in [0, \pi]$. The parameters $t = \theta/2$ and $t = \pi - \theta/2$ give the same angle, so @eq:sutw-integration becomes the density $(1 - \cos\theta)/\pi$ of @eq:lhaa-angle.

## Orthonormal and complete

::: theorem thm:sutw-complete (The characters of $SU(2)$)
1. $\displaystyle\int_{SU(2)} \chi_m\chi_n \, dg = 1$ if $m = n$, and it is $0$ if $m \ne n$.
2. Let $F$ be a continuous class function on $SU(2)$ with $\displaystyle\int_{SU(2)} F\chi_m \, dg = 0$ for all $m \ge 0$. Then $F = 0$.
:::

::: proof
By @eq:sutw-character and @eq:sutw-integration
$$ \int_{SU(2)} F\chi_m \, dg = \frac2\pi \int_0^\pi f(t)\sin t \, \sin((m + 1)t) \, dt . $$ {#eq:sutw-sine-coefficient}
For $F = \chi_n$ this is $\frac2\pi\int_0^\pi \sin((n + 1)t)\sin((m + 1)t) \, dt$, which is $1$ for $m = n$ and $0$ otherwise. This is part 1.

For part 2 define $f(t) = F(d(t))$ for all real $t$. It is continuous with period $2\pi$. The matrices $d(t)$ and $d(-t)$ are conjugate by $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, so $f$ is even. Then $h(t) = f(t)\sin t$ is odd, and its integral over a period against $\cos kt$ is $0$ for all $k \ge 0$. The integral against $\sin kt$ is twice the integral over $[0, \pi]$. By @eq:sutw-sine-coefficient this is $0$ for all $k \ge 1$. So $\int_{-\pi}^\pi h\,q \, dt = 0$ for each trigonometric polynomial $q$. By @cor:sw-trigonometric there are such $q$ that converge uniformly to $\bar h$. Hence $\int_{-\pi}^\pi |h|^2 dt = 0$ and $h = 0$. So $f(t) = 0$ if $\sin t \ne 0$, and by continuity everywhere. Each element is conjugate to some $d(t)$, so $F = 0$.
:::

::: corollary cor:sutw-multiplicity (The character knows the representation)
Let $V \cong \bigoplus_m a_mV_m$ be a representation of $SU(2)$ of finite dimension. Then
$$ a_m = \int_{SU(2)} \chi_V\chi_m \, dg , \qquad \int_{SU(2)} |\chi_V|^2 dg = \sum_m a_m^2 . $$ {#eq:sutw-multiplicity}
So two representations with the same character are isomorphic, and $V$ is irreducible exactly if the second integral is $1$.
:::

::: proof
$\chi_V = \sum_m a_m\chi_m$, and the $\chi_m$ are real and orthonormal.
:::

In practice we need no integral. Write $\chi_V(d(t)) = \sum_k n_ke^{ikt}$, where $n_k$ is the number of independent weight vectors of the weight $k$. In $V_m$ each of the weights $m, m - 2, \dots, -m$ occurs once, so $n_m = a_m + a_{m+2} + \dots$ for $m \ge 0$, and
$$ a_m = n_m - n_{m+2} . $$ {#eq:sutw-count}
This is @eq:sltw-multiplicity in the language of groups.

::: example ex:sutw-forms (Quadratic and cubic forms)
The space of the quadratic forms on $\mathbb{R}^3$ with complex coefficients is $\operatorname{Sym}^2 V_2$, because $V_2$ is the space of the linear functions. The products of the weights $2, 0, -2$ have the weights $4, 2, 0, 0, -2, -4$. So $n_4 = 1$, $n_2 = 1$, $n_0 = 2$, and the space is $V_4 \oplus V_0$, with $6 = 5 + 1$. This is @prop:sutw-five again, now from a count. For the cubic forms the weights $6, 4, 2, 0$ occur $1, 1, 2, 2$ times. So the space is $V_6 \oplus V_2$, and $10 = 7 + 3$.
:::

::: check chk:sutw-characters
1. Compute $\chi_4$ at the turns by $90^\circ$, $120^\circ$ and $180^\circ$.
2. A representation of $SU(2)$ has the character $4\cos^2 t$ on $d(t)$. Which one is it?
3. Is the function $F(g) = \operatorname{tr}(g^3)$ the character of a representation of $SU(2)$?
:::
