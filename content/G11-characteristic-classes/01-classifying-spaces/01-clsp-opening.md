---
title: A map that knows the bundle
---

Take the Möbius band of G4 (@ex:vbd-mobius-band) and put it into the plane in a new way. For the point $z = (\cos t, \sin t)$ of the circle, let $L(z)$ be the line through $0$ in $\mathbb{R}^2$ spanned by $u(t) = (\cos \tfrac{t}{2}, \sin \tfrac{t}{2})$. The angle $t + 2\pi$ gives the vector $-u(t)$, which spans the same line. So $L(z)$ depends only on $z$.

Put the line $L(z)$ over the point $z$, and look at the set

$$ E = \{ (z, v) \in S^1 \times \mathbb{R}^2 : v \in L(z) \} . $$ {#eq:clsp-mobius}

The map $[t, s] \mapsto ((\cos t, \sin t), s \, u(t))$ is a bijection from the band $E_1$ of G4 onto $E$, and it is linear on the fibres. The class $[t + 2\pi, -s]$ goes to the same point, since $-s \cdot (-u(t)) = s \, u(t)$. This is the isomorphism of @prop:vbd-tautological-mobius, read over the circle. So $E$ is a Möbius band whose fibres are lines in one fixed plane.

## The loop of lines

Each fibre of $E$ is a point of the projective line $\mathbb{R}P^1$, the space of lines through $0$ in $\mathbb{R}^2$. So the band gives the loop

$$ g \colon S^1 \to \mathbb{R}P^1 , \qquad z \mapsto L(z) . $$ {#eq:clsp-mobius-loop}

As $t$ goes from $0$ to $2\pi$, the line turns by the angle $\pi$. A line that turns by $\pi$ is back at its start, so the loop goes once round $\mathbb{R}P^1$, which is a circle. @fig:clsp-mobius shows the band and the turning line.

::: figure fig:clsp-mobius {fig=g11-clsp-mobius width=1.0}
(a) The Möbius band as the set of the pairs $(z, v)$ with $v$ in the line $L(z)$. (b) The lines $L(z)$ for eight points $z$ of the circle, all drawn through $0$. When $z$ goes once round, the line turns by half a turn.
:::

The tautological bundle $\gamma$ over $\mathbb{R}P^1$ has the line $L$ itself as its fibre at the point $L$ (@def:vbd-tautological). The set @eq:clsp-mobius is the set of the pairs $(z, v)$ with $v$ in the fibre of $\gamma$ at $g(z)$. That is the pullback $g^* \gamma$ of @def:vbd-pullback. The map $g$ knows the bundle.

The cylinder $S^1 \times \mathbb{R}$ fits into the same picture. Fix one line $L_0$ and put it over each point. The set of the pairs $(z, v)$ with $v \in L_0$ is a cylinder, and it is the pullback of $\gamma$ by the constant loop at $L_0$.

## More room

A line bundle may also sit in $S^1 \times \mathbb{R}^N$ for a larger $N$. Then its loop goes into $\mathbb{R}P^{N-1}$. The projective spaces form a chain $\mathbb{R}P^1 \subseteq \mathbb{R}P^2 \subseteq \cdots$, and their union is $\mathbb{R}P^\infty$. So all these loops go into one space.

More room changes the loops. In $\mathbb{R}P^1$ a loop can turn any number of times, and these loops are not homotopic. G4 proves that there are only two smooth line bundles over the circle, the cylinder and the Möbius band (@thm:vbd-line-bundles-circle). The chapter shows that the larger space forgets exactly the right amount. In $\mathbb{R}P^\infty$ there are exactly two homotopy classes of loops, and they are the classes of the constant loop and of @eq:clsp-mobius-loop. Section 1.5 proves that bundles are classes of maps, and Section 1.9 shows that each continuous bundle over the circle is smooth.

The example raises the questions of the chapter.

1. Does each bundle over a space $X$ come from a map of $X$ to a space of planes?
2. What does a homotopy of the map do to the bundle?
3. If two maps give isomorphic bundles, are the maps homotopic?
4. How many bundles of each rank are there over $S^2$ and $S^3$?

Over a sphere the answer to the last question is a count of maps from the equator to a group of matrices. Section 1.6 gives this count.

::: check chk:clsp-opening
1. Let $L'(z)$ be the line spanned by $z = (\cos t, \sin t)$ itself. Which bundle over $S^1$ is the set of the pairs $(z, v)$ with $v \in L'(z)$? How many times does its loop turn round $\mathbb{R}P^1$?
2. Why does the vector $u(t)$ itself not give a map from $S^1$ to $\mathbb{R}^2$?
3. Give a nowhere zero section of the cylinder and explain why the band @eq:clsp-mobius has none.
:::
