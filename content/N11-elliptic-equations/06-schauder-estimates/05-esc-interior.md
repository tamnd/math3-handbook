---
title: The interior estimate
---

## Freezing the coefficients

Let $u$ solve $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ with a variable matrix $A$. Fix a point $x_0$ and write $A_0 = A(x_0)$. Then $A \nabla u = A_0 \nabla u - (A_0 - A) \nabla u$, and so
$$ -\operatorname{div}(A_0 \nabla u) = f - \operatorname{div} \big( F + (A_0 - A) \nabla u \big) . $$ {#eq:esc-frozen}
This is **freezing the coefficients**. The equation has a constant matrix now, and the price is a new term on the right side. It contains $\nabla u$, which we do not know. But it has the factor $|A_0 - A| \le C R^\gamma$ on the ball $B_R(x_0)$, and this factor is as good as the data (@fig:esc-freezing).

::: figure fig:esc-freezing {fig=n11-esc-freezing width=0.95}
Freezing on the interval $(-R, R)$ with $R = \frac12$. (a) The coefficient $a(x) = 1 + |x|^{1/2} \operatorname{sign}(x) \cdot 0.8$ and its frozen value $a(0) = 1$. (b) The solution of $(a u')' = 0$ with $u(\pm R) = \pm R$, and the straight line that solves the frozen equation.
:::

::: theorem thm:esc-divergence (Hölder continuous gradient)
Let $A$ satisfy $A \xi \cdot \xi \ge a_0 |\xi|^2$ on $B_1$ with entries in $C^{0,\gamma}(\bar B_1)$ of norm at most $\Lambda$. Let $f \in L^\infty(B_1)$, and let $F \in C^{0,\gamma}(\bar B_1)$ with values in $\mathbb{R}^n$. If $u \in H^1(B_1)$ is a weak solution of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ in $B_1$, then $u \in C^{1,\gamma}(\bar B_{1/2})$ and
$$ \lVert u \rVert_{C^{1,\gamma}(\bar B_{1/2})} \le C \big( \lVert u \rVert_{L^2(B_1)} + \sup |f| + \lVert F \rVert_{C^{0,\gamma}(\bar B_1)} \big) . $$ {#eq:esc-divergence}
The constant $C$ depends only on $n$, $\gamma$, $a_0$ and $\Lambda$. The matrix $A$ need not be symmetric.
:::

The plan is to bound $J(\nabla u, B_r(x_0))$ by $C r^{n+2\gamma}$ and to use @thm:esc-campanato. At the start we know only that $\nabla u \in L^2$. So we go in three steps: first the integral of $|\nabla u|^2$ over small balls, then a bound for $|\nabla u|$ with a small loss, then the full exponent.

::: proof
*Energy.* Test with $\zeta^2 u$, where $\zeta \in C_c^\infty(B_1)$ and $\zeta = 1$ on $B_{7/8}$, as in the proof of @prop:edq-caccioppoli. There is one more term, $\int F \cdot \nabla (\zeta^2 u) \, dx$, and it is at most $\frac{a_0}{4} \int \zeta^2 |\nabla u|^2 \, dx + C \int_{B_1} (|F|^2 + u^2) \, dx$. So $\int_{B_{7/8}} |\nabla u|^2 \, dx \le C K^2$, where $K$ is the bracket on the right side of @eq:esc-divergence.

Now let $x_0 \in B_{3/4}$ and $0 < r \le R \le R_0 \le \frac18$, with $R_0$ to be chosen. All balls have the center $x_0$. In @eq:esc-frozen put $F_1 = F + (A_0 - A) \nabla u$. By the rules for $J$
$$ J(F_1, B_R) \le 2 J(F, B_R) + 2 \int_{B_R} |A_0 - A|^2 |\nabla u|^2 \, dx \le C K^2 R^{n+2\gamma} + C R^{2\gamma} \int_{B_R} |\nabla u|^2 \, dx . $$ {#eq:esc-frozen-error}
Also $R^2 \int_{B_R} f^2 \, dx \le C K^2 R^{n+2} \le C K^2 R^{n+2\gamma}$.

*Step 1.* Let $\varphi(r) = \int_{B_r} |\nabla u|^2 \, dx$. By @eq:esc-comparison-size
$$ \varphi(r) \le C \Big( \Big( \frac rR \Big)^n + R_0^{2\gamma} \Big) \varphi(R) + C K^2 R^{n+2\gamma} . $$
Let $\delta = \frac{\gamma}{4}$. Then $0 < n - 2\delta < n$, and $R^{n+2\gamma} \le R^{n-2\delta}$. Choose $R_0$ so small that $R_0^{2\gamma} \le \varepsilon_0$ in @lem:esc-iteration with $a = n$ and $b = n - 2\delta$. The lemma gives $\varphi(r) \le C K^2 r^{n - 2\delta}$ for $r \le R_0$. From now on $R_0$ is fixed, and it depends only on $n$, $\gamma$, $a_0$ and $\Lambda$.

*Step 2.* Let $\psi(r) = J(\nabla u, B_r)$. By @eq:esc-comparison, @eq:esc-frozen-error and Step 1
$$ \psi(r) \le C \Big( \frac rR \Big)^{n+2} \psi(R) + C K^2 R^{n + 2\gamma - 2\delta} . $$
Use @lem:esc-iteration with $a = n + 2$, $b = n + 2(\gamma - \delta)$ and $\varepsilon = 0$. Since $\psi(R_0) \le \varphi(R_0) \le C K^2$, we get $\psi(r) \le C K^2 r^{n + 2(\gamma - \delta)}$. This holds for all $x_0 \in B_{3/4}$. By @thm:esc-campanato with $U = B_{7/8}$ and $V = B_{3/4}$, $\nabla u$ is continuous on $B_{3/4}$ and $\sup_{B_{3/4}} |\nabla u| \le C K$.

*Step 3.* Let $x_0 \in B_{1/2}$. For $R \le R_0$ the ball $B_R$ lies in $B_{3/4}$, so now $\varphi(R) \le C K^2 R^n$. Then @eq:esc-frozen-error has the right side $C K^2 R^{n+2\gamma}$. Repeat Step 2 with $\delta = 0$; this is allowed because $n + 2\gamma < n + 2$. So $\psi(r) \le C K^2 r^{n+2\gamma}$ for $r \le R_0$. By @thm:esc-campanato $|\nabla u(x) - \nabla u(y)| \le C K |x - y|^\gamma$ for $x, y \in B_{1/2}$ with $|x - y| \le \frac12 R_0$. For larger distances the left side is at most $2 C K$, which is at most $C K |x - y|^\gamma$ with another $C$.

The bound of $\sup_{B_{1/2}} |u|$ follows from $\sup |\nabla u| \le CK$ and $\lVert u \rVert_{L^2(B_1)} \le K$.
:::

Lower order terms fit in. If $u \in H^1(B_1)$ is bounded together with $\nabla u$, then $b \cdot \nabla u + cu$ with bounded $b$ and $c$ can be moved to $f$. We will not need the general case.

## Second derivatives

For operators in nondivergence form we differentiate the frozen equation. Its solution is $u$, the function in the lemma is $w = \partial_k u$, and the right side becomes the divergence of a Hölder continuous field.

::: theorem thm:esc-interior (Interior Schauder estimate)
Let $L$ have the bounds $a_0$, $\Lambda$ on $B_1$, let $f \in C^{0,\gamma}(\bar B_1)$, and let $u \in C^2(B_1)$ be a bounded solution of $Lu = f$ in $B_1$. Then $u \in C^{2,\gamma}(\bar B_{1/2})$ and
$$ \lVert u \rVert_{C^{2,\gamma}(\bar B_{1/2})} \le C \big( \sup_{B_1} |u| + \lVert f \rVert_{C^{0,\gamma}(\bar B_1)} \big) , $$ {#eq:esc-interior}
where $C$ depends only on $n$, $\gamma$, $a_0$ and $\Lambda$.
:::

This is the interior **Schauder estimate**. For the proof we need one more small lemma, which absorbs a term on a larger ball.

::: lemma lem:esc-absorb (Absorbing on a larger ball)
Let $h \colon [\frac12, \frac34] \to [0, \infty)$ be bounded, let $m > 0$ and $K \ge 0$, and let $h(s) \le \frac12 h(t) + K (t - s)^{-m}$ for $\frac12 \le s < t \le \frac34$. Then $h(\frac12) \le C K$, where $C$ depends only on $m$.
:::

::: proof
Let $\tau \in (0, 1)$ with $\tau^{-m} = \frac32$, and let $s_0 = \frac12$, $s_{j+1} = s_j + \frac14 (1 - \tau) \tau^j$. Then $s_j < \frac34$. Use the hypothesis $k$ times:
$$ h(s_0) \le 2^{-k} h(s_k) + K \Big( \frac{4}{1 - \tau} \Big)^m \sum_{j=0}^{k-1} \Big( \frac34 \Big)^j , $$
since $2^{-j} \tau^{-jm} = (\frac34)^j$. Let $k \to \infty$.
:::

::: proof {of=thm:esc-interior}
*The equation of a derivative.* Fix $x_0 \in B_1$ and write $A_0 = A(x_0)$. The equation $Lu = f$ says
$$ -\sum_{i,j} a_{ij}(x_0) \, \partial_{ij} u = g , \qquad g = f + \sum_{i,j} \big( a_{ij} - a_{ij}(x_0) \big) \partial_{ij} u - b \cdot \nabla u - cu . $$ {#eq:esc-frozen-second}
Let $w = \partial_k u$. For $\varphi \in C_c^\infty(B_1)$ multiply by $-\partial_k \varphi$ and integrate. Because $A_0$ is constant, two integrations by parts are possible, also for $u$ of class $C^2$ (approximate $u$ by smooth functions near the support of $\varphi$):
$$ \int A_0 \nabla w \cdot \nabla \varphi \, dx = \int \sum_{i,j} a_{ij}(x_0) \, \partial_{ij} u \, \partial_k \varphi \, dx = -\int g \, \partial_k \varphi \, dx . $$
So $-\operatorname{div}(A_0 \nabla w) = -\operatorname{div} F$ with $F = -g e_k$, in the sense of @eq:esc-divergence-source.

*One pair of balls.* Let $\frac12 \le s < t \le \frac78$ and $N_t = \sup_{B_t} (|u| + |\nabla u| + |D^2 u|)$. This is finite because $u \in C^2(B_1)$. Let $x_0 \in B_s$ and $R_0 = t - s$. On $B_R(x_0)$, $R \le R_0$, the functions $u$ and $\nabla u$ change by at most $R N_t$. So
$$ |g(x) - g(x_0)| \le C R^\gamma \big( [f]_\gamma + N_t \big) , \qquad J(F, B_R(x_0)) \le C R^{n + 2\gamma} \big( [f]_\gamma + N_t \big)^2 . $$
Put this into @eq:esc-comparison, sum over $k$, and use @lem:esc-iteration with $a = n + 2$, $b = n + 2\gamma$ and $\varepsilon = 0$. For $r \le R_0$
$$ J \big( D^2 u, B_r(x_0) \big) \le C \Big( \frac{r}{R_0} \Big)^{n+2\gamma} R_0^n N_t^2 + C r^{n+2\gamma} \big( [f]_\gamma + N_t \big)^2 \le C \, \frac{r^{n + 2\gamma}}{R_0^{2\gamma}} \big( [f]_\gamma + N_t \big)^2 , $$
because $J(D^2 u, B_{R_0}(x_0)) \le C R_0^n N_t^2$. By @thm:esc-campanato, with $B_t$ and $B_s$ for $U$ and $V$, and for $|x - y| > \frac12 R_0$ directly,
$$ [D^2 u]_{\gamma; B_s} \le \frac{C_1}{(t - s)^\gamma} \big( [f]_\gamma + N_t \big) . $$ {#eq:esc-one-pair}

*Absorbing.* By @eq:esc-one-pair with $t = \frac78$ the function $h(s) = [D^2 u]_{\gamma; B_s}$ is bounded on $[\frac12, \frac34]$. In particular $u \in C^{2,\gamma}(\bar B_{3/4})$, and @lem:esc-interpolation applies on $B_t$ with $t \le \frac34$. For $\delta \le \frac14$ it gives $N_t \le C_2 \delta^\gamma h(t) + C \delta^{-2} \sup |u|$. Choose $\delta = c (t - s)$ with a small constant $c$, so that $C_1 (t - s)^{-\gamma} \, C_2 \delta^\gamma \le \frac12$. Then
$$ h(s) \le \frac12 h(t) + C (t - s)^{-2-\gamma} \big( \sup |u| + \lVert f \rVert_{C^{0,\gamma}} \big) . $$
@lem:esc-absorb bounds $h(\frac12)$, and @lem:esc-interpolation on $B_{1/2}$ bounds the lower derivatives.
:::

The proof gives two results in one. The qualitative part says that a solution of class $C^2$ is of class $C^{2,\gamma}$. The quantitative part is an estimate that contains only $\sup |u|$ and the data.

::: example ex:esc-root-coefficient (A coefficient with a root)
Consider $-(1 + |x|^{1/2}) \, \Delta u = 1$ in the unit disc with $u = 0$ on the circle. The solution is radial, and $(r u')' = -\frac{r}{1 + r^{1/2}}$. Near $0$ we have $\frac{r}{1 + r^{1/2}} = r - r^{3/2} + \dots$, and so
$$ \frac{u'}{r} = -\frac12 + \frac25 \, r^{1/2} + \dots , \qquad u'' = -\frac12 + \frac35 \, r^{1/2} + \dots . $$
The second derivatives are Hölder continuous with the exponent $\frac12$ and with no larger one. This is the exponent of the coefficient. The theorem gives no less, and the example allows no more.
:::

## Other balls, other sets

By scaling the estimate holds on each ball. For $u$ on $B_R(x_0)$ with $R \le 1$ let $v(y) = u(x_0 + Ry)$. Then $v$ solves an equation with the coefficients $a_{ij}$, $R b_i$ and $R^2 c$ at the point $x_0 + Ry$, whose norms are at most $\Lambda$ again, and with the right side $R^2 f$. So
$$ R \sup_{B_{R/2}} |\nabla u| + R^2 \sup_{B_{R/2}} |D^2 u| + R^{2+\gamma} [D^2 u]_{\gamma; B_{R/2}} \le C \big( \sup_{B_R} |u| + R^2 \sup_{B_R} |f| + R^{2+\gamma} [f]_{\gamma; B_R} \big) $$ {#eq:esc-interior-scaled}
with balls around $x_0$. If $V \Subset U$ and $L$ has the bounds $a_0$, $\Lambda$ on $U$, cover $\bar V$ by balls of the radius $R = \min(1, \frac12 \operatorname{dist}(V, \partial U))$ and combine the estimates. Points at a distance of more than $\frac R2$ are compared by the supremum. So
$$ \lVert u \rVert_{C^{2,\gamma}(\bar V)} \le C \big( \sup_U |u| + \lVert f \rVert_{C^{0,\gamma}(\bar U)} \big) . $$ {#eq:esc-interior-set}
Now $C$ also depends on the distance between $V$ and $\partial U$.

::: check chk:esc-interior
1. In Step 1 of the proof of @thm:esc-divergence, why can we not take $\delta = 0$?
2. Where does the proof of @thm:esc-interior use that $a_{ij}(x_0)$ does not depend on $x$?
3. For $L = -\Delta$ on $\mathbb{R}^n$ let $R \to \infty$ in @eq:esc-interior-scaled. What remains if $u$ and $f$ are bounded?
4. The estimate has $\sup |u|$ on the right side. Give an example in which $f = 0$ and the left side is not $0$.
:::
