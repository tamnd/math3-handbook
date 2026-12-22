---
title: The index of a geodesic
---

After the first conjugate point a geodesic can be shortened. In how many independent ways? The answer is a number that we can count on the geodesic.

::: definition def:svar-index (Index)
The **index of a geodesic** $\gamma \colon [0, b] \to M$ is the largest dimension $i(\gamma)$ of a subspace of $\mathcal{V}$ on which $I$ is negative definite.
:::

We could also use all piecewise smooth fields that are $0$ at the ends. By @eq:svar-tangential $I(V, V) < 0$ implies $I(V^\perp, V^\perp) < 0$. So $V \mapsto V^\perp$ is injective on a subspace where $I$ is negative definite, and $I$ is negative definite on the image. The index is the same.

::: theorem thm:svar-morse-index (Morse's index theorem)
Let $\gamma \colon [0, b] \to M$ be a geodesic of unit speed. For $0 < t \le b$ let $m(t)$ be the multiplicity of $\gamma(t)$ as a conjugate point of $\gamma(0)$ along $\gamma$, and $m(t) = 0$ if it is not conjugate. Then the index is finite, and
$$ i(\gamma) = \sum_{0 < t < b} m(t) . $$ {#eq:svar-morse}
:::

By @thm:jac-conjugate-critical the sum has finitely many terms that are not $0$. The end $t = b$ does not count.

## Broken Jacobi fields

The first step replaces $\mathcal{V}$ by a space of finite dimension.

*Short pieces.* There is an $\eta > 0$ such that for $0 < |\tau - \sigma| < \eta$ the points $\gamma(\sigma)$ and $\gamma(\tau)$ are not conjugate along the piece of $\gamma$ between them. To see this, cover the compact set $\gamma([0, b])$ by finitely many sets $W$ of @lem:rgeo-uniformly-normal. For small $\eta$ each such piece has both ends in one $W$ and is shorter than its radius. So $\exp_{\gamma(\sigma)}$ is a diffeomorphism near the vector of $\gamma(\tau)$, and @thm:jac-conjugate-critical applies. We call a division *fine* if its parts are shorter than $\eta$.

Let $0 = \tau_0 < \tau_1 < \dots < \tau_k = b$ be a fine division, and let
$$ \begin{aligned} \mathcal{T} &= \{X \in \mathcal{V} : X \text{ is a Jacobi field on each part } [\tau_{i-1}, \tau_i]\} , \\ \mathcal{T}' &= \{Y \in \mathcal{V} : Y(\tau_i) = 0 \text{ for all } i\} . \end{aligned} $$ {#eq:svar-broken}
By @exr:jac-boundary-values the values $X(\tau_1), \dots, X(\tau_{k-1})$ determine a field $X \in \mathcal{T}$, and all values in $\gamma'(\tau_i)^\perp$ occur. So $\mathcal{T}$ has the finite dimension $(k - 1)(n - 1)$.

::: lemma lem:svar-broken (Reduction to broken Jacobi fields)
$\mathcal{V} = \mathcal{T} \oplus \mathcal{T}'$, $I(X, Y) = 0$ for $X \in \mathcal{T}$ and $Y \in \mathcal{T}'$, and $I$ is positive definite on $\mathcal{T}'$. So $I$ has the same index on $\mathcal{T}$ as on $\mathcal{V}$, and the same null space.
:::

::: proof
For $V \in \mathcal{V}$ let $X \in \mathcal{T}$ be the field with the values $V(\tau_i)$. Then $V = X + (V - X)$ with $V - X \in \mathcal{T}'$. A field in both spaces is a Jacobi field on each part with the values $0$ at its ends, so it is $0$. In @eq:svar-parts for $I(X, Y)$ all terms vanish. For $Y \in \mathcal{T}'$ the last claim of @lem:svar-index-lemma holds on each part, so $I(Y, Y) > 0$ if $Y \ne 0$.

Let $I$ be negative definite on a subspace $N \subseteq \mathcal{V}$. For $V = X + Y \in N$, $V \ne 0$, we have $I(X, X) = I(V, V) - I(Y, Y) < 0$. So the projection of $N$ to $\mathcal{T}$ is injective, and $I$ is negative definite on its image. Hence the index on $\mathcal{T}$ is not smaller than the index on $\mathcal{V}$, and clearly not larger. If $X \in \mathcal{T}$ is in the null space of $I$ on $\mathcal{T}$, then $I(X, V) = 0$ for all $V \in \mathcal{V}$. Conversely, the fields in the null space on $\mathcal{V}$ are Jacobi fields (@lem:svar-null), so they are in $\mathcal{T}$.
:::

The definition of $i(\gamma)$ does not use a division, so it does not matter which fine division we choose. The index is finite.

## The index as a function of the end

::: proof (Proof of @thm:svar-morse-index)
*Plan: let $i(t)$ be the index of $\gamma$ on $[0, t]$. It is $0$ for small $t$. We show that it does not change on the left of a time $t_*$, and grows by $m(t_*)$ directly after $t_*$.*

For $t < \eta$ the index lemma gives $i(t) = 0$. If $t < t'$, a field on $[0, t]$ that is $0$ at the ends can be continued by $0$ to $[0, t']$, with the same value of $I$. So $i(t) \le i(t')$.

*A family of quadratic forms.* Fix $t_* \in (0, b]$. Choose $0 = \tau_0 < \dots < \tau_j < t_*$ with $j \ge 1$ such that $\tau_0, \dots, \tau_j, t$ is a fine division of $[0, t]$ for all $t \in (0, b]$ near $t_*$. Let
$$ F = \gamma'(\tau_1)^\perp \oplus \dots \oplus \gamma'(\tau_j)^\perp . $$ {#eq:svar-values}
For $x = (x_1, \dots, x_j) \in F$ and $t$ near $t_*$ let $X_t$ be the broken Jacobi field on $[0, t]$ with $X_t(\tau_i) = x_i$ and $X_t(t) = 0$, and let $Q_t(x) = I(X_t, X_t)$. By @lem:svar-broken and @lem:svar-null the quadratic form $Q_t$ on $F$ has the index $i(t)$, and its null space has the dimension $m(t)$. By @eq:svar-parts
$$ Q_t(x) = -\sum_{i=1}^{j} \langle \Delta X_t'(\tau_i), x_i \rangle . $$ {#eq:svar-form-family}
Only the last piece of $X_t$ depends on $t$. Let $C$ and $S$ be the matrix solutions of $Y'' + rY = 0$ with $C(\tau_j) = 1$, $C'(\tau_j) = 0$, $S(\tau_j) = 0$, $S'(\tau_j) = 1$. The matrix $S(t)$ is invertible, and the last piece starts with the derivative $-S(t)^{-1} C(t) x_j$. So $Q_t$ depends continuously on $t$.

By Sylvester's law of inertia (@thm:form-sylvester) $F = N \oplus N_0 \oplus P$, where $Q_{t_*}$ is negative definite on $N$ and positive definite on $P$, $N_0$ is its null space, and the three spaces are orthogonal for $Q_{t_*}$. Here $\dim N = i(t_*)$ and $\dim N_0 = m(t_*)$.

*On the left.* The unit sphere of $N$ is compact, so $Q_t$ is negative definite on $N$ for $t$ near $t_*$. Hence $i(t) \ge i(t_*)$. For $t < t_*$ also $i(t) \le i(t_*)$. So $i(t) = i(t_*)$ for $t < t_*$ near $t_*$.

*On the right, upper bound.* For $t$ near $t_*$ the form $Q_t$ is positive definite on $P$. A subspace on which it is negative definite meets $P$ only in $0$. So $i(t) \le \dim F - \dim P = i(t_*) + m(t_*)$.

*On the right, lower bound.* Let $t > t_*$ be near $t_*$, and let $x \in N \oplus N_0$, $x \ne 0$. We show that $Q_t(x) < 0$. Continue $X_{t_*}$ by $0$ to a field $Y$ on $[0, t]$. Then $I(Y, Y) = Q_{t_*}(x) \le 0$, and $Y = X_t$ on $[0, \tau_j]$. On $[\tau_j, t]$ both fields have the same values at the ends, and $X_t$ is a Jacobi field. So by the index lemma
$$ Q_t(x) \le I(Y, Y) = Q_{t_*}(x) \le 0 . $$ {#eq:svar-compare}
Suppose that both signs are equalities. Then $x \in N_0$, and $Y = X_t$ is a Jacobi field on $[\tau_j, t]$. It is $0$ on $[t_*, t]$, so it is $0$ on $[\tau_j, t]$. So $X_{t_*}$, which is a Jacobi field on $[0, t_*]$ because $x \in N_0$, is $0$ on $[\tau_j, t_*]$ and hence everywhere. This contradicts $x \ne 0$. So $Q_t$ is negative definite on $N \oplus N_0$, and $i(t) \ge i(t_*) + m(t_*)$.

Therefore $i(t) = i(t_*) + m(t_*)$ for $t > t_*$ near $t_*$. The function $i$ is constant near each time that is not conjugate. At a conjugate time it is continuous from the left and jumps by the multiplicity on the right. The sum of the jumps before $b$ is @eq:svar-morse.
:::

## The sphere

::: example ex:svar-sphere-index (The index on a sphere)
On $S^n$, $n \ge 2$, the conjugate points on a geodesic of unit speed are at the times $j\pi$, each with the multiplicity $n - 1$ (@ex:jac-sphere). So a geodesic of length $L$ has the index
$$ i = (n - 1) \cdot \#\{j \ge 1 : j\pi < L\} . $$ {#eq:svar-sphere-index}
We can check this without the theorem. For a parallel unit field $E \perp \gamma'$ and $j \ge 1$ the field $V_j = \sin\frac{j\pi t}{L} E$ has
$$ I(V_j, V_j) = \lambda_j \int_0^L |V_j|^2 \, dt , \qquad \lambda_j = \frac{j^2 \pi^2}{L^2} - 1 . $$ {#eq:svar-eigenvalues}
The fields $V_j$, for all $j$ and for $n - 1$ orthonormal $E$, are orthogonal for $I$. By Fourier series each field in $\mathcal{V}$ is a sum of them. So the index is the number of negative $\lambda_j$, each counted $n - 1$ times (@fig:svar-index). On $S^3$ it is $0$, $2$, $4$ and $6$ for $L = 3$, $4$, $7$ and $10$.
:::

::: figure fig:svar-index {fig=g8-svar-index width=1.0}
(a) The numbers $\lambda_1, \lambda_2, \lambda_3$ of @eq:svar-eigenvalues as functions of the length $L$. The number $\lambda_j$ is $0$ at $L = j\pi$. (b) The index of a geodesic of length $L$ on $S^3$. It jumps by $2$ at each multiple of $\pi$, and at $L = j\pi$ it still has the lower value.
:::

The index theorem contains the results of the last section. A geodesic without a conjugate point inside has the index $0$. If there is one inside, the index is positive. If the index is $0$ and $\gamma(b)$ is conjugate to $\gamma(0)$, there is a field $V \ne 0$ in $\mathcal{V}$ with $I(V, V) = 0$, and the second variation does not decide.

::: check chk:svar-index
1. What is the index of a geodesic of length $10$ in $\mathbb{R}^n$, and in $S^2 \times \mathbb{R}$ along a great circle of the first factor?
2. A geodesic of length exactly $2\pi$ on $S^4$: what are its index and the dimension of the null space of $I$?
3. Where does the proof of the index theorem use that the multiplicity at the end $b$ does not count?
:::
