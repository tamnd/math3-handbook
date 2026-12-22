---
title: Solutions
---

## Check yourself

::: answer chk:ubd-opening
1. For $f(x) = e^{-x^2/2}$, $P f = -i f' = i x f$, so $Q P f = i x^2 f$ and $P Q f = -i (x f)' = -i f + i x^2 f$. The difference is $-i f$.
2. In the inequality $\lVert P Q^n - Q^n P \rVert \le 2 \lVert P \rVert \lVert Q \rVert \lVert Q^{n-1} \rVert$, which needs finite norms, and in the products $P Q^n$ and $Q^n P$, which need $P$ and $Q$ to be defined on all of the space.
3. $B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, so $Q_2 = \frac{1}{\sqrt 2} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $P_2 = \frac{i}{\sqrt 2} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Then $P_2 Q_2 = \frac i2 \operatorname{diag}(-1, 1)$ and $Q_2 P_2 = \frac i2 \operatorname{diag}(1, -1)$, and $P_2 Q_2 - Q_2 P_2 = -i \operatorname{diag}(1, -1)$, as the formula with $m = 2$ says.
:::

::: answer chk:ubd-domains
1. $\Gamma(A) \subseteq \Gamma(B)$ says that each $x \in D(A)$ has $(x, A x) \in \Gamma(B)$, that is, $x \in D(B)$ and $B x = A x$. This is $A \subset B$.
2. $(1 + x^2)^{-s}$ is in $L^2(\mathbb{R})$ for $s > \frac14$, and $x (1 + x^2)^{-s}$ behaves like $|x|^{1 - 2s}$ at infinity, which is square integrable for $s > \frac34$. So the answer is $s > \frac34$.
3. $\sqrt x$ is absolutely continuous on $[0, 1]$, but its derivative $\frac{1}{2\sqrt x}$ is not in $L^2(0, 1)$, so $\sqrt x \notin H^1(0, 1)$. The derivative of $x^{3/4}$ is $\frac34 x^{-1/4}$, whose square $\frac{9}{16} x^{-1/2}$ is integrable, so $x^{3/4} \in H^1(0, 1)$.
:::

::: answer chk:ubd-closed
1. $\ker A$ is the preimage of $\Gamma(A)$ under the continuous map $x \mapsto (x, 0)$. The range need not be closed: $M_x$ on $L^2(0, 1)$ is bounded, so closed, and its range is dense but does not contain $1$, since $1/x \notin L^2$.
2. $\lVert e^x \rVert_{A_{max}}^2 = \int_0^1 e^{2x} \, dx + \int_0^1 e^{2x} \, dx = e^2 - 1$, so the graph norm is $\sqrt{e^2 - 1} \approx 2.53$.
3. $\Gamma(A^{-1})$ is the image of $\Gamma(A)$ under the swap $(x, y) \mapsto (y, x)$, an isometry of $\mathcal{H} \oplus \mathcal{H}$ onto itself.
:::

::: answer chk:ubd-closable
1. No. If $A$ is closed, then $\overline{A} = A$.
2. The closure contains $(0, h)$ and $(0, 0)$, two pairs with the same first coordinate.
3. Yes. Let $f \in D(M_x)$. By dominated convergence $\mathbf{1}_{[-R, R]} f \to f$ in the graph norm. For $f$ that vanishes outside $[-R, R]$, mollify as in @prop:ftr-schwartz-dense with a radius below $1$: this gives $\varphi_n \in C_c^\infty$ vanishing outside $[-R - 1, R + 1]$ with $\varphi_n \to f$ in $L^2$, and $\lVert x (\varphi_n - f) \rVert \le (R + 1) \lVert \varphi_n - f \rVert \to 0$.
:::

::: answer chk:ubd-spectrum
1. An operator that is not closable is not closed, so $\sigma(A) = \mathbb{C}$ by @prop:ubd-not-closed.
2. $R(z)$ is the inverse of the bijection $z - A$ of $D(A)$ onto $\mathcal{H}$, so it is a bijection of $\mathcal{H}$ onto $D(A)$.
3. $z - (A_0 + 5) = (z - 5) - A_0$ is a bijection of $D(A_0)$ onto $L^2$ for every $z$, since $\sigma(A_0) = \varnothing$. So $\sigma(A_0 + 5) = \varnothing$.
:::

::: answer chk:ubd-multiplication
1. $g$ takes the values $0, 1, 2$ on intervals of length $1$. So $\sigma(M_g) = \{ 0, 1, 2 \}$, and each point is an eigenvalue with the infinite dimensional eigenspace $L^2$ of its interval.
2. $0$ lies in the essential range $[0, 1]$, so $0 \in \sigma(M_x)$. It is not an eigenvalue, since $\{ x = 0 \}$ is a null set.
3. No. $g(x) = x$ on $(0, 1)$ has $\operatorname{Re} g > 0$, and $0 \in \sigma(M_g) = [0, 1]$. The resolvent $1/(0 - g)$ would be unbounded.
:::

::: answer chk:ubd-algebra
1. $(x_n, (A + 3i) x_n)$ converges if and only if $(x_n, A x_n)$ converges, and the limits correspond. So $\Gamma(A + 3i)$ is closed with $\Gamma(A)$.
2. No. The constant $1$ lies in both domains and has derivative $0$.
3. $D(A_0 T) = \{ x : 0 \in D(A_0) \} = L^2(0, 1)$, and $A_0 T = 0$ on all of $L^2(0, 1)$.
:::

::: answer chk:ubd-computing
1. The characteristic polynomial of a matrix has a root in $\mathbb{C}$. For $A_0$ there is no polynomial, and $z - A_0$ is invertible for every $z$.
2. $\lambda_k = 4 (1 - i^k)$, that is, $0$, $4 - 4i$, $8$ and $4 + 4i$.
3. They lie on the circle of radius $N e^{1/N}$ about $N$. For fixed $k$, $\lambda_k = N (1 - e^{(1 + 2\pi i k)/N}) \to -1 - 2 \pi i k$, so they approach $-1 + 2 \pi i \mathbb{Z}$. This is the spectrum of the derivative with $u(0) = e \, u(1)$, which is $A_\alpha$ of @exr:ubd-boundary-spectrum with $\alpha = e^{-1}$.
:::

## Solutions

::: solution exr:ubd-one-over-x
$\int_0^1 x^{2s - 2} \, dx$ is finite exactly when $2s - 2 > -1$, that is, $s > \frac12$. If $f = 0$ on $(0, \delta)$, then $|f(x)/x| \le |f(x)|/\delta$, so $f/x \in L^2$. The function $1/x$ is not in $L^2(0, 1)$, so $1 \notin D(M_g)$. By @prop:ubd-multiplication-dense, $D(M_g)$ is dense, and it is not all of $L^2$, so it is not closed.
:::

::: solution exr:ubd-c1-not-closed
Since $\sqrt{t^2 + \varepsilon^2} - |t| \le \varepsilon$, $u_n \to u = |x - \frac12|$ uniformly. The derivatives $u_n'(x) = (x - \frac12) / \sqrt{(x - \frac12)^2 + n^{-2}}$ have absolute value at most $1$ and tend to $\operatorname{sgn}(x - \frac12)$ for $x \ne \frac12$, so they converge in $L^2$ by dominated convergence. The limit $u$ is not in $C^1[0, 1]$, so $B$ is not closed. It is closable, since $B \subset A_{max}$ and $A_{max}$ is closed. In fact $\overline{B} = A_{max}$: for $u \in H^1(0, 1)$ choose continuous $v_n \to u'$ in $L^2$ and let $u_n(x) = u(0) + \int_0^x v_n$. Then $u_n \in C^1[0, 1]$, $u_n' = v_n \to u'$, and $|u_n - u| \le \lVert v_n - u' \rVert_1 \to 0$ uniformly.
:::

::: solution exr:ubd-graph-norm-h2
By Plancherel's theorem, with $t = \xi^2$, $\lVert u \rVert_A^2 = \int (1 + 16 \pi^4 t^2) |\hat u|^2 \, d\xi$ and $\lVert u \rVert_{H^2}^2 = \int (1 + t)^2 |\hat u|^2 \, d\xi$. Let $r(t) = (1 + 16 \pi^4 t^2)/(1 + t)^2$. Its derivative has the sign of $16 \pi^4 t - 1$, so $r$ decreases on $[0, t_0]$ and increases on $[t_0, \infty)$, with $t_0 = 1/(16 \pi^4)$. The minimum is $r(t_0) = 1/(1 + t_0) = 16\pi^4/(1 + 16\pi^4)$, and the supremum is $\lim_{t \to \infty} r(t) = 16 \pi^4$, larger than $r(0) = 1$. This gives the inequalities. They are sharp: if $\hat u$ is concentrated near $|\xi| = \sqrt{t_0}$, the quotient $\lVert u \rVert_A^2 / \lVert u \rVert_{H^2}^2$ is close to $r(t_0)$, and if $\hat u$ is concentrated near a large $|\xi|$, it is close to $16 \pi^4$.
:::

::: solution exr:ubd-rationals-range
$\mathbf{1}_{\mathbb{Q}} = 0$ almost everywhere, so its essential range is that of $0$, which is $\{ 0 \}$. Its multiplication operator is $0$, with spectrum $\{ 0 \}$. For the second part, $\{ |g - z| < \varepsilon \} \supseteq \{ g = z \}$, which has positive measure for every $\varepsilon$.
:::

::: solution exr:ubd-closed-inverse
$\Gamma(A^{-1})$ is the image of $\Gamma(A)$ under the swap $(x, y) \mapsto (y, x)$, an isometry of $\mathcal{H} \oplus \mathcal{H}$, so it is closed. If $\operatorname{ran} A = \mathcal{H}$, then $A^{-1}$ is closed and defined on all of $\mathcal{H}$, so it is bounded by @thm:omap-closed-graph. If $\operatorname{ran} A$ is closed, it is a Hilbert space, and the same theorem applies to $A^{-1}$ from $\operatorname{ran} A$ to $\mathcal{H}$. Example: on $\ell^2$ let $A e_k = k e_{k+1}$, with $D(A) = \{ x : \sum k^2 |x_k|^2 < \infty \}$. It is closed, since $A = S M$ with $M$ the closed diagonal operator $M e_k = k e_k$ and $S$ the isometric right shift. Its range is $\{ y : y_1 = 0 \}$, and $A^{-1} y = \sum_k y_{k+1} e_k / k$ has norm $1$.
:::

::: solution exr:ubd-closed-sum
$\lVert \Phi(x, y) \rVert \le (1 + \lVert T \rVert) \lVert (x, y) \rVert$, and $\Phi^{-1}(x, y) = (x, y - T x)$ is bounded in the same way. By definition $\Phi(\Gamma(A)) = \{ (x, A x + T x) : x \in D(A) \} = \Gamma(A + T)$. A bounded map with a bounded inverse carries closed sets to closed sets and closures to closures. So if $\Gamma(A)$ is closed, so is $\Gamma(A + T)$. If $A$ is closable, $\overline{\Gamma(A + T)} = \Phi(\overline{\Gamma(A)}) = \Phi(\Gamma(\overline{A})) = \Gamma(\overline{A} + T)$, a graph, so $A + T$ is closable with the closure $\overline{A} + T$. For the norms, $\lVert x \rVert_{A + T}^2 \le \lVert x \rVert^2 + 2 \lVert A x \rVert^2 + 2 \lVert T \rVert^2 \lVert x \rVert^2 \le (2 + 2 \lVert T \rVert^2) \lVert x \rVert_A^2$, and the reverse bound follows from $A = (A + T) + (-T)$.
:::

::: solution exr:ubd-closure-cc
$A_{00}$ is closed as in @ex:ubd-derivative-closed: point values converge in the graph norm, so $u_n(0) = u_n(1) = 0$ passes to the limit. Since $A_c \subset A_{00}$, $\overline{A_c} \subset A_{00}$. Conversely, let $u \in D(A_{00})$ and $w = u'$, so $\int_0^1 w = u(1) - u(0) = 0$. By @ex:ubd-dense-domains there are $\psi_n \in C_c^\infty(0, 1)$ with $\psi_n \to w$ in $L^2$. Fix $\theta \in C_c^\infty(0, 1)$ with $\int \theta = 1$, and let $\varphi_n = \psi_n - (\int \psi_n) \theta$. Since $\int \psi_n \to \int w = 0$, $\varphi_n \to w$ in $L^2$, and $\int \varphi_n = 0$. Let $v_n(x) = \int_0^x \varphi_n$. It is smooth, it vanishes near $0$, and near $1$ it equals $\int_0^1 \varphi_n = 0$, so $v_n \in C_c^\infty(0, 1)$. Then $v_n' = \varphi_n \to u'$ and $|v_n - u| \le \lVert \varphi_n - w \rVert_1 \to 0$ uniformly. So $(u, u') \in \overline{\Gamma(A_c)}$.
:::

::: solution exr:ubd-boundary-spectrum
$A_\alpha$ is closed as in @ex:ubd-derivative-closed, since point values converge. If $(z - A_\alpha) u = 0$, then $u = c e^{z x}$, and the condition gives $c e^z = \alpha c$. So $z$ is an eigenvalue exactly when $e^z = \alpha$. Let $e^z \ne \alpha$ and let $R_0$ be the resolvent of $A_0$ from @eq:ubd-volterra-resolvent. The solutions of $(z - A_{max}) u = f$ are $u = R_0 f + c e^{z x}$, with $u(0) = c$ and $u(1) = (R_0 f)(1) + c e^z$. The condition $u(1) = \alpha u(0)$ holds for exactly one $c$:
$$ R(z) f = R_0 f + \frac{(R_0 f)(1)}{\alpha - e^z} \, e^{z x} . $$
So $z - A_\alpha$ is a bijection and $z \in \rho(A_\alpha)$. As $\alpha \to 0$, the real part $\log |\alpha|$ of the spectrum tends to $-\infty$. The limit condition $u(1) = 0$ gives an operator with an empty spectrum, by the argument of @prop:ubd-spectrum-examples part 1. In the same way, as $|\alpha| \to \infty$ the spectrum moves to $+\infty$, and the condition tends to $u(0) = 0$, which is $A_0$.
:::

::: solution exr:ubd-square-domain
The polynomials are dense in $C[0, 1]$ for the max norm by Weierstrass's theorem, and $C[0, 1]$ is dense in $L^2(0, 1)$, so $D$ is dense. If $e^x p = 0$, then $p = 0$. Now $p \in D(A^2)$ means $e^x p = q$ for a polynomial $q$. Both sides are given by power series that converge on $\mathbb{R}$, and they agree on $(0, 1)$, so they agree on $\mathbb{R}$. If $p \ne 0$, then $|q(x)/p(x)| = e^x$ for large $x$, which is false, since $e^x$ grows faster than every rational function. So $D(A^2) = \{ 0 \}$. The operator $A$ is the restriction to $D$ of the bounded multiplication $M_{e^x}$ on $L^2(0, 1)$, so it is closable and $\overline{A} = M_{e^x}$, with $D(\overline{A}^2) = L^2(0, 1)$.
:::

::: hint exr:ubd-closable-graph
If $(x, y)$ and $(x, y')$ lie in a subspace $G$, then $(0, y - y') \in G$. So $G$ is a graph exactly when it meets $\{ 0 \} \oplus \mathcal{H}$ only in $0$. If $B$ is a closed extension of $A$, then $\overline{\Gamma(A)} \subseteq \Gamma(B)$, which meets $\{ 0 \} \oplus \mathcal{H}$ only in $0$. Conversely, if $\overline{\Gamma(A)}$ is a graph, its operator is closed and extends $A$.
:::

::: hint exr:ubd-given-spectrum
For $K = \varnothing$ take $A_0$. Otherwise let $z_1, z_2, \dots$ be a sequence whose set of values is a dense subset of $K$, and let $A$ be the diagonal operator $A e_n = z_n e_n$ on $\ell^2$, with $D(A) = \{ x : \sum |z_n x_n|^2 < \infty \}$. This is $M_g$ on $\mathbb{N}$ with the counting measure and $g(n) = z_n$. Every set $\{ n \}$ has measure $1$, so the essential range is the closure of $\{ z_n \}$, which is $K$, and each $z_n$ is an eigenvalue.
:::

::: hint exr:ubd-resolvent-norm
1. With $z = a + i b$, $R(z) = U R(a) U^{-1}$, where $U$ is the multiplication by $e^{i b x}$.
2. $R(a)^* g(x) = -\int_x^1 e^{a (s - x)} g(s) \, ds$. With $u = R(a) f$ and $v = R(a)^* u = \mu f$, one finds $u' = a u - v/\mu$, $u(0) = 0$, $v' + a v = u$ and $v(1) = 0$. Differentiate the third equation and use the first.
3. $R(a)$ has a bounded kernel, so $R(a)^* R(a)$ is compact and self-adjoint, and $\lVert R(a) \rVert^2$ is its largest eigenvalue. For $a^2 - 1/\mu = \kappa^2 > 0$ the solution is $v = \sinh(\kappa (1 - x))$, and the condition at $0$ is $\tanh \kappa = \kappa / a$, which has a positive root only for $a > 1$. For $a^2 - 1/\mu = -k^2$ it is $v = \sin(k (1 - x))$ with $a \sin k = k \cos k$, which gives smaller $\mu = 1/(a^2 + k^2)$. At $a = 1$, $v = 1 - x$ and $\mu = 1$. Numerically $\lVert R(z) \rVert = 1.73358$ for $\operatorname{Re} z = 2$ and $3.30520$ for $\operatorname{Re} z = 3$.
4. Write $\kappa = a - \delta$. Then $\tanh \kappa = 1 - 2 e^{-2\kappa} + \cdots = 1 - \delta / a$ gives $\delta \approx 2 a e^{-2a}$, and $a^2 - \kappa^2 \approx 2 a \delta \approx 4 a^2 e^{-2a}$.
:::

::: hint exr:ubd-wielandt-banach
1. The proof of @thm:ubd-wielandt uses only the norm inequality $\lVert x y \rVert \le \lVert x \rVert \lVert y \rVert$ and the unit, so it runs in $\mathcal{A}$ word for word, with $Q = x$ and $P = y$ up to the sign of $c$.
2. Replace $x$ by $x / \lambda$.
3. $\operatorname{tr}(x y) = \operatorname{tr}(y x)$, while $\operatorname{tr} 1 = n \ne 0$. On $\ell^2$ the identity has no finite trace, and the trace is not defined on all bounded operators.
:::

::: hint exr:ubd-sum-not-closable
1. Average $u(0) = u(x) - \int_0^x u'$ over $x \in (0, \delta)$ and use the Cauchy-Schwarz inequality on $(0, \delta)$.
2. Choose $\delta$ with $\lVert h \rVert \delta^{1/2} \le \frac12$. Then $\lVert N u \rVert \le \frac12 \lVert u' \rVert + C \lVert u \rVert$, so the graph norms of $A_{max}$ and $A_{max} + N$ are equivalent on $H^1(0, 1)$, and @prop:ubd-closed-graph-norm applies.
3. $A + B = N$ on $H^1(0, 1)$. The tents $u_n(x) = \max(0, 1 - n x)$ lie in $H^1(0, 1)$, tend to $0$ in $L^2$ and have $N u_n = h$.
:::

::: hint exr:ubd-von-neumann
1. If $g \mapsto \langle f, x g \rangle$ is bounded, the Riesz representation gives $k$ with $\langle f, x g \rangle = \langle k, g \rangle$ for $g \in D(M_x)$. Test with $g = \mathbf{1}_{[-n, n]} \varphi$ to get $x f = k$ on each $[-n, n]$.
2. $U$ is an isometry, so $(x_n, U A x_n)$ converges exactly when $(x_n, A x_n)$ does. And $\langle y, U A x \rangle = \langle U^* y, A x \rangle$.
3. This is Satz 18 of [@vonneumann1929b]. With such a $U$, $D(T) \cap D(T^*) = D(A) \cap U D(A) = \{ 0 \}$.
:::

::: hint exr:ubd-wintner
1. Multiply out $(1 - Q P)(1 + Q (1 - P Q)^{-1} P)$, and group $Q P Q (1 - PQ)^{-1} P$ with $Q (1 - PQ)^{-1} P$. For $z \ne 0$, $z - P Q = z (1 - (P/z) Q)$.
2. $z - P Q = (z - c) - Q P$. Let $K = \sigma(Q P)$, so $(K + c) \cup \{ 0 \} = K \cup \{ 0 \}$. Take $z \in K$ with the largest $\operatorname{Re}(z \bar c)$ and $w \in K$ with the smallest. Then $z + c \in K \cup \{ 0 \}$ forces $z = -c$, and $w - c \in K$ or $w = 0$ forces $w = 0$. But $\operatorname{Re}(-c \bar c) < 0$.
:::

::: solution exr:ubd-difference-compute
1. The distances for $N = 8, 16, 32, 64, 128, 256, 512$ are $2.42541$, $1.22842$, $0.61619$, $0.30834$, $0.15420$, $0.07710$, $0.03855$, and $2\pi^2/N$ is $2.46740$, $1.23370$, $0.61685$, $0.30843$, $0.15421$, $0.07711$, $0.03855$. The ratio tends to $1$, as @eq:ubd-periodic-error predicts.
2. With $\alpha = 0$ the root $r$ is $0$ and every $\lambda_k$ is $N$. With $\alpha = 10^{-16}$ and $N = 32$, all $32$ eigenvalues lie at the distance $32 \cdot 10^{-1/2} = 10.119$ from $32$.
3. The norms are $0.677372$, $0.656762$, $0.646630$, $0.641609$, $0.639111$, $0.637864$, $0.637242$. Their distances to $2/\pi = 0.636620$ are $4.08$, $2.01$, $1.00$, $0.499$, $0.249$, $0.124$, $0.0622$ times $10^{-2}$, and $1/(N\pi)$ is $3.98$, $1.99$, $0.995$, $0.497$, $0.249$, $0.124$, $0.0622$ times $10^{-2}$. The discrete norm approaches $2/\pi$ from above at the rate $1/(N \pi)$.
:::

::: solution exr:ubd-lean-closable
The closure is the closed extension. The converse uses that an operator below a closable one is closable.

```lean
import Mathlib.Topology.Algebra.Module.LinearPMap
import Mathlib.Analysis.InnerProductSpace.Basic

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F]

/-- A closable operator has a closed extension: its closure. -/
theorem closable_has_closed_extension (f : E →ₗ.[ℂ] F) (hf : f.IsClosable) :
    ∃ g : E →ₗ.[ℂ] F, g.IsClosed ∧ f ≤ g :=
  ⟨f.closure, hf.closure_isClosed, f.le_closure⟩

/-- Conversely, an operator with a closed extension is closable. -/
theorem closable_of_closed_extension (f g : E →ₗ.[ℂ] F) (hg : g.IsClosed) (h : f ≤ g) :
    f.IsClosable :=
  hg.isClosable.leIsClosable h

example (f : E →ₗ.[ℂ] F) :
    f.IsClosable ↔ ∃ g : E →ₗ.[ℂ] F, g.IsClosed ∧ f ≤ g :=
  ⟨closable_has_closed_extension f, fun ⟨g, hg, h⟩ => closable_of_closed_extension f g hg h⟩

example (f : E →ₗ.[ℂ] F) :
    f.IsClosable ↔ ∃ g : E →ₗ.[ℂ] F, g.IsClosed ∧ f ≤ g :=
  LinearPMap.isClosable_iff_exists_closed_extension
```

The two proofs of the equivalence agree: the Mathlib lemma is proved with the same two terms.

The code was checked with Lean 4.36.0 and Mathlib.
:::
