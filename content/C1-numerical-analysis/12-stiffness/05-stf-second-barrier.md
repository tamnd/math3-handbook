---
title: The second Dahlquist barrier
---

The trapezoidal method is an A-stable linear multistep method of order 2, and BDF2 is another. @fig:stf-bdf-regions suggests that BDF methods of higher order lose A-stability, and @fig:stf-adams-regions shows the same for the Adams methods. Dahlquist proved in 1963 that this is no accident [@dahlquist1963]. The result is the **second Dahlquist barrier**.

::: theorem thm:stf-second-barrier (Second Dahlquist barrier) {lean="none: the proof needs the order star argument or a map of the left half plane by a rational function, and it is long"}
Let a consistent linear multistep method be A-stable, and let $\rho$ and $\sigma$ have no common root. Then its order is at most 2. If its order is 2, its error constant $C = C_3/\sigma(1)$ satisfies
$$ C \le -\frac{1}{12} . $$ {#eq:stf-barrier-constant}
The trapezoidal method has order 2 and $C = -\frac{1}{12}$.
:::

So among the A-stable methods of order 2, the trapezoidal method has the smallest error constant in size; BDF2 has $C = -\frac{1}{3}$. The proof follows Dahlquist's idea in the form of Hairer and Wanner [@hairer1996, Section V.1]. It turns A-stability into a sign condition on the function $\sigma/\rho$, moves this function to a half plane, and compares two expansions at infinity.

## The proof

::: proof
Let $p \ge 1$ be the order and $q(\zeta) = \sigma(\zeta)/\rho(\zeta)$.

*Step 1: a sign condition.* Since $0 \in \mathbb{C}^{-} \subseteq \mathcal{S}$, the method is zero-stable, so $\rho$ has no root with $\lvert \zeta \rvert > 1$, and its roots on the unit circle are simple. Let $\lvert \zeta \rvert > 1$. If $\sigma(\zeta) = 0$, then $q(\zeta) = 0$. Otherwise let $z = \rho(\zeta)/\sigma(\zeta)$. Then $\zeta$ is a root of $\rho - z \sigma$ outside the closed disc, so $z \notin \mathcal{S}$, and A-stability gives $\operatorname{Re} z > 0$. Hence $\operatorname{Re} q(\zeta) = \operatorname{Re} z / \lvert z \rvert^{2} > 0$. So $q$ is holomorphic on $\lvert \zeta \rvert > 1$, also at $\infty$ with the value $\beta_k$, and $\operatorname{Re} q \ge 0$ there.

*Step 2: the expansion at $\zeta = 1$.* By @thm:lmm-order-conditions with $y = e^{t}$, the order $p$ means $\rho(e^{h}) - h \sigma(e^{h}) = C_{p + 1} h^{p + 1} + O(h^{p + 2})$. Put $h = \log \zeta$, which is $(\zeta - 1) + O((\zeta - 1)^{2})$ near $\zeta = 1$:
$$ \rho(\zeta) - \log \zeta \, \sigma(\zeta) = C_{p + 1} (\zeta - 1)^{p + 1} + O((\zeta - 1)^{p + 2}) . $$
Divide by $\rho(\zeta) \log \zeta = \rho'(1) (\zeta - 1)^{2} + O((\zeta - 1)^{3})$, and use $\rho'(1) = \sigma(1) \ne 0$ from consistency and zero-stability:
$$ q(\zeta) = \frac{1}{\log \zeta} - C (\zeta - 1)^{p - 1} + O((\zeta - 1)^{p}) . $$ {#eq:stf-q-expansion}
Both $q$ and $1/\log \zeta$ have a simple pole at 1 with the residue 1, so their difference is holomorphic near 1 and @eq:stf-q-expansion holds in a full neighbourhood of 1.

*Step 3: the half plane.* Put $\zeta = (w + 1)/(w - 1)$, so $w = (\zeta + 1)/(\zeta - 1)$. Then $\lvert \zeta \rvert > 1$ if and only if $\lvert w + 1 \rvert > \lvert w - 1 \rvert$, that is $\operatorname{Re} w > 0$. The circle $\lvert \zeta \rvert = 1$ goes to the imaginary axis, $\zeta = 1$ to $w = \infty$, and $\zeta = \infty$ to $w = 1$. Let $Q(w) = q((w + 1)/(w - 1))$. By Step 1, $Q$ is holomorphic on $\operatorname{Re} w > 0$ with $\operatorname{Re} Q \ge 0$, and it extends continuously to the imaginary axis except at the points $w_j = i \eta_j$ that come from the roots $\zeta_j \ne 1$ of $\rho$ on the circle. Near $w = \infty$ we have $\zeta - 1 = 2/(w - 1)$ and
$$ \log \zeta = \log \frac{1 + 1/w}{1 - 1/w} = 2 \Big( \frac{1}{w} + \frac{1}{3 w^{3}} + \dots \Big) , \qquad \frac{1}{\log \zeta} = \frac{w}{2} - \frac{1}{6 w} + O(w^{-3}) , $$
so @eq:stf-q-expansion becomes
$$ Q(w) = \frac{w}{2} - \frac{1}{6 w} - C \Big( \frac{2}{w - 1} \Big)^{p - 1} + O(w^{-p}) . $$ {#eq:stf-qw-expansion}

*Step 4: the poles on the axis.* Each $\zeta_j$ is a simple root of $\rho$ and $\sigma(\zeta_j) \ne 0$, so $Q(w) = c_j/(w - w_j) + g_j(w)$ with $c_j \ne 0$ and $g_j$ holomorphic near $w_j$. For $w = w_j + \varepsilon e^{i \phi}$ with $\lvert \phi \rvert < \pi/2$ and small $\varepsilon$, $\operatorname{Re} Q(w) \ge 0$ gives $\operatorname{Re} (c_j e^{-i \phi}) \ge -O(\varepsilon)$. As $\varepsilon \to 0$, $\operatorname{Re} (c_j e^{-i \phi}) \ge 0$ for all $\lvert \phi \rvert < \pi/2$, which forces $c_j > 0$.

*Step 5: a function with nonnegative real part.* Let
$$ k(w) = Q(w) - \frac{w}{2} - \sum_j \frac{c_j}{w - w_j} . $$
It is holomorphic on $\operatorname{Re} w > 0$ and continuous on $\operatorname{Re} w \ge 0$, since the poles are removed. On the imaginary axis $w/2$ and each $c_j/(w - w_j)$ are imaginary, so $\operatorname{Re} k(i y) = \operatorname{Re} Q(i y) \ge 0$. Assume now $p \ge 2$. Then $k(w) \to 0$ as $\lvert w \rvert \to \infty$ by @eq:stf-qw-expansion. The real part of $k$ is a [[harmonic-function|harmonic function]]. On the half disc $\lvert w \rvert < r$, $\operatorname{Re} w > 0$ it is at least its minimum on the boundary, which tends to a number $\ge 0$ as $r \to \infty$. So $\operatorname{Re} k \ge 0$ on the whole half plane.

*Step 6: the comparison.* For real $x \to \infty$, $Q(x)$ is real, and with $S = \sum_j c_j \ge 0$,
$$ \operatorname{Re} \frac{c_j}{x - i \eta_j} = \frac{c_j x}{x^{2} + \eta_j^{2}} = \frac{c_j}{x} + O(x^{-3}) . $$
So @eq:stf-qw-expansion gives
$$ x \, \operatorname{Re} k(x) \to \begin{cases} -\frac{1}{6} - S & \text{if } p \ge 3 , \\ -\frac{1}{6} - 2 C - S & \text{if } p = 2 . \end{cases} $$
For $p \ge 3$ the limit is negative, against Step 5. So $p \le 2$. For $p = 2$ the limit must be $\ge 0$, so $C \le -\frac{1}{12} - \frac{1}{2} S \le -\frac{1}{12}$.

For the trapezoidal method $\rho(\zeta) = \zeta - 1$ and $\sigma(\zeta) = \frac{1}{2} (\zeta + 1)$, so $C_3 = \frac{1}{6} - \frac{1}{2} \cdot \frac{1}{2} = -\frac{1}{12}$ by @eq:lmm-constants and $\sigma(1) = 1$.
:::

@fig:stf-barrier-proof shows the change of variables of Step 3. The outside of the unit disc, where Step 1 gives the sign condition, becomes the right half plane, and the circles $\lvert \zeta \rvert = r$ become circles around the point $w = 1$, the image of $\zeta = \infty$.

::: figure fig:stf-barrier-proof {fig=c1-stf-barrier-proof width=0.95}
The map $w = (\zeta + 1)/(\zeta - 1)$. (a) The $\zeta$ plane with the unit circle and the circles $\lvert \zeta \rvert = 1.5$, $2$ and $3$; the outside of the disc is shaded. (b) The $w$ plane: the unit circle goes to the imaginary axis, the outside of the disc to $\operatorname{Re} w > 0$, and $\lvert \zeta \rvert = r$ to the circle with the centre $(r^{2} + 1)/(r^{2} - 1)$ and the radius $2 r/(r^{2} - 1)$. The points A to E are $\zeta = -1$, $i$, $-i$, $2$ and $-2$.
:::

For the trapezoidal method $q(\zeta) = (\zeta + 1)/(2 (\zeta - 1)) = w/2$, so $Q(w) = w/2$ exactly and $k = 0$: it is the extreme case of the proof. The proof also shows when equality holds in @eq:stf-barrier-constant: then $S = 0$, so $\rho$ has no root on the unit circle other than 1.

## Order stars

G. Wanner, E. Hairer and S. P. Nørsett found in 1978 a geometric tool that gives such barriers in a few lines [@wanner1978]. For a Runge-Kutta method with the stability function $R$, the **order star** is the set
$$ A_{+} = \{ z \in \mathbb{C} : \lvert R(z) \rvert > \lvert e^{z} \rvert \} , $$ {#eq:stf-order-star}
together with $A_{-} = \{ \lvert R(z) \rvert < \lvert e^{z} \rvert \}$. It compares the method with the exact solution of the test equation and not with the number 1. Three facts make it useful.

1. Near 0, $R(z) e^{-z} = 1 + K z^{p + 1} + O(z^{p + 2})$ with $K \ne 0$ when $p$ is the exact order. So $\lvert R e^{-z} \rvert > 1$ on $p + 1$ sectors of the angle $\pi/(p + 1)$ at 0, which alternate with $p + 1$ sectors of $A_{-}$: the star has $2 (p + 1)$ arms.
2. Each bounded connected component of $A_{+}$ contains a pole of $R$. If a bounded component $F$ had no pole, then $g = R e^{-z}$ would be holomorphic on the closure of $F$, with $\lvert g \rvert = 1$ on the boundary and $\lvert g \rvert > 1$ inside, against the maximum modulus principle. In the same way, each bounded component of $A_{-}$ contains a zero of $R$.
3. On the imaginary axis $\lvert e^{z} \rvert = 1$. By @prop:stf-maximum-principle, the method is A-stable if and only if $R$ has no pole in $\mathbb{C}^{-}$ and $A_{+}$ does not meet the imaginary axis.

@fig:stf-order-star shows two order stars. For the trapezoidal method of order 2 six arms meet at 0. The imaginary axis is part of the boundary, and the one bounded component of $A_{+}$, on the right, contains the pole $z = 2$. RK4 has order 4 and ten arms. Its $R$ is a polynomial without poles, so by fact 2 every component of $A_{+}$ is unbounded, and $A_{+}$ crosses the imaginary axis where $\lvert y \rvert > 2 \sqrt{2}$.

::: figure fig:stf-order-star {fig=c1-stf-order-star width=0.95}
Order stars, with $A_{+} = \{ \lvert R(z) \rvert > \lvert e^{z} \rvert \}$ shaded. (a) The trapezoidal method: 6 arms meet at 0, $A_{+}$ never crosses the imaginary axis, and its bounded part on the right contains the pole $z = 2$. (b) RK4: 10 arms, and $A_{+}$ crosses the imaginary axis for $\lvert \operatorname{Im} z \rvert > 2 \sqrt{2}$, so RK4 is not A-stable.
:::

When the method is A-stable, the arms of $A_{+}$ that start into the right half plane cannot cross the imaginary axis. Wanner, Hairer and Nørsett showed that these arms lie in bounded components, each with a pole. By counting arms against poles they proved that an A-stable rational $R$ with a denominator of degree $j$ has order $p \le 2 j$. They also decided which Padé approximations of $e^{z}$ are A-stable [@wanner1978]. For a multistep method the roots of $\rho - z \sigma$ form an algebraic function of $z$ with $k$ branches, and the order star lives on its Riemann surface. The same counting then gives the second barrier again [@wanner1978; @hairer1996, Section V.4].

::: check chk:stf-second-barrier
1. Compute the error constant of BDF2 from $\rho(\zeta) = \zeta^{2} - \frac{4}{3} \zeta + \frac{1}{3}$ and $\sigma(\zeta) = \frac{2}{3} \zeta^{2}$, and compare it with @eq:stf-barrier-constant.
2. Find the images of $\zeta = 3$ and $\zeta = e^{i \pi/3}$ under $w = (\zeta + 1)/(\zeta - 1)$.
3. How many arms does the order star of implicit Euler have, and where is the pole of $R$?
:::
