---
title: Rational maps and blow-ups
---

## The Cremona transformation

The rational map $\mathbb{A}^2 \dashrightarrow \mathbb{P}^1$, $(x, y) \mapsto [x : y]$ is not defined at the origin. On the blow-up $B$ it becomes a morphism, the second projection $B \to \mathbb{P}^1$. A blow-up can do the same for other rational maps of surfaces. Recall the quadratic Cremona transformation $\kappa([x : y : z]) = [yz : xz : xy]$ from @prop:mrat-cremona. It is not defined at the coordinate points $p_1 = [1 : 0 : 0]$, $p_2 = [0 : 1 : 0]$, $p_3 = [0 : 0 : 1]$, and it sends each coordinate line to one point.

We can blow up several points of a surface one after another. Each blow-up changes the surface only over its own point, so the order does not matter.

::: proposition prop:blw-cremona (The Cremona transformation by blow-ups)
Let
$$ G = \{ ([x : y : z], [x' : y' : z']) \in \mathbb{P}^2 \times \mathbb{P}^2 : xx' = yy' = zz' \} , $$ {#eq:blw-cremona}
with the two projections $\sigma, \tau : G \to \mathbb{P}^2$.

1. $\sigma$ is the blow-up of $\mathbb{P}^2$ at $p_1, p_2, p_3$, and so is $\tau$.
2. $G$ is the closure of the graph of $\kappa$. We have $\tau = \kappa \circ \sigma$ where $\kappa \circ \sigma$ is defined.
3. Let $E_i = \sigma^{-1}(p_i)$, and let $L_1, L_2, L_3$ be the strict transforms of the lines $x = 0$, $y = 0$, $z = 0$ under $\sigma$. Then $\tau$ sends $L_i$ to the point $p_i$, and it sends $E_1, E_2, E_3$ onto the lines $x' = 0$, $y' = 0$, $z' = 0$. The curves $E_i$ and $L_j$ meet, in one point, exactly when $i \ne j$.
:::

::: proof
*Part 1.* Over the plane $z = 1$ the equations are $xx' = yy'$ and $z' = xx'$. So $x'$ and $y'$ are not both $0$, and $[x' : y' : z']$ is determined by $x, y$ and $[x' : y']$. With $[u : v] = [y' : x']$ the equation $xx' = yy'$ is $xv = yu$. This is @eq:blw-plane, so $G$ is over this plane the blow-up of $p_3$. In the same way $G$ is over the planes $x = 1$ and $y = 1$ the blow-up of $p_1$ and of $p_2$. These three planes cover $\mathbb{P}^2$. The equations do not change when we exchange the two factors, so the same is true for $\tau$.

*Part 2.* By part 1, $G$ is irreducible. Its nonempty open subset $xyz \ne 0$ consists of the pairs with $[x' : y' : z'] = [1/x : 1/y : 1/z] = [yz : xz : xy]$, so it is part of the graph of $\kappa$.

*Part 3.* Over $p_3$ the equations say $z' = 0$, and $E_3 = \{ p_3 \} \times \{ z' = 0 \}$. A point of the line $x = 0$ with $yz \ne 0$ has $y' = z' = 0$, so $\tau$ sends it and hence all of $L_1$ to $p_1$. The other indices are similar. The line $x = 0$ contains $p_2$ and $p_3$ but not $p_1$, and its strict transform meets $E_2$ and $E_3$ in the point of its direction.
:::

::: figure fig:blw-cremona {fig=g7-blw-cremona width=0.95}
The triangle of the coordinate lines, the hexagon on the blown-up plane, and the triangle on the other side. On the left the points become the sides $E_i$ of the hexagon. On the right the sides $L_i$ become points. The row of numbers at each side of the hexagon is its class, which we define in @sec:blw-classes. Each side has the self-intersection number $-1$.
:::

So $\kappa$ is three blow-ups followed by three contractions (@fig:blw-cremona). Two of the lines $L_i$ meet in $\mathbb{P}^2$ but not on $G$, and in the same way the $E_i$ are disjoint while their images are the sides of a triangle.

## The quadric and the plane

The projection of a smooth quadric from one of its points is a birational map to the plane. We use the model $\mathbb{P}^1 \times \mathbb{P}^1$ of @prop:mrat-segre with the coordinates $[a : b]$ and $[c : d]$.

::: proposition prop:blw-quadric (A quadric and a plane)
Let
$$ B_2 = \{ ([X : Y : Z], [a : b], [c : d]) \in \mathbb{P}^2 \times \mathbb{P}^1 \times \mathbb{P}^1 : Xb = Za , \ Xd = Yc \} . $$ {#eq:blw-quadric}
The projection to the first factor is the blow-up of $\mathbb{P}^2$ at the points $p_2 = [0 : 1 : 0]$ and $p_3 = [0 : 0 : 1]$. The projection to the other two factors is the blow-up of $\mathbb{P}^1 \times \mathbb{P}^1$ at the point $o = ([0 : 1], [0 : 1])$. Its exceptional curve is the strict transform of the line $X = 0$ through $p_2$ and $p_3$. The strict transforms of the two lines $a = 0$ and $c = 0$ of the quadric through $o$ are the exceptional curves over $p_3$ and $p_2$.
:::

The proof is @exr:blw-quadric. The map from the quadric to the plane is $[ac : ad : bc]$, the projection of the Segre quadric from the point $o$ (@fig:blw-quadric).

::: figure fig:blw-quadric {fig=g7-blw-quadric width=0.95}
The projection of a quadric from its point $o$ to a plane. The two lines of the quadric through $o$ are contracted to the points $p_2$ and $p_3$. The point $o$ is blown up, and its directions become the points of the line through $p_2$ and $p_3$.
:::

## How to recognise a blow-up

In both propositions we knew the equations. In Chapter 11 a cubic surface comes with a morphism to $\mathbb{P}^1 \times \mathbb{P}^1$, and we want to see that it is a blow-up. The following criterion looks at local parameters only.

::: proposition prop:blw-recognise (A criterion for blow-ups)
Let $\varphi : T \to S$ be a morphism of irreducible quasi-projective surfaces, let $p \in S$ be a smooth point with local parameters $s, t$, and let $Z = \varphi^{-1}(p)$. Suppose:

1. $\varphi$ restricts to an isomorphism $T \setminus Z \to S \setminus \{ p \}$.
2. $T$ is smooth at each point $q \in Z$, and near $q$ there is a regular function $b$ with $t = bs$ such that $s$ and $b - b(q)$ are local parameters at $q$, or the same is true with $s$ and $t$ exchanged.
3. The map $Z \to \mathbb{P}^1$ that these functions define, $q \mapsto [1 : b(q)]$ or $[b(q) : 1]$, is bijective.

Then there is an isomorphism $\psi$ from $T$ to the blow-up of $S$ at $p$ with $\sigma \circ \psi = \varphi$.
:::

::: proof
Outside $Z$ nothing is to be shown, so we replace $S$ by the neighbourhood $U$ of @prop:blw-local, and the blow-up by $U_{s, t}$. On the dense set $T \setminus Z$ the function $b$ is $t/s$. So the maps $q \mapsto (\varphi(q), [1 : b(q)])$ and $(\varphi(q), [b(q) : 1])$ agree where two of them are defined. Together they are a morphism $\psi : T \to U_{s, t}$ over $U$, and $\psi$ is bijective by 1 and 3.

*The local rings are equal.* Let $q \in Z$ and $e = \psi(q)$. We regard $A = \mathcal{O}_e$ and $A' = \mathcal{O}_{T, q}$ as subrings of the common function field, with $A \subseteq A'$ and the maximal ideals $\mathfrak{m}$ and $\mathfrak{m}'$. By @prop:blw-local and by 2, the same two functions are local parameters in both rings. By @prop:tspc-power-series the monomials of degree less than $N$ in them are a basis of $A/\mathfrak{m}^N$ and of $A'/\mathfrak{m}'^N$. So $A' = A + \mathfrak{m}'^N$ and $A \cap \mathfrak{m}'^N = \mathfrak{m}^N$. Let $h \in A'$ and $h = g_1/g_2$ with $g_1, g_2 \in A$. Write $h = h_N + r_N$ with $h_N \in A$ and $r_N \in \mathfrak{m}'^N$. Then $g_1 - g_2h_N = g_2r_N$ lies in $A \cap \mathfrak{m}'^N = \mathfrak{m}^N$. So $g_1 \in g_2A + \mathfrak{m}^N$ for all $N$. By Krull's intersection theorem (A7, @thm:acmp-krull-intersection), used in $A/g_2A$, we get $g_1 \in g_2A$, and $h \in A$.

*The inverse.* The coordinate functions of an affine neighbourhood $V$ of $q$ are in $A' = A$. So they are regular near $e$ and define a morphism $\chi$ from a neighbourhood of $e$ to $V$. On a dense set $\chi$ is the inverse of $\psi$, so $\psi \circ \chi = \mathrm{id}$ near $e$. Since $\psi$ is bijective, $\chi = \psi^{-1}$ there. So $\psi^{-1}$ is a morphism.
:::

In the chart $(x, y_1) \mapsto (x, xy_1)$ condition 2 holds with $s = x$, $t = y$ and $b = y_1$. So a morphism of smooth surfaces is a blow-up if it has this form near the fibre and is an isomorphism outside it. A curve $Z$ that is the exceptional curve of such a morphism can be *contracted* to the smooth point $p$.

::: check chk:blw-maps
1. Which of the six curves $E_i, L_i$ does $\sigma$ contract to a point, and which does $\tau$ contract? Give a curve on $G$ that both maps send onto a line.
2. The map $\mathbb{P}^2 \dashrightarrow \mathbb{P}^1$, $[x : y : z] \mapsto [x : y]$ is not defined at $p_3$. Describe the fibres of the morphism that it defines on the blow-up of $\mathbb{P}^2$ at $p_3$.
3. Which conditions of @prop:blw-recognise fail for the map $\mathbb{A}^2 \to \mathbb{A}^2$, $(x, y) \mapsto (x, xy)$, and $p = 0$?
:::
