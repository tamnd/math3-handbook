---
title: Solutions
---

## Check yourself

::: answer chk:weya-opening
1. $\partial x^2 = (x\partial + 1) x = x \partial x + x = x(x\partial + 1) + x = x^2 \partial + 2x$.
2. The operator gives $x^2 \cdot 6x + 4x \cdot 3x^2 + 2x^3 = 20 x^3$, and $\partial^2 x^5 = 20 x^3$. They agree, as @ex:weya-two-two predicts.
3. $c_m = m^2$, since $x\partial$ multiplies $x^m$ by $m$.
:::

::: answer chk:weya-basis
1. $\partial_1 x_1 x_2 \partial_2 = (x_1 \partial_1 + 1) x_2 \partial_2 = x_1 x_2 \partial_1 \partial_2 + x_2 \partial_2$, because $\partial_1$ commutes with $x_2$.
2. $3x^2 \partial^2 + \partial$.
3. $\partial^2 x = x \partial^2 + 2\partial$, so $\rho(\partial^2 x)(1) = x y^2 + 2y$. Directly: $X(1) = x$, $D(x) = 1 + xy$, and $D(1 + xy) = 2y + xy^2$.
4. $\theta(\partial^3) = 0$ in characteristic $3$, so $\theta(\partial^3 + x)$ is the multiplication by $x$.
:::

::: answer chk:weya-filtrations
1. In normal order the element is $\partial^3 + x^3 \partial + x^2$. Its order is $3$, with symbol $\xi^3$. Its Bernstein degree is $4$, with symbol $x^3 \xi$.
2. $\dim B_1 = 3$, with basis $1, x, \partial$. $\dim B_2 = 6$, with basis $1, x, \partial, x^2, x\partial, \partial^2$. Both agree with $\binom{m+2}{2}$.
3. The associated graded ring is commutative by @prop:weya-graded, so @lem:weya-symbol-product (2) applies.
:::

::: answer chk:weya-simple
1. $[x\partial^2, x] = 2x\partial$, then $[2x\partial, x] = 2x$, then $[\partial, 2x] = 2$, which is not $0$.
2. In characteristic $2$, $[\partial, x^2] = 2x = 0$ and $x^2$ commutes with $x$, so $x^2$ is central. Over $\mathbb{Q}$, $[\partial, x^2] = 2x \neq 0$, so it is not.
3. Every step of (1). @prop:weya-graded holds over every field, a polynomial ring over a field is a domain, and @lem:weya-symbol-product holds for every filtered ring. No step divides by an integer.
4. $3^{2 \cdot 2} = 81$, by @prop:weya-centre.
:::

::: answer chk:weya-noetherian
1. Each element of $L$ is $P\partial$, with symbol $\sigma(P)\xi$ by @lem:weya-symbol-product. The monomial $x^a \xi^{b+1}$ is the symbol of $x^a \partial^b \cdot \partial$. So $\operatorname{gr} L = \xi\, k[x, \xi]$.
2. $\tau(x^2 \partial) = \tau(\partial) \tau(x)^2 = -\partial x^2 = -x^2 \partial - 2x$.
3. In the first step. Every nonzero element must have a degree $d \geq 0$, so that an element $u$ of least degree exists and $u - v \neq 0$ has a smaller degree.
4. $\partial A_1 \supsetneq \partial^2 A_1 \supsetneq \cdots$. If $\partial^m = \partial^{m+1} P$, then $1 = \partial P$ in the domain $A_1$. The Bernstein degree of $\partial P$ is at least $1$, which is a contradiction.
:::

::: answer chk:weya-operators
1. For $g \in k[x]$, $[\frac{d}{dx}, f](g) = (fg)' - f g' = f' g$. So $[\frac{d}{dx}, f]$ is the multiplication by $f'$, which lies in $D_0$.
2. The recipe gives $g_0 = \varphi(1) = 0$ and $g_1 = \varphi(x) - g_0 x = x^3$. So $P = x^3 \partial$.
3. It uses characteristic $0$ to divide by $c!$ and for the injectivity of $\theta$. The inclusion $\theta(F_m A_n) \subseteq D_m(S)$ and @lem:weya-low-degree hold in every characteristic.
:::

::: answer chk:weya-left-ideals
1. Write $P = Q\partial + f(x)$, as in the proof of @prop:weya-annihilator. Then $P \cdot 1 = f$. So $P \cdot 1 = 0$ exactly when $P \in A_1 \partial$.
2. $\partial^3 = \partial \cdot \partial^2$ and $x^2 \partial - x = x(x\partial - 1)$. So $U = \partial$ and $V = x$.
3. Four. The argument in @sec:weya-left-ideals gives at least $3 + 1 = 4$, and $x^3, x^2 y, x y^2, y^3$ generate.
:::

::: answer chk:weya-dixmier
1. $J_F$ has rows $(1, 0)$ and $(2x, 1)$, so $\det J_F = 1$, and $J_F^{-1}$ has rows $(1, 0)$ and $(-2x, 1)$. So $D_1 = \partial_1 - 2x \partial_2$ and $D_2 = \partial_2$. The inverse is $G(u, v) = (u, v - u^2)$. Last, $[D_1, y + x^2] = 2x - 2x = 0$.
2. The products $xy$ and $y^2$ do not change when $x$ and $y$ change sign, so neither does $F_1$. Every term of $F_2$ and of $F_3$ has odd total degree in $x$ and $y$, so both change sign.
3. The map $(F_1, F_2, F_3, x_4)$ is a counterexample in dimension $4$, as in @thm:weya-dixmier-fails. Adding variables goes up in dimension only. A counterexample in dimension $3$ says nothing about dimension $2$.
:::

::: answer chk:weya-next
1. $\sigma_{m, \lambda}(\sigma_{m, \mu}(x)) = \sigma_{m, \lambda}(x + \mu \partial^m) = x + (\lambda + \mu) \partial^m$, and both maps fix $\partial$. Two endomorphisms that agree on $x$ and $\partial$ are equal.
2. $\sigma_{1,1} \circ \tau_{1,-1} \circ \sigma_{1,1}$. It sends $x$ to $\sigma_{1,1}(\tau_{1,-1}(x + \partial)) = \sigma_{1,1}(\partial) = \partial$. It sends $\partial$ to $\sigma_{1,1}(\partial - x) = \partial - x - \partial = -x$.
3. An isomorphism keeps the dimension. A subalgebra $B \subseteq A$ with $\dim B = \dim A < \infty$ is $A$ itself.
:::

## Exercises

::: solution exr:weya-normal-cube
By @exr:weya-dpow-xpow, or by hand, $\partial^3 x = x \partial^3 + 3 \partial^2$ and $\partial x^3 = x^3 \partial + 3x^2$. On $x^2$, the first gives $\partial^3(x^3) = 6$ and $0 + 3 \cdot 2 = 6$. The second gives $\partial(x^5) = 5x^4$ and $x^3 \cdot 2x + 3x^2 \cdot x^2 = 5x^4$.
:::

::: solution exr:weya-bracket-square
The second rule of @eq:weya-leibniz with $a = b = \partial$ gives $[\partial^2, f] = \partial [\partial, f] + [\partial, f] \partial = \partial f' + f' \partial$. By @lem:weya-brackets, $\partial f' = f' \partial + f''$. So $[\partial^2, f] = 2 f' \partial + f''$.
:::

::: solution exr:weya-euler-falling
By @ex:weya-euler-cube, $E^2 = x^2 \partial^2 + x\partial$, so $E(E-1) = E^2 - E = x^2 \partial^2$. Next, $E(E-1)(E-2) = E^3 - 3E^2 + 2E$. With $E^3 = x^3 \partial^3 + 3x^2 \partial^2 + x\partial$ this is $x^3 \partial^3$. In general $E(E-1) \cdots (E-j+1) = x^j \partial^j$, which matches the action on $x^m$.
:::

::: solution exr:weya-bernstein-count
Degree $0$: $1$. Degree $1$: $x_1, x_2, \partial_1, \partial_2$. Degree $2$: the ten products of two of these four letters, with repeats allowed and $x$ on the left: $x_1^2, x_2^2, x_1 x_2, \partial_1^2, \partial_2^2, \partial_1 \partial_2, x_1 \partial_1, x_1 \partial_2, x_2 \partial_1, x_2 \partial_2$. In total $1 + 4 + 10 = 15 = \binom{6}{4}$.
:::

::: solution exr:weya-dpow-xpow
Write $c_j(a) = j! \binom{a}{j} \binom{b}{j}$, with $b$ fixed. We use induction on $a$. For $a = 0$ both sides are $x^b$. By @lem:weya-brackets, $\partial x^m = x^m \partial + m x^{m-1}$. Multiply the formula for $a$ on the left by $\partial$:

$$ \partial x^{b-j} \partial^{a-j} = x^{b-j} \partial^{a+1-j} + (b - j)\, x^{b-j-1} \partial^{a-j} . $$

So the coefficient of $x^{b-j} \partial^{a+1-j}$ in $\partial^{a+1} x^b$ is $c_j(a) + (b - j + 1)\, c_{j-1}(a)$. Since $(b - j + 1) \binom{b}{j-1} = j \binom{b}{j}$, this is $j! \binom{b}{j} \bigl( \binom{a}{j} + \binom{a}{j-1} \bigr) = c_j(a+1)$. All coefficients are integers, so the formula holds in every characteristic. For $a = b = 3$:

$$ \partial^3 x^3 = x^3 \partial^3 + 9 x^2 \partial^2 + 18 x \partial + 6 . $$
:::

::: solution exr:weya-kx-module
Let $k$ have characteristic $0$, and let $N \neq 0$ be a submodule. Choose $f \in N$ of degree $d$ with leading coefficient $c \neq 0$. Then $\partial^d \cdot f = d!\, c$ is a nonzero constant in $N$, so $1 \in N$. Then $x^m \cdot 1 = x^m \in N$ for all $m$, and $N = k[x]$.

In characteristic $p$, the space $N = x^p k[x]$ is closed under multiplication by $x$. Also $\partial \cdot x^m = m x^{m-1}$, which is $0$ for $m = p$ and lies in $N$ for $m > p$. So $N$ is a submodule. It contains $x^p$ and not $1$.
:::

::: solution exr:weya-fourier
We have $[\varphi(\partial), \varphi(x)] = [-x, \partial] = [\partial, x] = 1$. So $\varphi$ is an endomorphism by the property after @def:weya-weyl-algebra. Then $\varphi^2(x) = \varphi(\partial) = -x$ and $\varphi^2(\partial) = \varphi(-x) = -\partial$. So $\varphi^4$ fixes $x$ and $\partial$, and $\varphi^4$ is the identity. Hence $\varphi$ is bijective, with inverse $\varphi^3$. Also $\varphi \neq \mathrm{id}$. The map $\varphi^2$ is the identity exactly when $-x = x$, that is, in characteristic $2$. So the order is $4$, or $2$ in characteristic $2$.
:::

::: solution exr:weya-gauge
$[\partial + f(x), x] = [\partial, x] + [f(x), x] = 1$, so $\psi_f$ exists. The map $\psi_g$ fixes $x$, so it fixes every polynomial in $x$. Hence $\psi_g(\psi_f(\partial)) = \psi_g(\partial) + f(x) = \partial + g(x) + f(x)$. So $\psi_g \circ \psi_f$ and $\psi_{f+g}$ agree on the generators, and they are equal. Since $\psi_0$ is the identity, the inverse of $\psi_f$ is $\psi_{-f}$, and $\psi_f$ is an automorphism. For $f = \lambda x^m$ this is $\tau_{m, \lambda}$ of @sec:weya-next.
:::

::: solution exr:weya-units
Nonzero constants are units. Let $PQ = 1$. Then $P$ and $Q$ are nonzero. Give $A_n(k)$ the Bernstein filtration. Its associated graded ring is a domain by @prop:weya-graded. By @lem:weya-symbol-product the degree of $PQ$ is $\deg P + \deg Q$, and it is $\deg 1 = 0$. So $\deg P = 0$, and $P \in B_0 = k$.
:::

::: solution exr:weya-xp-ideal
By @prop:weya-centre, $x_1^p$ is central. So $P x_1^p Q = P Q x_1^p$ lies in $A_n x_1^p$ for all $P$ and $Q$, and $A_n x_1^p$ is a two-sided ideal. It contains $x_1^p \neq 0$. Suppose that $1 = P x_1^p$. With the Bernstein filtration, @lem:weya-symbol-product gives $0 = \deg P + p \geq p$, which is false. So $1 \notin A_n x_1^p$.
:::

::: solution exr:weya-keller-char-p
$f'(t) = 1 + p t^{p-1} = 1$. The roots of $f$ are $0$ and the roots of $t^{p-1} + 1$. The field $k$ is algebraically closed, so $t^{p-1} + 1$ has a root $t_0$, and $t_0 \neq 0$. Then $f(0) = f(t_0) = 0$, so $f$ is not injective on $k$. A polynomial inverse would make $f$ injective. So in characteristic $p$ the Jacobian conjecture fails already for $n = 1$, while in characteristic $0$ it holds for $n = 1$. For this reason the conjectures are stated in characteristic $0$.
:::

::: solution exr:weya-alpoege-compute
1. The degrees are $7$, $6$ and $4$, from the terms $x^3 y^3 z$, $3x^3 y^2 z$ and $-x^3 z$. `Det3(Jacobian(Alpoege()))` is the constant $-2$.
2. `Eval` gives $(-\frac14, 0, 0)$ at each of the three points.
3. Write $D_i = \sum_l c_{il} \partial_l$. Then $D_i(F_j) = (J_F J_F^{-1})_{ji} = \delta_{ij}$, and the program confirms it. The coefficient of $\partial_l$ in $[D_i, D_j]$ is $D_i(c_{jl}) - D_j(c_{il})$. The program finds $0$, so $[D_i, D_j] = 0$, as the proof of @thm:weya-dixmier-jacobian says in general.

The test `TestAlpoegeIdentities` of `examples/A18/weyl` makes the checks of part 3, and `TestAlpoege` those of parts 1 and 2.
:::

::: solution exr:weya-cyclic
1. The map $\tau$ is $k$-linear and bijective, and $\tau(x^a \partial^b) = \tau(\partial)^b \tau(x)^a = (-1)^b \partial^b x^a$. It sends the basis of @prop:weya-basis to the elements $\pm \partial^b x^a$, so these form a basis.
2. Write $P = \sum c_{ab}\, \partial^b x^a$. Then $Px = \sum c_{ab}\, \partial^b x^{a+1}$. So $A_1 x$ is the span of the $\partial^b x^a$ with $a \geq 1$, and the classes $e_b$ of the $\partial^b$ form a basis of $M$. Also $\partial e_b = e_{b+1}$, since $\partial \cdot \partial^b = \partial^{b+1}$. By @lem:weya-brackets, $x \partial^b = \partial^b x - b \partial^{b-1}$. So $x e_b = -b\, e_{b-1}$, and $x e_0 = 0$.
3. Let $N \neq 0$ be a submodule and $v = \sum_{b \leq m} c_b e_b \in N$ with $c_m \neq 0$. By part 2, $x^m e_b = 0$ for $b < m$, and $x^m e_m = (-1)^m m!\, e_0$. So $x^m v = (-1)^m m!\, c_m e_0$, which is not $0$ in characteristic $0$. Hence $e_0 \in N$, then $e_b = \partial^b e_0 \in N$ for all $b$, and $N = M$.
:::

::: solution exr:weya-hasse
1. $[\partial^{(c)}, x](x^m) = \bigl( \binom{m+1}{c} - \binom{m}{c} \bigr) x^{m+1-c} = \binom{m}{c-1} x^{m-(c-1)}$, by Pascal's rule. Now use induction on $c$; $\partial^{(0)}$ is the identity, in $D_0$. Let $V$ be the set of $s \in k[x]$ with $[\partial^{(c)}, s] \in D_{c-1}$. It is a subspace, and it contains $1$, and $x$ by induction. It is closed under products, since $[\varphi, st] = [\varphi, s] t + s [\varphi, t]$ and $S D_{c-1} S \subseteq D_{c-1}$. So $V = k[x]$, and $\partial^{(c)} \in D_c$.
2. $\theta(\partial^c)(x^m) = m(m-1) \cdots (m-c+1)\, x^{m-c} = c! \binom{m}{c} x^{m-c}$.
3. By @prop:weya-operators, $\theta(\partial^b) = 0$ for $b \geq p$. So each element of $\theta(A_1)$ is $\psi = \sum_{b < p} g_b(x)\, \theta(\partial^b)$. Suppose $\psi = \partial^{(p)}$. For $c < p$, $\partial^{(p)}(x^c) = 0$. By induction on $c < p$, $0 = \psi(x^c) = c!\, g_c$, so $g_c = 0$, since $c!$ is not $0$ in $k$. Then $\psi = 0$, but $\partial^{(p)}(x^p) = 1$.
:::

::: solution exr:weya-not-fg
1. On $\operatorname{End}_k(S)$ let $L(\psi) = s\psi$ and $R(\psi) = \psi s$. Then $LR = RL$, and $[\psi, s] = (R - L)(\psi)$. In $\mathbb{F}_p[t]$, $(1 + t)^q = 1 + t^q$ by the Frobenius map, so $p$ divides $\binom{q}{i}$ for $0 < i < q$. The binomial theorem for $R$ and $-L$ then gives $(R - L)^q = R^q - L^q$; for $p = 2$ note $-1 = 1$. So $(R - L)^q(\psi) = \psi s^q - s^q \psi = [\psi, s^q]$.
2. For $\varphi \in D_m(S)$, $m$ brackets with $s$ give an element of $D_0(S) = S$, and one more gives $0$. If $q > m$, part 1 gives $[\varphi, s^q] = 0$. Take $s = x$.
3. $[\partial^{(q)}, x^q](1) = \partial^{(q)}(x^q) - x^q \partial^{(q)}(1) = 1$.
4. Suppose $g_1, \dots, g_N$ generate $D(S)$ as a $k$-algebra. They lie in some $D_m(S)$. Choose $r$ with $q = p^r > m$. The maps that commute with $x^q$ form a subalgebra of $\operatorname{End}_k(S)$. By part 2 it contains every $g_i$, so it contains $D(S)$. But $\partial^{(q)} \in D_q(S)$ by @exr:weya-hasse, and part 3 contradicts this. Generators as a ring would also generate as a $k$-algebra, so that case is covered. This exercise is ours.
:::

::: solution exr:weya-lean
The first identity is the product rule. Two linear maps are equal when they agree on each polynomial $f$, so the second reduces to the same computation:

```lean
open Polynomial

example {K : Type*} [CommRing K] (f : K[X]) :
    derivative (X * f) - X * derivative f = f := by
  rw [derivative_mul, derivative_X, one_mul, add_sub_cancel_right]

example {K : Type*} [CommRing K] :
    (derivative : K[X] →ₗ[K] K[X]) ∘ₗ LinearMap.mulLeft K (X : K[X])
      - LinearMap.mulLeft K (X : K[X]) ∘ₗ derivative = LinearMap.id := by
  refine LinearMap.ext fun f => ?_
  simp [derivative_mul]
```

The relation needs only the product rule, which holds over every commutative ring. Injectivity in @prop:weya-operators needs more: the operator $\theta(\partial^p)$ is $0$ in characteristic $p$.
:::
