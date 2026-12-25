---
title: The cap product
---

The cup product multiplies two cochains. The cap product lets a cochain act on a chain and lowers its dimension. Capping with the fundamental class is the map of the duality theorem.

## The definition

As in Section 10.2, for a singular simplex $\sigma \colon \Delta^n \to X$ we write $\sigma | [v_0, \ldots, v_p]$ for its front $p$-face and $\sigma | [v_p, \ldots, v_n]$ for its back $(n - p)$-face.

::: definition def:pdual-cap (Cap product) {lean="none: the definition uses singular cochains, which Mathlib does not have"}
Let $\varphi \in C^p(X; R)$ and let $\sigma$ be a singular $n$-simplex with $n \ge p$. The **cap product** of $\varphi$ and $\sigma$ is the chain
$$ \varphi \frown \sigma = \varphi(\sigma | [v_0, \ldots, v_p]) \, \sigma | [v_p, \ldots, v_n] \in C_{n-p}(X; R) . $$ {#eq:pdual-cap}
It extends linearly to a map $C^p(X; R) \times C_n(X; R) \to C_{n-p}(X; R)$.
:::

The cochain reads the front face, and the back face is what remains (@fig:pdual-cap). For $p = 0$ the cochain is a function on the points, and $\varphi \frown \sigma = \varphi(\sigma(v_0)) \, \sigma$. For $p = n$ the result is a multiple of the last vertex, and the augmentation $\varepsilon \colon C_0(X; R) \to R$, the sum of the coefficients, gives
$$ \varepsilon(\varphi \frown \sigma) = \varphi(\sigma) . $$ {#eq:pdual-cap-top}

::: figure fig:pdual-cap {fig=g5-pdual-cap width=0.8}
The cap product of a $1$-cochain $\varphi$ with a $2$-simplex $\sigma$. The cochain reads the front edge $[v_0, v_1]$. The result is the back edge $[v_1, v_2]$, with the coefficient $\varphi(\sigma | [v_0, v_1])$.
:::

## The boundary formula

::: proposition prop:pdual-cap-boundary (The boundary of a cap product) {lean="none: the statement uses the cap product, which this library has not defined yet"}
For $\varphi \in C^p(X; R)$ and $\sigma \in C_n(X; R)$,
$$ \partial (\varphi \frown \sigma) = (-1)^p \left( \varphi \frown \partial \sigma - \delta \varphi \frown \sigma \right) . $$ {#eq:pdual-cap-boundary}
:::

::: proof
It suffices to take a simplex $\sigma$. Write $[i, \ldots, j]$ for $\sigma | [v_i, \ldots, v_j]$, and a hat for a vertex that is left out. The face of $\sigma$ without $v_i$ has the front $p$-face $[0, \ldots, \hat{i}, \ldots, p+1]$ if $i \le p$, and $[0, \ldots, p]$ if $i > p$. So
$$ \varphi \frown \partial \sigma = \sum_{i=0}^{p} (-1)^i \varphi([0, \ldots, \hat{i}, \ldots, p+1]) \, [p+1, \ldots, n] + \sum_{i=p+1}^{n} (-1)^i \varphi([0, \ldots, p]) \, [p, \ldots, \hat{i}, \ldots, n] . $$
Also $\delta \varphi \frown \sigma = \sum_{i=0}^{p+1} (-1)^i \varphi([0, \ldots, \hat{i}, \ldots, p+1]) \, [p+1, \ldots, n]$. In the difference the terms with $i \le p$ cancel. The term $i = p + 1$ of $- \delta \varphi \frown \sigma$ is $(-1)^p \varphi([0, \ldots, p]) \, [p+1, \ldots, n]$, the missing term $i = p$ of the second sum. So
$$ \varphi \frown \partial \sigma - \delta \varphi \frown \sigma = \sum_{i=p}^{n} (-1)^i \varphi([0, \ldots, p]) \, [p, \ldots, \hat{i}, \ldots, n] = (-1)^p \, \partial(\varphi \frown \sigma) . $$
:::

Let $\varphi$ be a cocycle. If $\sigma$ is a cycle, @eq:pdual-cap-boundary shows that $\varphi \frown \sigma$ is a cycle. If $\sigma = \partial \tau$, then $\varphi \frown \sigma = (-1)^p \partial(\varphi \frown \tau)$ is a boundary. If $\sigma$ is a cycle and $\psi$ is a $(p-1)$-cochain, then $\delta \psi \frown \sigma = (-1)^p \partial(\psi \frown \sigma)$ is a boundary. So the cap product of classes is well defined:
$$ H^p(X; R) \times H_n(X; R) \to H_{n-p}(X; R) , \qquad [\varphi] \frown [\sigma] = [\varphi \frown \sigma] . $$
It is bilinear over $R$.

There are two relative forms. If $\sigma$ lies in $A \subseteq X$, so does $\varphi \frown \sigma$. So the cap product passes to $C_\bullet(X, A)$, and it gives $H^p(X; R) \times H_n(X, A; R) \to H_{n-p}(X, A; R)$. If $\varphi$ vanishes on the chains of $A$, then $\varphi \frown \sigma = 0$ for $\sigma$ in $A$, since the front face of $\sigma$ lies in $A$. This gives
$$ H^p(X, A; R) \times H_n(X, A; R) \to H_{n-p}(X; R) . $$ {#eq:pdual-cap-relative}
The second form is the one that duality uses, with $A = M \setminus K$ for a compact set $K$.

## Naturality and the cup product

::: proposition prop:pdual-cap-cup (Naturality and the cup product) {lean="none: the statement uses the cap product, which this library has not defined yet"}
Let $f \colon X \to Y$ be a map, $\varphi \in C^p(Y; R)$, $\psi \in C^q(X; R)$ and $\sigma \in C_n(X; R)$.

1. *Naturality.* $f_\sharp(f^\sharp \varphi \frown \sigma) = \varphi \frown f_\sharp \sigma$. So $f_*(f^* a \frown x) = a \frown f_* x$ for classes, and the same holds for maps of pairs in both relative forms.
2. *Evaluation.* For $\varphi \in C^p(X; R)$ and $\psi \in C^{n-p}(X; R)$, $\psi(\varphi \frown \sigma) = (\varphi \smile \psi)(\sigma)$. For classes, $\langle b, a \frown x \rangle = \langle a \smile b, x \rangle$, where $\langle b, y \rangle$ is the value of $b$ on $y$.
3. *Products.* For $\varphi \in C^p(X; R)$ and $\psi \in C^q(X; R)$, $(\varphi \smile \psi) \frown \sigma = \psi \frown (\varphi \frown \sigma)$, and $1 \frown \sigma = \sigma$.
:::

::: proof
1. For a simplex $\sigma$, $(f \circ \sigma) | [v_0, \ldots, v_p] = f \circ (\sigma | [v_0, \ldots, v_p])$, and the same for the back face. So both sides are $\varphi(f \circ \sigma | [v_0, \ldots, v_p]) \, f \circ \sigma | [v_p, \ldots, v_n]$.
2. Both sides are $\varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_n])$, by @eq:pdual-cap and @eq:cup-cup.
3. Both sides are $\varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_{p+q}]) \, \sigma | [v_{p+q}, \ldots, v_n]$. For the unit, the cochain $1$ has the value $1$ on the vertex $v_0$.
:::

Part 3 makes $H_\bullet(X; R)$ a right module over the ring $H^\bullet(X; R)$, with $x \cdot a = a \frown x$, since then $(x \cdot a) \cdot b = x \cdot (a \smile b)$. Part 2 will turn duality into a statement about the cup product in Section 11.6.

This book puts the cochain on the left and lets it read the front face, as in [@hatcher2002, Section 3.3]. Some books let the cochain read the back face instead. Then part 2 takes the form $\langle \alpha \smile \beta, \mu \rangle = \langle \alpha, \beta \frown \mu \rangle$, with the same content.

## The torus

Take the Delta complex of the torus $T$ of @prop:cup-torus, with $[T] = [\sigma - \tau]$. The front and back edges are $a$ and $b$ for $\sigma$, and $b$ and $a$ for $\tau$. For the cocycle $a^* + c^*$ of $\alpha$,
$$ (a^* + c^*) \frown \sigma = 1 \cdot b , \qquad (a^* + c^*) \frown \tau = 0 \cdot a , $$
so $\alpha \frown [T] = [b]$. In the same way $\beta \frown [T] = - [a]$ for $\beta = [b^* + c^*]$. The cocycle $a^* + c^*$ counts the crossings with the vertical curve $A'$ of @fig:cup-torus-delta, and capping it with $[T]$ gives the class of that curve, since $A'$ is parallel to $b$. For the generator $\gamma = [\sigma^*]$ of $H^2(T)$, $\sigma^* \frown (\sigma - \tau)$ is the vertex $v$, so $\gamma \frown [T]$ is the class of a point. In all degrees $a \mapsto a \frown [T]$ is an isomorphism $H^k(T) \to H_{2-k}(T)$.

::: check chk:pdual-cap
1. Compute $\varphi \frown \sigma$ for a $2$-cochain $\varphi$ and the $3$-simplex $\sigma = [v_0, v_1, v_2, v_3]$.
2. Let $\varphi$ be a $0$-cochain and $\sigma = [v_0, v_1]$ a $1$-simplex. Compute both sides of @eq:pdual-cap-boundary, and check that they agree.
3. On the torus, find $(\alpha \smile \beta) \frown [T]$ in two ways, with part 3 of @prop:pdual-cap-cup and with @eq:cup-torus.
:::
