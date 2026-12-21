---
title: Derivations
---

A derivation of $L$ is a linear map $D \colon L \to L$ with $D[x, y] = [Dx, y] + [x, Dy]$, and the derivations form the Lie algebra $\operatorname{Der} L \subseteq \mathfrak{gl}(L)$ (Chapter 1). Each $\operatorname{ad} x$ is a derivation by the Jacobi identity, and these are the inner ones. We keep $k \subseteq \mathbb{C}$.

## Inner derivations form an ideal

For $D \in \operatorname{Der} L$ and $x, y \in L$,
$$ [D, \operatorname{ad} x](y) = D[x, y] - [x, Dy] = [Dx, y] . $$
So
$$ [D, \operatorname{ad} x] = \operatorname{ad}(Dx), $$ {#eq:kill-der-ad}
and $\operatorname{ad} L$ is an ideal of $\operatorname{Der} L$. The map $x \mapsto \operatorname{ad} x$ is a homomorphism onto $\operatorname{ad} L$ with kernel $Z(L)$. When $L$ is semisimple, $Z(L)$ is an abelian ideal and so it is $0$. Then $\operatorname{ad} L \cong L$.

::: theorem thm:kill-derivations-inner (Derivations of a semisimple algebra are inner)
Let $L$ be a semisimple Lie algebra over $k \subseteq \mathbb{C}$. Then every derivation of $L$ is $\operatorname{ad} x$ for exactly one $x \in L$. So $\operatorname{Der} L = \operatorname{ad} L \cong L$.
:::

::: proof
Write $D = \operatorname{Der} L$ and $A = \operatorname{ad} L$. The algebra $A$ is isomorphic to $L$, so it is semisimple, and its Killing form $\kappa_A$ is nondegenerate by @thm:kill-cartan-semisimple. Since $A$ is an ideal of $D$, $\kappa_A$ is the restriction of $\kappa_D$ to $A$ (@prop:kill-ideal-restriction). We do not know whether $\kappa_D$ is nondegenerate.

Let $A^{\perp}$ be the orthogonal space of $A$ in $D$ for $\kappa_D$. It is the kernel of the linear map from $D$ to the dual space $A^{*}$ that sends $\delta$ to the functional $\kappa_D(\delta, \cdot)$ on $A$. So $\dim A^{\perp} \ge \dim D - \dim A$. An element of $A \cap A^{\perp}$ is in the radical of $\kappa_A$, so $A \cap A^{\perp} = 0$. Together, $D = A \oplus A^{\perp}$.

Both $A$ and $A^{\perp}$ are ideals of $D$, the second by @prop:kill-perp-ideal. So $[A^{\perp}, A] \subseteq A \cap A^{\perp} = 0$. Let $\delta \in A^{\perp}$. By @eq:kill-der-ad, $\operatorname{ad}(\delta x) = [\delta, \operatorname{ad} x] = 0$ for every $x \in L$. Since $\operatorname{ad}$ is injective, $\delta x = 0$ for every $x$, and $\delta = 0$. So $A^{\perp} = 0$ and $D = A$. The element $x$ with $\delta = \operatorname{ad} x$ is unique, again since $\operatorname{ad}$ is injective.
:::

::: figure fig:kill-derivations {fig=a9-kill-derivations width=0.85}
The proof of @thm:kill-derivations-inner. The large box is $\operatorname{Der} L$, split into the ideal $\operatorname{ad} L$ and its orthogonal space for the Killing form of $\operatorname{Der} L$. Every $\delta$ in the orthogonal space has $\operatorname{ad}(\delta x) = 0$ for all $x$, so that box has dimension $0$.
:::

@fig:kill-derivations shows the two ideals of the proof. @exr:kill-derivations-inner gives a second proof, which finds the element $x$ by solving linear equations.

## Examples

::: example ex:kill-der-sl3 (Two algebras of dimension 8 and 3)
For $\mathfrak{sl}_3$ the theorem gives $\dim \operatorname{Der} \mathfrak{sl}_3 = \dim \mathfrak{sl}_3 = 8$. Chapter 1 found the same number by solving a linear system for the $64$ entries of $D$. The theorem explains why the solution space is not larger.

For the Heisenberg algebra with $[x, y] = z$, the center is the line of $z$. So the inner derivations have dimension $3 - 1 = 2$. A derivation $D$ sends the center to itself, so $Dz = cz$. Write $Dx = a_{11}x + a_{21}y + b_1z$ and $Dy = a_{12}x + a_{22}y + b_2z$. The one condition is $Dz = [Dx, y] + [x, Dy] = (a_{11} + a_{22})z$. The pairs $(x, z)$ and $(y, z)$ give $0 = 0$. So the six numbers $a_{ij}$, $b_i$ are free, and $\dim \operatorname{Der} \mathfrak{n}_3 = 6$. The inner derivations are those with $a_{ij} = 0$ for all $i$ and $j$. So four dimensions of derivations are not inner, and the theorem needs its hypothesis.
:::

::: example ex:kill-find-inner (Finding the inner element)
On $\mathfrak{sl}_2$ let $D$ be the linear map with $De = -2e$, $Dh = -2f$ and $Df = 2f + h$. We look for its element $x$. Is $D$ a derivation? Write $x = \alpha e + \beta h + \gamma f$. Then
$$ [x, e] = 2\beta e - \gamma h, \qquad [x, h] = -2\alpha e + 2\gamma f, \qquad [x, f] = \alpha h - 2\beta f . $$
The equation for $De$ needs $\beta = -1$ and $\gamma = 0$. The equation for $Dh$ then needs $-2\alpha e = -2f$, which is false. So $D$ is not $\operatorname{ad} x$ for any $x$, and by the theorem $D$ is not a derivation. With $Dh = -2e$ in place of $-2f$, the value $\alpha = 1$ solves all three equations, and $D = \operatorname{ad}(e - h)$.
:::

The converse of the theorem is false. The algebra with $[x, y] = y$ is solvable, and Chapter 1 shows that all its derivations are inner.

::: check chk:kill-derivations
1. Show that $D = \operatorname{ad} h$ on $\mathfrak{sl}_2$ is diagonalizable, and find every derivation of $\mathfrak{sl}_2$ that is diagonal in the basis $e$, $h$, $f$.
2. Let $L$ be semisimple. Show that every derivation of $L$ has trace $0$.
3. Find a derivation of the abelian algebra $k^2$ that is not inner.
:::
