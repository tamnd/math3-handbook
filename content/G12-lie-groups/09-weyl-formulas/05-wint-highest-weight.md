---
title: The theorem of the highest weight
---

Each irreducible representation has a highest weight. Which weights occur, and does the highest weight determine the representation?

## The list of the irreducible representations

::: theorem thm:wint-highest-weight (Theorem of the highest weight)
Let $G$ be a compact connected Lie group with a maximal torus $T$, and fix the positive roots. The map that takes $V$ to its highest weight is a bijection from the set $\widehat G$ of the irreducible representations, up to isomorphism, to the set of the dominant weights in $X^*(T)$.
:::

We write $V(\lambda)$ for the representation with the highest weight $\lambda$, and $\chi_\lambda$ for its character.

::: proof
*Different representations have different weights.* The highest weight $\lambda$ determines $\chi_V$ on the regular elements of $T$ (@thm:wint-character-formula). These are dense in $T$, because their complement is closed and has measure $0$, and $\chi_V$ is continuous. So $\lambda$ determines $\chi_V$ on $T$ and on $G$, and hence $V$ (@cor:pewe-characters).

*Each dominant weight occurs.* Suppose that a dominant $\lambda \in X^*(T)$ is not the highest weight of any $V \in \widehat G$. We look for a class function that contradicts @cor:pewe-class-functions.

For a class function $F \in L^2(G)$ let
$$ \Lambda(F) = \frac{1}{|W|}\int_T F|_T\,A_\rho\,\overline{A_{\lambda + \rho}} \, dt . $$ {#eq:wint-functional}
By @eq:wint-class and @eq:wint-a-rho the mean of $|F|_T A_\rho|^2$ over $T$ is $|W|\,\lVert F \rVert^2$. So by the Cauchy-Schwarz inequality $|\Lambda(F)| \le \lVert F \rVert$, and $\Lambda$ is continuous on the class functions in $L^2(G)$. Let $V \in \widehat G$ have the highest weight $\mu$. Then $\chi_VA_\rho = A_{\mu + \rho}$ and $\mu \ne \lambda$, so $\Lambda(\chi_V) = 0$ by @lem:wint-alternating. By @cor:pewe-class-functions each class function $F \in L^2(G)$ is the sum of a series of multiples of the $\chi_V$. So $\Lambda(F) = 0$ for all $F$.

Now consider the sum over the orbit
$$ S_\lambda = \sum_{u \in W} e^{u\lambda} . $$ {#eq:wint-orbit-sum}
It is a continuous function on $T$ that $W$ keeps. By @cor:mtor-classes it is a continuous function on the space of the conjugacy classes, so it extends to a continuous class function $F$ on $G$. The function $S_\lambda A_\rho$ is alternating with whole coefficients. We find the coefficient of $e^{\lambda + \rho}$. A product $e^{u\lambda}e^{w\rho}$ gives this term if $u\lambda = \lambda + (\rho - w\rho) \ge \lambda$. But $u\lambda \le \lambda$. So $u\lambda = \lambda$ and $w = e$. The coefficient is the number $k$ of the $u \in W$ with $u\lambda = \lambda$, and $k \ge 1$. By @lem:wint-alternating $\Lambda(F) = k \ne 0$. This is a contradiction.
:::

The proof does not build $V(\lambda)$. It shows that the characters would not be a complete system without it. Two sections below we find the space for $U(n)$, and Section 9.8 finds it as a space of functions on $G$. As a side result, each quotient $A_{\lambda + \rho}/A_\rho$ with a dominant $\lambda \in X^*(T)$ is a finite sum with whole coefficients $\ge 0$. The formula does not show this directly.

::: example ex:wint-lists (The lists for some groups)
- *A torus.* Each $\lambda \in X^*(T)$ is dominant, and $V(\lambda)$ has the dimension $1$.
- *$SU(2)$.* The dominant weights are the $m\frac\alpha2$ with $m \ge 0$, and $V(m\frac\alpha2) = V_m$. This is the list of @thm:sutw-irreducible and @thm:sutw-complete.
- *$SO(3)$.* The dominant weights are the $l\alpha$ with $l \ge 0$. These are the $V_m$ with an even $m = 2l$.
- *$SU(3)$.* There is one representation $V(a, b)$ for each pair of integers $a, b \ge 0$, with the highest weight $a\omega_1 + b\omega_2$.
- *$U(n)$.* There is one representation for each sequence of integers $\lambda_1 \ge \dots \ge \lambda_n$. The sequence $(1, \dots, 1)$ belongs to the determinant, and $(-1, \dots, -1)$ to its inverse.
:::

Let $G$ be semisimple. The derivative of $V(\lambda)$ is an irreducible module of the complex Lie algebra $\mathfrak{g}_{\mathbb{C}}$ with the same weights. So it is the module $L(\lambda)$ of A9. The algebra $\mathfrak{g}_{\mathbb{C}}$ has one irreducible module of finite dimension for each dominant weight of $P$. The group keeps only those in $X^*(T)$. For example, the irreducible modules of $\mathfrak{sl}(2, \mathbb{C})$ of even dimension do not come from $SO(3)$. By @prop:wint-lattices the set $X^*(T)$ has a finite index in $P$. Chapter 10 shows that this index is the order of the fundamental group of $G$.

## The weights of $V(\lambda)$

All weights $\mu$ of $V(\lambda)$ satisfy $\mu \le \lambda$. The set of the weights is invariant under $W$, and so $w\mu \le \lambda$ for all $w$. For $SU(3)$ this puts the weights into a hexagon or a triangle whose corners are the points $w\lambda$ (@fig:wint-weights).

::: figure fig:wint-weights {fig=g12-wint-weights width=1.0}
The weights of the representations $V(1, 1)$, $V(3, 0)$ and $V(2, 2)$ of $SU(3)$, which have the dimensions $8$, $10$ and $27$. The numbers are the multiplicities. In a hexagon they grow by $1$ from one layer to the next until the layer is a triangle or a point.
:::

The highest weight tells us at once how the parts of a product fit together. If $\mu$ is a maximal weight of a representation $U$, not necessarily irreducible, then $V(\mu)$ is contained in $U$: some irreducible part has the weight $\mu$, and its highest weight cannot be larger. For example, $V(\lambda) \otimes V(\mu)$ contains $V(\lambda + \mu)$. The dual of $V(\lambda)$ has the weights $-\mu$ for the weights $\mu$ of $V(\lambda)$. Its highest weight is the dominant element of the orbit of $-\lambda$. For $U(n)$ this is $(-\lambda_n, \dots, -\lambda_1)$, and $V(a, b)^* \cong V(b, a)$ for $SU(3)$.

::: pitfall pit:wint-integral (Integral for the algebra or for the group)
A dominant weight in $P$ is not enough. Let $G = SO(3)$ and $\lambda = \frac\alpha2$. Then $A_{\lambda + \rho}/A_\rho = e^{i\theta/2} + e^{-i\theta/2}$ is a good function on $\mathfrak{t}$, but it is not a function on $T$: it changes its sign when $\theta$ grows by $2\pi$. Check that $\lambda$ has integer values on $X_*(T)$ and not only on the coroots.
:::

::: check chk:wint-highest-weight
1. Which $V(\lambda)$ of $U(n)$ have the dimension $1$?
2. Show that $\Lambda^2\mathbb{C}^4$ is isomorphic to its dual as a representation of $SU(4)$.
3. Which irreducible representation of $SU(3)$ has the highest weight $\rho$? What is its zero weight space?
:::
