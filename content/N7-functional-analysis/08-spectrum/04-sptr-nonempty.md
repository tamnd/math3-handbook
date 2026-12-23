---
title: The spectrum is not empty
---

A complex matrix has an eigenvalue, since its characteristic polynomial has a root. An operator has no characteristic polynomial, and @ex:sptr-shift-no-eigenvalue shows that it need not have an eigenvalue. This section proves that its spectrum is still not empty. The proof has four steps, and it uses only Green's theorem of N2 from complex analysis. In this section $X$ is a complex Banach space with $X \ne \{0\}$, and $T \in B(X)$.

## Step 1: the resolvent identity

::: proposition prop:sptr-resolvent-identity (The resolvent identity)
Let $z$ and $w$ be in the resolvent set of $T$. Then
$$ R(z) - R(w) = (w - z) \, R(z) R(w) , $$ {#eq:sptr-resolvent-identity}
and $R(z) R(w) = R(w) R(z)$.
:::

::: proof
Insert $(w - T) R(w) = I$ on the right and $R(z) (z - T) = I$ on the left:
$$ R(z) - R(w) = R(z) \big( (w - T) - (z - T) \big) R(w) = (w - z) \, R(z) R(w) . $$
Exchange $z$ and $w$. This gives $R(w) - R(z) = (z - w) R(w) R(z)$. The sum of the two identities is $0 = (w - z) \big( R(z) R(w) - R(w) R(z) \big)$, so the two products agree for $z \ne w$. For $z = w$ there is nothing to prove.
:::

::: lean prop:sptr-resolvent-identity
:::

Divide @eq:sptr-resolvent-identity by $z - w$, and let $z \to w$. Since the resolvent is continuous (@thm:sptr-closed-bounded),
$$ \frac{R(z) - R(w)}{z - w} = - R(z) R(w) \to - R(w)^2 . $$
So the resolvent has a complex derivative, with values in $B(X)$.

## Step 2: the Cauchy-Riemann equations

We turn the operators into numbers. Fix $x \in X$ and a bounded functional $f \in X^*$, and put $g(z) = f(R(z) x)$ on the resolvent set. Write $z = s + i t$ with $s, t$ real. A function $h$ of $z$ satisfies the Cauchy-Riemann equations if $\partial h/\partial t = i \, \partial h/\partial s$.

::: lemma lem:sptr-cauchy-riemann (The resolvent satisfies the Cauchy-Riemann equations)
1. The function $g(z) = f(R(z) x)$ has continuous partial derivatives on the resolvent set of $T$, with
$$ \frac{\partial g}{\partial s} = - f \big( R(z)^2 x \big) , \qquad \frac{\partial g}{\partial t} = - i \, f \big( R(z)^2 x \big) = i \, \frac{\partial g}{\partial s} . $$
2. Let $h$ have continuous partial derivatives on an open set $\Omega$, with $\partial h/\partial t = i \, \partial h/\partial s$. Let $0 < r_1 < r_2$, and let $\Omega$ contain the closed annulus $r_1 \le |z| \le r_2$. Then the means
$$ m(r) = \frac{1}{2 \pi} \int_0^{2\pi} h(r e^{i\theta}) \, d\theta $$
are equal for $r = r_1$ and $r = r_2$.
:::

::: proof
For part 1, apply $f$ to @eq:sptr-resolvent-identity, at $z = w + \tau$ and at $z = w + i \tau$ with real $\tau \to 0$:
$$ \frac{g(w + \tau) - g(w)}{\tau} = - f \big( R(w + \tau) R(w) x \big) , \qquad \frac{g(w + i \tau) - g(w)}{\tau} = - i \, f \big( R(w + i \tau) R(w) x \big) . $$
By the continuity of $R$, these tend to $- f(R(w)^2 x)$ and to $- i f(R(w)^2 x)$. The partial derivatives are continuous, since $|f(R(z)^2 x) - f(R(w)^2 x)| \le \lVert f \rVert \lVert R(z)^2 - R(w)^2 \rVert \lVert x \rVert$.

For part 2, the open set $\Omega' = \Omega \setminus \{0\}$ contains the annulus $\Gamma = \{ z : r_1 \le |z| \le r_2 \}$. Let $\varphi(z) = h(z)/z$ on $\Omega'$. The function $1/z$ satisfies the Cauchy-Riemann equations, and the product rule gives $\partial_t \varphi = (\partial_t h)/z + h \, \partial_t (1/z) = i \, \partial_s \varphi$. Take the field $(P, Q) = (- i \varphi, \varphi)$ on $\Omega'$. Its curl is
$$ \frac{\partial Q}{\partial s} - \frac{\partial P}{\partial t} = \partial_s \varphi + i \, \partial_t \varphi = \partial_s \varphi - \partial_s \varphi = 0 . $$
On the circle $C_r$ run counterclockwise, $z = r e^{i\theta}$, $ds = - r \sin\theta \, d\theta$ and $dt = r \cos\theta \, d\theta$. So $P \, ds + Q \, dt = - i \varphi (ds + i \, dt) = - i \varphi \cdot i z \, d\theta = h \, d\theta$. Apply Green's theorem (@thm:green-general) to the real and the imaginary parts of the field, on the annulus, as in @eq:green-annulus:
$$ 2 \pi \, m(r_2) - 2 \pi \, m(r_1) = \int_{C_{r_2}} P \, ds + Q \, dt - \int_{C_{r_1}} P \, ds + Q \, dt = \iint_\Gamma 0 \, dA = 0 . $$
:::

::: lean lem:sptr-cauchy-riemann
:::

The mean $m(r)$ is the average of $h$ over the circle with respect to the angle $\theta$. It is not the contour integral $\int h \, dz$ of N5, but part 2 plays the same part for means as Cauchy's theorem on an annulus plays for contour integrals. @fig:sptr-circles shows the circles for a matrix.

::: example ex:sptr-means-diagonal (Means for a diagonal matrix)
Let $T$ be the diagonal matrix with the entries $1$ and $2$, let $x = (1, 1)$, and let $f(y) = y_1 + y_2$. Then $g(z) = \frac{1}{z - 1} + \frac{1}{z - 2}$. For $|z| = r > |a|$, the geometric series $\frac{1}{z - a} = \sum_{n \ge 0} a^n z^{-n-1}$ converges uniformly in $\theta$, and each term has the mean $0$. For $r < |a|$, $\frac{1}{z - a} = - \sum_{n \ge 0} z^n a^{-n-1}$, with the mean $-1/a$. So $m(r) = -\frac32$ for $0 < r < 1$, $m(r) = -\frac12$ for $1 < r < 2$, and $m(r) = 0$ for $r > 2$. The mean changes only where the circle meets the spectrum.
:::

::: figure fig:sptr-circles {fig=n7-sptr-circles width=0.95}
Left: the spectrum $\{1, 2\}$ of the diagonal matrix of @ex:sptr-means-diagonal (dots), with circles about $0$ of the radii $\frac12$, $\frac32$ and $\frac52$, and the annulus $\frac54 \le |z| \le \frac74$ shaded. Right: the mean $m(r)$ of $g$ on the circle of radius $r$. It is constant on each interval of $r$ where the annulus contains no point of the spectrum.
:::

## Steps 3 and 4: the limits of the mean

::: theorem thm:sptr-nonempty (The spectrum is not empty)
Let $X \ne \{0\}$ be a complex Banach space, and let $T \in B(X)$. Then $\sigma(T)$ is not empty.
:::

::: proof
Suppose that $\sigma(T)$ is empty, so that the resolvent set is $\mathbb{C}$. Fix $x \in X$ and $f \in X^*$, and let $g(z) = f(R(z) x)$. By @lem:sptr-cauchy-riemann, the mean $m(r)$ of $g$ on the circle of radius $r$ is the same number $m$ for all $r > 0$.

Let $r \to 0$. The function $g$ is continuous, so it is uniformly continuous on the disc $|z| \le 1$, and $g(r e^{i\theta}) \to g(0)$ uniformly in $\theta$. So $m = g(0) = f(R(0) x)$. Here $R(0) = (-T)^{-1} = - T^{-1}$, so $m = - f(T^{-1} x)$.

Let $r \to \infty$. For $r \ge 2 \lVert T \rVert$ and $|z| = r$, @eq:sptr-neumann gives $\lVert R(z) \rVert \le 1/(r - \lVert T \rVert) \le 2/r$. So $|m| \le 2 \lVert f \rVert \lVert x \rVert / r$ for all large $r$, and $m = 0$.

So $f(T^{-1} x) = 0$ for all $x \in X$ and $f \in X^*$. Take $x \ne 0$, which exists since $X \ne \{0\}$. Then $T^{-1} x \ne 0$. A norming functional of Section 4.3, in its complex form (@exr:hahn-complex-real), gives an $f \in X^*$ with $f(T^{-1} x) = \lVert T^{-1} x \rVert \ne 0$. This is a contradiction.
:::

::: lean thm:sptr-nonempty
:::

The proof needs complex scalars twice. The Cauchy-Riemann equations compare the derivatives in the directions $1$ and $i$, and the circles $r e^{i\theta}$ lie in the complex plane. The rotation of Section 8.1 shows that the theorem fails for real scalars. Section 8.7 gives a shorter proof with Liouville's theorem of N5.

::: check chk:sptr-nonempty
1. Check the resolvent identity for $T = 0$ on $X = \mathbb{C}$.
2. For the matrix of @ex:sptr-means-diagonal, take $x = (1, 0)$ and $f(y) = y_1$. Find $m(r)$ for $r \ne 1$.
3. Where does the proof of @thm:sptr-nonempty use the hypothesis $X \ne \{0\}$? What is $\sigma(T)$ for the only operator on $X = \{0\}$?
:::
