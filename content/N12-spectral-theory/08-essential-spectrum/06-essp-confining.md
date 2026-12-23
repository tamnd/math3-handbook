---
title: Confining potentials
---

A potential that grows at infinity traps every state with bounded energy in a bounded region. Then the essential spectrum is empty. The operator is defined by its form, so that $V$ needs only to be integrable on bounded sets.

::: theorem thm:essp-confining (Confining potentials)
Let $V$ be a real function on $\mathbb{R}^n$ that is integrable on bounded sets, with $V \ge -c$ for a constant $c \ge 0$ and $V(x) \to \infty$ as $|x| \to \infty$. Let
$$ q(u) = \int |\nabla u|^2 \, dx + \int V |u|^2 \, dx , \qquad Q(q) = \Big\{ u \in H^1(\mathbb{R}^n) : \int |V| |u|^2 \, dx < \infty \Big\} . $$
Then $q$ is closed and bounded below by $-c$, and its operator $H$ of @thm:qfrm-representation has compact resolvent. So $\sigma_{ess}(H) = \emptyset$, and $\sigma(H)$ is a sequence of eigenvalues of finite multiplicity that tends to $\infty$.
:::

The proof is @exr:essp-confining. The form is closed by @exr:qfrm-form-sum, applied to $V + c \ge 0$. For compactness, as in @lem:qfrm-compact-embedding, the unit ball of $Q(q)$ in the norm $(q(u) + (c + 1) \lVert u \rVert^2)^{1/2}$ satisfies the conditions of @thm:lsp-kolmogorov-riesz. The translates are close since $\lVert \tau_h u - u \rVert \le |h| \lVert \nabla u \rVert$. The tails are small since
$$ \int_{|x| > R} |u|^2 \, dx \le \frac{1}{m(R)} \int (V + c + 1) |u|^2 \, dx \le \frac{1}{m(R)} , \qquad m(R) = \inf_{|x| > R} (V(x) + c + 1) \to \infty . $$ {#eq:essp-tails}

::: example ex:essp-oscillators (Oscillators)
For $V = x^2$ on $\mathbb{R}$ the theorem gives an operator $H$ with compact resolvent. It is the oscillator of @ex:sadj-oscillator: for $u \in C_c^\infty(\mathbb{R})$ an integration by parts gives $q(v, u) = \langle v, -u'' + x^2 u \rangle$ for all $v \in Q(q)$, so $H$ extends the closure of the oscillator by part 4 of @thm:qfrm-representation, and the two self-adjoint operators are equal by @prop:sadj-maximal. So $\sigma_{ess}(-\frac{d^2}{dx^2} + x^2) = \emptyset$, as the eigenvalues $2n + 1$ showed.

For $\beta \ge 0$ the anharmonic oscillator $H(\beta)$ of @eq:krel-anharmonic is the operator of the form $\lVert u' \rVert^2 + \lVert x u \rVert^2 + \beta \lVert x^2 u \rVert^2$, which is $q$ for $V = x^2 + \beta x^4$. This $V$ tends to $\infty$, so $H(\beta)$ has compact resolvent, and its spectrum is a sequence of eigenvalues $E_0(\beta) \le E_1(\beta) \le \cdots \to \infty$. This is the fact that Chapter 7 used.
:::

The condition $V \to \infty$ is not needed. On $\mathbb{R}^2$ the potential $V(x, y) = x^2 y^2$ vanishes on both axes, and a classical particle with any energy can run to infinity along a channel around an axis (@fig:essp-confining). But $-\Delta + x^2 y^2$ still has compact resolvent. Simon's argument [@simon1983] is short. For fixed $y$, the oscillator bound $-\frac{d^2}{dx^2} + y^2 x^2 \ge |y|$, from @ex:sadj-oscillator by scaling, gives
$$ \int \Big( |\partial_x u|^2 + x^2 y^2 |u|^2 \Big) \, dx \ge |y| \int |u|^2 \, dx . $$
Integrating over $y$, and doing the same with $x$ and $y$ exchanged, gives $q(u) \ge \frac12 \int \big( |\nabla u|^2 + (|x| + |y|) |u|^2 \big)$. So the unit ball of $q$ lies in a ball of the form of the confining potential $\frac12 (|x| + |y|)$, and the proof of the theorem applies. The channels narrow like $1/|y|$, and the cost $|y|$ of the narrowing confines the particle in quantum mechanics.

::: figure fig:essp-confining {fig=n12-essp-confining width=0.95}
(a) The level sets $x^2 y^2 = 1$, $4$ and $16$ in the square $[-5, 5]^2$. The region $\{ x^2 y^2 < 4 \}$, shaded, contains the four channels along the axes, of width $4/|y|$ at the height $y$. (b) The lowest eigenvalue $|y|$ of $-\frac{d^2}{dx^2} + y^2 x^2$ against $y$, computed by finite differences, with the line $|y|$.
:::

::: check chk:essp-confining
1. Does $V(x) = \log(1 + x^2)$ satisfy the conditions of @thm:essp-confining? Does $V(x) = -x^2$?
2. Show that $\int_{\{ x^2 y^2 < 1 \}} dx \, dy = \infty$. Why does this not contradict compactness?
:::
