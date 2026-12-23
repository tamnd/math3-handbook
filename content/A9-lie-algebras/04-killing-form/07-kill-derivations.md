---
title: Derivations
---

A derivation of $L$ is a linear map $D \colon L \to L$ with $D[x, y] = [Dx, y] + [x, Dy]$, and the derivations form the Lie algebra $\operatorname{Der} L \subseteq \mathfrak{gl}(L)$ (@prop:lalg-der-subalgebra). Each $\operatorname{ad} x$ is a derivation by the Jacobi identity, and these are the inner ones. We keep $k \subseteq \mathbb{C}$.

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
Write $D = \operatorname{Der} L$ and $A = \operatorname{ad} L$. The algebra $A$ is isomorphic to $L$, so it is semisimple, and its Killing form $\kappa_A$ is nondegenerate by @thm:kill-cartan-semisimple. Since $A$ is an ideal of $D$, $\kappa_A$ is the restriction of $\kappa_D$ to $A$ (@prop:kill-ideal-restriction).

Let $A^{\perp}$ be the orthogonal space of $A$ in $D$ for $\kappa_D$. It is the kernel of the linear map from $D$ to the dual space $A^{*}$ that sends $\delta$ to the functional $\kappa_D(\delta, \cdot)$ on $A$. So $\dim A^{\perp} \ge \dim D - \dim A$. An element of $A \cap A^{\perp}$ is in the radical of $\kappa_A$, so $A \cap A^{\perp} = 0$. Together, $D = A \oplus A^{\perp}$.

Both $A$ and $A^{\perp}$ are ideals of $D$, the second by @prop:kill-perp-ideal. So $[A^{\perp}, A] \subseteq A \cap A^{\perp} = 0$. Let $\delta \in A^{\perp}$. By @eq:kill-der-ad, $\operatorname{ad}(\delta x) = [\delta, \operatorname{ad} x] = 0$ for every $x \in L$. Since $\operatorname{ad}$ is injective, $\delta x = 0$ for every $x$, and $\delta = 0$. So $A^{\perp} = 0$ and $D = A$. So each derivation is $\operatorname{ad} x$ for some $x$, and $x$ is unique, since $\operatorname{ad}$ is injective.
:::

::: lean thm:kill-derivations-inner
:::

@fig:kill-derivations shows the two ideals of the proof, and @exr:kill-derivations-inner gives a second proof.

::: figure fig:kill-derivations {fig=a9-kill-derivations width=0.95}
The proof of @thm:kill-derivations-inner. The large box is $\operatorname{Der} L$, split into the ideal $\operatorname{ad} L$ and its orthogonal space for the Killing form of $\operatorname{Der} L$. Every $\delta$ in the orthogonal space has $\operatorname{ad}(\delta x) = 0$ for all $x$, so that box has dimension $0$.
:::

## Examples

::: example ex:kill-der-sl3 (Two algebras of dimension 8 and 3)
For $\mathfrak{sl}_3$ the theorem gives $\dim \operatorname{Der} \mathfrak{sl}_3 = \dim \mathfrak{sl}_3 = 8$. @alg:lalg-derivations finds the same number by solving a linear system for the $64$ entries of $D$.

For the Heisenberg algebra with $[x, y] = z$, the center is the line of $z$. So the inner derivations have dimension $3 - 1 = 2$. A derivation $D$ sends the center to itself, so $Dz = cz$. Write $Dx = a_{11}x + a_{21}y + b_1z$ and $Dy = a_{12}x + a_{22}y + b_2z$. The one condition is $Dz = [Dx, y] + [x, Dy] = (a_{11} + a_{22})z$. The pairs $(x, z)$ and $(y, z)$ give $0 = 0$. So the six numbers $a_{ij}$, $b_i$ are free, and $\dim \operatorname{Der} \mathfrak{n}_3 = 6$. The inner derivations are those with $a_{ij} = 0$ for all $i$ and $j$. So $\operatorname{Der} \mathfrak{n}_3$ is larger than $\operatorname{ad} \mathfrak{n}_3$, and the theorem needs its hypothesis.
:::

The converse of the theorem is false. The algebra with $[x, y] = y$ is solvable, and all its derivations are inner (@exr:lalg-der-two).

::: check chk:kill-derivations
1. Show that $D = \operatorname{ad} h$ on $\mathfrak{sl}_2$ is diagonalizable, and find every derivation of $\mathfrak{sl}_2$ that is diagonal in the basis $e$, $h$, $f$.
2. Let $L$ be semisimple. Show that every derivation of $L$ has trace $0$.
3. Find a derivation of the abelian algebra $k^2$ that is not inner.
:::
