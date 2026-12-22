---
title: Singular integrals of bounded functions
---

Let $T$ be a Calderón-Zygmund operator with the kernel $K$ and the constants $A$ and $\delta$ (@def:hcz-operator). For $f \in L^\infty(\mathbb{R}^n)$ the integral $\int K(x, y) f(y) \, dy$ can diverge at infinity, as we saw for $\operatorname{sgn}$ in @eq:hbm-sgn. But a difference $K(x, y) - K(z, y)$ decays like $|y|^{-n-\delta}$, and this is integrable at infinity. So we can define the differences $Tf(x) - Tf(z)$, and with them the class $Tf + \mathbb{C}$.

For a cube $Q$ with center $z$ let $Q^* = 2 \sqrt n \, Q$, the closed cube with the center $z$ and the side $2 \sqrt n \, \ell(Q)$. For $f \in L^\infty(\mathbb{R}^n)$ and $x \in Q$ let
$$ F_Q(x) = T(f 1_{Q^*})(x) + \int_{\mathbb{R}^n \setminus Q^*} \big( K(x, y) - K(z, y) \big) f(y) \, dy . $$ {#eq:hbm-local}
The first term is defined almost everywhere, because $f 1_{Q^*} \in L^2$. If $x \in Q$ and $y \notin Q^*$, then $|x - z| \le \frac12 \sqrt n \, \ell(Q) = \rho$ and $|y - z| > 2 \rho$. So condition 3 of @def:hcz-kernel applies, and as in @eq:hcz-kernel-hormander
$$ \int_{\mathbb{R}^n \setminus Q^*} |K(x, y) - K(z, y)| \, dy \le A \rho^\delta \int_{|y - z| > 2 \rho} \frac{dy}{|y - z|^{n + \delta}} = \frac{n \omega_n}{2^\delta \delta} \, A . $$ {#eq:hbm-far-part}
Hence the integral in @eq:hbm-local converges absolutely.

::: theorem thm:hbm-singular (Bounded functions go to BMO) {lean="none: new; Mathlib has no singular integrals and no BMO"}
Let $T$ be a Calderón-Zygmund operator with the constants $A$ and $\delta$, and let $f \in L^\infty(\mathbb{R}^n)$.

1. There is a function $Tf \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ such that for each cube $Q$ the difference $Tf - F_Q$ is constant almost everywhere on $Q$. Two such functions differ by a constant.
2. If $f$ is also in $L^p(\mathbb{R}^n)$ for some $p < \infty$, then the function $Tf$ of Chapter 4 has the property of part 1.
3. There is $C$ that depends only on $n$ and $\delta$ with
$$ \lVert Tf \rVert_{\mathrm{BMO}} \le C A \, \lVert f \rVert_\infty . $$ {#eq:hbm-singular}
:::

::: proof
*Part 1.* Let $Q \subseteq R$ be cubes with the centers $z$ and $w$. We show that $F_R - F_Q$ is constant almost everywhere on $Q$. In each coordinate $z$ and $w$ differ by at most $\frac12 (\ell(R) - \ell(Q))$, so $Q^* \subseteq R^*$. By @prop:hcz-kernel-formula almost every $x \in Q$ satisfies
$$ T(f 1_{R^*})(x) - T(f 1_{Q^*})(x) = \int_{R^* \setminus Q^*} K(x, y) f(y) \, dy . $$
We subtract the integrals in @eq:hbm-local, and all terms with $K(x, y)$ cancel. So for almost every $x \in Q$
$$ F_R(x) - F_Q(x) = \int_{R^* \setminus Q^*} K(z, y) f(y) \, dy + \int_{\mathbb{R}^n \setminus R^*} \big( K(z, y) - K(w, y) \big) f(y) \, dy . $$ {#eq:hbm-constant}
The first integral is finite by condition 1 of @def:hcz-kernel, and the second by @eq:hbm-far-part for $R$ and $z \in R$. The right side does not depend on $x$.

Now let $Q_N = [-N, N]^n$, and let $c_N$ be the constant value of $F_{Q_N} - F_{Q_1}$ on $Q_1$. For $N < N'$ the functions $F_{Q_N} - c_N$ and $F_{Q_{N'}} - c_{N'}$ differ by a constant on $Q_N$. On $Q_1$ both are $F_{Q_1}$, so they agree almost everywhere on $Q_N$. So together they define $Tf$ on $\mathbb{R}^n$. Each cube $Q$ lies in some $Q_N$. There $Tf - F_{Q_N}$ is constant, and $F_{Q_N} - F_Q$ is constant on $Q$. If $g$ is another function with this property, then $Tf - g$ is constant on each $Q_N$, so it is constant. By @eq:hbm-far-part $F_Q$ is integrable over $Q$, so $Tf \in L^1_{\mathrm{loc}}$.

*Part 2.* The two parts $f 1_{Q^*}$ and $f - f 1_{Q^*}$ of $f$ are in $L^p$. By @prop:hcz-kernel-formula almost every $x \in Q$ satisfies
$$ Tf(x) = T(f 1_{Q^*})(x) + \int_{\mathbb{R}^n \setminus Q^*} K(x, y) f(y) \, dy = F_Q(x) + \int_{\mathbb{R}^n \setminus Q^*} K(z, y) f(y) \, dy . $$
By Hölder's inequality the last integral converges, because $|K(z, y)| \le A |y - z|^{-n}$ is in $L^{p'}$ of the complement of $Q^*$. It does not depend on $x$.

*Part 3.* By the Cauchy-Schwarz inequality and the bound of $T$ on $L^2$ the mean of $|T(f 1_{Q^*})|$ over $Q$ is at most
$$ |Q|^{-1/2} \, \lVert T(f 1_{Q^*}) \rVert_2 \le |Q|^{-1/2} A \, \lVert f \rVert_\infty |Q^*|^{1/2} = (2 \sqrt n)^{n/2} A \, \lVert f \rVert_\infty . $$
By @eq:hbm-far-part the second part of $F_Q$ is at most $\frac{n \omega_n}{2^\delta \delta} A \lVert f \rVert_\infty$. So the mean of $|F_Q|$ over $Q$ is at most $C A \lVert f \rVert_\infty$. As $Tf$ and $F_Q$ differ by a constant on $Q$, @eq:hbm-any-constant gives @eq:hbm-singular.
:::

The proof has the two parts of every argument about BMO. Near the cube we use the bound on $L^2$. Far from it we use that the kernel is smooth and subtract a constant.

The construction is linear in $f$, so $T$ is a linear map from $L^\infty$ to the classes of BMO. For $T = H$ and $f = \operatorname{sgn}$ it gives the class of $\frac2\pi \log |x|$. To see this take $Q = [-r, r]$, where $F_Q$ and @eq:hbm-sgn with $R = 2r$ differ by
$$ \frac1\pi \int_{|y| > 2r} \Big( \frac{1}{x - y} + \frac1y \Big) \operatorname{sgn} y \, dy = \frac1\pi \int_{2r}^\infty \Big( \frac{1}{x - y} + \frac{1}{-x - y} + \frac2y \Big) \, dy = \frac1\pi \log \Big( 1 - \frac{x^2}{4 r^2} \Big) . $$
This cancels the last term of @eq:hbm-sgn, so $F_Q(x) = \frac2\pi \log |x| - \frac2\pi \log 2r$.

::: remark rem:hbm-exponential-class (Level sets of $Tf$)
Let $|f| \le 1$. By @thm:hbm-john-nirenberg and @eq:hbm-singular the share of a cube $Q$ where $|Tf - (Tf)_Q| > \alpha$ is at most $C e^{-c \alpha / A}$, with $c$, $C > 0$ that depend only on $n$ and $\delta$. For $T = H$ and a bounded $f$ that is $0$ outside a set of finite measure, @cor:hht-exponential gives the integrability of $e^{c |Hf|}$ over bounded sets by another proof.
:::

Bounded functions are not the only ones that go to BMO, and not all of BMO comes from them under one operator. Chapter 8 shows that BMO is the dual of the Hardy space, and from this that each $f \in \mathrm{BMO}$ is a sum of a bounded function and of Riesz transforms of bounded functions.

::: check chk:hbm-singular
1. Why is $T(f 1_{Q^*})$ defined, although $Tf$ is not given by an integral?
2. Where does the proof use condition 3 of @def:hcz-kernel, and where condition 1?
3. Find $H1$, the class of the Hilbert transform of the constant $1$.
:::
