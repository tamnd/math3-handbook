---
title: Plurisubharmonic functions
---

A real function on $\mathbb{R}^n$ is convex if it is convex on each line. We now put complex lines in the place of lines, and subharmonic functions in the place of convex ones.

::: definition def:plsh-psh (Plurisubharmonic function) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open. A function $v \colon \Omega \to [-\infty, \infty)$ is a **plurisubharmonic function** on $\Omega$ if it is upper semicontinuous and if for all $a \in \Omega$ and $w \in \mathbb{C}^n$ the function
$$ \tau \mapsto v(a + \tau w) \qquad \text{on the open set } \{ \tau \in \mathbb{C} : a + \tau w \in \Omega \} $$ {#eq:plsh-line-function}
is subharmonic. The set of these functions is $\operatorname{PSH}(\Omega)$. A real function $v$ is *pluriharmonic* if $v$ and $-v$ are plurisubharmonic.
:::

As in Section 4.2 the function $-\infty$ is allowed, on $\Omega$ or on some components of $\Omega$. For $n = 1$ the plurisubharmonic functions are the subharmonic ones, since $\tau \mapsto a + \tau w$ is a rotation with a dilation for $w \ne 0$.

By part 2 of @prop:plsh-subharmonic, an upper semicontinuous $v$ is plurisubharmonic exactly if
$$ v(a) \le \frac{1}{2\pi} \int_0^{2\pi} v(a + e^{i\theta} w) \, d\theta $$ {#eq:plsh-psh-mean}
for all $a \in \Omega$ and $w \in \mathbb{C}^n$ such that $a + \tau w \in \Omega$ for $\lvert \tau \rvert \le 1$. It is enough to have this for $\lvert w \rvert \le r_a$, with some $r_a > 0$ for each $a$. So the property is local.

## The Levi form

::: definition def:plsh-levi-form (Levi form) {lean="none: not in Mathlib"}
Let $v$ be a real function of class $C^2$ on an open set $\Omega \subseteq \mathbb{C}^n$, and write $v_{j \bar k} = \partial_j \bar\partial_k v$. The **Levi form** of $v$ at $z \in \Omega$ is
$$ L_v(z; w) = \sum_{j, k = 1}^n v_{j \bar k}(z) \, w_j \bar w_k , \qquad w \in \mathbb{C}^n . $$ {#eq:plsh-levi-form}
:::

Since $v$ is real, $v_{k \bar j} = \overline{v_{j \bar k}}$. So the matrix $(v_{j \bar k})$ is Hermitian, and $L_v(z; w)$ is a real number.

::: proposition prop:plsh-levi-form (The test for smooth functions) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $v$ a real function of class $C^2$ on $\Omega$.

1. The function $v$ is plurisubharmonic on $\Omega$ if and only if $L_v(z; w) \ge 0$ for all $z \in \Omega$ and $w \in \mathbb{C}^n$.
2. Let $D \subseteq \mathbb{C}^m$ be open and $F \colon D \to \Omega$ holomorphic. Then
$$ L_{v \circ F}(z; w) = L_v \bigl( F(z) ; F'(z) w \bigr) \qquad \text{for } z \in D , \ w \in \mathbb{C}^m . $$ {#eq:plsh-levi-map}
3. Let $\chi$ be a real function of class $C^2$ on an interval that contains the values of $v$. Then
$$ L_{\chi \circ v}(z; w) = \chi'(v(z)) \, L_v(z; w) + \chi''(v(z)) \, \Bigl\lvert \sum_{j=1}^n \partial_j v(z) \, w_j \Bigr\rvert^2 . $$ {#eq:plsh-levi-chi}
:::

::: proof
*Part 2.* The functions $F_i$ are holomorphic, so $\bar\partial_k F_i = 0$ and $\bar\partial_k \overline{F_i} = \overline{\partial_k F_i}$. The chain rule gives $\bar\partial_k (v \circ F) = \sum_l \bigl( (\bar\partial_l v) \circ F \bigr) \, \overline{\partial_k F_l}$. The factor $\overline{\partial_k F_l}$ has $\partial_j \overline{\partial_k F_l} = 0$. So
$$ \partial_j \bar\partial_k (v \circ F) = \sum_{i, l} (v_{i \bar l} \circ F) \, \partial_j F_i \, \overline{\partial_k F_l} . $$
Multiply by $w_j \bar w_k$ and take the sum.

*Part 1.* Let $F(\tau) = a + \tau w$ with $m = 1$. By part 2, $\partial_\tau \bar\partial_\tau \, v(a + \tau w) = L_v(a + \tau w; w)$. Now use part 5 of @prop:plsh-subharmonic.

*Part 3.* We have $\bar\partial_k (\chi \circ v) = \chi'(v) \, \bar\partial_k v$ and $\partial_j \bar\partial_k (\chi \circ v) = \chi'(v) \, v_{j \bar k} + \chi''(v) \, \partial_j v \, \bar\partial_k v$. Since $v$ is real, $\bar\partial_k v = \overline{\partial_k v}$.
:::

If $L_v(z; w) > 0$ for all $z \in \Omega$ and all $w \ne 0$, we call $v$ *strictly plurisubharmonic*. An example is $\lvert z \rvert^2 = \sum z_j \bar z_j$ with $L(z; w) = \lvert w \rvert^2$.

::: example ex:plsh-levi (A Levi form at four points)
Let $v(z, w) = \lvert z \rvert^2 - \lvert w \rvert^2 + \lvert zw \rvert^2$ on $\mathbb{C}^2$. The matrix of the Levi form is
$$ \begin{pmatrix} v_{z \bar z} & v_{z \bar w} \\ v_{w \bar z} & v_{w \bar w} \end{pmatrix} = \begin{pmatrix} 1 + \lvert w \rvert^2 & \bar z w \\ z \bar w & \lvert z \rvert^2 - 1 \end{pmatrix} , \qquad \det = \lvert z \rvert^2 - \lvert w \rvert^2 - 1 . $$ {#eq:plsh-matrix}
At $(0, 0)$ the matrix is diagonal with the entries $1$ and $-1$, so the form takes both signs. At $(1, 0)$ the entries are $1$ and $0$, and the form is $\ge 0$ but not positive definite. At $(2, 0)$ they are $1$ and $3$. At $(1, 1)$ the determinant is $-1$, and both signs occur again. The first entry is positive, so the form is $\ge 0$ exactly where the determinant is. Hence $v$ is plurisubharmonic on the open set $\lvert z \rvert^2 > 1 + \lvert w \rvert^2$, and it is strictly plurisubharmonic there.
:::

The program in `examples/N15/levi/` finds Levi forms of polynomials with exact derivatives. This is the function for the form:

```go file=examples/N15/levi/levi.go region=form
// Form gives the Levi form of v at the point (z, w) for the vector (s, t).
func Form(v Poly, z, w, s, t complex128) float64 {
    a := v.D(Z).D(ZBar).Eval(z, w)
    b := v.D(Z).D(WBar).Eval(z, w)
    d := v.D(W).D(WBar).Eval(z, w)
    mixed := 2 * real(b*s*cmplx.Conj(t))
    return real(a)*abs2(s) + mixed + real(d)*abs2(t)
}
```

## Rules

::: proposition prop:plsh-calculus (Rules for plurisubharmonic functions) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open.

1. *Sums and maxima.* If $v_1, v_2 \in \operatorname{PSH}(\Omega)$ and $c > 0$, then $v_1 + v_2$, $c v_1$ and $\max(v_1, v_2)$ are in $\operatorname{PSH}(\Omega)$.
2. *Limits and suprema.* If $v_k \in \operatorname{PSH}(\Omega)$ and $v_1 \ge v_2 \ge \cdots$, then $\lim v_k \in \operatorname{PSH}(\Omega)$. Let $(v_\alpha)$ be a nonempty family in $\operatorname{PSH}(\Omega)$. If $v = \sup_\alpha v_\alpha$ is upper semicontinuous with $v < \infty$, then $v \in \operatorname{PSH}(\Omega)$.
3. *Convex functions.* Let $T \in (-\infty, \infty]$, and let $\chi \colon (-\infty, T) \to \mathbb{R}$ be convex and increasing, with $\chi(-\infty) = \lim_{t \to -\infty} \chi(t)$. If $v \in \operatorname{PSH}(\Omega)$ and $v < T$, then $\chi \circ v \in \operatorname{PSH}(\Omega)$.
4. *Mollified functions.* Let $v \in \operatorname{PSH}(\Omega)$. On each component $C$ of $\Omega$ either $v = -\infty$, or $v$ is integrable on each compact subset of $C$. Suppose that the second case holds for each component. Let $\kappa$ be a mollifier on $\mathbb{C}^n$ that depends on $\lvert z \rvert$ only, and let $\Omega_\varepsilon$ be the set of all $z$ whose closed ball of radius $\varepsilon$ lies in $\Omega$. Then
$$ v_\varepsilon(z) = \int_{\lvert \zeta \rvert \le 1} v(z + \varepsilon \zeta) \, \kappa(\zeta) \, d\lambda(\zeta) , \qquad z \in \Omega_\varepsilon , $$ {#eq:plsh-psh-mollified}
is plurisubharmonic and of class $C^\infty$ on $\Omega_\varepsilon$. At each point the values $v_\varepsilon(z)$ decrease to $v(z)$ as $\varepsilon$ decreases to 0.
5. *Holomorphic maps.* Let $D \subseteq \mathbb{C}^m$ be open and $F \colon D \to \Omega$ holomorphic. If $v \in \operatorname{PSH}(\Omega)$, then $v \circ F \in \operatorname{PSH}(D)$.
6. *Maximum principle.* Let $v \in \operatorname{PSH}(\Omega)$. If $\Omega$ is connected and $v$ takes a largest value, then $v$ is constant. If $\Omega$ is bounded, $m \in \mathbb{R}$, and $\limsup_{z \to p} v(z) \le m$ for each $p \in \partial\Omega$, then $v \le m$ on $\Omega$.
:::

::: proof
We use @eq:plsh-psh-mean. All means exist in $[-\infty, \infty)$, because the functions are bounded above on circles.

*Part 1.* The sum of two upper semicontinuous functions with values in $[-\infty, \infty)$ is upper semicontinuous, and so is the maximum. The inequality @eq:plsh-psh-mean holds for sums and for $c v_1$. If $v_1(a) \ge v_2(a)$, then the maximum at $a$ is $v_1(a)$. It is at most the mean of $v_1$, and so at most the mean of the maximum.

*Part 2.* Let $v = \lim v_k = \inf v_k$. Then $\{ v < c \}$ is the union of the open sets $\{ v_k < c \}$. The inequality for $v_k$ goes over to the limit by @thm:mct-monotone for the functions $v_1 - v_k \ge 0$, which are defined almost everywhere on the circle. (If the mean of $v_1$ is $-\infty$, then $v_1(a) = -\infty$, and there is nothing to prove.) For the supremum, $v_\alpha(a)$ is at most the mean of $v_\alpha$, and so at most the mean of $v$. Take the supremum over $\alpha$.

*Part 3.* The function $\chi$ is continuous and increasing on $[-\infty, T)$, so $\chi \circ v$ is upper semicontinuous. If $v(a) = -\infty$, then $\chi(v(a))$ is the infimum of $\chi$, and the inequality holds. Let $t_0 = v(a) \in \mathbb{R}$. By @lem:mvt-three-chords the slopes of chords of $\chi$ increase. So there is a number $s$ between the slopes to the left and to the right of $t_0$, with $\chi(t) \ge \chi(t_0) + s (t - t_0)$ for all $t < T$, and $s \ge 0$ since $\chi$ is increasing. For $s > 0$ this holds for $t = -\infty$ too, since the right side is $-\infty$. For $s = 0$ we read the right side as $\chi(t_0)$. Put $t = v(a + e^{i\theta} w)$ and take the mean over $\theta$. The mean of $v$ is at least $t_0$, so the mean of $\chi \circ v$ is at least $\chi(t_0)$.

*Part 4.* Let $b \in \Omega$, and let the closed ball of radius $R$ around $b$ lie in $\Omega$. For each $\theta$ the map $\zeta \mapsto e^{i\theta} \zeta$ preserves the volume and the unit ball $B_n$. So
$$ \int_{B_n} v(b + R \zeta) \, d\lambda(\zeta) = \int_{B_n} \Bigl( \frac{1}{2\pi} \int_0^{2\pi} v(b + R e^{i\theta} \zeta) \, d\theta \Bigr) d\lambda(\zeta) \ge v(b) \, \lambda(B_n) . $$ {#eq:plsh-ball-mean}
Tonelli's theorem applies, since $v$ is bounded above on the ball. This is the analog of @eq:plsh-area-mean. The rest of the first claim follows as in part 4 of @prop:plsh-subharmonic, with balls in the place of discs.

Since $\kappa(e^{i\theta} \zeta) = \kappa(\zeta)$, the same step gives
$$ v_\varepsilon(z) = \int_{\lvert \zeta \rvert \le 1} \Bigl( \frac{1}{2\pi} \int_0^{2\pi} v(z + \varepsilon e^{i\theta} \zeta) \, d\theta \Bigr) \kappa(\zeta) \, d\lambda(\zeta) . $$
The inner mean is the circle mean with radius $\varepsilon$ of the function $\tau \mapsto v(z + \tau \zeta)$. By part 3 of @prop:plsh-subharmonic it decreases to $v(z)$ as $\varepsilon \to 0$. Monotone convergence gives $v_\varepsilon(z) \to v(z)$ from above. As in one variable, $v_\varepsilon$ is the integral of $v(\omega) \, \varepsilon^{-2n} \kappa \bigl( \frac{\omega - z}{\varepsilon} \bigr)$, so it is of class $C^\infty$. The inequality @eq:plsh-psh-mean for $v_\varepsilon$ follows from the one for $v$ by Fubini's theorem.

*Part 5.* The function $v \circ F$ is upper semicontinuous. The claim is local, so let $D$ be a small ball around a point $a$, and let $\Omega$ be a ball around $F(a)$ with $F(D) \subseteq \Omega_\varepsilon$ for all small $\varepsilon$. For $v = -\infty$ the claim is trivial. If not, the functions $v_\varepsilon \circ F$ are plurisubharmonic by parts 1 and 2 of @prop:plsh-levi-form. They decrease to $v \circ F$, and part 2 applies.

*Part 6.* Let $m = \max v$, and let $m \ne -\infty$. The set $\{ v = m \}$ is closed in $\Omega$. If it contains $a$ and $\Omega$ contains the ball of radius $r$ around $a$, then $v = m$ on each disc $\{ a + \tau w : \lvert \tau \rvert < r \}$ with $\lvert w \rvert = 1$, by part 1 of @prop:plsh-subharmonic. So the set is open. The second claim follows as for $n = 1$.
:::

::: example ex:plsh-standard (Functions that we use often)
*Logarithms.* Let $f \in \mathcal{O}(\Omega)$. On a complex line $f$ is holomorphic in $\tau$, so $\log \lvert f \rvert$ is plurisubharmonic by @ex:plsh-log. In particular $\max(\log \lvert z \rvert, \log \lvert w \rvert)$ is plurisubharmonic on $\mathbb{C}^2$. It is negative exactly on $\Delta^2$.

*Logarithms of sums.* On $\mathbb{C}^m \setminus \{0\}$ let $u(\zeta) = \log \lvert \zeta \rvert^2$. By @eq:plsh-levi-chi with $\chi = \log$ and $v = \lvert \zeta \rvert^2$,
$$ L_u(\zeta; w) = \frac{\lvert w \rvert^2}{\lvert \zeta \rvert^2} - \frac{\lvert \langle w, \zeta \rangle \rvert^2}{\lvert \zeta \rvert^4} \ge 0 . $$ {#eq:plsh-log-norm}
This is the Cauchy-Schwarz inequality, and the form is 0 exactly for the multiples $w$ of $\zeta$. With $u(0) = -\infty$ the function $u$ is plurisubharmonic on $\mathbb{C}^m$. So $\log(\lvert f_1 \rvert^2 + \cdots + \lvert f_m \rvert^2) \in \operatorname{PSH}(\Omega)$ for $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$, by part 5.

*The ball.* On $B_n$ let $u(z) = -\log(1 - \lvert z \rvert^2)$. The function $\chi(t) = -\log(1 - t)$ is convex and increasing for $t < 1$, and
$$ L_u(z; w) = \frac{\lvert w \rvert^2}{1 - \lvert z \rvert^2} + \frac{\lvert \langle w, z \rangle \rvert^2}{(1 - \lvert z \rvert^2)^2} . $$ {#eq:plsh-ball}
So $u$ is strictly plurisubharmonic, and it tends to $\infty$ at the boundary.
:::

::: example ex:plsh-powers (Powers of the norm)
Let $a \in \mathbb{R}$, $a \ne 0$. For $z \ne 0$ we have $\lvert z \rvert^a = \chi(u)$ with $u = \log \lvert z \rvert^2$ and $\chi(t) = e^{at/2}$.

For $a > 0$ the function $\chi$ is convex and increasing with $\chi(-\infty) = 0$. So $\lvert z \rvert^a$ is plurisubharmonic on $\mathbb{C}^n$ by part 3.

For $a < 0$ the function $\chi$ is convex and decreasing. If $n = 1$, then $u$ is harmonic on $\mathbb{C} \setminus \{0\}$. Only the second term of @eq:plsh-levi-chi remains, and it is positive. So $\frac{1}{\lvert z \rvert}$ is subharmonic there. For $n \ge 2$ take $w \ne 0$ with $\langle w, z \rangle = 0$. Then the second term is 0, and the form is $\frac a2 \lvert z \rvert^{a - 2} \lvert w \rvert^2 < 0$. So $\frac{1}{\lvert z \rvert}$ is not plurisubharmonic near any point of $\mathbb{C}^n \setminus \{0\}$ for $n \ge 2$.
:::

## Gluing

::: lemma lem:plsh-glue (Gluing) {lean="none: not in Mathlib"}
Let $\Omega' \subseteq \Omega \subseteq \mathbb{C}^n$ be open sets, $v_2 \in \operatorname{PSH}(\Omega)$ and $v_1 \in \operatorname{PSH}(\Omega')$. Suppose that
$$ \limsup_{\Omega' \ni z \to p} v_1(z) \le v_2(p) \qquad \text{for each } p \in \Omega \cap \partial\Omega' . $$ {#eq:plsh-glue}
Then the function
$$ v = \max(v_1, v_2) \text{ on } \Omega' , \qquad v = v_2 \text{ on } \Omega \setminus \Omega' $$
is plurisubharmonic on $\Omega$.
:::

::: proof
On $\Omega'$ and on the interior of $\Omega \setminus \Omega'$ there is nothing to show, since the property is local. Let $p \in \Omega \cap \partial\Omega'$. Then $v(p) = v_2(p)$, and by @eq:plsh-glue the upper limit of $v$ at $p$ is at most $v_2(p)$. So $v$ is upper semicontinuous. For all small $w$ the value $v(p) = v_2(p)$ is at most the mean of $v_2$ over the circle $p + e^{i\theta} w$. Since $v \ge v_2$ on $\Omega$, it is at most the mean of $v$.
:::

In @fig:plsh-glue the change from one function to the other happens inside $\Omega'$.

::: figure fig:plsh-glue {fig=n15-plsh-glue width=0.8}
Values on the real axis for $v_2(z) = \lvert z \rvert^2 - 1$ on $\mathbb{C}$ and $v_1(z) = \frac15 \operatorname{Re} z - \frac35$ on the disc $\lvert z \rvert < \frac45$. The thick line is the glued function. At the ends of the interval $v_1$ lies below $v_2$.
:::

::: check chk:plsh-functions
1. Which of these are plurisubharmonic on $\mathbb{C}^2$: $\operatorname{Re}(zw)$, $\lvert z \rvert^2 - \lvert w \rvert^2$, $\lvert zw \rvert$, $\log \lvert z \rvert + \log \lvert w \rvert$?
2. Find the Levi form of $\lvert z + w \rvert^2$ on $\mathbb{C}^2$. For which vectors is it 0?
3. Let $v_1 = 0$ on the disc $\lvert z \rvert < 1$ and $v_2 = -1$ on $\mathbb{C}$. Why does @lem:plsh-glue not apply? Is the function $v$ of the lemma subharmonic?
:::
