---
title: Solutions
---

## Check yourself

::: answer chk:lrmg-opening
1. $\sigma(\Pi) - \Pi = -2\sqrt2$ has the valuation $3$.
2. The sum is $2 + 4 + 2 = 8$. The minimal polynomial is $g(x) = (x + 1)^4 + 1$, so $g'(\Pi) = 4\zeta^3$ also has the valuation $8$. This is no accident, because $g'(\Pi)$ is the product of the $\Pi - \sigma_a(\Pi)$.
3. Yes. $3 \cdot 7 = 21 \equiv 5 \pmod 8$, so $\sigma_3\sigma_7 = \sigma_5$.
:::

::: answer chk:lrmg-monogenic
1. Both answers are no. Since $(i\sqrt3)^2 = -3$, the first ring has the rank $2$ over $\mathbb{Z}_3$, and $\mathcal{O}_L$ has the rank $4$. The second ring is $\mathbb{Z}_3[i]$, again of rank $2$.
2. For example $x = \zeta_3 + \sqrt2$. With $h(X) = X^2 + X + 1$ we get $h(x) = 2 + \sqrt2(2\zeta_3 + 1)$, of valuation $v_L = 1$.
3. The step to an $x$ with $v_L(h(x)) = 1$. For $e = 1$ only $j = 0$ occurs in @eq:lrmg-basis, so each $a$ in the class $\alpha$ is a generator.
:::

::: answer chk:lrmg-lower
1. $G_0$ is the group of $L$ over $\mathbb{Q}_2(\sqrt5)$, of order $2$. Its nontrivial element maps $\Pi = \sqrt3 - 1$ to $-\sqrt3 - 1$. The difference has the valuation $v_L(2) = 2$. So $G_{-1} = G$, $G_0 = G_1$ has the order $2$, and $G_2 = 1$.
2. $\mathcal{O}_L = \mathcal{O}_K[\Pi]$, so $i_G(\sigma) = v_L(\sigma(\Pi) - \Pi) = v_L(a - 2\Pi)$. The break is $i_G(\sigma) - 1$.
3. $\Pi$ generates $\mathcal{O}_L$ only over $\mathcal{O}_{L_0}$. For $L = \mathbb{Q}_3(i, \sqrt3)$ let $\sigma(i) = -i$ and $\sigma(\sqrt3) = \sqrt3$. Then $\frac{\sigma(\Pi)}\Pi = 1$ for $\Pi = \sqrt3$, but $\sigma \notin G_0$.
:::

::: answer chk:lrmg-quotients
1. $\frac{\sigma_4(\Pi)}\Pi - 1 = \frac{\zeta^4 - \zeta}\Pi = \frac{\zeta(\zeta^3 - 1)}\Pi$. Here $\zeta^3 - 1 = \Pi^3 + 3\Pi^2 + 3\Pi \equiv \Pi^3 \pmod{\Pi^4}$, because $v_L(3) = 6$. So the quotient is $\Pi^2$ modulo $\Pi^3$, and $\theta_2(\sigma_4) = 1$.
2. $\lvert G_0 \rvert = e = 20$, and $G_1$ has the order $5$, the power of $5$ in $20$.
3. $G_1$ is a $2$-group in a group of odd order, so $G_1 = 1$. Then $e = \lvert G_0 \rvert$ is odd, and the extension is tame.
:::

::: answer chk:lrmg-herbrand
1. The group of $L/M$ is $\{1, \sigma_5\}$ with the break $3$. So $\varphi_{L/M}(u) = u$ for $u \leq 3$ and $\varphi_{L/M}(u) = 3 + \frac{u - 3}2$ for $u \geq 3$. The image of $G_1$ has the number $\varphi_{L/M}(1) = 1$, and this is the break of $\mathbb{Q}_2(i)$.
2. $\frac u{e'}$, because $G_t = 1$ for $t > 0$.
3. The automorphisms $\sigma_2, \sigma_5, \sigma_8$ have the image $s$, and each has $i_G = 1$. The sum divided by $e(L/M) = 3$ is $1$. In $M$ the uniformizer $\zeta_3 - 1$ goes to $\zeta_3^{-1} - 1$. The difference has the valuation $1$, so $i_{G/H}(s) = 1$.
:::

::: answer chk:lrmg-upper
1. The fields are $\mathbb{Q}_2(\sqrt3)$ and $\mathbb{Q}_2(\sqrt7)$. Since $21 \equiv 5 \pmod 8$, the third field is $\mathbb{Q}_2(\sqrt5)$, with the break $-1$.
2. $G^v = S_3$ for $-1 \leq v \leq 0$, $G^v = A_3$ for $0 < v \leq \frac32$, and $G^v = 1$ for $v > \frac32$.
3. $\varphi(t) = \frac{9 + 3(t - 1)}9 = 1 + \frac{t - 1}3$ is a whole number, so $t \equiv 1 \pmod 3$.
:::

::: answer chk:lrmg-cyclotomic
1. The lower breaks are $0$ and $4$, the upper ones are $0$ and $1$.
2. $a - 1 = -2$ gives $i_G(\sigma_{-1}) = 2$. For $n = 3$ the field of $\{1, \sigma_{-1}\}$ is $\mathbb{Q}_2(\sqrt2)$, with the break $2$.
3. $G^{5/2} = G(3)$. These are the $a$ modulo $81$ with $a \equiv 1 \pmod{27}$, so the order is $3$.
:::

::: answer chk:lrmg-norm-index
1. The norm of $\sqrt3$ is $-3$. The extension is tame, so the norms that are units are the units whose class in $\mathbb{F}_3^\times$ is a square. These are the elements of $1 + 3\mathbb{Z}_3$. The norm group is $\langle -3 \rangle \times (1 + 3\mathbb{Z}_3)$, of index $2$.
2. $s(m) = \lfloor \frac{m + 4}3 \rfloor$ has the values $1, 1, 2, 2, 2$.
3. In the tame case for the order of $k^\times$. In the wild case the map $x \mapsto x^p$ on $k$ is surjective because $k$ is finite, and the image of $x^p - \beta x$ has the index $p$ because the kernel has $p$ elements.
:::

::: answer chk:lrmg-computing
1. The points are $(1, 1)$ and $(2, 0)$, since $v_L(c_1) = \min(2 + 1 - 2, 2 + 2 - 2) = 1$. There is one side with the slope $-1$, so the break is $1$. The roots are $1 \pm \sqrt3$, and the field is $\mathbb{Q}_2(\sqrt3)$.
2. $c_n = a_n = 1$. The coefficient of $x$ in $g(\Pi x + \Pi)$ is $\Pi g'(\Pi)$, so $c_1 = \frac{g'(\Pi)}{\Pi^{n - 1}}$.
3. The value $\varphi(1) = 1$ gives $g_1 = g_0$, and the last slope gives $g_0 = 8$. Then $g_2 + g_3 = 8 \cdot \frac12 = 4$. The orders are powers of $2$ with $g_2 \geq g_3$, so the list is $8, 8, 2, 2, 1$.
:::

## Exercises

::: solution exr:lrmg-zeta-five
The extension is totally ramified of degree $p - 1$, with $\Pi = \zeta - 1$. For $a \neq 1$ the number $\zeta^{a - 1}$ is again a primitive $p$-th root of unity. So $\sigma_a(\Pi) - \Pi = \zeta(\zeta^{a - 1} - 1)$ has the valuation $1$. Hence $G_{-1} = G_0 = G$ and $G_1 = 1$. The Herbrand function is $\varphi(u) = \frac u{p - 1}$ for $u \geq 0$, that is $\frac u4$ for $p = 5$. For $p = 2$ the field is $\mathbb{Q}_2$, and $G = 1$.
:::

::: solution exr:lrmg-sqrt-three
$\sigma(\sqrt3) - \sqrt3 = -2\sqrt3$ has the valuation $1$, so the break is $0$. In general the order of $G$ is $2$, so the $p$-group $G_1$ is trivial for odd $p$. The extension is ramified, so $G_0 = G$. The break is $0$.
:::

::: solution exr:lrmg-phi-nine
The orders of $G_0, \dots, G_3$ are $6, 3, 3, 1$. So the values of $\varphi$ are $0$, $\frac12$, $1$ and $\frac76$. The slopes are $\frac12$ for $0 < u < 2$ and $\frac16$ for $u > 2$. The inverse function has the slopes $2$ and $6$. So $\psi(1) = 2$ and $\psi(2) = 2 + 6 = 8$. The number $8$ is the next lower break in $\mathbb{Q}_3(\zeta_{27})$.
:::

::: solution exr:lrmg-norms-unramified
The extension is unramified of degree $2$. By @prop:lunr-norm-units each unit is a norm, and the valuation of a norm is even. So the norm group consists of the classes $1, 3, 5, 7$. The number $2$ is not a norm. The element $2 + \sqrt5$ has the norm $4 - 5 = -1$.
:::

::: solution exr:lrmg-subgroup-upper
$H$ has the lower break $2$. The function of the subgroup is $u$ up to $2$, so its upper break is $2$ too. Hence $H^v = H$ for $v \leq 2$ and $H^v = 1$ for $v > 2$. The upper breaks of $G$ are $0$ and $1$, and $G^v = H$ for $0 < v \leq 1$. So $H \cap G^v = H$ for $v \leq 1$ and $1$ for $v > 1$. The two groups are different for $1 < v \leq 2$.

The cubic subfield belongs to the quotient by $\{1, \sigma_8\}$. By @thm:lrmg-upper the image of $G^v$ has the order $3$ for $v \leq 1$ and the order $1$ for $v > 1$. So the upper break is $1$. The lower break is $\psi(1) = 1$ for this cubic extension, because its function is $u$ up to the first positive break.
:::

::: solution exr:lrmg-biquadratic
1. The subfields are $\mathbb{Q}_2(\sqrt2)$, $\mathbb{Q}_2(\sqrt3)$ and $\mathbb{Q}_2(\sqrt6)$, with the breaks $2, 1, 2$. As in @ex:lrmg-composite $G^v = G$ for $v \leq 1$. For $1 < v \leq 2$ it is the group of order $2$ with the fixed field $\mathbb{Q}_2(\sqrt3)$, and for $v > 2$ it is $1$. The upper breaks are $1$ and $2$. The lower ones are $\psi(1) = 1$ and $\psi(2) = 1 + 2 = 3$.
2. The subfields $\mathbb{Q}_2(\sqrt2)$, $\mathbb{Q}_2(\sqrt5)$, $\mathbb{Q}_2(\sqrt{10})$ have the breaks $2, -1, 2$. So the upper breaks are $-1$ and $2$, and $G_0$ has the order $2$. Then $\varphi(u) = u$ up to $2$, and the lower breaks are the same.
3. Let the breaks be $v_1 \leq v_2 \leq v_3$. For $v > v_2$ the group $G^v$ is trivial on two different quadratic fields, by @thm:lrmg-upper. They generate $L$, so $G^v = 1$. Then $G^v$ is also trivial on the third field, and $v_3 \leq v_2$.
:::

::: solution exr:lrmg-tame
Let $p$ be the characteristic of $k$. For $p = 0$ all extensions are tame and $G_1 = 1$. Now let $p > 0$. The extension is tame exactly if $e = \lvert G_0 \rvert$ is prime to $p$. By @cor:lrmg-structure $G_1$ is the Sylow $p$-subgroup of $G_0$. So this means $G_1 = 1$.

The group $G_1$ is normal in $G$. For $M = L^{G_1}$ the inertia group of $M/K$ is the image $G_0/G_1$ of $G_0$, by @thm:lrmg-herbrand with $u = 0$. Its order is prime to $p$, so $M/K$ is tame. Let $M'/K$ be a tame extension in $L$ and $H' = \operatorname{Gal}(L/M')$. Then $e(M'/K) = \frac{\lvert G_0 \rvert}{\lvert G_0 \cap H' \rvert}$ is prime to $p$. So $G_0 \cap H'$ contains a Sylow $p$-subgroup of $G_0$. This is $G_1$, because there is only one. From $G_1 \subseteq H'$ we get $M' \subseteq M$.
:::

::: solution exr:lrmg-artin-schreier
We treat $t^{-m}$ at once. Since $y^p - y$ has a pole, $v_L(y) < 0$, and then $v_L(y^p - y) = p\,v_L(y)$. So $p\,v_L(y) = -m\,e(L/K)$. As $p$ does not divide $m$, it divides $e(L/K) \leq [L : K] \leq p$. So $L/K$ is totally ramified of degree $p$, and $v_L(y) = -m$. For $m = 1$ the element $\frac1y$ is a uniformizer.

Choose whole numbers $b, c$ with $-mb + pc = 1$. Then $\Pi = y^bt^c$ is a uniformizer, and $p \nmid b$. For $\sigma(y) = y + a$ with $a \neq 0$ we have
$$ \frac{\sigma(\Pi)}\Pi = \Bigl( 1 + \frac ay \Bigr)^b \equiv 1 + \frac{ab}y \pmod{\Pi^{m + 1}} . $$
Here $ab \neq 0$ in $\mathbb{F}_p$, so $\frac{\sigma(\Pi)}\Pi - 1$ has the valuation $m$. By part 6 of @prop:lrmg-lower $\sigma \in G_m$ and $\sigma \notin G_{m + 1}$. The break is $m$. So in characteristic $p$ the breaks of extensions of degree $p$ are not bounded.
:::

::: solution exr:lrmg-a5-s4
1. The group $A_5$ is simple and not abelian, so it is not solvable. By @cor:lrmg-solvable it cannot occur.
2. The normal subgroups of $S_4$ are $1$, $V$, $A_4$ and $S_4$, with $V$ of order $4$. The quotient $S_4/G_0$ is cyclic, so $G_0$ is $A_4$ or $S_4$. The group $G_1$ is a normal $p$-subgroup of $S_4$, so $G_1$ is $1$, or it is $V$ with $p = 2$. The quotient $G_0/G_1$ is cyclic. The groups $A_4$, $S_4$ and $S_4/V \cong S_3$ are not cyclic. So $G_0 = A_4$, $G_1 = V$ and $p = 2$.
3. The polynomial $x^4 + 2x + 2$ is an Eisenstein polynomial. So it is irreducible, and $4$ divides the order of the group $G$. The points $(0, 2), (1, 3), (3, 0)$ give the Newton polygon of $y^3 - 8y - 4$, one side with the slope $-\frac23$. So the zeros $y$ have the valuation $\frac23$ and the degree $3$, and $3$ divides the order of $G$. The subgroups of $S_4$ whose order is divisible by $12$ are $A_4$ and $S_4$. The discriminant is $16 \cdot 101$ with $101 \equiv 5 \pmod 8$, so it is not a square in $\mathbb{Q}_2$. Hence $G$ is not contained in $A_4$, and $G = S_4$. The square class $5$ agrees with part 2: the fixed field of $A_4 = G_0$ is the unramified field $\mathbb{Q}_2(\sqrt5)$.
:::

::: solution exr:lrmg-psi-whole
For $v = -1$ and $v = 0$ we have $\psi(v) = v$. Let $v > 0$ be whole and $u = \psi(v)$. Let $m$ be the whole number with $m < u \leq m + 1$. By @eq:lrmg-herbrand-sum
$$ \lvert G_0 \rvert v = \lvert G_1 \rvert + \dots + \lvert G_m \rvert + (u - m)\lvert G_{m + 1} \rvert . $$
The order of $G_{m + 1}$ divides the orders of $G_0, \dots, G_m$. So $u - m$ is a whole number. For $\mathbb{Q}_2(\zeta_8)$ we have $\varphi(2) = \frac32$. The slope of $\psi$ at $\varphi(t)$ is $[G_0 : G_t]$, and it grows with $t$. So $\psi$ is convex.
:::

::: solution exr:lrmg-norm-squares
For $x \in K^\times$ the norm is $x^2$. And $N(\sqrt d) = \sqrt d \cdot (-\sqrt d) = -d$.

The field $\mathbb{Q}_2(i)$ has $d = 7$ and the break $1$. So the norm group contains $1 + 4\mathbb{Z}_2$, and with it the classes $1$ and $5$. The norm of $1 + i$ is $2$. So the classes $2$ and $10$ also belong to it. The index is $2$, so the norm group consists of the classes $1, 2, 5, 10$.

The norm of $x + yi$ is $x^2 + y^2$. So an odd number $n$ is a sum of two squares in $\mathbb{Q}_2$ exactly if it lies in the class $1$ or $5$, that is, if $n \equiv 1 \pmod 4$.
:::

::: solution exr:lrmg-commutator
We have $v_L(a) \geq i$ and $v_L(b) \geq j$. We write $b = \beta\Pi^j$ with $\beta \in \mathcal{O}_L$. Since $\sigma \in G_i$, $\sigma(\beta) \equiv \beta \pmod{\Pi^{i + 1}}$. So
$$ \sigma(b) = \sigma(\beta)\Pi^j(1 + a)^j \equiv b + jab \pmod{\Pi^{i + j + 1}} . $$
In the same way $\tau(a) \equiv a + iab$. Hence modulo $\Pi^{i + j + 2}$
$$ \sigma\tau(\Pi) - \tau\sigma(\Pi) = \Pi(1 + a)(1 + \sigma(b)) - \Pi(1 + b)(1 + \tau(a)) \equiv (j - i)ab\,\Pi . $$
Let $\rho = \sigma\tau\sigma^{-1}\tau^{-1}$ and $\Pi' = \tau\sigma(\Pi)$. This is a uniformizer with $\rho(\Pi') = \sigma\tau(\Pi)$ and $\frac{\Pi'}\Pi \in U_L^{(1)}$. So $\frac{\rho(\Pi')}{\Pi'} \equiv 1 + (j - i)ab \pmod{\Pi^{i + j + 1}}$. By part 6 of @prop:lrmg-lower $\rho \in G_{i + j}$. By @thm:lrmg-quotients we may use $\Pi'$ to compute the class of $\rho$. The class of $a\Pi^{-i}$ is $\theta_i(\sigma)$ and the class of $b\Pi^{-j}$ is $\theta_j(\tau)$. This gives the formula.
:::

::: solution exr:lrmg-breaks-congruent
Let $j$ be the largest break, so $G_{j + 1} = 1$, and let $i \geq 1$ be any break. Choose $\sigma \in G_i$ with $\sigma \notin G_{i + 1}$ and $\tau \in G_j$ with $\tau \neq 1$. The commutator of $\sigma$ and $\tau$ lies in $G_{i + j} \subseteq G_{j + 1} = 1$. So @exr:lrmg-commutator gives $(j - i)\theta_i(\sigma)\theta_j(\tau) = 0$ in $\ell$. Both factors $\theta_i(\sigma)$ and $\theta_j(\tau)$ are not $0$. Hence $p$ divides $j - i$. Each break $\geq 1$ is congruent to the largest one, so any two are congruent.

For $\mathbb{Q}_p(\zeta_{p^n})$ the breaks $\geq 1$ are numbers $p^m - 1$ with $m \geq 1$, and all of them are $\equiv -1 \pmod p$.
:::

::: solution exr:lrmg-quaternion
1. The orders of $G_0, \dots, G_4$ are $8, 8, 2, 2, 1$. So the upper breaks are $\varphi(1) = 1$ and $\varphi(3) = \frac{8 + 2 + 2}8 = \frac32$. The quaternion group is not abelian, so the theorem does not apply.
2. All subgroups of the quaternion group are normal. The three subgroups of order $4$ give three quadratic extensions of $K$, and $\{\pm1\}$ gives their composite, with the group $\mathbb{Z}/2 \times \mathbb{Z}/2$. For $v \leq 1$ the image of $G^v = G$ is the whole quotient. For $v > 1$ it is trivial, because $G^v \subseteq \{\pm1\}$. So each of these four fields has the only break $1$ in the upper numbering, and also in the lower one. For $L$ the lower breaks are $1$ and $3$.
3. $G_1/G_2$ has $4$ elements and is isomorphic to a subgroup of $\ell$. Since $L/K$ is totally ramified, $\ell = k$. So $K = \mathbb{Q}_2$ is not possible.
:::

::: solution exr:lrmg-norm-tame
Let $w \in U_L^{(n)}$ with $n \geq 1$. All conjugates of $w$ lie in $U_L^{(n)}$, so $N(w)$ lies in $U_L^{(n)} \cap K = U_K^{(\lceil n/e \rceil)}$. For $m \geq 1$ this shows that $U_L^{(em)}$ goes into $U_K^{(m)}$ and $U_L^{(em + 1)}$ into $U_K^{(m + 1)}$. Since $\ell = k$, each class in $U_L^{(em)}/U_L^{(em + 1)}$ contains an element $1 + a\pi^m$ with $a \in \mathcal{O}_K$ and a uniformizer $\pi$ of $K$. Its norm is $(1 + a\pi^m)^e \equiv 1 + ea\pi^m \pmod{\pi^{m + 1}}$. So on this level the norm is $x \mapsto ex$. This map is bijective, because $e$ is prime to $p$. The function $\psi_{L/K}(m) = em$ gives the level again.

On the level $0$ all conjugates of $w$ have the same class, so the norm is $x \mapsto x^e$ on $k^\times$. By @cor:lrmg-structure $e$ divides $q - 1$. So the kernel and the cokernel have $e$ elements.

As in the proof of @thm:lrmg-norm-index each element of $U_K^{(1)}$ is a norm. So $[U_K : N(U_L)] = [k^\times : k^{\times e}] = e$. The norm of a uniformizer of $L$ is a uniformizer of $K$, and @eq:lrmg-units-index gives the claim.
:::

::: solution exr:lrmg-hasse-arf
1. Let $\tau(\Pi) = \Pi(1 + b)$ with $b = \beta\Pi^t$, and let $\Pi' = \sigma(\Pi)$. Then
$$ \sigma\tau\sigma^{-1}(\Pi') = \sigma(\tau(\Pi)) = \Pi'(1 + \sigma(\beta)\sigma(\Pi)^t) . $$
Here $\sigma(\beta) \equiv \beta \pmod \Pi$, and the class of $\frac{\sigma(\Pi)}\Pi$ is $\theta_0(\sigma)$. So $\theta_t(\sigma\tau\sigma^{-1}) = \theta_0(\sigma)^t\theta_t(\tau)$. The group is abelian, so the left side is $\theta_t(\tau)$. As $t$ is a break, there is a $\tau$ with $\theta_t(\tau) \neq 0$. Hence $\theta_0(\sigma)^t = 1$ for all $\sigma \in G_0$. The group $\theta_0(G_0)$ is cyclic of order $m$, so $m$ divides $t$.
2. The breaks $-1$ and $0$ stay the same. If there is one break $t \geq 1$, then $\varphi(t) = \frac{t\lvert G_1 \rvert}{m\lvert G_1 \rvert} = \frac tm$, a whole number by part 1. If there are two breaks $1 \leq t_1 < t_2$, then $\lvert G_1 \rvert = p^2$ and $\lvert G_{t_2} \rvert = p$. So
$$ \varphi(t_1) = \frac{t_1}m , \qquad \varphi(t_2) = \frac{t_1}m + \frac{t_2 - t_1}{mp} . $$
By part 1 $m$ divides $t_2 - t_1$, and by @exr:lrmg-breaks-congruent $p$ divides it. Since $m$ is prime to $p$, $mp$ divides $t_2 - t_1$.
3. With three breaks and the orders $p^3, p^2, p$ we have to show that $p^2$ divides $t_3 - t_2$. @exr:lrmg-breaks-congruent only gives one factor $p$.
:::

::: solution exr:lrmg-small-degrees
| $K$ | degree | extensions | break |
| --- | --- | --- | --- |
| $\mathbb{Q}_2$ | $2$ | $\sqrt5$ | $-1$ |
| $\mathbb{Q}_2$ | $2$ | $\sqrt3$, $\sqrt7$ | $1$ |
| $\mathbb{Q}_2$ | $2$ | $\sqrt2$, $\sqrt6$, $\sqrt{10}$, $\sqrt{14}$ | $2$ |
| $\mathbb{Q}_2$ | $3$ | the unramified one | $-1$ |
| $\mathbb{Q}_3$ | $2$ | $\sqrt{-1}$ | $-1$ |
| $\mathbb{Q}_3$ | $2$ | $\sqrt3$, $\sqrt{-3}$ | $0$ |
| $\mathbb{Q}_3$ | $3$ | the unramified one | $-1$ |
| $\mathbb{Q}_3$ | $3$ | three ramified ones (@ex:lunr-cubic-three) | $1$ |

A ramified cyclic cubic extension of $\mathbb{Q}_2$ would be tame, and then $3$ would divide $q - 1 = 1$ by @cor:lrmg-structure. So there is none.

For $\mathbb{Q}_3$ the program finds $54$ Eisenstein polynomials with coefficients from $0$ to $26$ and a square as discriminant. All of them have the break $1$. For the proof let $x^3 + ax^2 + bx + c$ be an Eisenstein polynomial of a cyclic extension with the break $t$. Then $t \geq 1$, and the only side of the polygon has the length $2$ and the slope $-t$. So $v_L(c_1) = 2t$. By @eq:lrmg-polygon-points
$$ v_L(c_1) = \min\bigl( 3v_3(b) - 2, \; 3v_3(2a) - 1, \; 3 \bigr) \leq 3 . $$
So $2t \leq 3$ and $t = 1$. We also see that $v_3(a) = 1$ and $v_3(b) \geq 2$.
:::

::: solution exr:lrmg-lean-inertia
The inertia group is defined as the kernel of a homomorphism, and a kernel is normal.

```lean
theorem inertia_normal (K : Type*) {L : Type*} [Field K] [Field L] [Algebra K L]
    (A : ValuationSubring L) : (A.inertiaSubgroup K).Normal := by
  unfold ValuationSubring.inertiaSubgroup
  exact MonoidHom.normal_ker _
```

For the second part we use the hypothesis on $g$ for the element $h^{-1}x$ and apply $h$.

```lean
theorem ram_conj {G R : Type*} [Group G] [CommRing R] [MulSemiringAction G R] (I : Ideal R)
    (hI : ∀ g : G, ∀ x ∈ I, g • x ∈ I) (g h : G) (hg : ∀ x : R, g • x - x ∈ I) (x : R) :
    (h * g * h⁻¹) • x - x ∈ I := by
  have h1 := hI h _ (hg (h⁻¹ • x))
  rw [smul_sub, smul_inv_smul] at h1
  rwa [mul_smul, mul_smul]
```
:::
