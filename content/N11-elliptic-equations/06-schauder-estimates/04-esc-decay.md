---
title: Constant coefficients
---

## Decay over balls

Let $A_0$ be a constant matrix with $A_0 \xi \cdot \xi \ge a_0 |\xi|^2$ and $|A_0 \xi| \le a_1 |\xi|$. A solution of $-\operatorname{div}(A_0 \nabla v) = 0$ is smooth. So it is nearly constant in a small ball. The next lemma puts this into oscillation integrals.

::: lemma lem:esc-decay (Decay for constant coefficients)
Let $v \in L^2(B_R)$ be in $H^1(B_\rho)$ and a weak solution of $-\operatorname{div}(A_0 \nabla v) = 0$ in $B_\rho$, for each $\rho < R$. Then for $0 < r \le R$
$$ \int_{B_r} v^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} v^2 \, dx , \qquad J(v, B_r) \le C \Big( \frac rR \Big)^{n+2} J(v, B_R) . $$ {#eq:esc-decay}
The constant $C$ depends only on $n$, $a_0$ and $a_1$.
:::

::: proof
The function $v(Rx)$ satisfies an equation with the same $A_0$, so let $R = 1$. For $r > \frac12$ the inequalities hold with $C = 2^{n+2}$, because the integrals increase with the radius. Let $r \le \frac12$.

By @thm:edq-interior-smooth $v$ is smooth in $B_1$. Because $A_0$ is constant, all derivatives $\partial^\alpha v$ satisfy the same equation. Take the radii $1 > \rho_0 > \rho_1 > \dots > \rho_k = \frac12$ at equal distances, and use @prop:edq-caccioppoli for $v$, for its first derivatives, and so on. Each step bounds one more derivative in $L^2$ on a smaller ball. So $\lVert v \rVert_{H^k(B_{1/2})} \le C \lVert v \rVert_{L^2(B_1)}$ with a constant that depends only on $n$, $k$, $a_0$ and $a_1$. For $k > \frac n2 + 1$ part 3 of @thm:esm-embedding gives
$$ \sup_{B_{1/2}} \big( |v| + |\nabla v| \big) \le C \lVert v \rVert_{L^2(B_1)} . $$ {#eq:esc-smooth-bound}
The first inequality of @eq:esc-decay follows, since $\int_{B_r} v^2 \, dx \le \omega_n r^n \sup_{B_{1/2}} v^2$. For the second, apply @eq:esc-smooth-bound to $v - m$, where $m$ is the mean of $v$ over $B_1$. This is a solution too. By the first rule in @eq:esc-oscillation-rules
$$ J(v, B_r) \le \int_{B_r} |v - v(0)|^2 \, dx \le \omega_n r^n \cdot r^2 \sup_{B_{1/2}} |\nabla v|^2 \le C r^{n+2} \int_{B_1} |v - m|^2 \, dx . $$
:::

If $v$ is a solution in $H^1(B_R)$, then each $\partial_i v$ is a solution in $L^2(B_R)$. So the lemma holds for the components of $\nabla v$ as well, with $|\nabla v|^2$ and $J(\nabla v, \cdot)$ in place of $v^2$ and $J(v, \cdot)$. For harmonic functions one can prove @eq:esc-decay with mean values and the best constants (@exr:esc-harmonic-decay).

## Comparison

Now let $w$ solve an equation with the same matrix and a right side. In each ball we split $w$ into a solution of the homogeneous equation and a remainder that is $0$ on the sphere.

::: lemma lem:esc-comparison (Comparison with the homogeneous equation)
Let $g \in L^2(B_R)$ and $F \in L^2(B_R)$ with values in $\mathbb{R}^n$, $R > 0$. Let $w \in H^1(B_R)$ be a weak solution of $-\operatorname{div}(A_0 \nabla w) = g - \operatorname{div} F$ in $B_R$, that is
$$ \int_{B_R} A_0 \nabla w \cdot \nabla \varphi \, dx = \int_{B_R} (g \varphi + F \cdot \nabla \varphi) \, dx \qquad \text{for all } \varphi \in H_0^1(B_R) . $$ {#eq:esc-divergence-source}
Then for $0 < r \le R$, with a constant $C$ that depends only on $n$, $a_0$ and $a_1$,
$$ J(\nabla w, B_r) \le C \Big( \frac rR \Big)^{n+2} J(\nabla w, B_R) + C \, J(F, B_R) + C R^2 \int_{B_R} g^2 \, dx , $$ {#eq:esc-comparison}
$$ \int_{B_r} |\nabla w|^2 \, dx \le C \Big( \frac rR \Big)^n \int_{B_R} |\nabla w|^2 \, dx + C \, J(F, B_R) + C R^2 \int_{B_R} g^2 \, dx . $$ {#eq:esc-comparison-size}
:::

::: proof
By @thm:ewk-existence there is $z \in H_0^1(B_R)$ with $-\operatorname{div}(A_0 \nabla z) = g - \operatorname{div} F$. Then $v = w - z$ solves the homogeneous equation. Let $F_{B_R}$ be the mean of $F$. For $\varphi \in H_0^1(B_R)$ the integral of $F_{B_R} \cdot \nabla \varphi$ is $0$. So testing with $z$ gives
$$ a_0 \int_{B_R} |\nabla z|^2 \, dx \le \int_{B_R} |F - F_{B_R}| \, |\nabla z| \, dx + \int_{B_R} |g| \, |z| \, dx . $$
By Poincaré's inequality @prop:psv-poincare $\lVert z \rVert_{L^2(B_R)} \le 2R \lVert \nabla z \rVert_{L^2(B_R)}$. Hence $\int_{B_R} |\nabla z|^2 \, dx \le C J(F, B_R) + C R^2 \int_{B_R} g^2 \, dx$.

By the rules @eq:esc-oscillation-rules and by @lem:esc-decay for $\nabla v$
$$ J(\nabla w, B_r) \le 2 J(\nabla v, B_r) + 2 \int_{B_r} |\nabla z|^2 \, dx \le C \Big( \frac rR \Big)^{n+2} J(\nabla v, B_R) + 2 \int_{B_R} |\nabla z|^2 \, dx , $$
and $J(\nabla v, B_R) \le 2 J(\nabla w, B_R) + 2 \int_{B_R} |\nabla z|^2 \, dx$. This is @eq:esc-comparison. The proof of @eq:esc-comparison-size is the same with $\int |\nabla v|^2 \, dx$ in place of $J(\nabla v, \cdot)$.
:::

The first term becomes small when the ball shrinks. The other terms do not contain the factor $\frac rR$, but they are small if $R$ is small. A sum over scales must bring the two together.

## The iteration lemma

::: lemma lem:esc-iteration (Iteration over scales)
Let $0 < b < a$ and $A \ge 1$. There are constants $\varepsilon_0 > 0$ and $C$ that depend only on $A$, $a$ and $b$, with the following property. Let $\varphi \colon (0, R_0] \to [0, \infty)$ be increasing, let $B \ge 0$ and $0 \le \varepsilon \le \varepsilon_0$, and let
$$ \varphi(r) \le A \Big( \Big( \frac rR \Big)^a + \varepsilon \Big) \varphi(R) + B R^b \qquad \text{for all } 0 < r \le R \le R_0 . $$ {#eq:esc-iteration-hypothesis}
Then
$$ \varphi(r) \le C \Big( \Big( \frac rR \Big)^b \varphi(R) + B r^b \Big) \qquad \text{for all } 0 < r \le R \le R_0 . $$ {#eq:esc-iteration}
:::

The gain is in the last term: $R^b$ has become $r^b$. The exponent of the first term is now $b$, which is a loss that we can afford. @fig:esc-iteration shows the values on a logarithmic scale.

::: figure fig:esc-iteration {fig=n11-esc-iteration width=0.85}
The iteration for $a = 2$, $b = 1$, $A = 1$, $B = 1$, $\varepsilon = 0$ and $\theta = \frac14$, at the radii $\theta^k$, on logarithmic scales. The dots are the largest values that the recursion allows if $\varphi(1) = 4$. The dashed line has the slope $2$, the dotted line the slope $1$. In the end the dots follow the dotted line.
:::

::: proof
Let $c = \frac{a+b}{2}$. Choose $\theta \in (0, 1)$ with $2A \theta^a \le \theta^c$, and let $\varepsilon_0 = \theta^a$. For $R \le R_0$ the hypothesis with $r = \theta R$ gives
$$ \varphi(\theta R) \le 2A \theta^a \varphi(R) + B R^b \le \theta^c \varphi(R) + B R^b . $$
Use this for $R$, $\theta R$, $\theta^2 R$ and so on. By induction
$$ \varphi(\theta^k R) \le \theta^{kc} \varphi(R) + B R^b \theta^{(k-1)b} \sum_{j=0}^{k-1} \theta^{j(c - b)} \le \theta^{kb} \varphi(R) + \frac{\theta^{-b}}{1 - \theta^{c-b}} \, B \, (\theta^k R)^b . $$
For $0 < r \le R$ take $k \ge 0$ with $\theta^{k+1} R < r \le \theta^k R$. Then $\varphi(r) \le \varphi(\theta^k R)$ and $\theta^k R < r / \theta$. This gives @eq:esc-iteration.
:::

::: example ex:esc-iteration-numbers (A recursion with numbers)
Let $\varphi(r) \le \big( \frac rR \big)^2 \varphi(R) + R$, so $a = 2$, $b = 1$, $A = B = 1$ and $\varepsilon = 0$, on $(0, 1]$. With $\theta = \frac14$ the values $y_k = 4^k \varphi(4^{-k})$ satisfy
$$ y_{k+1} \le 4^{k+1} \Big( \frac{1}{16} \, \varphi(4^{-k}) + 4^{-k} \Big) = \frac14 \, y_k + 4 . $$
The fixed point is $\frac{16}{3}$. So $\varphi(4^{-k}) \le \big( \frac{16}{3} + 4^{-k} \varphi(1) \big) 4^{-k}$. The start value is forgotten, and $\varphi$ is at most a multiple of $r$.

If $b = a$, the same computation gives $y_{k+1} \le y_k + C$. Then $\varphi(r) \le C r^a (1 + |\log r|)$, and the logarithm is back. The strict inequality $b < a$ is the reason for $\gamma < 1$ in this chapter: we will use $a = n + 2$ and $b = n + 2\gamma$.
:::

::: check chk:esc-decay
1. Find $J(v, B_r)$ for $v = x_1$ and for $v = x_1^2 - x_2^2$ in the plane. Which one shows that the exponent $n + 2$ in @eq:esc-decay is the best one?
2. In the proof of @lem:esc-comparison, why may we subtract the mean of $F$?
3. The hypothesis @eq:esc-iteration-hypothesis with $B = 0$ and $\varepsilon = \frac{1}{10 A}$: does $\varphi(r) \to 0$ follow for each $A \ge 1$?
4. Does @lem:esc-decay hold if $A_0$ is not symmetric?
:::
