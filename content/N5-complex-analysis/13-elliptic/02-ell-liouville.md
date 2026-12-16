---
title: Liouville's theorems
---

Liouville found the first general facts about elliptic functions in 1847. They all come from two tools of the earlier chapters: Liouville's theorem for entire functions, and the residue theorem on the boundary of a fundamental parallelogram. Throughout, $\Lambda$ is a lattice with basis $(\omega_1, \omega_2)$, and $P_a$ is the fundamental parallelogram of @def:ell-fundamental-parallelogram.

## No poles, no change

::: theorem thm:ell-liouville-constant (Liouville's first theorem)
An elliptic function without poles is constant.
:::

::: proof
Let $f$ be elliptic without poles. Then $f$ is entire, and in particular continuous on the compact set $\bar P_0$, so $|f| \le C$ there. Every value of $f$ is a value on $P_0$, so $|f| \le C$ on $\mathbb{C}$. By Liouville's theorem (@thm:cif-liouville) $f$ is constant.
:::

::: corollary cor:ell-same-poles (Equal principal parts)
If two elliptic functions for $\Lambda$ have the same poles with the same principal parts, they differ by a constant.
:::

::: proof
Their difference is elliptic, and at each pole the principal parts cancel, so the difference has removable singularities only (@thm:laur-riemann-removable). By @thm:ell-liouville-constant it is constant.
:::

So an elliptic function is fixed, up to an additive constant, by its poles and their principal parts. The next theorems say which poles are possible.

## The residues add up to zero

Let $f$ be elliptic. Its poles are isolated (@def:laur-meromorphic), so the closed parallelogram $\bar P_a$ contains only finitely many of them. We may choose $a$ so that no pole lies on the boundary of $P_a$. Indeed, the poles in $\bar P_0$ lie on finitely many lines parallel to $\omega_1$ and finitely many lines parallel to $\omega_2$, and a small shift $a$ moves the boundary away from all of them. Then $\partial P_a$ is the closed polygon through $a$, $a + \omega_1$, $a + \omega_1 + \omega_2$, $a + \omega_2$, run counterclockwise when $\operatorname{Im}(\omega_2 / \omega_1) > 0$. We assume this orientation from now on; otherwise swap $\omega_1$ and $\omega_2$. @fig:ell-parallelogram-contour shows the contour.

::: figure fig:ell-parallelogram-contour {fig=n5-ell-parallelogram-contour width=0.55}
The boundary of $P_a$, run counterclockwise, with three poles inside. The translation by $\omega_2$ takes the bottom side to the top side, which the boundary runs in the opposite direction. The translation by $\omega_1$ does the same for the left and the right side.
:::

::: lemma lem:ell-opposite-sides (Opposite sides cancel)
Let $g$ be continuous on $\partial P_a$ and periodic for $\Lambda$ where it is defined near $\partial P_a$. Then $\int_{\partial P_a} g(z) \, dz = 0$.
:::

::: proof
As @fig:ell-parallelogram-contour shows, the bottom side is $z = a + t \omega_1$, $0 \le t \le 1$, and the top side is the same path moved by $\omega_2$ and run backwards. So the two integrals are $\int_0^1 g(a + t\omega_1) \omega_1 \, dt$ and $-\int_0^1 g(a + \omega_2 + t\omega_1) \omega_1 \, dt$. They cancel, since $g(z + \omega_2) = g(z)$. The left and the right side cancel in the same way, with $\omega_1$ in place of $\omega_2$.
:::

::: theorem thm:ell-residue-sum (Liouville's second theorem)
Let $f$ be elliptic, and let no pole of $f$ lie on $\partial P_a$. Then the sum of the residues of $f$ at its poles in $P_a$ is $0$.
:::

::: proof
By the residue theorem (@thm:res-residue-theorem), $2\pi i$ times the sum of the residues inside is $\int_{\partial P_a} f(z) \, dz$, and this integral is $0$ by @lem:ell-opposite-sides.
:::

::: corollary cor:ell-no-order-one (No single simple pole)
No elliptic function has exactly one pole in $P_a$, a simple one.
:::

::: proof
A simple pole has a residue $\ne 0$ (@prop:res-simple-pole), so the sum of the residues would not be $0$.
:::

The sum in @thm:ell-residue-sum does not depend on $a$. Each pole in $P_a$ is congruent to exactly one pole in $P_b$, and the residues at congruent poles agree, since $f(z + \omega) = f(z)$ gives the same Laurent series about $z_0$ and $z_0 + \omega$.

## The order

::: definition def:ell-order (Order of an elliptic function)
The **order of an elliptic function** $f$ is the number of its poles in a fundamental parallelogram $P_a$, each counted with its order (@def:laur-order).
:::

The order does not depend on $a$, by the same argument as for the residues. A constant has order $0$, and by @thm:ell-liouville-constant it is the only kind of elliptic function with order $0$. By @cor:ell-no-order-one there is no elliptic function of order $1$. So a nonconstant elliptic function has order at least $2$. @sec:ell-weierstrass-p constructs one of order $2$.

::: theorem thm:ell-zeros-poles (Liouville's third theorem)
Let $f$ be a nonconstant elliptic function of order $n$, and $c \in \mathbb{C}$. Then the equation $f(z) = c$ has exactly $n$ solutions in $P_a$, each counted with its multiplicity.
:::

::: proof
The function $g = f - c$ is elliptic with the same poles and orders as $f$, and it is not the zero function. So $g'/g$ is elliptic. Choose $a$ so that no zero or pole of $g$ lies on $\partial P_a$; the count does not depend on $a$, by the argument for the residues. By the argument principle (@thm:argp-argument-principle),
$$ \frac{1}{2\pi i} \int_{\partial P_a} \frac{g'(z)}{g(z)} \, dz = Z - N , $$
where $Z$ is the number of zeros and $N = n$ the number of poles in $P_a$, counted with multiplicity. The integral is $0$ by @lem:ell-opposite-sides, so $Z = n$.
:::

So an elliptic function of order $n$ maps the torus onto the sphere $\mathbb{C} \cup \{ \infty \}$, and it takes each value exactly $n$ times. For $c = \infty$ this is the definition of the order.

## Abel's relation

The positions of the zeros and the poles are not free.

::: theorem thm:ell-abel (Abel's relation)
Let $f$ be a nonconstant elliptic function. Let $a_1, \dots, a_n$ be its zeros and $b_1, \dots, b_n$ its poles in $P_a$, each listed as often as its multiplicity, with none on $\partial P_a$. Then
$$ a_1 + \dots + a_n - (b_1 + \dots + b_n) \in \Lambda . $$ {#eq:ell-abel}
:::

::: proof
The function $z f'(z) / f(z)$ has the residue $k z_0$ at a zero or pole $z_0$ of order $\pm k$, since $f'/f$ has the residue $\pm k$ there (@prop:argp-log-derivative-residues). So by the residue theorem
$$ \frac{1}{2\pi i} \int_{\partial P_a} z \frac{f'(z)}{f(z)} \, dz = \sum_j a_j - \sum_j b_j . $$
The factor $z$ is not periodic, so the sides no longer cancel. On the bottom side and the top side, $z$ and $z + \omega_2$ differ by $\omega_2$, and $f'/f$ takes the same values. The two integrals add up to
$$ -\omega_2 \int_a^{a + \omega_1} \frac{f'(z)}{f(z)} \, dz . $$
Along the segment from $a$ to $a + \omega_1$, the integral of $f'/f$ is the change of a continuous logarithm of $f$. The values $f(a)$ and $f(a + \omega_1)$ agree, so the change is $2\pi i k$ for an integer $k$. The left and the right side give $2\pi i l \, \omega_1$ for an integer $l$ in the same way. Dividing by $2\pi i$, the sum $\sum a_j - \sum b_j$ is $l \omega_1 - k \omega_2 \in \Lambda$.
:::

The converse holds too: if points $a_j$ and $b_j$ satisfy @eq:ell-abel and no $a_j$ is congruent to a $b_k$, then an elliptic function with exactly these zeros and poles exists. The proof needs the Weierstrass $\sigma$-function, an entire function with a simple zero at each lattice point, built as in Chapter 11; we do not give it.

::: example ex:ell-order-two (Order two)
Let $f$ have order $2$ with two simple poles $b_1, b_2$ in $P_a$. By @thm:ell-residue-sum their residues are $r$ and $-r$. By @thm:ell-zeros-poles, for each $c$ the equation $f = c$ has two solutions $z_1, z_2$, and by @thm:ell-abel $z_1 + z_2 \equiv b_1 + b_2$. So the solutions come in pairs $z$ and $b_1 + b_2 - z$, and $f(b_1 + b_2 - z) = f(z)$ for all $z$.
:::

::: check chk:ell-liouville
Let $f$ be elliptic of order $3$. (a) How many solutions does $f(z) = 5$ have in $P_a$? (b) If the poles in $P_a$ are a triple pole at $b$, what can you say about the sum of the three zeros? (c) Can $f$ have a double pole at $b_1$ and a simple pole at $b_2$, with residue $1$ at $b_2$ and residue $0$ at $b_1$?
:::
