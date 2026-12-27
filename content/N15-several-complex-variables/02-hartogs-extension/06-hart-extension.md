---
title: Hartogs' theorem on compact holes
---

In Section 2.2 the hole was a point, or a ball in a ball. Now it is any compact set $K$ in an open set $\Omega$. No family of circles is needed. We use the equation instead.

::: theorem thm:hart-extension (Hartogs' extension theorem) {lean="none: not in Mathlib"}
Let $n \ge 2$, let $\Omega \subseteq \mathbb{C}^n$ be open, and let $K \subset \Omega$ be a compact set, possibly empty, such that $\Omega \setminus K$ is connected and not empty. Then each $f \in \mathcal{O}(\Omega \setminus K)$ has exactly one extension $F \in \mathcal{O}(\Omega)$.
:::

This is **Hartogs' extension theorem**. Before the proof look at the idea in @fig:hart-cutoff. Multiply $f$ by a smooth function that is 0 near $K$ and 1 far from $K$. The product is defined and smooth on all of $\Omega$, and it is equal to $f$ far from $K$. It is not holomorphic, but its error $\bar\partial$ has compact support. @thm:hart-compact removes the error and changes nothing near the outer boundary.

::: figure fig:hart-cutoff {fig=n15-hart-cutoff width=0.7}
The sets in the proof. $K$ is the dark set, and the shaded set around it is the support of $\chi$. The form $f \bar\partial \chi$ lives in the ring between the two curves, where $0 < \chi < 1$ is possible. In the light part of $\Omega$ outside the support we have $\chi = 0$ and $u = 0$, so $F = f$.
:::

::: proof
If $K$ is empty, take $F = f$. Let $K$ be not empty.

*The cut-off function.* Let $\delta > 0$ be so small that the points with distance at most $2\delta$ from $K$ lie in $\Omega$ (@cor:mcont-nearest-point). By @prop:pou-cutoff there is $\chi \in C^\infty_c(\Omega)$ with $\chi = 1$ at all points with distance at most $\delta$ from $K$ and $\chi = 0$ at all points with distance at least $2\delta$. Put $F_0 = (1 - \chi) f$ on $\Omega \setminus K$ and $F_0 = 0$ on $K$. Then $F_0 = 0$ near $K$, so $F_0 \in C^\infty(\Omega)$.

*The error.* On $\Omega \setminus K$ we have $\bar\partial F_0 = - f \, \bar\partial\chi$, because $\bar\partial f = 0$. Let $g$ be the form $f \, \bar\partial\chi$ on $\Omega \setminus K$, and $g = 0$ on $K$ and outside $\Omega$. Its support lies in $\operatorname{supp} \chi$ and does not meet the points close to $K$. So $g$ is a smooth form on $\mathbb{C}^n$ with compact support. It is $\bar\partial$-closed: on $\Omega \setminus K$ it is $\bar\partial (f \chi)$, and elsewhere it is 0 near each point.

*The correction.* By @thm:hart-compact there is $u \in C^\infty_c(\mathbb{C}^n)$ with $\bar\partial u = g$. Put
$$ F = F_0 + u = (1 - \chi) f + u \qquad \text{on } \Omega . $$ {#eq:hart-correction}
Then $\bar\partial F = -g + g = 0$, so $F \in \mathcal{O}(\Omega)$ by @prop:hsev-dbar.

*It extends $f$.* Let $S = \operatorname{supp} \chi$ and let $V$ be the unbounded component of $\mathbb{C}^n \setminus S$. There is only one, as in the proof of @thm:hart-compact. The function $u$ is holomorphic on $V$ and 0 for large $\lvert z \rvert$, so $u = 0$ on $V$. Since $S$ is not empty, $V \ne \mathbb{C}^n$, and $V$ has a boundary point $p$. A boundary point of a component of the open set $\mathbb{C}^n \setminus S$ does not lie in $\mathbb{C}^n \setminus S$. So $p \in S \subset \Omega$, and $\Omega$ is a neighborhood of $p$. So $V \cap \Omega$ is not empty. It is open, and it does not meet $K \subseteq S$. On $V \cap \Omega$ we have $\chi = 0$ and $u = 0$, so $F = f$. Since $\Omega \setminus K$ is connected, $F = f$ on $\Omega \setminus K$ by @thm:hsev-identity.

*There is one extension.* First, $\Omega$ is connected. The connected set $\Omega \setminus K$ lies in one component of $\Omega$. Another component would be a subset of $K$. It would be closed in $\Omega$, so it would be a compact and open subset of $\mathbb{C}^n$, and such a set is empty. Two extensions are equal on the open set $\Omega \setminus K$, so they are equal on $\Omega$.
:::

Leon Ehrenpreis gave this kind of proof in 1961. The function $u$ need not be 0 near $K$. There $F = u$, so the correction is the extension.

## The conditions

*The dimension.* For $n = 1$ the function $\frac1z$ on $\Delta \setminus \{0\}$ does not extend. In the proof $g = \frac1z \bar\partial \chi$ has the moment $m_0 = \int \bar\partial(\chi) \frac1z \, d\lambda = - \pi$ by @eq:hart-pompeiu-compact for $\chi$ at the point 0. So the transform is not 0 far away.

*The complement is connected.* Let $\Omega = B(0, 2) \subset \mathbb{C}^2$ and let $K$ be the sphere $\lvert (z, w) - (1, 0) \rvert = \frac12$. The set $\Omega \setminus K$ has two parts, inside and outside the sphere, and $z \ne 0$ inside. Put $f = \frac1z$ inside and $f = 0$ outside. Then $f \in \mathcal{O}(\Omega \setminus K)$. An extension to $\Omega$ would be 0 on an open set, so by @thm:hsev-identity it would be 0 everywhere. So $f$ has no extension.

*The hole is compact.* A hole that reaches the boundary of $\Omega$ can stay.

::: example ex:hart-line (A shell without a line)
Let $\Omega = \{ (z, w) \in B(0, 2) : z \ne 0 \}$ and $K = \{ (z, w) \in \Omega : \lvert (z, w) \rvert \le 1 \}$. The set $\Omega \setminus K$ is a shell from which the line $z = 0$ is removed. The function $f = \frac1z$ is holomorphic on it and extends to $\Omega$. But $K$ is not compact: it contains the points $(\frac1m, 0)$, and their limit is not in $\Omega$. So the theorem says nothing here.

Now ask for the ball $B(0, 2)$ in place of $\Omega$. The shell without the line is $B(0, 2) \setminus K_1$ with $K_1 = \overline{B}(0, 1) \cup \{ z = 0 \}$. This set is closed in $B(0, 2)$, but it is not compact either: it reaches the sphere $\lvert (z, w) \rvert = 2$. The function $\frac1z$ has no extension to the ball.

A bounded function on the shell without the line does extend to the ball. Section 2.7 closes the line, and then @cor:hart-isolated closes the hole.
:::

The theorem gives new information on zeros. Let $f$ be holomorphic on $\mathbb{C}^n$ with $n \ge 2$. If its zeros form a compact set, then $\frac1f$ is holomorphic around this set and extends into it. So there are no zeros at all: @exr:hart-zeros-compact.

::: check chk:hart-extension
1. Let $\Omega = \Delta^2$ and $K = \{ (z, 0) : \lvert z \rvert \le \frac12 \}$. Is $\Omega \setminus K$ connected? Does $\frac1w$ contradict the theorem?
2. Where does the proof use that $\Omega \setminus K$ is connected?
3. Let $f$ already be holomorphic on $\Omega$. What is $u$ in @eq:hart-correction?
:::
