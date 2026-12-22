---
title: The torus again
---

Chapter 5 described the principal divisors on a torus with the group law. This section says the same with integrals of $dz$. In this form the statement makes sense on every compact surface.

## Points as integrals

Let $\Lambda \subset \mathbb{C}$ be a lattice and $X = \mathbb{C}/\Lambda$. Fix a base point $p_0 = [z_0]$. Let $\gamma$ be a path from $p_0$ to a point $p$. Its lift to $\mathbb{C}$ that starts at $z_0$ ends at some $z$ with $[z] = p$, and $\int_\gamma dz = z - z_0$. Another path from $p_0$ to $p$ gives a lift with another end, and the ends differ by an element of $\Lambda$. So the class
$$ A(p) = \int_{p_0}^p dz \bmod \Lambda $$ {#eq:ajac-torus-map}
does not depend on the path, and $A(p) = p - p_0$ in the group $\mathbb{C}/\Lambda$. With $p_0 = [0]$ the map $A$ is the identity of $X$.

Now let $D = \sum_i n_i [a_i]$ be a divisor of degree $0$ on $X$. By @prop:divl-torus-classes it is principal exactly when $\sum_i n_i a_i = 0$ in $\mathbb{C}/\Lambda$. By @eq:ajac-torus-map this says
$$ \sum_i n_i \int_{p_0}^{[a_i]} dz \in \Lambda . $$ {#eq:ajac-torus-abel}
The base point does not matter, since $\sum_i n_i = 0$. The set $\Lambda$ is also a set of integrals: it is the set of the periods of $dz$ along closed paths (@ex:sdf-torus-periods). So @eq:ajac-torus-abel speaks only about the holomorphic differential $dz$ and its integrals.

## The question in genus $g$

Let $X$ be a compact Riemann surface of genus $g$, and let $\omega_1, \dots, \omega_g$ be a basis of $\Omega(X)$ (@thm:hodg-dimension). For a path $\gamma$ we take the vector
$$ \Big( \int_\gamma \omega_1 , \ \dots , \ \int_\gamma \omega_g \Big) \in \mathbb{C}^g . $$ {#eq:ajac-vector}
Two paths with the same ends give vectors that differ by the vector of a closed path. By @thm:sdf-period-map the vector of a closed path depends only on its class in $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$. So three questions arise.

1. Do the vectors of the closed paths form a lattice in $\mathbb{C}^g = \mathbb{R}^{2g}$? Sections 7.2 to 7.4 show this.
2. Let $D$ be a divisor of degree $0$. Is it principal exactly when the corresponding sum of vectors is in this lattice? This is Abel's theorem in Section 7.5.
3. Is each vector in $\mathbb{C}^g$, modulo the lattice, the vector of a divisor of degree $0$? This is Jacobi's inversion problem, and Section 7.6 solves it.

For $g = 0$ there is no differential, $\mathbb{C}^0$ is a point, and all conditions are empty. On $\mathbb{P}^1$ each divisor of degree $0$ is principal (@prop:divl-sphere-classes), as the second question predicts.

::: example ex:ajac-half-periods (Half periods on $y^2 = x^5 - 1$)
Let $X$ be the surface $y^2 = x^5 - 1$ of genus $2$, with $\omega_1 = dx/y$ and $\omega_2 = x \, dx/y$. Let $\zeta = e^{2 \pi i/5}$ and let $p = (1, 0)$ and $q = (\zeta, 0)$ be two ramification points. Lift the segment from $1$ to $\zeta$ to a path $\gamma$ on $X$ from $p$ to $q$. The other lift of the segment is $\sigma \circ \gamma$ with $\sigma(x, y) = (x, -y)$. Since $\sigma^* \omega_j = - \omega_j$, we have $\int_{\sigma \circ \gamma} \omega_j = - \int_\gamma \omega_j$. So the closed path that follows $\gamma$ and returns along $\sigma \circ \gamma$ has the integral $2 \int_\gamma \omega_j$, for both $j$ at once. This fits the second question: the divisor $2q - 2p$ is the divisor of the function $(x - \zeta)/(x - 1)$, and its vector $2 \int_\gamma$ is a vector of periods. The divisor $q - p$ has degree $0$ too, but it is not principal, since a function with one simple pole exists only on $\mathbb{P}^1$ (@cor:brc-simple-pole).
:::

The example shows that both sides of the second question can be computed. It also shows closed paths on a hyperelliptic surface that lie over a segment between two branch points. The next section uses them to build a basis of $H_1(X, \mathbb{Z})$.

::: check chk:ajac-torus
1. Let $\Lambda = \mathbb{Z} + i \mathbb{Z}$ and $D = [\frac{1}{2}] + [\frac{i}{2}] - 2 [a]$. For which $a$ is $D$ principal?
2. Why does the sum in @eq:ajac-torus-abel not depend on $p_0$? What changes for a divisor of degree $1$?
3. For the points of @ex:ajac-half-periods, find a function with the divisor $5q - 5p$, or show that there is none.
:::
