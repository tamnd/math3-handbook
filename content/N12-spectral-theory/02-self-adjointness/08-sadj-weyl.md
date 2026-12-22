---
title: Weyl's alternative
---

For $-i \frac{d}{dx}$ the deficiency indices were read off from $e^{\pm x}$. For $\tau = -\frac{d^2}{dx^2} + q$ on a half-line the solutions of $\tau u = \pm i u$ are rarely known in closed form. In 1910, before the abstract theory existed, Weyl found a way to decide whether they are square integrable without solving the equation.

Throughout this section $q$ is real and continuous on $[0, \infty)$, and $\tau u = -u'' + q u$. For every $z \in \mathbb{C}$ and every point $x_0 \ge 0$, the equation $\tau u = z u$ is the linear system $(u, u')' = (u', (q - z) u)$. By the theorem of Picard and Lindelöf (@thm:cmap-picard-lindelof), applied on each interval $[0, b]$, it has a unique solution on $[0, \infty)$ with given $u(x_0)$ and $u'(x_0)$. The solutions form a space of dimension $2$. For two solutions $u, v$ of the same equation, the Wronskian $W(u, v) = u v' - u' v$ is constant, since $W' = u v'' - u'' v = 0$.

## Green's identity

For functions $v, w$ of class $C^2$ on $[a, b]$ let $[v, w] = \bar v w' - \bar v' w$. Two integrations by parts give Green's identity
$$ \int_a^b \big( \bar v \, \tau w - \overline{\tau v} \, w \big) \, dx = [v, w](a) - [v, w](b) . $$ {#eq:sadj-green}
This is @eq:sadj-boundary-form-interval with a potential; the term $q$ cancels because $q$ is real.

::: definition def:sadj-limit-point (Limit point and limit circle)
The expression $\tau$ is in the **limit circle case** at $\infty$ if for some $z \in \mathbb{C}$ every solution of $\tau u = z u$ lies in $L^2(0, \infty)$. Otherwise it is in the **limit point case** at $\infty$.
:::

Since solutions are continuous on $[0, \infty)$, only their behaviour near $\infty$ matters. The definition looks as if it depends on $z$. Weyl's theorem says that it does not.

::: theorem thm:sadj-weyl-alternative (Weyl's alternative)
1. If every solution of $\tau u = z_0 u$ lies in $L^2(0, \infty)$ for one $z_0 \in \mathbb{C}$, then every solution of $\tau u = z u$ lies in $L^2(0, \infty)$ for every $z \in \mathbb{C}$.
2. For $\operatorname{Im} z \ne 0$ the equation $\tau u = z u$ has a solution $u \ne 0$ in $L^2(0, \infty)$. In the limit point case it is unique up to a factor.
:::

::: proof
Part 1. Let $u_1, u_2$ be solutions of $\tau u = z_0 u$ with $W(u_1, u_2) = 1$, both in $L^2(0, \infty)$, and let $u$ solve $\tau u = z u$. Then $-u'' + (q - z_0) u = (z - z_0) u$, and variation of constants gives, for $c \ge 0$, constants $c_1, c_2$ with
$$ u(x) = c_1 u_1(x) + c_2 u_2(x) - (z - z_0) \int_c^x G(x, t) \, u(t) \, dt , \qquad G(x, t) = u_1(t) u_2(x) - u_1(x) u_2(t) . $$
(Differentiate twice to check; the upper limit of the integral contributes $W(u_1, u_2) = 1$ times the factor $-(z - z_0) u(x)$.) Let $M_c = \max(\lVert u_1 \rVert_{L^2(c, \infty)}, \lVert u_2 \rVert_{L^2(c, \infty)})$, and let $N(x) = \lVert u \rVert_{L^2(c, x)}$, which increases with $x$. By the Cauchy-Schwarz inequality, $\big| \int_c^s G(s, t) u(t) \, dt \big| \le \big( |u_1(s)| + |u_2(s)| \big) M_c N(x)$ for $c \le s \le x$. Taking the $L^2(c, x)$ norm in $s$, $N(x) \le (|c_1| + |c_2|) M_c + 2 |z - z_0| M_c^2 N(x)$. Since $M_c \to 0$ as $c \to \infty$, we can choose $c$ with $2 |z - z_0| M_c^2 \le \frac{1}{2}$. Then $N(x) \le 2 (|c_1| + |c_2|) M_c$ for all $x \ge c$, so $u \in L^2(c, \infty)$, and $u$ is continuous on $[0, c]$.

Part 2 is proved below with Weyl's circles. Uniqueness: if two independent solutions were in $L^2$, then all would be, and $\tau$ would be in the limit circle case.
:::

## Weyl's circles

Fix $z = x + i y$ with $y > 0$ and an angle $\alpha \in [0, \pi)$. Let $\theta$ and $\varphi$ be the solutions of $\tau u = z u$ with $\theta(0) = \cos\alpha$, $\theta'(0) = -\sin\alpha$, $\varphi(0) = \sin\alpha$ and $\varphi'(0) = \cos\alpha$. Then $W(\theta, \varphi) = 1$, and $\varphi$ satisfies the condition $\cos\alpha \, u(0) - \sin\alpha \, u'(0) = 0$. For $m \in \mathbb{C}$ let $\psi_m = \theta + m \varphi$. Apply @eq:sadj-green on $[0, b]$ with $v = w = \psi_m$. The left side is $(z - \bar z) \int_0^b |\psi_m|^2 = 2 i y \int_0^b |\psi_m|^2$, and $[\psi, \psi] = 2 i \operatorname{Im}(\bar \psi \psi')$. At $0$, $\operatorname{Im}(\bar \psi_m(0) \psi_m'(0)) = \operatorname{Im}\big( (\cos\alpha + \bar m \sin\alpha)(-\sin\alpha + m \cos\alpha) \big) = \operatorname{Im} m$. So
$$ y \int_0^b |\psi_m|^2 \, dx = \operatorname{Im} m - \operatorname{Im}\big( \overline{\psi_m(b)} \, \psi_m'(b) \big) . $$ {#eq:sadj-weyl-identity}

::: lemma lem:sadj-weyl-circles (Weyl's circles)
For $b > 0$ the set
$$ D_b = \Big\{ m \in \mathbb{C} : y \int_0^b |\psi_m|^2 \, dx \le \operatorname{Im} m \Big\} = \big\{ m : \operatorname{Im}\big( \overline{\psi_m(b)} \, \psi_m'(b) \big) \ge 0 \big\} $$
is a closed disk in the upper half-plane with radius $r_b = \big( 2 y \int_0^b |\varphi|^2 \big)^{-1}$. If $b < b'$, then $D_{b'} \subset D_b$.
:::

::: proof
The two descriptions agree by @eq:sadj-weyl-identity. Let $Q(m) = \operatorname{Im}(\overline{\psi_m(b)} \psi_m'(b)) = \frac{1}{2i} [\psi_m, \psi_m](b)$. Expanding, and using $[\varphi, \theta] = -\overline{[\theta, \varphi]}$,
$$ Q(m) = a |m|^2 + 2 \operatorname{Re}(e \, m) + d , \qquad a = \tfrac{1}{2i} [\varphi, \varphi](b) , \quad e = \tfrac{1}{2i} [\theta, \varphi](b) , \quad d = \tfrac{1}{2i} [\theta, \theta](b) , $$
with $a$ and $d$ real. By @eq:sadj-weyl-identity for $\varphi$ itself (where the term at $0$ is $\operatorname{Im}(\sin\alpha \cos\alpha) = 0$), $a = -y P$ with $P = \int_0^b |\varphi|^2 > 0$. So $Q(m) \ge 0$ means $\big| m - \frac{\bar e}{y P} \big|^2 \le \frac{|e|^2 - a d}{a^2}$. To compute the right side, let $M$ be the matrix with the columns $(\theta(b), \theta'(b))$ and $(\varphi(b), \varphi'(b))$, and $J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Then $[v, w](b) = \bar V^{\mathsf T} J W$ for the columns $V, W$ of $v, w$, so the matrix $M^* J M$ has the entries $[\theta, \theta]$, $[\theta, \varphi]$, $[\varphi, \theta]$ and $[\varphi, \varphi]$. Its determinant is $[\theta, \theta][\varphi, \varphi] + |[\theta, \varphi]|^2 = |\det M|^2 \det J = W(\theta, \varphi)^2 = 1$. Since $[\theta, \theta][\varphi, \varphi] = (2i)^2 a d = -4 a d$ and $|[\theta, \varphi]|^2 = 4 |e|^2$, this gives $|e|^2 - a d = \frac{1}{4}$, so $D_b$ is the disk with center $\frac{\bar e}{y P}$ and radius $\frac{1}{2 |a|} = \frac{1}{2 y P}$. For $m \in D_b$, $\operatorname{Im} m \ge y \int_0^b |\psi_m|^2 > 0$, since $\psi_m \ne 0$. The integral in the first description of $D_b$ increases with $b$, so the disks are nested.
:::

Now we finish the proof of @thm:sadj-weyl-alternative. The disks $D_b$ are compact and nested, so their intersection $D_\infty$ is not empty. It is a point if $r_b \to 0$ and a disk of radius $r_\infty > 0$ otherwise; hence the names. For $m \in D_\infty$, $y \int_0^b |\psi_m|^2 \le \operatorname{Im} m$ for all $b$, so $\psi_m$ is a nonzero solution in $L^2(0, \infty)$. For $\operatorname{Im} z < 0$ take complex conjugates: $\bar u$ solves $\tau \bar u = \bar z \bar u$, because $q$ is real. Moreover $r_\infty > 0$ if and only if $\varphi \in L^2(0, \infty)$. In that case $\varphi$ and $\psi_m$ are two independent square integrable solutions, and $\tau$ is in the limit circle case. In the limit point case $r_\infty = 0$ and $\varphi \notin L^2(0, \infty)$.

::: algorithm alg:sadj-weyl-circle (Weyl's circle at $b$)
1. input: the potential $q$, a number $z$ with $y = \operatorname{Im} z > 0$, the angle $\alpha$, the point $b$ and a number $N$ of steps
2. let $s = b / N$, and at $x = 0$ let $(\theta, \theta', \varphi, \varphi', P) = (\cos\alpha, -\sin\alpha, \sin\alpha, \cos\alpha, 0)$
3. for $j = 0, \dots, N - 1$, advance the system $\theta'' = (q - z) \theta$, $\varphi'' = (q - z) \varphi$, $P' = |\varphi|^2$ from $js$ to $(j + 1)s$ by one step of the classical Runge-Kutta method
4. let $e = \frac{1}{2i} \big( \bar\theta \varphi' - \bar\theta' \varphi \big)$ at $b$
5. return the center $\frac{\bar e}{y P}$ and the radius $\frac{1}{2 y P}$
:::

The Go function `WeylCircle` implements the algorithm. With $z = i$, $\alpha = 0$ and $N = 4000 b$, the radius at $b = 2, 3, 6$ is $0.1741$, $0.0396$, $0.0006$ for $q = 0$ and $0.3761$, $0.3010$, $0.2437$ for $q = -x^4$.

For $q = 0$ the solution of $-u'' = i u$ in $L^2$ is $e^{-\omega x}$ with $\omega = \frac{1 - i}{\sqrt 2}$, which is $\theta - \omega \varphi$; the circles shrink to the point $m = -\omega = \frac{-1 + i}{\sqrt 2} \approx -0.7071 + 0.7071i$. For $q = -x^4$ the radius decreases more and more slowly towards a positive limit near $0.2$ (@fig:sadj-weyl-circles).

::: figure fig:sadj-weyl-circles {fig=n12-sadj-weyl-circles width=0.95}
Weyl's circles $\partial D_b$ for $z = i$ and the condition $u(0) = 0$. Left: $q = 0$ and $b = 1.5, 2, 3$; the circles shrink to the point $\frac{-1 + i}{\sqrt 2}$, the limit point case. Right: $q = -x^4$ and $b = 1.5, 2, 3, 6$; the circles shrink to a circle of positive radius, the limit circle case.
:::

## Self-adjointness on the half-line

For $\alpha \in [0, \pi)$ let $A_\alpha = \tau$ on the $u \in C^2[0, \infty)$ that vanish outside a bounded set and satisfy $\cos\alpha \, u(0) - \sin\alpha \, u'(0) = 0$. For two such functions $[v, u](0) = 0$, because $(u(0), u'(0))$ and $(v(0), v'(0))$ are both multiples of the real vector $(\sin\alpha, \cos\alpha)$. So @eq:sadj-green on a large interval shows that $A_\alpha$ is symmetric.

::: corollary cor:sadj-weyl-self-adjoint (Weyl's criterion)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
$A_\alpha$ is essentially self-adjoint if and only if $\tau$ is in the limit point case at $\infty$. In the limit circle case $A_\alpha$ has the deficiency indices $(1, 1)$.
:::

::: proof
Let $v \in D(A_\alpha^*)$ with $A_\alpha^* v = \pm i v$. On a bounded interval $(a, b) \subset (0, \infty)$, $A_\alpha$ contains $\tau$ on $C_c^\infty(a, b)$, whose adjoint is $\tau$ on $H^2(a, b)$ by @sec:sadj-adjoint and @prop:sadj-sum-product. So $v \in H^2(a, b)$, and $v'' = (q \mp i) v$ is continuous: $v$ is a classical solution of $\tau v = \pm i v$ on $[0, \infty)$. For $u \in D(A_\alpha)$, @eq:sadj-green gives $0 = \langle v, \tau u \rangle - \langle \tau v, u \rangle = [v, u](0) = \overline{v(0)} u'(0) - \overline{v'(0)} u(0)$. With a $u$ that has $(u(0), u'(0)) = (\sin\alpha, \cos\alpha)$, this says that $v$ satisfies the condition at $0$. So $v$ is a multiple of $\varphi(\cdot, \pm i)$, the solution with $\varphi(0) = \sin\alpha$ and $\varphi'(0) = \cos\alpha$.

Conversely, if $\varphi(\cdot, \pm i) \in L^2(0, \infty)$, the same identity shows that it lies in $\ker(A_\alpha^* \mp i)$. Hence $n_\pm = 1$ if $\varphi(\cdot, \pm i) \in L^2(0, \infty)$ and $n_\pm = 0$ otherwise. Since $\varphi(\cdot, -i) = \overline{\varphi(\cdot, i)}$, $n_+ = n_-$. By the end of the proof of @thm:sadj-weyl-alternative, $\varphi(\cdot, i) \in L^2$ exactly in the limit circle case. @cor:sadj-essential-criterion finishes the proof.
:::

In the limit circle case the self-adjoint extensions of $A_\alpha$ form a circle, like the momenta on $(0, 1)$: a particle that reaches infinity needs a rule for coming back. A potential that is bounded below never lets this happen.

::: proposition prop:sadj-bounded-below (Potentials bounded below)
If $q \ge -C$ on $[0, \infty)$ for a constant $C$, then $\tau$ is in the limit point case at $\infty$.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
The proof is @exr:sadj-bounded-below: for real $\lambda < -C$, the solution of $\tau u = \lambda u$ with $u(0) = u'(0) = 1$ is convex while it is positive, so it never falls below $1$. For $q = 0$, $-\frac{d^2}{dx^2}$ on $C^2$ functions with compact support and a condition at $0$ is essentially self-adjoint.

## A particle that escapes

::: example ex:sadj-quartic (The potential $-x^4$)
Let $q(x) = -x^4$. We show that every real solution of $u'' = -x^4 u$, the equation $\tau u = 0$, is $O(1/x)$, so all solutions are in $L^2(0, \infty)$ and $\tau$ is in the limit circle case. Let
$$ H = \frac{u'^2}{x^2} + x^2 u^2 + \frac{2 u u'}{x^3} = \Big( \frac{u'}{x} + \frac{u}{x^2} \Big)^2 + u^2 \Big( x^2 - \frac{1}{x^4} \Big) \qquad (x \ge 1) . $$
Differentiating and using $u'' = -x^4 u$, all terms cancel except $H' = -\frac{6 u u'}{x^4}$. For $x \ge 2$ the second form gives $u^2 \le \frac{2H}{x^2}$. The first form gives $\big| \frac{u'}{x} + \frac{u}{x^2} \big| \le \sqrt{H}$, so $\frac{|u'|}{x} \le \sqrt{H} + \frac{|u|}{x^2} \le 2 \sqrt{H}$. Hence $|H'| \le \frac{12 \sqrt 2 \, H}{x^4} \le \frac{17 H}{x^4}$. By Gronwall's argument $H(x) \le H(2) e^{17 / 24}$ for $x \ge 2$, so $u^2 \le \frac{2H}{x^2}$ is integrable. The real and imaginary parts of a complex solution are real solutions.
:::

The classical picture explains this. A particle of energy $E \ge 0$ with the Hamiltonian $p^2 + q(x)$ moves by $x' = 2 \sqrt{E + x^4}$, and from $x = 1$ it reaches $\infty$ in a time at most $\int_1^\infty \frac{dx}{2 x^2} = \frac{1}{2}$ (@fig:sadj-escape). A boundary condition at $\infty$ says how the quantum particle comes back.

::: figure fig:sadj-escape {fig=n12-sadj-escape width=0.85}
Classical motion with the energy $0$ from $x = 1$. In the potential $-x^4$ the particle moves by $x(t) = \frac{1}{1 - 2t}$ and reaches infinity at $t = \frac{1}{2}$ (dashed). In the potential $-x^2$ it moves by $x(t) = e^{2t}$ and is at a finite place at every time.
:::

## The inverse square potential

Let $q$ be continuous on $(0, \infty)$, possibly unbounded near $0$. Then $\tau$ is in the limit circle case at $0$ if every solution of $\tau u = z u$ lies in $L^2(0, 1)$, and @thm:sadj-weyl-alternative holds at $0$: the proof of part 1 runs with $c \to 0$ instead of $c \to \infty$.

::: proposition prop:sadj-inverse-square (The inverse square potential)
Let $q(x) = \frac{c}{x^2}$ on $(0, \infty)$ with $c$ real. Then $\tau$ is in the limit point case at $0$ if and only if $c \ge \frac{3}{4}$.
:::

The proof is @exr:sadj-inverse-square. The equation $\tau u = 0$ has the solutions $x^a$ with $a(a - 1) = c$, that is
$$ a_\pm = \frac{1}{2} \pm \sqrt{\frac{1}{4} + c} , $$ {#eq:sadj-inverse-square-exponents}
and $x^a \in L^2(0, 1)$ exactly when $a > -\frac{1}{2}$. The exponent $a_+ \ge \frac{1}{2}$ is always good, and $a_- > -\frac{1}{2}$ means $c < \frac{3}{4}$ (@fig:sadj-inverse-square). For $c = 0$ the end is regular and limit circle. For $c = \frac{3}{4}$ the exponents are $\frac{3}{2}$ and $-\frac{1}{2}$, and $x^{-1/2} \notin L^2(0, 1)$, so the end is limit point, at the border.

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
At $\infty$ the potential $\frac{c}{x^2}$ is bounded on $[1, \infty)$, so $\tau$ is in the limit point case there by @prop:sadj-bounded-below. By the version of @cor:sadj-weyl-self-adjoint for two singular ends [@teschl2014, Chapter 9], the minimal operator on $C_c^\infty(0, \infty)$ is essentially self-adjoint for $c \ge \frac{3}{4}$. For $c < \frac{3}{4}$ it needs one condition at $0$. For $c = l(l + 1)$ this is the radial part of $-\Delta$ in $\mathbb{R}^3$ on functions of angular momentum $l$, and only $l = 0$ needs a condition, the one behind @exr:sadj-punctured-laplacian.

::: figure fig:sadj-inverse-square {fig=n12-sadj-inverse-square width=0.85}
The exponents $a_\pm = \frac{1}{2} \pm \sqrt{\frac{1}{4} + c}$ of the solutions $x^a$ of $-u'' + \frac{c}{x^2} u = 0$, against $c \ge -\frac{1}{4}$. The solution $x^a$ is square integrable near $0$ above the dashed line $a = -\frac{1}{2}$ (shaded). The lower branch leaves the shaded region at $c = \frac{3}{4}$; the dots mark $c = 0$, $\frac{3}{4}$ and $2$.
:::

::: check chk:sadj-weyl
1. Check @eq:sadj-weyl-identity for $q = 0$, $z = i$, $\alpha = 0$ and $m = \frac{-1 + i}{\sqrt 2}$ by letting $b \to \infty$.
2. Is $-\frac{d^2}{dx^2} + x^2$ on $(0, \infty)$ in the limit point case at $\infty$? And $-\frac{d^2}{dx^2} - x^4$?
3. Find the exponents $a_\pm$ for $c = -\frac{3}{16}$, and decide the case at $0$.
:::
