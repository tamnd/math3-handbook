---
title: An operator that cannot be bounded
---

A particle on a line has a wave function $f \in L^2(\mathbb{R})$ with $\lVert f \rVert_2 = 1$. Its position is the operator $Q$ and its momentum the operator $P$, given by
$$ (Q f)(x) = x f(x) , \qquad (P f)(x) = -i f'(x) . $$ {#eq:ubd-position-momentum}
Neither formula makes sense for every $f \in L^2(\mathbb{R})$. The function $x f(x)$ need not be square integrable, and $f$ need not have a derivative. Both make sense on the Schwartz space $\mathcal{S}(\mathbb{R})$ (@def:ftr-schwartz), and they map it into itself. By @prop:ftr-schwartz-dense this space is dense in $L^2(\mathbb{R})$.

For $f \in \mathcal{S}(\mathbb{R})$ the product rule gives $P Q f = -i (x f)' = -i f - i x f'$ and $Q P f = -i x f'$. So
$$ (PQ - QP) f = -i f \qquad \text{for every } f \in \mathcal{S}(\mathbb{R}) . $$ {#eq:ubd-ccr}
This is Heisenberg's commutation relation, in units with $\hbar = 1$.

## A first obstruction: the trace

In finite dimensions the relation is impossible for a simple reason. If $P$ and $Q$ are $m \times m$ matrices, then $\operatorname{tr}(PQ) = \operatorname{tr}(QP)$, so $\operatorname{tr}(PQ - QP) = 0$, while $\operatorname{tr}(-iI) = -im$.

::: example ex:ubd-truncation
Let $B$ be the $m \times m$ matrix with $B_{k+1, k} = \sqrt{k}$ for $k = 1, \dots, m-1$ and all other entries $0$, and let
$$ Q_m = \tfrac{1}{\sqrt 2} (B + B^T) , \qquad P_m = \tfrac{i}{\sqrt 2} (B - B^T) . $$
These are the matrices of $Q$ and $P$ on the span of the first $m$ Hermite functions of the scale $e^{-x^2/2}$, cut off to that span. A direct computation gives $B^T B = \operatorname{diag}(1, 2, \dots, m-1, 0)$ and $B B^T = \operatorname{diag}(0, 1, \dots, m-1)$, so
$$ P_m Q_m - Q_m P_m = i (B B^T - B^T B) = -i \operatorname{diag}(1, \dots, 1, 1 - m) . $$
The relation holds except in the last diagonal entry, which is $i(m - 1)$. That entry is forced: it makes the trace $0$.
:::

The trace argument does not survive in infinite dimensions, since $I$ has no trace there. The norm gives an argument that does.

## Wielandt's theorem

::: theorem thm:ubd-wielandt (Wielandt's theorem)
Let $X \ne \{0\}$ be a normed space, and let $P$ and $Q$ be bounded operators on $X$. Then $PQ - QP \ne c I$ for every $c \ne 0$.
:::

::: proof
Suppose that $PQ - QP = cI$ with $c \ne 0$. We show by induction that
$$ P Q^n - Q^n P = n c \, Q^{n-1} \qquad (n \ge 1) . $$ {#eq:ubd-wielandt-step}
For $n = 1$ this is the assumption. If it holds for $n$, then
$$ P Q^{n+1} - Q^{n+1} P = (P Q^n - Q^n P) Q + Q^n (P Q - Q P) = n c \, Q^n + c \, Q^n = (n + 1) c \, Q^n . $$

Suppose first that $Q^n \ne 0$ for every $n$. By @eq:ubd-wielandt-step,
$$ n |c| \lVert Q^{n-1} \rVert \le \lVert P \rVert \lVert Q^n \rVert + \lVert Q^n \rVert \lVert P \rVert \le 2 \lVert P \rVert \lVert Q \rVert \lVert Q^{n-1} \rVert . $$
Divide by $\lVert Q^{n-1} \rVert > 0$. Then $n |c| \le 2 \lVert P \rVert \lVert Q \rVert$ for every $n$, which is false for large $n$.

Otherwise let $m \ge 1$ be the least integer with $Q^m = 0$. Since $X \ne \{0\}$, $Q^0 = I \ne 0$. By @eq:ubd-wielandt-step, $m c \, Q^{m-1} = P Q^m - Q^m P = 0$, so $Q^{m-1} = 0$, against the choice of $m$.
:::

The inequality in the proof is what @fig:ubd-opening shows for the matrices of @ex:ubd-truncation. Their commutator is $-iI$ except in one corner, yet the quotient $\lVert P_m Q_m^n - Q_m^n P_m \rVert / \lVert Q_m^{n-1} \rVert$ does not grow like $n$. It stays below $2 \lVert P_m \rVert \lVert Q_m \rVert$ for every $n$, as the proof says it must. The corner is not small: its entry $i(m - 1)$ by itself gives $\lVert P_m Q_m - Q_m P_m \rVert = m - 1$, the first dot.

## Why the operators of physics have domains

::: corollary cor:ubd-no-bounded-ccr (No bounded position and momentum)
Let $D$ be a dense subspace of $\mathcal{H}$, and let $P$ and $Q$ be linear maps of $D$ into $D$ with $(PQ - QP) x = -i x$ for $x \in D$. Then $P$ and $Q$ are not both bounded on $D$. If $P$ and $Q$ are defined on all of $\mathcal{H}$, then they are not both symmetric.
:::

::: proof
Suppose that both are bounded on $D$. A bounded linear map on a dense subspace has exactly one bounded extension to $\mathcal{H}$, by uniform continuity. Call the extensions $\tilde P$ and $\tilde Q$. Then $\tilde P \tilde Q - \tilde Q \tilde P$ and $-iI$ are bounded and agree on $D$, so they agree on $\mathcal{H}$, against @thm:ubd-wielandt. If $P$ and $Q$ are defined on $\mathcal{H}$ and symmetric, then both are bounded by @thm:omap-hellinger-toeplitz, which the first part excludes.
:::

Observables in quantum mechanics are symmetric: $\langle P f, g \rangle = \langle f, P g \rangle$. For $P$ and $Q$ on $\mathcal{S}(\mathbb{R})$ this follows from an integration by parts. So @cor:ubd-no-bounded-ccr says that at least one of them is unbounded, and that they cannot be extended to symmetric operators on all of $L^2(\mathbb{R})$. In fact both are unbounded. For $f \in \mathcal{S}(\mathbb{R})$ and $s > 0$ let $f_s(x) = \sqrt{s} f(s x)$. Then $\lVert f_s \rVert_2 = \lVert f \rVert_2$, while $\lVert P f_s \rVert_2 = s \lVert P f \rVert_2$ and $\lVert Q f_s \rVert_2 = s^{-1} \lVert Q f \rVert_2$.

So an operator of physics comes with a subspace on which it acts. The subspace is part of the operator, and the rest of this chapter is about the consequences.

::: check chk:ubd-opening
1. Check @eq:ubd-ccr for $f(x) = e^{-x^2/2}$.
2. Where does the proof of @thm:ubd-wielandt use that $P$ and $Q$ are bounded?
3. Let $m = 2$ in @ex:ubd-truncation. Write $Q_2$ and $P_2$, and compute $P_2 Q_2 - Q_2 P_2$.
:::
