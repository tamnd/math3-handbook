---
title: The representation theorem
---

Every self-adjoint $A \ge m$ has the form $\langle u, A u \rangle$, and this section shows that the converse holds for closed forms. The result is the **representation theorem for forms**. Its proof needs only the Riesz-Fréchet theorem, applied in the form domain with the form norm.

::: theorem thm:qfrm-representation (The representation theorem for forms)
Let $q$ be a closed form bounded below by $m$. There is exactly one self-adjoint operator $A$ with $D(A) \subset Q(q)$ and
$$ q(u, v) = \langle u, A v \rangle \qquad (u \in Q(q), \ v \in D(A)) . $$
Moreover:

1. $A \ge m$, and $\inf \sigma(A) = \inf \{ q(u) : u \in Q(q), \ \lVert u \rVert = 1 \}$.
2. $D(A)$ is a form core of $q$.
3. $Q(q) = D((A - m)^{1/2})$, and $q(u, v) = \langle (A - m)^{1/2} u, (A - m)^{1/2} v \rangle + m \langle u, v \rangle$ on $Q(q)$.
4. $D(A)$ is the set of $v \in Q(q)$ for which some $f \in \mathcal{H}$ has $q(u, v) = \langle u, f \rangle$ for all $u \in Q(q)$, and then $A v = f$.

Conversely, for every self-adjoint $A \ge m$ the right side of part 3 is a closed form on $D((A - m)^{1/2})$, and its operator is $A$.
:::

::: proof
Adding $(1 - m) \lVert u \rVert^2$ to $q$ adds $1 - m$ to $A$ and does not change any of the statements, so we may assume $m = 1$. Then $\langle u, v \rangle_q = q(u, v)$ and $\lVert u \rVert \le \lVert u \rVert_q$.

*The inverse.* For $f \in \mathcal{H}$, $u \mapsto \langle f, u \rangle$ is a bounded linear functional on the Hilbert space $Q(q)$, since $|\langle f, u \rangle| \le \lVert f \rVert \lVert u \rVert_q$. By @thm:hilb-riesz-frechet there is exactly one $G f \in Q(q)$ with $\langle f, u \rangle = q(G f, u)$, that is,
$$ q(u, G f) = \langle u, f \rangle \qquad (u \in Q(q)) . $$ {#eq:qfrm-inverse}
$G$ is linear, and with $u = G f$, $\lVert G f \rVert_q^2 = \langle G f, f \rangle \le \lVert G f \rVert_q \lVert f \rVert$, so $\lVert G f \rVert \le \lVert G f \rVert_q \le \lVert f \rVert$. With $u = G g$, @eq:qfrm-inverse gives $\langle G g, f \rangle = q(G g, G f) = \overline{q(G f, G g)} = \langle g, G f \rangle$, so $G$ is a bounded self-adjoint operator, and $\langle f, G f \rangle = q(G f) \ge 0$. If $G f = 0$, then $\langle u, f \rangle = 0$ for all $u$ in the dense set $Q(q)$, so $f = 0$. If $w \in Q(q)$ has $q(w, G f) = 0$ for all $f$, then $\langle w, f \rangle = 0$ for all $f$ and $w = 0$. So the range of $G$ is dense in $Q(q)$ for the form norm, and then also in $\mathcal{H}$.

*The operator.* Let $A = G^{-1}$, with $D(A) = \operatorname{ran} G$. For $v = G f$ and $v' = G f'$, $\langle v, A v' \rangle = \langle G f, f' \rangle = \langle f, G f' \rangle = \langle A v, v' \rangle$, so $A$ is symmetric, and its range is $\mathcal{H}$. By @prop:sadj-real-point with the real point $0$, $A$ is self-adjoint. @eq:qfrm-inverse with $v = G f$ is the identity $q(u, v) = \langle u, A v \rangle$.

*Parts 1, 2 and 4.* $\langle v, A v \rangle = q(v) \ge \lVert v \rVert^2$, so $A \ge 1$. Part 2 is the density of $\operatorname{ran} G$, and with it the infimum of $q(u)$ over unit vectors of $Q(q)$ equals the infimum over $D(A)$, which is $\inf \sigma(A)$ by @eq:qfrm-bottom. For part 4, if $q(u, v) = \langle u, f \rangle$ for all $u$, then $q(u, v - G f) = 0$ for all $u \in Q(q)$, and $u = v - G f$ gives $v = G f \in D(A)$ with $A v = f$.

*Uniqueness.* If $A'$ is self-adjoint with $D(A') \subset Q(q)$ and $q(u, v) = \langle u, A' v \rangle$, part 4 gives $A' \subset A$, and $A' = A$ by @prop:sadj-maximal.

*Part 3.* Let $B = A^{1/2}$, defined by the functional calculus of @def:spub-functional-calculus. By @prop:spub-integral, $D(A) \subset D(B)$ and $\langle B u, B v \rangle = \langle u, A v \rangle = q(u, v)$ for $u, v \in D(A)$, and $\lVert B x \rVert^2 = \int \lambda \, d\mu_x \ge \lVert x \rVert^2$ for $x \in D(B)$. $D(A)$ is a core of $B$: for $x \in D(B)$, $x_n = E([0, n]) x$ lies in $D(A)$, $x_n \to x$ and $B x_n = E([0, n]) B x \to B x$. So $D(B)$ is the completion of $D(A)$ in the norm $\lVert B x \rVert$, and by part 2, $Q(q)$ is the completion of $D(A)$ in the form norm. The two norms agree on $D(A)$, and both completions are realized in $\mathcal{H}$ as the limits of the same Cauchy sequences. So $Q(q) = D(B)$ and $q(u, v) = \langle B u, B v \rangle$ there. Undoing the shift, $q(u, v) + (1 - m) \langle u, v \rangle = \langle (A + 1 - m)^{1/2} u, (A + 1 - m)^{1/2} v \rangle$, which is part 3, since $\int (\lambda + 1 - m) \, d\mu_x = \int (\lambda - m) \, d\mu_x + \lVert x \rVert^2$ and the domains of the two square roots agree.

*The converse.* For $A \ge m$, the form norm of the form in part 3 is the graph norm of the closed operator $(A - m)^{1/2}$, so the form is closed. For $v \in D(A)$ its value at $(u, v)$ is $\langle u, A v \rangle$, as above, and uniqueness shows that its operator is $A$.
:::

So closed forms bounded below and self-adjoint operators bounded below correspond one to one. We call $A$ the operator of $q$, and $q$ the closed form of $A$. Its domain $Q(q) = D((A - m)^{1/2})$ is the form domain of $A$, written $Q(A)$. The domain of the operator is usually hard to describe and the form domain easy, as on the L-shape.

When $q$ is bounded on its form domain, which is then a Hilbert space $V$, the map $G$ of the proof is the solution operator of the theorem of Lax and Milgram (@thm:hilb-lax-milgram). There $v = G f$ is the solution of $q(u, v) = \langle u, f \rangle$ for all $u \in V$.

## The form as a limit

For $A \ge 0$ with the closed form $q$, the heat operators recover $q$. Let $u \in \mathcal{H}$ and $t > 0$. By @prop:spub-integral,
$$ \frac1t \langle u, (1 - e^{-tA}) u \rangle = \int \frac{1 - e^{-t\lambda}}{t} \, d\mu_u(\lambda) . $$
The function $s \mapsto (1 - e^{-s})/s$ decreases on $(0, \infty)$, since $1 - e^{-s}$ is concave and $0$ at $0$, so the integrand increases to $\lambda$ as $t$ decreases to $0$. By monotone convergence (@thm:mct-monotone) and part 3,
$$ \lim_{t \to 0} \frac1t \langle u, (1 - e^{-tA}) u \rangle = \int \lambda \, d\mu_u = \begin{cases} q(u) , & u \in Q(q) , \\ \infty , & u \notin Q(q) , \end{cases} $$ {#eq:qfrm-form-limit}
and the limit is increasing. Like @eq:ston-fractional for the powers $A^s$ with $0 < s < 1$, this formula finds $Q(q)$ and $q$ from the heat operators and nothing else, and @sec:qfrm-positivity uses it in that way.

::: check chk:qfrm-representation
1. Let $A$ be the multiplication by $(k\pi)^2$ on the $k$-th coordinate of $\ell^2$, $k \ge 1$. Find its closed form and its form domain.
2. For the form of part 1, find the operator $G$ of the proof after the shift to $m = 1$.
:::
