---
title: Kesten's criterion
---

The isoperimetric constant is an infimum over all finite sets. Now we find the same information in one operator. As in @sec:grow-harmonic let $\ell^2(G)$ be the Hilbert space of the functions $f \colon G \to \mathbb{C}$ with $\sum |f(x)|^2 < \infty$, and let
$$ (Af)(x) = \frac{1}{|S|} \sum_{s \in S} f(xs) . $$ {#eq:amen-average}
So $A$ replaces the value at $x$ by the average over the neighbours. $A$ is self-adjoint since $S$ is symmetric, and $\|A\| \leq 1$ since $A$ is an average of unitary operators. How near to $1$ is the norm? By @prop:sptr-numerical-norm it is the supremum of $|\langle Af, f \rangle|$ over all $f$ with $\|f\| = 1$, and by continuity the $f$ with finite support are enough.

For a finite nonempty set $F$ let $f = |F|^{-1/2} \, 1_F$, so $\|f\| = 1$. Then $\langle Af, f \rangle$ is $\frac{1}{|S| \, |F|}$ times the number of pairs $(x, s)$ with $x \in F$ and $xs \in F$. There are $|S| \, |F|$ pairs with $x \in F$, and by @eq:amen-count $|\partial F|$ of them have $xs \notin F$. So
$$ 1 - \langle Af, f \rangle = \frac{|\partial F|}{|S| \, |F|} . $$ {#eq:amen-indicator}
This is an exact equation. Loops from $1 \in S$ and elements of order $2$ are counted correctly on both sides. It suggests the letter
$$ \kappa = \frac{h(G, S)}{|S|} , \qquad 0 \leq \kappa \leq 1 . $$

::: theorem thm:amen-cheeger (Boundary and norm)
For each finitely generated group $G$ and each finite symmetric generating set $S$
$$ \frac{\kappa^2}{2} \leq 1 - \sqrt{1 - \kappa^2} \leq 1 - \|A\| \leq \kappa . $$ {#eq:amen-cheeger}
:::

The upper bound says that a set with a small boundary gives a function that $A$ hardly changes. For the lower bound we must find a set from a function. As in Section 7.3 we take level sets.

::: proof
*Upper bound.* By @eq:amen-indicator $\|A\| \geq 1 - |\partial F| / (|S| \, |F|)$ for each finite nonempty $F$. Take the infimum of the quotient over $F$.

*Lower bound.* Let $f$ have finite support and $\|f\| = 1$. Since $|\langle Af, f \rangle| \leq \langle A|f|, |f| \rangle$, we may assume that $f \geq 0$. Put $\theta = \langle Af, f \rangle \geq 0$, and consider the sum
$$ I = \sum_{x \in G} \sum_{s \in S} |f(xs)^2 - f(x)^2| . $$

*The sum $I$ is large.* For $t > 0$ let $F_t = \{ x : f(x)^2 > t \}$. For a pair $(x, s)$ the number $|f(xs)^2 - f(x)^2|$ is the length of the set of the $t > 0$ for which exactly one of $x$ and $xs$ is in $F_t$. For a fixed $t$ there are $2|\partial F_t|$ such pairs, since each edge is seen from both ends. Hence
$$ I = 2 \int_0^\infty |\partial F_t| \, dt \geq 2h \int_0^\infty |F_t| \, dt = 2h \sum_x f(x)^2 = 2h , \qquad h = h(G, S) . $$

*The sum $I$ is not too large.* We have $|f(xs)^2 - f(x)^2| = |f(xs) - f(x)| \cdot (f(xs) + f(x))$. Expand the squares, and use $\sum_x f(xs)^2 = 1$ for each $s$:
$$ \sum_{x, s} (f(xs) - f(x))^2 = 2|S|(1 - \theta) , \qquad \sum_{x, s} (f(xs) + f(x))^2 = 2|S|(1 + \theta) . $$
By the inequality of Cauchy and Schwarz $I \leq 2|S| \sqrt{(1 - \theta)(1 + \theta)}$.

Both estimates together give $h \leq |S| \sqrt{1 - \theta^2}$, so $\theta^2 \leq 1 - \kappa^2$. The supremum over $f$ gives $\|A\| \leq \sqrt{1 - \kappa^2}$. The first inequality in @eq:amen-cheeger holds since $(1 - \frac12\kappa^2)^2 \geq 1 - \kappa^2$.
:::

::: theorem thm:amen-kesten (Kesten's criterion)
Let $S$ be a finite symmetric generating set of $G$, and let $A$ be the averaging operator on $\ell^2(G)$. The following are equivalent:

1. $G$ is amenable;
2. $\|A\| = 1$;
3. $1$ lies in the spectrum of $A$.

This is **Kesten's criterion**.
:::

::: proof
By @thm:amen-cheeger $\|A\| = 1$ holds exactly if $\kappa = 0$, that is, if $h(G, S) = 0$. If $1 \in \sigma(A)$, then $\|A\| \geq 1$. Now let $h(G, S) = 0$. By @eq:amen-indicator the supremum of $\langle Af, f \rangle$ over the unit vectors is at least $1$, and it is at most $\|A\| \leq 1$. The supremum lies in the spectrum of a self-adjoint operator (@thm:sptr-self-adjoint), so $1 \in \sigma(A)$.
:::

In an infinite amenable group $1$ is in the spectrum but not an eigenvalue: no function of $\ell^2(G)$ is harmonic except $0$ (@lem:grow-laplacian). In a finite group the constant functions are eigenvectors.

## The norm for the free group

::: proposition prop:amen-free-norm (The norm for $F_2$)
For $F_2$ and the basis $a, b$ with $S = \{ a^{\pm 1}, b^{\pm 1} \}$ we have $\|A\| = \frac{\sqrt3}{2} = 0.8660\dots$
:::

::: proof
*Upper bound.* Here $h = 2$ and $|S| = 4$, so $\kappa = \frac12$. By @thm:amen-cheeger $\|A\| \leq \sqrt{1 - \frac14} = \frac{\sqrt3}{2}$.

*Lower bound.* For $n \geq 1$ let $f_n(x) = 3^{-|x|/2}$ for $1 \leq |x| \leq n$, and $f_n(x) = 0$ for all other $x$. There are $4 \cdot 3^{k-1}$ words of length $k$, so each $k$ from $1$ to $n$ contributes $\frac43$ to $\|f_n\|^2$, and $\|f_n\|^2 = \frac43 n$. For $\langle Af_n, f_n \rangle$ we sum over the edges between the lengths $k$ and $k + 1$ for $1 \leq k < n$. There are $4 \cdot 3^k$ of them, and each one is seen from both ends:
$$ \langle Af_n, f_n \rangle = \frac14 \cdot 2 \sum_{k=1}^{n-1} 4 \cdot 3^k \cdot 3^{-k/2} \cdot 3^{-(k+1)/2} = \frac{2}{\sqrt3}(n - 1) . $$
So $\|A\| \geq \frac{2}{\sqrt3}(n - 1) \cdot \frac{3}{4n} = \frac{\sqrt3}{2} \big( 1 - \frac1n \big)$ for each $n$.
:::

The free group shows that the bound $\|A\| \leq \sqrt{1 - \kappa^2}$ cannot be better in general. The numbers in @eq:amen-cheeger are $0.125 \leq 0.1340 \leq 0.1340 \leq 0.5$.

*A second proof of the upper bound.* Let $q(x) = 3^{-|x|/2}$ on all of $F_2$ (@fig:amen-radial). A vertex $x \neq 1$ has one neighbour that is shorter and three that are longer, so
$$ (Aq)(x) = \tfrac14 \big( \sqrt3 + 3 \cdot \tfrac{1}{\sqrt3} \big) q(x) = \tfrac{\sqrt3}{2} \, q(x) . $$
The vertex $1$ has four longer neighbours, and $(Aq)(1) = \frac{1}{\sqrt3} \leq \frac{\sqrt3}{2}$. So $q$ is a positive function with $Aq \leq \frac{\sqrt3}{2} q$ everywhere. By the test of Schur (@prop:bop-schur) this gives $\|A\| \leq \frac{\sqrt3}{2}$. The function $q$ is not in $\ell^2(F_2)$, and the functions $f_n$ are finite pieces of it.

::: figure fig:amen-radial {fig=g17-amen-radial width=0.8}
The function $q(x) = 3^{-|x|/2}$ on the tree. The area of a disc is proportional to $q(x)^2 = 3^{-|x|}$. All words of one length $k \geq 1$ together have the area $\frac43$ of the disc at $1$, so the sum over all lengths is infinite.
:::

::: check chk:amen-kesten
1. Compute all numbers in @eq:amen-cheeger for a group with two elements, once with $S = \{ s \}$ and once with $S = \{ 1, s \}$. Is $-1$ in the spectrum in the first case?
2. Let $F_m$ have a basis with $m$ elements. Compute $\kappa$ and the upper bound of $\|A\|$ from the theorem.
3. Why is $1_G$ not allowed as a function $f$ for an infinite $G$?
:::
