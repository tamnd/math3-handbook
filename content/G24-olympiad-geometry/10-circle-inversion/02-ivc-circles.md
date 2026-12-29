---
title: Lines and circles
---

Invert many points of a line, and the images seem to lie on a circle through $O$. Points of a circle seem to go to a circle, but the centre does not go to the centre. This section proves both pictures.

## Four cases

Recall that the power of $O$ for a circle $\omega$ with the centre $P$ and the radius $\rho$ is $\operatorname{pow}(O, \omega) = \lvert OP \rvert^2 - \rho^2$. It is positive when $O$ is outside $\omega$, zero on $\omega$ and negative inside.

::: theorem thm:ivc-line-circle (Images of lines and circles) {lean="none: G24 writes no Lean; Mathlib has the case of a circle through the centre as EuclideanGeometry.image_inversion_sphere_dist_center in Mathlib/Geometry/Euclidean/Inversion/ImageHyperplane.lean"}
Take the inversion with the centre $O$ and the radius $k$, and write $X'$ for the image of $X$.

(a) If a line $\ell$ passes through $O$, the image of $\ell$ without $O$ is $\ell$ without $O$.

(b) Let a line $\ell$ not pass through $O$, and let $A$ be the foot of the perpendicular from $O$ to $\ell$. The image of $\ell$ is the circle with the diameter $OA'$ without the point $O$. This circle has the diameter $k^2 / \lvert OA \rvert$, and its tangent at $O$ is parallel to $\ell$.

(c) Let a circle $\omega$ pass through $O$, and let $OB$ be a diameter of $\omega$. The image of $\omega$ without $O$ is the line through $B'$ perpendicular to $OB$. This line does not pass through $O$, and it is parallel to the tangent to $\omega$ at $O$.

(d) Let a circle $\omega$ with the centre $P$ and the radius $\rho$ not pass through $O$, and put $p = \operatorname{pow}(O, \omega)$. Let $h$ be the homothety with the centre $O$ and the factor $\lambda = k^2/p$. Then the image of $\omega$ is the circle $h(\omega)$, with the centre $Q = O + \lambda(P - O)$ and the radius $k^2 \rho / \lvert p \rvert$. If $P \ne O$, then $Q \ne P'$. If $P = O$, the image is the circle with the centre $O$ and the radius $k^2/\rho$.

(e) In (d), write $\omega'$ for the image. For every point $X \ne O$,
$$ \operatorname{pow}(X', \omega') = \frac{k^4 \operatorname{pow}(X, \omega)}{p \, \lvert OX \rvert^2} . $$ {#eq:ivc-power}
So if $O$ is outside $\omega$, a point is inside $\omega$ exactly when its image is inside $\omega'$. If $O$ is inside $\omega$, a point is inside $\omega$ exactly when its image is outside $\omega'$.
:::

::: figure fig:ivc-line-circle {fig=g24-ivc-line-circle width=0.95}
(a) The image of a line $\ell$ that does not pass through $O$ is the circle with the diameter $OA'$, without $O$. The right angle at $A$ becomes the right angle at $X'$. (b) The image of the circle $\omega$ is a circle with the centre $Q$, and $Q$ is not the image $P'$ of the centre $P$.
:::

::: proof
(a) A point $X \ne O$ of $\ell$ and its image are on one ray from $O$, so $X'$ is on $\ell$. Each point $Y \ne O$ of $\ell$ is the image of $Y'$, which is on $\ell$ too.

(b) Let $\sigma$ be the circle with the diameter $OA'$ (@fig:ivc-line-circle (a)). The point $A'$ is the image of $A$, and $A'$ is on $\sigma$. Let $X \ne A$ be a point of $\ell$. Then $O$, $A$, $X$ are not collinear, and $\angle OAX = 90^\circ$. By @lem:ivc-similar (b), $\angle OX'A' = \angle OAX = 90^\circ$, so $X'$ is on $\sigma$ by @cor:cir-semicircle (b). Conversely, let $Y \ne O$ be a point of $\sigma$ other than $A'$, and put $X = Y'$, so that $X' = Y$. The circle $\sigma$ meets the line $OA$ only at $O$ and $A'$, so $Y$ is not on this line, and neither is $X$. By @cor:cir-semicircle (a) and @lem:ivc-similar (b), $\angle OAX = \angle OYA' = 90^\circ$. So $X$ is on $\ell$, which is the line through $A$ perpendicular to $OA$. The diameter is $\lvert OA' \rvert = k^2/\lvert OA \rvert$. The tangent at $O$ is perpendicular to $OA'$ (@thm:cir-tangent-radius), and so is $\ell$, so the two lines are parallel.

(c) The point $B$ is not $O$, and $B'$ is on the ray $OB$. Let $\ell$ be the line through $B'$ perpendicular to $OB$. Then $B'$ is the foot of the perpendicular from $O$ to $\ell$, and $(B')' = B$. By (b), the image of $\ell$ is the circle with the diameter $OB$ without $O$, which is $\omega$ without $O$. Twice is once, so the image of $\omega$ without $O$ is $\ell$. The tangent to $\omega$ at $O$ is perpendicular to $OB$, so it is parallel to $\ell$.

(d) Let $X$ be a point of $\omega$. Then $X \ne O$. The line $OX$ meets $\omega$ at $X$ and at a second point $Y$, with $Y = X$ when the line touches $\omega$. Take a ruler on this line with the unit vector $w$, as in the proof of @prop:hmt-image (b), so that $Z - O = \overline{OZ}\,w$ for each point $Z$ of the line. By @prop:rax-power, $\overline{OX} \cdot \overline{OY} = p$. Hence $Y - O = (p / \lvert OX \rvert^2)(X - O)$, and
$$ X' - O = \frac{k^2}{\lvert OX \rvert^2} (X - O) = \frac{k^2}{p} (Y - O) . $$
So $X' = h(Y)$. The map from $X$ to $Y$ takes $\omega$ onto $\omega$, because the second point of $Y$ is $X$ again. So the image of $\omega$ is $h(\omega)$. By @prop:hmt-image (c), this is the circle with the centre $h(P) = Q$ and the radius $\lvert \lambda \rvert \rho$. If $P \ne O$, then $P' = O + (k^2/\lvert OP \rvert^2)(P - O)$. This equals $Q$ only if $p = \lvert OP \rvert^2$, that is $\rho = 0$, which is false. If $P = O$, then $p = -\rho^2$, and $h(\omega)$ has the centre $O$ and the radius $k^2/\rho$.

(e) Let $X \ne O$ be any point. Put $\mu = p/\lvert OX \rvert^2$ and $Y = O + \mu(X - O)$. The computation of (d) gives $X' = h(Y)$ again. Put $f(t) = \operatorname{pow}(O + t(X - O), \omega)$. Expanding the square gives $f(t) = \lvert OX \rvert^2 t^2 + 2ct + p$ with a number $c$. As $\mu \lvert OX \rvert^2 = p$, we get $\mu f(1) = p + 2\mu c + \mu^2 \lvert OX \rvert^2 = f(\mu)$. So $\operatorname{pow}(Y, \omega) = \mu \operatorname{pow}(X, \omega)$. A homothety multiplies all distances by $\lvert \lambda \rvert$, so $\operatorname{pow}(h(Y), h(\omega)) = \lambda^2 \operatorname{pow}(Y, \omega)$. Together,
$$ \operatorname{pow}(X', \omega') = \frac{k^4}{p^2} \cdot \frac{p}{\lvert OX \rvert^2} \operatorname{pow}(X, \omega) , $$
which is @eq:ivc-power. The factor in front has the sign of $p$, which gives the last two sentences.
:::

So the image of a line or a circle is always a line or a circle. In (a) and (b) the drawn image passes through $O$, but $O$ is not the image of a point. In (c) the image is a whole line, and each of its points is an image. In (d), the line $OP$ is an axis of symmetry of $\omega$ and of the image. So the two points of $\omega$ on the line $OP$ go to the two ends of a diameter of the image. This is the fastest way to find $Q$. If $O$ is inside $\omega$, then $\lambda < 0$, and $O$ is inside the image too.

## A circle in numbers

::: example ex:ivc-numbers (The images in coordinates)
Take $O$ as the origin and $k = 4$. Find the image of the circle $\omega$ with the centre $P = (5, 0)$ and the radius $1$, and the image of the circle $\omega_0$ with the centre $(2, 0)$ and the radius $2$.
:::

*How the figure leads to the idea.* Both circles are symmetric in the $x$-axis, and so are their images. The circle $\omega$ does not pass through $O$, so its image is a circle, and its points on the $x$-axis give a diameter. The circle $\omega_0$ passes through $O$, so its image is a line.

::: proof
The circle $\omega$ meets the $x$-axis at $(4, 0)$ and $(6, 0)$. Their images are $(4, 0)$, which is on $\Gamma$, and $(\tfrac{8}{3}, 0)$. So the image of $\omega$ has the centre $Q = (\tfrac{10}{3}, 0)$ and the radius $\tfrac{2}{3}$. This agrees with @thm:ivc-line-circle (d): $p = 25 - 1 = 24$ and $\lambda = \tfrac{16}{24} = \tfrac{2}{3}$, so $Q = \tfrac{2}{3}(5, 0)$ and the radius is $\tfrac{16}{24}$. The image of the centre is $P' = (\tfrac{16}{5}, 0)$, and $\tfrac{16}{5} \ne \tfrac{10}{3}$.

The circle $\omega_0$ passes through $O$, and $OB$ with $B = (4, 0)$ is a diameter. Here $B' = (4, 0)$, so by @thm:ivc-line-circle (c) the image of $\omega_0$ without $O$ is the line $x = 4$. As a test, the point $(2, 2)$ of $\omega_0$ goes to $\tfrac{16}{8}(2, 2) = (4, 4)$, which is on this line.
:::

The image of $\omega$ lies inside $\Gamma$, and it touches $\Gamma$ at $(4, 0)$, because $\omega$ touches $\Gamma$ there from outside. Touching is the subject of @sec:ivc-angles.

::: check chk:ivc-circles
1. Find the image of the line $x = 2$ for the inversion with the centre $(0, 0)$ and $k = 2$. Which point of the image circle is missing?
2. In @ex:ivc-numbers, test @eq:ivc-power at $X = P = (5, 0)$.
3. A circle has the centre $O$ and the radius $3$, and $k = 6$. What is its image?
4. Can the image of a circle that does not pass through $O$ be a line?
:::
