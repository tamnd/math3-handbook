---
title: The spectral theorem
---

The proof moves a projection-valued measure from one space to another, so we first record how integrals behave under a change of variables. Let $X$ and $Y$ be $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{R}^n$, let $E$ be a projection-valued measure on $X$, and let $\varphi \colon X \to Y$ be a Borel map. The image of $E$ under $\varphi$ is
$$ (\varphi_* E)(\Omega) = E(\varphi^{-1}(\Omega)) \qquad \text{for Borel } \Omega \subseteq Y . $$

::: lemma lem:spub-image (Change of variables)
$\varphi_* E$ is a projection-valued measure on $Y$, its spectral measures are the images $\varphi_* \mu_x$ of those of $E$, and for every Borel $f$ on $Y$
$$ \int f \, d(\varphi_* E) = \int (f \circ \varphi) \, dE , $$
with the same domain on both sides. If $\psi \colon Y \to Z$ is Borel, then $\psi_* (\varphi_* E) = (\psi \circ \varphi)_* E$.
:::

::: proof
Preimages respect complements and disjoint unions, so $\varphi_* E$ satisfies @def:spbd-pvm, and $\langle x, E(\varphi^{-1}(\Omega)) x \rangle = \mu_x(\varphi^{-1}(\Omega))$. For $f = \chi_\Omega$ the formula is the definition, for simple $f$ it follows by linearity, and for bounded $f$ by uniform limits and @eq:spbd-pvm-norm. For general $f$, $\int |f|^2 \, d(\varphi_* \mu_x) = \int |f \circ \varphi|^2 \, d\mu_x$, so the domains of @prop:spub-integral agree, and the truncations $f \chi_{\{ |f| \le n \}}$ compose to the truncations of $f \circ \varphi$. The last statement holds because $(\psi \circ \varphi)^{-1}(\Omega) = \varphi^{-1}(\psi^{-1}(\Omega))$.
:::

Now let $A$ be self-adjoint. By @prop:sadj-cayley its Cayley transform $V = (A - i)(A + i)^{-1}$ is unitary, $1 - V$ is injective with range $D(A)$, and
$$ A (1 - V) y = i (1 + V) y \qquad \text{for every } y \in \mathcal{H} . $$ {#eq:spub-cayley-inverse}
The map $\varphi(t) = (t - i)/(t + i)$ takes $\mathbb{R}$ one to one onto the unit circle $\mathbb{T}$ without the point $1$, with the inverse $\psi(w) = i (1 + w)/(1 - w)$. Once the theorem is proved, @prop:spub-spectrum-support shows that $\varphi$ takes $\sigma(A)$ onto $\sigma(V) \setminus \{ 1 \}$ (@fig:spub-cayley). Let $\tilde \psi \colon \mathbb{C} \to \mathbb{R}$ be $\psi$ on $\mathbb{T} \setminus \{ 1 \}$ and $0$ elsewhere. It is Borel, and $\tilde \psi \circ \varphi$ is the identity of $\mathbb{R}$.

::: figure fig:spub-cayley {fig=n12-spub-cayley width=0.95}
The Cayley map $\varphi(t) = (t - i)/(t + i)$. (a) The real line, with the spectrum $[0, \infty)$ of $-\frac{d^2}{dx^2}$ in bold and the points $-1$, $0$, $1$, $3$. (b) The unit circle. $\varphi$ takes $[0, \infty)$ onto the lower half circle from $-1$ to $1$, and $-1$, $0$, $1$ to $i$, $-1$, $-i$. The point $1$, the image of $\pm \infty$, is open: it is never an eigenvalue of the Cayley transform.
:::

::: theorem thm:spub-spectral (Spectral theorem for self-adjoint operators)
Let $A$ be a self-adjoint operator in $\mathcal{H}$. There is exactly one projection-valued measure $E$ on $\mathbb{R}$ with
$$ A = \int \lambda \, dE(\lambda) , $$ {#eq:spub-spectral}
in the sense of @prop:spub-integral. In particular $D(A) = \{ x : \int \lambda^2 \, d\mu_x(\lambda) < \infty \}$ and $\lVert A x \rVert^2 = \int \lambda^2 \, d\mu_x$ for $x \in D(A)$.
:::

::: proof
*The circle.* By @thm:spbd-normal, $V = \int w \, dF(w)$ for a projection-valued measure $F$ on $\mathbb{C}$ with support $\sigma(V) \subseteq \mathbb{T}$, since $V$ is unitary. Let $y = F(\{1\}) x$. Then $V y = \int w \chi_{\{1\}}(w) \, dF(w) \, x = F(\{1\}) x = y$, so $(1 - V) y = 0$ and $y = 0$. Hence $F(\{1\}) = 0$, and $F$ is carried by $\mathbb{T} \setminus \{ 1 \}$.

*The line.* Let $E = \tilde \psi_* F$, a projection-valued measure on $\mathbb{R}$ by @lem:spub-image, and let $T = \int \lambda \, dE(\lambda) = \int \tilde \psi \, dF$. Since $\tilde \psi$ is real, $T$ is self-adjoint by @prop:spub-integral. We show that $A \subset T$. Let $x \in D(A)$, so $x = (1 - V) y = \int (1 - w) \, dF(w) \, y$ for some $y$. For $w \in \mathbb{T} \setminus \{1\}$, $\tilde \psi(w) (1 - w) = i (1 + w)$. So by part 3 of @prop:spub-integral, with the bounded function $1 - w$,
$$ T x = \int \tilde \psi(w) (1 - w) \, dF(w) \, y = \int i (1 + w) \, dF(w) \, y = i (1 + V) y = A x , $$
using $F(\{1\}) = 0$ and @eq:spub-cayley-inverse. Hence $A \subset T$. Taking adjoints, $T = T^* \subset A^* = A$, so $A = T$.

*Uniqueness.* Let $E'$ be a projection-valued measure on $\mathbb{R}$ with $A = \int \lambda \, dE'$. By part 3 of @prop:spub-integral, $(A + i) \int (\lambda + i)^{-1} \, dE' = \int 1 \, dE' = I$. Since $A + i$ is injective, $(A + i)^{-1} = \int (\lambda + i)^{-1} \, dE'$, and by part 3 again
$$ V = (A - i)(A + i)^{-1} = \int (\lambda - i)(\lambda + i)^{-1} \, dE'(\lambda) = \int \varphi \, dE' = \int w \, d(\varphi_* E')(w) . $$
So $\varphi_* E'$ is a projection-valued measure on $\mathbb{C}$ with support in $\mathbb{T}$ and integral $V$, and $\varphi_* E' = F$ by the uniqueness in @thm:spbd-normal. By @lem:spub-image, $E' = (\tilde \psi \circ \varphi)_* E' = \tilde \psi_* F = E$.
:::

@thm:spub-spectral is the **spectral theorem for unbounded self-adjoint operators**. We call $E = E_A$ the projection-valued measure of $A$, or its resolution of the identity, and $\mu_x$ the spectral measures of $A$. When $A$ is bounded, the uniqueness shows that $E$ is the measure of @thm:spbd-spectral.

The proof reads off two more facts. The spectrum of $V$ is the support of $F$, a closed subset of $\mathbb{T}$, and $1$ is never an eigenvalue of $V$. It may still lie in $\sigma(V)$, and it does exactly when $A$ is unbounded (@exr:spub-bounded-support). Second, every bounded operator $B$ that commutes with $(A + i)^{-1}$ and $(A - i)^{-1}$ commutes with $V$ and $V^* = V^{-1}$. By the argument of part 4 of @thm:spbd-borel-calculus it commutes with every $\int g \, dF$, $g$ bounded and Borel, so with every $E(\Omega)$.

::: example ex:spub-diagonal (Diagonal operators)
Let $(\lambda_n)$ be real and let $A$ be the multiplication by $\lambda_n$ on $\ell^2$, with $D(A) = \{ x : \sum \lambda_n^2 |x_n|^2 < \infty \}$. Then $E(\Omega) x = \sum_{\lambda_n \in \Omega} x_n \delta_n$, since this is a projection-valued measure whose integral against $\lambda$ has the domain and the values of $A$. The spectral measure of $x$ is $\sum_n |x_n|^2 \delta_{\lambda_n}$, and $x \in D(A)$ means that its second moment is finite.
:::

::: pitfall
@thm:spub-spectral needs self-adjointness, not only symmetry. A closed symmetric operator that is not self-adjoint, such as the closure of $A_c$ in @ex:sadj-momentum-theta, has a Cayley transform that is an isometry but not unitary, and it is not $\int \lambda \, dE$ for any projection-valued measure. Indeed every such integral is self-adjoint by part 2 of @prop:spub-integral.
:::

::: check chk:spub-theorem
1. Compute $\varphi(\sqrt 3)$ and $\psi(e^{i\theta})$ for $0 < \theta < 2\pi$, and check that $\psi$ is real on $\mathbb{T} \setminus \{ 1 \}$.
2. Let $A$ be self-adjoint with $A^2 = I$ on $D(A) = \mathcal{H}$. Find $F$ and $E$ when $\ker(A - 1)$ and $\ker(A + 1)$ are both nonzero.
:::
