---
title: Existence
---

## The energy estimate

The Lax-Milgram theorem needs a coercive form. Take $v = u$ in @eq:ewk-form. The main part gives $\int_U A \nabla u \cdot \nabla u \, dx \ge a_0 \lVert \nabla u \rVert^2$. The term with $b$ can be negative, but it is small compared with $\lVert \nabla u \rVert^2$, up to a multiple of $\lVert u \rVert^2$. The tool is the inequality
$$ st \le \frac{\varepsilon}{2} s^2 + \frac{1}{2\varepsilon} t^2 \qquad (s, t \ge 0, \ \varepsilon > 0) , $$ {#eq:ewk-young}
which is $(\varepsilon s - t)^2 \ge 0$ in another form.

::: lemma lem:ewk-energy (Energy estimate)
Let $\beta = \frac{1}{2a_0} \lVert b \rVert_{L^\infty(U)}^2 + \lVert c_- \rVert_{L^\infty(U)}$. For all $u \in H^1(U)$
$$ a(u, u) + \beta \lVert u \rVert^2 \ge \frac{a_0}{2} \lVert \nabla u \rVert^2 . $$ {#eq:ewk-energy}
:::

::: proof
By @eq:ewk-young with $\varepsilon = a_0$, $s = |\nabla u|$ and $t = |b| |u|$,
$$ \Big| \int_U (b \cdot \nabla u) \, u \, dx \Big| \le \frac{a_0}{2} \lVert \nabla u \rVert^2 + \frac{1}{2a_0} \lVert b \rVert_{L^\infty(U)}^2 \lVert u \rVert^2 . $$
Also $\int_U c u^2 \, dx \ge -\lVert c_- \rVert_{L^\infty(U)} \lVert u \rVert^2$. Add these to $\int_U A \nabla u \cdot \nabla u \, dx \ge a_0 \lVert \nabla u \rVert^2$.
:::

So the form $a$ is coercive on $H_0^1(U)$ up to a multiple of $\lVert u \rVert^2$. We can add this multiple to the operator.

::: theorem thm:ewk-existence (Existence and uniqueness)
Let $L$ be uniformly elliptic with bounded coefficients.

1. Let $U$ be any nonempty open set and $\mu \ge \beta + \frac{a_0}{2}$, with $\beta$ from @lem:ewk-energy. For each $\ell \in H^{-1}(U)$ there is exactly one weak solution $u \in H_0^1(U)$ of $Lu + \mu u = \ell$, and
$$ \lVert u \rVert_{H^1(U)} \le \frac{2}{a_0} \lVert \ell \rVert_{H^{-1}(U)} . $$ {#eq:ewk-estimate}
2. Let $U$ be bounded, $b = 0$ and $c \ge 0$. For each $\ell \in H^{-1}(U)$ there is exactly one weak solution $u \in H_0^1(U)$ of $Lu = \ell$, and
$$ \lVert u \rVert_{H^1(U)} \le \frac{1}{a_0} \Big( 1 + \frac{d^2}{\pi^2} \Big) \lVert \ell \rVert_{H^{-1}(U)} . $$ {#eq:ewk-estimate-zero}
:::

::: proof
*Part 1.* The form $a(u, v) + \mu \int_U uv \, dx$ belongs to $L + \mu$. It is bounded by @eq:ewk-bounded, and by @eq:ewk-energy
$$ a(u, u) + \mu \lVert u \rVert^2 \ge \frac{a_0}{2} \lVert \nabla u \rVert^2 + \frac{a_0}{2} \lVert u \rVert^2 = \frac{a_0}{2} \lVert u \rVert_{H^1(U)}^2 . $$
@thm:hilb-lax-milgram in the Hilbert space $H_0^1(U)$ gives the claim.

*Part 2.* Now $a(u, u) \ge a_0 \lVert \nabla u \rVert^2 \ge a_0 \big( 1 + \frac{d^2}{\pi^2} \big)^{-1} \lVert u \rVert_{H^1(U)}^2$ by @eq:ewk-poincare. Use @thm:hilb-lax-milgram again.
:::

Look at what the theorem does not ask. The boundary of $U$ can be anything. The coefficients can jump at every point. The right side can be a surface charge. In exchange the solution is only in $H^1$, and the boundary condition says that $u \in H_0^1(U)$, no more.

::: example ex:ewk-small-domain (Small domains need no shift)
Let $L = -\Delta + c$ with a bounded $c$, and let $U$ lie between two planes at the distance $d$. Then
$$ a(u, u) \ge \lVert \nabla u \rVert^2 - \lVert c_- \rVert_{L^\infty(U)} \lVert u \rVert^2 \ge \Big( 1 - \frac{d^2}{\pi^2} \lVert c_- \rVert_{L^\infty(U)} \Big) \lVert \nabla u \rVert^2 . $$
So the form is coercive as long as $\lVert c_- \rVert_{L^\infty(U)} < \frac{\pi^2}{d^2}$. For $U = (0, 1)$ and a constant $c$ this means $c > -\pi^2$. At $c = -\pi^2$ existence fails, as @ex:ewk-resonance shows.
:::

If $f \in L^2(U)$ and $\ell(v) = \int_U f v \, dx$, then $\lVert \ell \rVert_{H^{-1}(U)} \le \lVert f \rVert$. So the map $f \mapsto u$ is bounded from $L^2(U)$ to $H_0^1(U)$. A small error in the data gives a small error in the solution, measured in the energy.

::: pitfall pit:ewk-estimate-first (The estimate and the solution)
The inequality $\lVert u \rVert_{H^1(U)} \le C \lVert \ell \rVert_{H^{-1}(U)}$ for every solution proves uniqueness, but not existence. A bounded operator with a lower bound is injective, and its range is closed. The range can still be a proper subspace. The coercive form does more: it gives the same lower bound for the adjoint form $a(v, u)$, and this closes the gap. For general $L$ on a bounded set compactness does this work, in the next section.
:::

::: check chk:ewk-existence
1. Let $U = (0, 1)$ and $Lu = -u'' + 3u'$. Find $\beta$. Is the shift of @thm:ewk-existence needed for this operator? Compute $a(u, u)$ first.
2. Let $U = \mathbb{R}^n$ and $L = -\Delta$. Show that no constant $C$ satisfies $\lVert u \rVert_{H^1} \le C \lVert Lu \rVert_{H^{-1}}$ for all $u \in C_c^\infty(\mathbb{R}^n)$. So part 2 of @thm:ewk-existence needs a condition on $U$.
3. Let $u_1, u_2$ solve $Lu_i = f_i$ in $H_0^1(U)$ with $b = 0$, $c \ge 0$. Estimate $\lVert \nabla (u_1 - u_2) \rVert$ by $\lVert f_1 - f_2 \rVert$.
:::
