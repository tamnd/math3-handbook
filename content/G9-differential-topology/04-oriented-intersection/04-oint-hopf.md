---
title: The theorem of Hopf on degrees
---

Two homotopic maps to $S^n$ have the same degree. Hopf proved in 1927 that the converse holds too, so one integer decides [@hopf1927c]. The plan of the proof is easy to say: move the zeros of a map into one ball, and let them cancel there.

## Moving points

::: lemma lem:oint-move-points (Moving points) {lean="none: Mathlib has no such statement for manifolds"}
Let $N$ be a connected manifold of dimension $n \geq 1$ without boundary. Let $x_1, \dots, x_r$ be different points of $N$, and $y_1, \dots, y_r$ different points of $N$. Let $n \geq 2$ or $r = 1$. Then there are a compact set $K \subseteq N$ and a smooth map $\Phi \colon [0, 1] \times N \to N$, $\phi_t = \Phi(t, \cdot)$, such that

1. each $\phi_t$ is a diffeomorphism, $\phi_0$ is the identity, and $\phi_t(x) = x$ for all $t$ and all $x \notin K$;
2. $\phi_1(x_i) = y_i$ for $i = 1, \dots, r$.
:::

::: proof
*One point.* Call $x$ and $y$ related if there is such a family with $\phi_1(x) = y$. Two families $\phi_t$ and $\psi_t$ have the composition $\psi_t \circ \phi_t$. The family $\phi_t^{-1}$ is smooth in $(t, x)$, by the inverse function theorem for $(t, x) \mapsto (t, \phi_t(x))$. So the relation is an equivalence relation. The proof of @lem:pou-homogeneity gives, for each point $\mathbf{v}$ near $x = \mathbf{0}$ in a chart, the family $\phi_t(\mathbf{x}) = \mathbf{x} + t\beta(\mathbf{x})\mathbf{v}$ with a bump function $\beta$. These are diffeomorphisms, the identity outside a compact set, and $\phi_1(\mathbf{0}) = \mathbf{v}$. So the classes are open. Since $N$ is connected, there is one class.

*Several points, $n \geq 2$.* We move them one after the other. Suppose that a family is found whose last map takes $x_j$ to $y_j$ for $j < i$, and let $x'$ be the image of $x_i$. The set $N' = N \setminus \{y_1, \dots, y_{i-1}\}$ contains $x'$ and $y_i$, and it is connected by @prop:trnv-complement, since points have codimension $n \geq 2$. So there is a family on $N'$ that takes $x'$ to $y_i$. It is the identity outside a compact subset of $N'$. So it continues by the identity to $N$, and it fixes $y_1, \dots, y_{i-1}$. Compose the two families.
:::

A family as in part 1 is an isotopy with compact support. In dimension $1$ the lemma is false for two points: a diffeomorphism of $\mathbb{R}$ that is isotopic to the identity keeps the order of the points.

## The theorem

If $W$ is a compact oriented manifold of dimension $n + 1$, then $\partial W$ may have several components. The degree of a map $\partial W \to S^n$ is the number $I(f, \{y\})$, so it is the sum of the degrees on the components.

::: theorem thm:oint-hopf-degree (Hopf degree theorem) {lean="none: Mathlib has no degree of maps between manifolds"}
Let $n \geq 1$.

1. Let $W$ be a compact connected oriented manifold of dimension $n + 1$ with boundary. A continuous map $f \colon \partial W \to S^n$ extends to a continuous map $W \to S^n$ exactly if $\deg f = 0$.
2. Let $M$ be a compact connected oriented manifold of dimension $n$ without boundary. Two continuous maps $f_0, f_1 \colon M \to S^n$ are homotopic exactly if $\deg f_0 = \deg f_1$.
3. For $M$ as in part 2, every integer is the degree of a map $M \to S^n$.
:::

This is the **Hopf degree theorem**. If $f$ extends, then $\deg f = 0$ by @thm:oint-boundary. The rest of part 1 has two steps. Step 1 is the case of the ball, by induction on $n$. @fig:oint-hopf shows the idea of both steps for $n = 1$.

::: figure fig:oint-hopf {fig=g9-oint-hopf width=1}
(a) Four zeros of a map to the plane move into one ball. Their signs have the sum $0$. (b) The map $f$ on the ball, with one zero of each sign. On the circle its direction has degree $0$. (c) A map $g$ without zeros that has the same values on the circle. Inside the ball we replace $f$ by $g$.
:::

::: proof (Step 1. A map $f \colon S^n \to S^n$ of degree $0$ extends to $D^{n+1}$)
By @prop:htpy-nullhomotopic-extends this says that $f$ is homotopic to a constant map.

*The case $n = 1$.* Let $S^1$ be the unit circle in $\mathbb{C}$. There is a continuous $g \colon \mathbb{R} \to \mathbb{R}$ with $f(e^{is}) = e^{i g(s)}$, and $g(s + 2\pi) = g(s) + 2\pi d$ for an integer $d$. The maps $e^{i((1 - t) g(s) + t d s)}$ are a homotopy from $f$ to $z \mapsto z^d$. For $d \neq 0$ this map has $|d|$ points over $1$, each with the sign of $d$, so $\deg f = d$ for each $d$. If $d = 0$, then $z \mapsto z^d$ is constant.

*The step from $n - 1$ to $n$, for $n \geq 2$.* By @thm:trnv-whitney-approximation we may take $f$ smooth. By @thm:pou-sard it has two different regular values $a$ and $b$. If $f$ misses $a$, then $f$ is a map to $S^n \setminus \{a\}$, which is contractible, and we are done. In the other case $f^{-1}(a)$ and $f^{-1}(b)$ are finite, and $U = S^n \setminus f^{-1}(b)$ is connected (@prop:trnv-complement). Choose a closed ball $B$ in a chart of $U$. By @lem:oint-move-points there is a family $\phi_t$ with compact support in $U$ such that $\phi_1$ brings the points of $f^{-1}(a)$ into the interior of $B$. The map $f \circ \phi_1^{-1}$ is homotopic to $f$. So we may assume that $f^{-1}(a)$ lies in the interior of $B$, and that $f(B)$ does not contain $b$.

Identify $S^n \setminus \{b\}$ with $\mathbb{R}^n$ by a diffeomorphism that preserves the orientation and takes $a$ to $\mathbf{0}$. So $f|_B$ is a map $F \colon B \to \mathbb{R}^n$. Its zeros are the points of $f^{-1}(a)$, and the signs of $\det dF$ at them have the sum $\deg f = 0$. By @lem:oint-direction the map $F/|F| \colon \partial B \to S^{n-1}$ has degree $0$. By the case $n - 1$ it extends to a map $u \colon B \to S^{n-1}$. Let $c \colon B \to (0, \infty)$ be continuous with $c = |F|$ on $\partial B$. Then $g = cu$ has no zero, and $g = F$ on $\partial B$. The homotopy $(1 - t)F + tg$ in $\mathbb{R}^n$ is constant on $\partial B$. So $f$ is homotopic to the map that is $g$ on $B$ and $f$ outside $B$. This map misses $a$, so it is homotopic to a constant.
:::

::: proof (Step 2. A map $f \colon \partial W \to S^n$ of degree $0$ extends to $W$)
*An extension with zeros.* We see $f$ as a map to $\mathbb{R}^{n+1}$. By the Tietze theorem (@thm:ury-tietze) for each coordinate, it extends to a continuous $F \colon W \to \mathbb{R}^{n+1}$. By @prop:pou-cutoff there is a smooth $\rho \colon W \to [0, 1]$ that is $1$ where $|F| \leq 5/8$ and $0$ where $|F| \geq 3/4$. By @thm:trnv-whitney-approximation and @thm:pou-sard there is a smooth $G \colon W \to \mathbb{R}^{n+1}$ with $|G - F| < 1/4$ that has the regular value $\mathbf{0}$. Let $F_1 = F + \rho (G - F)$. On $\partial W$ we have $|F| = 1$, so $F_1 = f$. Where $|F| \geq 5/8$ we have $|F_1| > 3/8$. Where $|F| < 5/8$ we have $F_1 = G$. So $F_1$ has finitely many zeros, all in $W \setminus \partial W$. If it has none, $F_1/|F_1|$ is the extension.

*Into one ball.* The manifold $W \setminus \partial W$ is connected. Indeed, each point of $\partial W$ has small neighbourhoods in $W$ whose part outside $\partial W$ is connected, so a decomposition of $W \setminus \partial W$ into two open parts would give one of $W$. Its dimension is $n + 1 \geq 2$. By @lem:oint-move-points there is a diffeomorphism $\phi$ of $W$, the identity near $\partial W$, that brings all zeros of $F_1$ into the interior of a closed ball $B$ in a chart. Let $F_2 = F_1 \circ \phi^{-1}$ and $u = F_2/|F_2|$. The map $u$ is defined on $W$ without the interior of $B$, and the oriented boundary of this manifold is $\partial W - \partial B$. By @thm:oint-boundary $\deg u|_{\partial B} = \deg f = 0$. By Step 1 the map $u|_{\partial B}$ extends to $B$. Together with $u$ outside $B$ this is an extension of $f$ to $W$.
:::

::: proof (Parts 2 and 3)
Let $W = [0, 1] \times M$, and let $f$ be $f_0$ on $\{0\} \times M$ and $f_1$ on $\{1\} \times M$. A homotopy from $f_0$ to $f_1$ is an extension of $f$ to $W$. Since $\partial W = \{1\} \times M - \{0\} \times M$, we have $\deg f = \deg f_1 - \deg f_0$. So part 2 is part 1 for this $W$.

For part 3 let $q = (\mathbf{0}, 1) \in S^n$ and let $B \subset \mathbb{R}^n$ be the closed unit ball. There is a smooth map $c \colon B \to S^n$ of the form
$$ c(\mathbf{x}) = \Bigl( \sin(\pi s(|\mathbf{x}|)) \, \frac{\mathbf{x}}{|\mathbf{x}|}, \; -\cos(\pi s(|\mathbf{x}|)) \Bigr) , $$ {#eq:oint-collapse}
where $s(r) = r$ near $0$, $s' > 0$ on $[0, 3/4)$ and $s = 1$ on $[3/4, 1]$. It is $q$ near $\partial B$, and it maps the open ball of radius $3/4$ diffeomorphically onto $S^n \setminus \{q\}$. After a reflection of $B$ if necessary, its determinants have the sign that we want. For $d \neq 0$ take $|d|$ disjoint closed balls in positive charts of $M$. Let $f$ be such a map $c$ on each ball, with the sign of $d$, and let $f = q$ outside the balls. Then $f$ is smooth, and each $y \neq q$ is a regular value with $|d|$ points of the same sign. So $\deg f = d$. For $d = 0$ take a constant map.
:::

::: example ex:oint-torus-sphere (A map that spheres do not see)
Let $f \colon T^2 \to S^2$ be the map of part 3 with $d = 1$. Let $\alpha \colon S^k \to T^2$ be continuous, $k \geq 1$. For $k = 1$ the map $f \circ \alpha$ is homotopic to a constant since $\pi_1(S^2)$ is trivial. For $k \geq 2$ the map $\alpha$ lifts to the plane, which is contractible. So $f \circ \alpha$ is homotopic to a constant for each map $\alpha$ from a sphere. But $\deg f = 1$, so $f$ is not homotopic to a constant. By the theorem the homotopy classes of maps $T^2 \to S^2$ are exactly the integers.
:::

*Where did we use the orientation?* Let $M$ be compact and connected without boundary, but not orientable. Then the integers are lost, and *two maps $M \to S^n$ are homotopic exactly if they have the same degree modulo $2$*. One direction is @thm:pou-mod2-degree. Here is the idea of the other one. Let $W = [0, 1] \times M$, for $n \geq 1$, and repeat Step 2. Now $F_1$ has an even number of zeros, by the same count modulo $2$. A zero that moves into $B$ along a path arrives with a sign for the orientation of $B$. Lead the path around a loop that reverses the orientation, and it arrives with the other sign. So we can arrange that half of the signs are $+1$. The sum is $0$, and the proof goes on as before.

::: check chk:oint-hopf
1. Is the antipodal map of $S^3$ homotopic to the identity? And the one of $S^2$?
2. Let $W$ be a disc with two holes. Give a map $\partial W \to S^1$ that is constant on no component and extends to $W$.
3. Where does the induction use that $n - 1 \geq 1$?
:::
