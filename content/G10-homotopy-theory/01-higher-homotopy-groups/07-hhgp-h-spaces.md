---
title: H-spaces
---

The circle is a group: two points of $S^1$ multiply as complex numbers. You can multiply two maps $f, g \colon I^n \to S^1$ point by point, and this gives a second sum on $\pi_n(S^1)$. This section shows that such a second sum always agrees with the first, and that it forces $\pi_1$ to act as the identity.

## H-spaces

::: definition def:hhgp-h-space (H-space) {lean="none: math3-lean has no tie to this label yet"}
An **H-space** is a space $X$ with a point $x_0$ and a map $\mu \colon X \times X \to X$ with $\mu(x_0, x_0) = x_0$, such that the maps $x \mapsto \mu(x, x_0)$ and $x \mapsto \mu(x_0, x)$ are homotopic to the identity rel $x_0$.
:::

A topological group with its unit as $x_0$ is an H-space, and its two maps are equal to the identity. So $S^1$, $S^3$ as the unit quaternions, and $SO(n)$ are H-spaces.

The loop space is the second example. For loops $\gamma$ and $\delta$ at $x_0$ let $\mu(\gamma, \delta) = \gamma \cdot \delta$, the product of paths of G5. The map $(\gamma, \delta, t) \mapsto (\gamma \cdot \delta)(t)$ is $\gamma(2t)$ for $t \le \frac12$ and $\delta(2t - 1)$ for $t \ge \frac12$. Each piece is continuous on $\Omega X \times \Omega X \times [0, \frac12]$ or on $\Omega X \times \Omega X \times [\frac12, 1]$, by @thm:fsp-evaluation. So the whole map is continuous by @thm:tmap-pasting, and $\mu \colon \Omega X \times \Omega X \to \Omega X$ is continuous by part 1 of @thm:fsp-exponential-law. The constant loop $c$ satisfies $\mu(c, c) = c$. The formula
$$ R(\gamma, u)(t) = \gamma \bigl( \min \bigl( \tfrac{2t}{1 + u}, 1 \bigr) \bigr) $$
defines a map $R \colon \Omega X \times I \to \Omega X$ by the same two theorems. We have $R(\gamma, 0) = \gamma \cdot c$, $R(\gamma, 1) = \gamma$ and $R(c, u) = c$. So $\gamma \mapsto \gamma \cdot c$ is homotopic to the identity rel $c$. The map $\gamma(\max(\frac{2t - 1 + u}{1 + u}, 0))$ does the same for $\gamma \mapsto c \cdot \gamma$. Hence $\Omega X$ is an H-space.

## The action of the fundamental group

::: proposition prop:hhgp-h-space-action (H-spaces are abelian) {lean="none: the statement uses the action of the fundamental group on based classes, which math3-lean has not stated"}
Let $(X, x_0, \mu)$ be a path-connected H-space, and let $Z$ be a CW complex with a $0$-cell $z_0$ as base point. Then $\pi_1(X, x_0)$ acts as the identity on $[Z, X]_*$. In particular, $X$ is an abelian space.
:::

::: proof
Let $f \colon (Z, z_0) \to (X, x_0)$ be a based map and $\gamma$ a loop at $x_0$. Put $F(z, t) = \mu(f(z), \gamma(1 - t))$. Then $F_0 = F_1 = \mu(f(\cdot), x_0)$, which is homotopic to $f$ rel $z_0$. The track of $F$ is $t \mapsto \lambda(\gamma(1 - t))$ with $\lambda(x) = \mu(x_0, x)$. So by part 1 of @prop:hhgp-free-classes, $[\lambda \circ \gamma] \cdot [F_0] = [F_1]$. Since $[F_0] = [F_1] = [f]$, this says $[\lambda \circ \gamma] \cdot [f] = [f]$. Let $L$ be a homotopy rel $x_0$ from $\lambda$ to the identity. Then $(t, u) \mapsto L(\gamma(t), u)$ is a homotopy rel the ends from $\lambda \circ \gamma$ to $\gamma$. So $[\gamma] \cdot [f] = [f]$. For $Z = S^n$, part 3 of @prop:hhgp-free-classes says that this action is the action of @prop:hhgp-change-basepoint. So $\pi_1$ acts as the identity on each $\pi_n$.
:::

For example, $\mathbb{R}P^2$ is not an H-space, since it is not abelian (@ex:hhgp-rp2-action). The proposition follows [@hatcher2002, Example 4A.3].

## The Eckmann-Hilton argument

::: lemma lem:hhgp-eckmann-hilton (The Eckmann-Hilton argument) {lean="none: math3-lean has no tie to this label yet"}
Let $M$ be a set with two operations $\circ$ and $\bullet$. Let $e_\circ$ be a two-sided unit for $\circ$ and $e_\bullet$ one for $\bullet$. Suppose that
$$ (a \bullet b) \circ (c \bullet d) = (a \circ c) \bullet (b \circ d) $$ {#eq:hhgp-eh-interchange}
for all $a, b, c, d \in M$. Then $e_\circ = e_\bullet$, the two operations are equal, and this operation is commutative and associative.
:::

::: proof
With $a = d = e_\bullet$ and $b = c = e_\circ$, @eq:hhgp-eh-interchange gives
$$ e_\circ = e_\circ \circ e_\circ = (e_\bullet \bullet e_\circ) \circ (e_\circ \bullet e_\bullet) = (e_\bullet \circ e_\circ) \bullet (e_\circ \circ e_\bullet) = e_\bullet \bullet e_\bullet = e_\bullet . $$
Call this unit $e$. Then $a \circ b = (a \bullet e) \circ (e \bullet b) = (a \circ e) \bullet (e \circ b) = a \bullet b$, so the two operations are equal. Also $a \circ b = (e \bullet a) \circ (b \bullet e) = (e \circ b) \bullet (a \circ e) = b \bullet a = b \circ a$. For associativity, @eq:hhgp-eh-interchange with the operations equal gives $(a \circ b) \circ (e \circ c) = (a \circ e) \circ (b \circ c)$, that is, $(a \circ b) \circ c = a \circ (b \circ c)$.
:::

The same argument gives part 2 of @prop:hhgp-abelian again: the sums $+_1$ and $+_2$ on $\pi_n$ satisfy @eq:hhgp-eh-interchange by @eq:hhgp-interchange.

Let $(X, x_0, \mu)$ be an H-space and $n \ge 1$. For maps $f, g \colon (I^n, \partial I^n) \to (X, x_0)$ let $(f \odot g)(s) = \mu(f(s), g(s))$. It is a map of pairs, since $\mu(x_0, x_0) = x_0$. A homotopy of $f$ and one of $g$ give a homotopy of $f \odot g$, so $[f] \odot [g] = [f \odot g]$ is well defined. The class $[c]$ is a unit: $f \odot c = \mu(\cdot, x_0) \circ f$ is homotopic to $f$ by @prop:hhgp-induced, and in the same way $c \odot f \simeq f$. Both lines of @eq:hhgp-sum give
$$ (f + g) \odot (f' + g') = (f \odot f') + (g \odot g') , $$
so @eq:hhgp-eh-interchange holds with $\bullet = +$ and $\circ = \odot$. The lemma now gives the following.

::: corollary cor:hhgp-h-space-sum (The sum in an H-space) {lean="none: math3-lean has no tie to this label yet"}
Let $(X, x_0, \mu)$ be an H-space and $n \ge 1$. Then $[f] + [g] = [\mu \circ (f, g)]$ in $\pi_n(X, x_0)$. In particular, $\pi_1(X, x_0)$ is abelian.
:::

For $X = S^1$ and $n = 1$ the corollary says that the loop $t \mapsto e^{2 \pi i (k + l) t}$, the pointwise product of $t \mapsto e^{2 \pi i k t}$ and $t \mapsto e^{2 \pi i l t}$, has the class $k + l$. For $X = \Omega Y$ it says that $\pi_1(\Omega Y) \cong \pi_2(Y)$ is abelian, which agrees with @prop:hhgp-abelian.

::: check chk:hhgp-h-spaces
1. In $S^1$ with the product of complex numbers, let $f(t) = e^{2 \pi i t}$ and $g(t) = e^{-2 \pi i t}$. What is $f \odot g$, and what does @cor:hhgp-h-space-sum say about it?
2. Let $M = \mathbb{Z}$ with $a \circ b = a + b$ and $a \bullet b = \max(a, b)$. Which hypotheses of @lem:hhgp-eckmann-hilton fail?
3. Why is $\mathbb{R}P^2$ not an H-space, although $S^2 \to \mathbb{R}P^2$ is a covering and $\pi_n(\mathbb{R}P^2) \cong \pi_n(S^2)$ for $n \ge 2$?
:::
