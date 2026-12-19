---
title: Two exact examples
---

Two members of the family can be solved completely, $c = 0$ and $c = -2$. They are the extremes of what follows: for one the Julia set is a smooth curve, for the other it is a segment with no inside.

## The circle

::: proposition prop:jul-circle (The squaring map)
Let $c = 0$, so $f(z) = z^2$.

1. $K_0$ is the closed unit disc and $J_0$ is the unit circle.
2. On $J_0$, with $z = e^{2\pi i t}$, the map is $t \mapsto 2t \bmod 1$, the doubling map.
3. The points of $J_0$ of period dividing $n$ are the roots $e^{2\pi i k/(2^n - 1)}$, $0 \le k < 2^n - 1$. They are dense in $J_0$, and on each cycle of period $n$ the derivative of $f^n$ has modulus $2^n$.
:::

::: proof
1. We have $|f^n(z)| = |z|^{2^n}$, which tends to $0$ if $|z| < 1$, stays $1$ if $|z| = 1$, and tends to $\infty$ if $|z| > 1$. So $K_0 = D_1$, whose boundary is the unit circle.
2. $(e^{2\pi i t})^2 = e^{2\pi i \cdot 2t}$, and $e^{2\pi i s}$ depends only on $s \bmod 1$.
3. A point $z \ne 0$ satisfies $f^n(z) = z$ exactly when $z^{2^n - 1} = 1$. These roots are equally spaced at the angles $k/(2^n - 1)$ of a turn, which are dense as $n$ grows, as in @prop:orb-doubling-periodic. By the chain rule $(f^n)'(z) = 2^n z^{2^n - 1}$, which has modulus $2^n$ on $J_0$.
:::

So every orbit inside the circle tends to the fixed point $0$, every orbit outside tends to $\infty$, and on the circle the map is the doubling map, chaotic in the sense of @def:chao-devaney. The circle is where the two kinds of orbit meet. A small move of $z$ off the circle decides its fate, while the moduli $|f^n(z)|$ separate at the rate $2^n$. @fig:jul-circle shows orbits on both sides.

The doubling map has a code. Write $t \in [0, 1)$ in binary, $t = 0.t_1 t_2 t_3 \ldots$. Then $2t \bmod 1 = 0.t_2 t_3 \ldots$, so $f$ on $J_0$ deletes the first digit, which is the shift of @def:symb-shift on the sequence of digits. The code is not a conjugacy: the dyadic angles have two expansions, such as $0.1000\ldots = 0.0111\ldots$, and the map from sequences to the circle glues these pairs. The periodic points are the angles with periodic expansions, such as $1/7 = 0.001001\ldots$, whose orbit $1/7, 2/7, 4/7$ appears in @fig:jul-circle.

::: figure fig:jul-circle {fig=n10-jul-circle panels=1 width=0.7}
Orbits of $z \mapsto z^2$. From $0.93\,e^{6\pi i/7}$ the moduli shrink to $0$ while the angles run through $3/7$, $6/7$, $5/7$ of a turn; from $1.04\,e^{0.05 i}$ the moduli grow while the angles double. On the circle the triangle joins the cycle of angles $1/7$, $2/7$, $4/7$.
:::

## The segment

For $c = -2$ the critical orbit is $0, -2, 2, 2, \ldots$, which lands on the fixed point $2$. The map $f(z) = z^2 - 2$ is the Chebyshev map, and a change of variable turns it into the squaring map.

::: theorem thm:jul-chebyshev (The Chebyshev map)
Let $f(z) = z^2 - 2$ and $h(w) = w + 1/w$.

1. $h$ is a bijection from $\{ w : |w| > 1 \}$ onto $\mathbb{C} \setminus [-2, 2]$, and $h(w^2) = f(h(w))$.
2. $f(2\cos t) = 2\cos 2t$, so $[-2, 2]$ is invariant.
3. $K_{-2} = J_{-2} = [-2, 2]$.
:::

::: proof
1. The identity is $h(w)^2 - 2 = w^2 + 2 + w^{-2} - 2 = h(w^2)$. Fix $z$. The equation $h(w) = z$ reads $w^2 - zw + 1 = 0$, whose two roots have product $1$. If $z = 2\cos t$ with $t$ real, the roots are $e^{\pm it}$, both of modulus $1$. If one root has modulus $1$, say $e^{it}$, then $z = e^{it} + e^{-it} = 2\cos t$. So for $z \notin [-2, 2]$ neither root has modulus $1$, and since their product is $1$, exactly one has modulus greater than $1$. This is the bijection.
2. $4\cos^2 t - 2 = 2\cos 2t$.
3. By part 2 the orbits of points of $[-2, 2]$ stay in $[-2, 2]$. If $z \notin [-2, 2]$, write $z = h(w)$ with $|w| > 1$. By part 1 and induction, $f^n(z) = h(w^{2^n})$, and $|h(w^{2^n})| \ge |w|^{2^n} - 1 \to \infty$. So $K_{-2} = [-2, 2]$. This set has no interior in $\mathbb{C}$, so it equals its boundary.
:::

Part 2 gives $f^n(2\cos t) = 2\cos(2^n t)$, so $f^n(z) = 2T_{2^n}(z/2)$ for the Chebyshev polynomial of @def:sw-chebyshev-polynomial, which explains the name. On the segment the angle $t$ doubles, so $f$ is conjugate there to $t \mapsto 2t$ on the circle, folded by $t \mapsto -t$. Outside, $h$ is a conjugacy from $w \mapsto w^2$ on $|w| > 1$ to $f$ on $\mathbb{C} \setminus [-2, 2]$, as @fig:jul-chebyshev shows.

The conjugacy also gives the escape rate of @eq:jul-escape-rate. If $z = h(w)$ with $|w| > 1$, then $f^n(z) = w^{2^n} + w^{-2^n}$, so $2^{-n} \log |f^n(z)| \to \log |w|$ and $G_{-2}(z) = \log |w|$. The level curves of $G_{-2}$ are the ellipses of the figure. For $c = 0$ the conjugacy is the identity, and $G_0(z) = \log |z|$ outside the unit disc, with circles as level curves. In both cases the level curves near $K_c$ follow its shape, and the escape-time pictures of this chapter draw such curves.

::: figure fig:jul-chebyshev {fig=n10-jul-chebyshev panels=2 width=1.0}
The map $h(w) = w + 1/w$. Left, circles $|w| = r$ and rays outside the unit circle. Right, their images: $h$ maps $|w| = r$ onto the ellipse with semi-axes $r + 1/r$ and $r - 1/r$ and foci $\pm 2$, and the unit circle onto $[-2, 2]$, covered twice.
:::

The substitution $z = 2 - 4x$ gives
$$ f(2 - 4x) = 2 - 16x + 16x^2 = 2 - 4L(x), \qquad L(x) = 4x(1 - x) , $$ {#eq:jul-logistic-chebyshev}
so on the segment $f$ is the logistic map with $\mu = 4$ (@def:logi-logistic-map), whose chaos comes from its conjugacy with the tent map (@prop:orb-tent-logistic). The fixed points of $f$ are the roots of $z^2 - z - 2 = 0$, namely $2$ and $-1$, with the derivatives $f'(2) = 4$ and $f'(-1) = -2$. They correspond to the fixed points $x = 0$ and $x = 3/4$ of $L$, with the same derivatives, as a conjugacy demands.

The two examples show the two shapes a Julia set can take for $c \in M$. For $c = 0$ the filled set has an interior and $J_0$ bounds it. For $c = -2$ the filled set is all boundary. In both, $J_c$ is the closure of the periodic points, the map on $J_c$ is chaotic, and every periodic point in $J_c$ repels. @sec:jul-basins and @sec:jul-properties show that these traits hold for every $c$.

::: check chk:jul-examples
1. Find the points of period $2$ of $z \mapsto z^2$ and of $z \mapsto z^2 - 2$.
2. Which point $w$ with $|w| > 1$ does $h$ send to $z = 3$?
3. Show that $f^n(z) \to \infty$ for every $z$ off $[-2, 2]$ when $c = -2$, using only $|h(w)| \ge |w| - 1/|w|$.
:::
