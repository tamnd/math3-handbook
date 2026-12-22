---
title: The Friedrichs extension
---

A symmetric operator $S \ge m$ gives the form $q_S(u, v) = \langle u, S v \rangle$ on $D(S)$. If this form is closable, the representation theorem turns its closure into a self-adjoint operator. This operator extends $S$, so every semibounded symmetric operator has a self-adjoint extension. The deficiency indices of Chapter 2 are not needed: they are equal automatically.

::: theorem thm:qfrm-friedrichs (The Friedrichs extension)
Let $S$ be a densely defined symmetric operator with $S \ge m$. Then:

1. The form $q_S$ is closable. Let $\bar q_S$ be its closure and $A_F$ the operator of $\bar q_S$.
2. $A_F$ is a self-adjoint extension of $S$, and $\inf \sigma(A_F) = \inf \{ \langle u, S u \rangle : u \in D(S), \ \lVert u \rVert = 1 \}$.
3. $A_F$ is the restriction of $S^*$ to $D(S^*) \cap Q(\bar q_S)$.
4. $A_F$ is the only self-adjoint extension of $S$ with domain in $Q(\bar q_S)$.
:::

The operator $A_F$ is the **Friedrichs extension** of $S$.

::: proof
As in the representation theorem we may assume $m = 1$, so that $\lVert u \rVert_q^2 = q_S(u)$.

*Part 1.* We test @eq:qfrm-closable. Let $u_n \in D(S)$ with $\lVert u_n \rVert \to 0$ and $q_S(u_n - u_k) \to 0$. The sequence is Cauchy in the form norm, so $q_S(u_n) \le C$. Since $S$ is symmetric,
$$ q_S(u_n) = q_S(u_n, u_n - u_k) + \langle S u_n, u_k \rangle . $$
Given $\varepsilon > 0$ choose $N$ with $q_S(u_n - u_k) \le \varepsilon^2$ for $n, k \ge N$. By the Cauchy-Schwarz inequality for the positive form $q_S$, the first term is at most $C^{1/2} \varepsilon$. For a fixed $n \ge N$ the second term tends to $0$ as $k \to \infty$. So $q_S(u_n) \le C^{1/2} \varepsilon$ for $n \ge N$, and $q_S(u_n) \to 0$.

*Part 2.* Let $v \in D(S)$. For $u \in D(S)$, $\bar q_S(u, v) = \langle u, S v \rangle$. Both sides are continuous in $u$ for the form norm, and $D(S)$ is a form core, so the identity holds for all $u \in Q(\bar q_S)$. By part 4 of @thm:qfrm-representation, $v \in D(A_F)$ and $A_F v = S v$. The lower bound follows from part 1 of @thm:qfrm-representation, since $D(S)$ is a form core.

*Part 3.* Let $v \in D(A_F)$ and $u \in D(S)$. By part 2, $\langle S u, v \rangle = \overline{\bar q_S(v, u)} = \bar q_S(u, v) = \langle u, A_F v \rangle$, so $v \in D(S^*)$ and $S^* v = A_F v$. Conversely let $v \in D(S^*) \cap Q(\bar q_S)$. For $u \in D(S)$, $\bar q_S(u, v) = \overline{\bar q_S(v, u)} = \overline{\langle v, S u \rangle} = \langle u, S^* v \rangle$, and by continuity this holds for all $u \in Q(\bar q_S)$. Part 4 of @thm:qfrm-representation gives $v \in D(A_F)$.

*Part 4.* If $B$ is a self-adjoint extension of $S$ with $D(B) \subset Q(\bar q_S)$, then $B = B^* \subset S^*$, so $B \subset A_F$ by part 3, and $B = A_F$ by @prop:sadj-maximal.
:::

Every self-adjoint extension $B$ of $S$ has $\inf \sigma(B) \le \inf \sigma(A_F)$, by @eq:qfrm-bottom, since $D(S) \subset D(B)$. So the Friedrichs extension has the largest lower bound of all self-adjoint extensions. Other extensions can have a smaller one (@fig:qfrm-friedrichs).

::: example ex:qfrm-friedrichs-interval (The Friedrichs extension on an interval)
Let $S = -\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$ in $L^2(0, 1)$. Integration by parts gives $q_S(u) = \int_0^1 |u'|^2 \, dx$, so $S \ge 0$, and the form norm with $m = 0$ is $\big( \int_0^1 |u'|^2 + |u|^2 \big)^{1/2}$, the graph norm of the derivative $A_c$ on $C_c^\infty(0, 1)$. The closure of $C_c^\infty(0, 1)$ in this norm is $H_0^1(0, 1)$, the set of $u \in H^1(0, 1)$ with $u(0) = u(1) = 0$, by @exr:ubd-closure-cc. So
$$ Q(\bar q_S) = H_0^1(0, 1) , \qquad \bar q_S(u) = \int_0^1 |u'|^2 \, dx . $$
By @sec:sadj-extensions, $S^*$ is $-\frac{d^2}{dx^2}$ on $H^2(0, 1)$. Part 3 of the theorem gives $D(A_F) = H^2(0, 1) \cap H_0^1(0, 1)$, so $A_F$ is the Dirichlet operator $A_D$ of @ex:sadj-dirichlet, and $\inf \sigma(A_D) = \pi^2$ is the lower bound of $S$. The Neumann operator of @sec:sadj-extensions is another self-adjoint extension of $S$. Its domain contains the constant $1$, which is not in $H_0^1(0, 1)$, and its lower bound is $0$.
:::

::: figure fig:qfrm-friedrichs {fig=n12-qfrm-friedrichs width=0.95}
The first eigenvalues of five self-adjoint extensions of $S = -\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, one row each, on a common axis. The dashed line marks the lower bound $\pi^2$ of $S$. Only the Friedrichs extension, the Dirichlet operator, keeps it. The Robin operator with $h = 10$ starts at $6.90$, the Neumann operator at $0$, the Robin operator with $h = -2$ at $-5.76$, and the Krein extension of @sec:qfrm-extensions at $0$, with multiplicity $2$.
:::

The theorem says more than existence. The Friedrichs extension is the extension whose functions have finite energy for the form of $S$. For differential operators that is the Dirichlet condition, as the next section shows in every dimension.

::: check chk:qfrm-friedrichs
1. Let $S \ge m$ have a self-adjoint closure $\bar S$. Show that $A_F = \bar S$.
2. Show that the Robin operator of @sec:sadj-extensions with $h > 0$ is not the Friedrichs extension of $S$ in @ex:qfrm-friedrichs-interval, without computing its eigenvalues.
:::
