---
title: Solutions
---

## Check yourself

::: answer chk:wint-opening
1. For $n = 1$ the trace has the absolute value $1$, so all means are $1$.
2. $\mathbb{C}^n$ is irreducible under $U(n)$. So one $m_V$ is $1$ and the others are $0$, and $M_1(n) = 1$.
3. Let $c \in U(1)$. The Haar measure is invariant under $g \mapsto cg$. So the mean $m$ of $(\operatorname{tr} g)^k$ satisfies $m = c^km$ for all $c$. For $k = 1$ and $k = 2$ this gives $m = 0$.
:::

::: answer chk:wint-integration
1. $J = |e^{i\theta_1} - e^{i\theta_2}|^2\,|e^{i\theta_1} - e^{i\theta_3}|^2\,|e^{i\theta_2} - e^{i\theta_3}|^2$. The condition on the sum of the angles changes only the torus.
2. We have $|\operatorname{tr} g|^2 = 2 + 2\cos\psi$. Write $c = \cos\psi$. The mean is the mean of $4(1 + c)^2(1 - c) = 4(1 + c - c^2 - c^3)$ over the circle, which is $4(1 - \frac12) = 2$.
3. Then $G/T$ is a point, $|W| = 1$, and the product is empty. The formula says $\int_G f = \int_T f$.
:::

::: answer chk:wint-weights
1. The products $e_ie_j$ with $i \le j$ have the weights $\theta_i + \theta_j$. All six are different. The largest one is $2\theta_1$.
2. For $U(2)$ we have $\rho = \frac12(\theta_1 - \theta_2)$, which is not in $X^*(T)$. For $U(3)$ we have $\rho = \theta_1 - \theta_3 \in X^*(T)$.
3. The center consists of the $cI$ with $c^3 = 1$. There $e^{\omega_1} = c$ and $e^{\omega_2} = c^2 = c^{-1}$. So the condition is $c^{a - b} = 1$, which means that $a - b$ is divisible by $3$. These are the weights in $\mathbb{Z}\Phi$.
:::

::: answer chk:wint-character
1. We have $e^{\alpha/2}(d(t)) = e^{it}$. So $\chi_V = \dfrac{e^{i(m+1)t} - e^{-i(m+1)t}}{e^{it} - e^{-it}} = e^{imt} + e^{i(m-2)t} + \dots + e^{-imt}$.
2. $V$ is a sum of irreducible representations, and each part with the highest weight $\lambda$ contributes $A_{\lambda + \rho}$. So $c_\nu$ is the multiplicity of the representation with the highest weight $\nu - \rho$.
3. No. The product with $A_\rho$ is $A_{\theta_1 + \rho} - A_\rho$, and a multiplicity cannot be $-1$. The function is the difference of two characters.
:::

::: answer chk:wint-highest-weight
1. If $d_V = 1$, then the only weight $\lambda$ is invariant under $W$. So all $\lambda_j$ are equal, and $V(\lambda)$ is a power of the determinant. Conversely, these powers have the dimension $1$.
2. The weights are the $\theta_i + \theta_j$ with $i < j$, each once. On $SU(4)$ we have $\theta_1 + \theta_2 + \theta_3 + \theta_4 = 0$, so $-(\theta_i + \theta_j) = \theta_k + \theta_l$ with the two other indices. The dual has the same weights, so the two representations are isomorphic.
3. $\rho = \alpha_1 + \alpha_2$ is the largest root, so this is $V(1, 1) = \mathfrak{g}_{\mathbb{C}}$ with $\operatorname{Ad}$. The zero weight space is $\mathfrak{t}_{\mathbb{C}}$, of the dimension $2$.
:::

::: answer chk:wint-dimension
1. For $\lambda = \rho$ each factor is $(2\rho, \alpha)/(\rho, \alpha) = 2$.
2. Both are $8$. The formula contains only differences of the $\lambda_j$, and $V(5, 4, 3) = V(2, 1, 0) \otimes \det^3$.
3. Take $(\alpha, \alpha) = 1$. Then $(\rho, \alpha) = \frac12$ and $(\lambda + \rho, \alpha) = \frac{m + 1}2$. With $t = \frac s4$ we get $\frac{\sin(m+1)t}{\sin t}$. For a torus of dimension $1$ the curve is the whole torus, so this is the whole character.
:::

::: answer chk:wint-unitary
1. The second row $(p, q)$ satisfies $1 \ge p \ge 0 \ge q \ge -1$. This gives $V(1, 0)$, $V(1, -1)$, $V(0, 0)$ and $V(0, -1)$ with the dimensions $2, 3, 1, 2$. As $V(1, 0, -1) = V(2, 1, 0) \otimes \det^{-1}$, all entries of the patterns are smaller by $1$.
2. The second row is $(1, 1, 0)$ or $(1, 0, 0)$. Each of them has $3$ patterns, so there are $6$. The representation is $\Lambda^2\mathbb{C}^4$, which has the highest weight $\theta_1 + \theta_2$ and the dimension $6$.
3. The dominant weights with $|\lambda| = 3$ and $\lambda_2 \ge 0$ are $(3, 0)$ with $f = 1$ and $(2, 1)$ with $f = 2$. So $M_3(2) = 1 + 4 = 5$.
:::

::: answer chk:wint-laplacian
1. $\lambda = l\alpha$ and $\rho = \frac\alpha2$ give $c_\lambda = (l + \frac12)^2 - \frac14 = l(l + 1)$ with the multiplicity $(2l + 1)^2$.
2. $\Gamma(0) \cong V(0)$ has the dimension $1$. It contains the constants, so it consists of the constants.
3. The vectors $X_k/\sqrt s$ are an orthonormal basis for the new scalar product. So $\Omega$ and all $c_\lambda$ are divided by $s$.
:::

::: answer chk:wint-computing
1. The table $n$ has the value $1$ at $m\frac\alpha2$ and $-1$ at $-(m + 2)\frac\alpha2$. The sums along the line are $1$ at $m\frac\alpha2, (m - 2)\frac\alpha2, \dots, -m\frac\alpha2$, and then $0$.
2. The weights of $V(1, 0)$ are $(1, 0)$, $(-1, 1)$ and $(0, -1)$ in the coordinates of the program. With $\mu + \rho = (2, 1)$ we get $x = (3, 1)$, $(1, 2)$ and $(2, 0)$. The last one gives nothing. The parts are $V(2, 0)$ and $V(0, 1)$.
3. The loop runs through the weights of the first factor, so a small table is faster. The result does not depend on the order of the factors.
:::

## Exercises

::: solution exr:wint-so3-means
By @ex:wint-so3 the mean of a class function is $\frac1\pi\int_0^\pi f(R(\theta))(1 - \cos\theta) \, d\theta$, and $\operatorname{tr} R(\theta) = 1 + 2c$ with $c = \cos\theta$. The means of $c$, $c^2$, $c^3$, $c^4$ over $[0, \pi]$ are $0$, $\frac12$, $0$, $\frac38$. So
$$ (1 + 2c)(1 - c) = 1 + c - 2c^2 , \quad (1 + 2c)^2(1 - c) = 1 + 3c - 4c^3 , \quad (1 + 2c)^3(1 - c) = 1 + 5c + 6c^2 - 4c^3 - 8c^4 $$
have the means $0$, $1$ and $1 + 3 - 3 = 1$. By @cor:pewe-characters the mean of $(\operatorname{tr} g)^k$ is the multiplicity of the trivial representation in $(\mathbb{C}^3)^{\otimes k}$. For $k = 2$ the invariant element is the scalar product, and for $k = 3$ it is the determinant.
:::

::: solution exr:wint-torus
Here $W$ is trivial, $\Phi$ is empty and $\rho = 0$. So $A_\nu = e^\nu$, and the character formula says $\chi_V = e^\lambda$. Each $\lambda \in X^*(T)$ is dominant, so the irreducible representations are the homomorphisms $e^\lambda \colon T \to U(1)$, one for each $\lambda \in X^*(T)$. The dimension is the empty product $1$.
:::

::: solution exr:wint-su3-dimensions
By @eq:wint-su3-dimension: $\frac12 \cdot 4 \cdot 1 \cdot 5 = 10$, $\frac12 \cdot 3 \cdot 2 \cdot 5 = 15$ and $\frac12 \cdot 3 \cdot 3 \cdot 6 = 27$.
:::

::: solution exr:wint-dominant-lists
*$SO(3)$.* $\lambda = l\alpha$ with integers $l \ge 0$ (@ex:wint-lattices), and $\dim = (l + \frac12)/\frac12 = 2l + 1$.

*$SO(4)$.* The positive roots are $\theta_1 - \theta_2$ and $\theta_1 + \theta_2$ (@prop:mtor-classical), and $X^*(T)$ consists of the $m_1\theta_1 + m_2\theta_2$ with $m_1, m_2 \in \mathbb{Z}$. The values on the two coroots are $m_1 - m_2$ and $m_1 + m_2$. So the condition is $m_1 \ge |m_2|$, and $\dim = (m_1 - m_2 + 1)(m_1 + m_2 + 1)$, because $\rho = \theta_1$ has the values $1$ and $1$.

*$U(2)$.* The integers $m_1 \ge m_2$, with $\dim = m_1 - m_2 + 1$.
:::

::: solution exr:wint-fourth-moment
Use @eq:wint-paths for $k = 2$. For $n \ge 2$ the weights are $(2, 0, \dots)$ and $(1, 1, 0, \dots)$, each with $f^\lambda = 1$. So the mean is $2$. For $n = 1$ there is only $(2)$, and the mean is $1$. This agrees with @exr:lhaa-unitary-moments.

Let $n \ge 2$. For $\lambda = 2\theta_1$ only the pairs $(1, k)$ in @eq:wint-un-dimension give factors other than $1$, and $\dim V(\lambda) = \prod_{k=2}^n \frac{k + 1}{k - 1} = \frac{n(n + 1)}2$. This is $\dim S^2\mathbb{C}^n$. For $\lambda = \theta_1 + \theta_2$ the pairs $(1, k)$ and $(2, k)$ with $k \ge 3$ give
$$ \prod_{k=3}^n \frac{k}{k - 1} \cdot \prod_{k=3}^n \frac{k - 1}{k - 2} = \frac n2\,(n - 1) = \dim\Lambda^2\mathbb{C}^n . $$
The two spaces have the maximal weights $2\theta_1$ and $\theta_1 + \theta_2$. So they contain $V(2\theta_1)$ and $V(\theta_1 + \theta_2)$, and by the dimensions they are equal to them.
:::

::: solution exr:wint-angle-densities
*$Sp(1)$* is isomorphic to $SU(2)$, and @ex:wint-so3 gives $\frac2\pi\sin^2t$ on $[0, \pi]$. *$SO(3)$* is in the same example: $\frac1\pi(1 - \cos\theta)$ on $[0, \pi]$.

*$SO(4)$.* The positive roots are $\theta_1 \pm \theta_2$, and $|1 - e^{-ix}|^2 = 4\sin^2\frac x2$. So
$$ J = 16\sin^2\tfrac{\theta_1 - \theta_2}2\,\sin^2\tfrac{\theta_1 + \theta_2}2 = 4(\cos\theta_1 - \cos\theta_2)^2 . $$
The Weyl group has $4$ elements. So the density on $(-\pi, \pi]^2$ is $\frac14 \cdot \frac{1}{4\pi^2}J = \frac{1}{4\pi^2}(\cos\theta_1 - \cos\theta_2)^2$. Here the pair of angles is chosen at random in its orbit under $W$. As a test, the mean of $(\cos\theta_1 - \cos\theta_2)^2$ over the torus is $\frac12 + \frac12 = 1$.
:::

::: solution exr:wint-eight-eight
The weights $\nu$ of $V(1, 1)$ are $(2, -1)$, $(-1, 2)$, $(1, 1)$, their negatives, and $(0, 0)$ twice. We add $\mu + \rho = (2, 2)$ and get
$$ (4, 1), \; (1, 4), \; (3, 3), \; (0, 3), \; (3, 0), \; (1, 1), \; (2, 2) \text{ twice} . $$
Two of them have a coordinate $0$ and give nothing. After the subtraction of $\rho = (1, 1)$ the parts are $V(3, 0)$, $V(0, 3)$, $V(2, 2)$, $V(0, 0)$ and twice $V(1, 1)$. The dimensions are $10 + 10 + 27 + 1 + 8 + 8 = 64$.
:::

::: solution exr:wint-powers
Let $e_1, \dots, e_n$ be the standard basis.

*$\Lambda^k\mathbb{C}^n$ with $1 \le k \le n$.* The products $e_{i_1} \wedge \dots \wedge e_{i_k}$ have the weights $\theta_{i_1} + \dots + \theta_{i_k}$ with different indices, each once. The group $S_n$ permutes them transitively, so only one of them is dominant, $\theta_1 + \dots + \theta_k$. Each irreducible part has a dominant weight. This weight occurs only once, so there is only one part.

*$S^k\mathbb{C}^n$.* The monomials of degree $k$ in the $e_i$ have the weights $m_1\theta_1 + \dots + m_n\theta_n$ with $m_i \ge 0$ and $m_1 + \dots + m_n = k$, each once. The maximal one is $k\theta_1$. So $S^k\mathbb{C}^n$ contains $V(k\theta_1)$. In a pattern with the top row $(k, 0, \dots, 0)$ each row is $(p, 0, \dots, 0)$, and the first entries satisfy $k \ge p_{n-1} \ge \dots \ge p_1 \ge 0$. The differences of neighbors are $n$ numbers $\ge 0$ with the sum $k$. So there are $\binom{n + k - 1}k$ patterns. This is the number of the monomials, so $S^k\mathbb{C}^n = V(k\theta_1)$.
:::

::: solution exr:wint-sp2
By @prop:mtor-classical the positive roots are $\theta_1 - \theta_2$, $\theta_1 + \theta_2$, $2\theta_1$ and $2\theta_2$. Half of the sum is $\rho = 2\theta_1 + \theta_2$. We use the scalar product with the orthonormal basis $\theta_1, \theta_2$, which $W$ keeps. For $\lambda + \rho = (\lambda_1 + 2, \lambda_2 + 1)$ the four quotients are
$$ \frac{\lambda_1 - \lambda_2 + 1}1 , \quad \frac{\lambda_1 + \lambda_2 + 3}3 , \quad \frac{\lambda_1 + 2}2 , \quad \frac{\lambda_2 + 1}1 . $$
The product is the formula. It gives $4$ for $(1, 0)$, $5$ for $(1, 1)$, $10$ for $(2, 0)$, $14$ for $(2, 2)$ and $16$ for $(2, 1)$. The first one is $\mathbb{C}^4 = \mathbb{H}^2$, and the one of dimension $10$ is $\mathfrak{g}_{\mathbb{C}}$, whose largest root is $2\theta_1$.
:::

::: solution exr:wint-so5-so4
The groups have the same maximal torus. For $SO(5)$ the positive roots are $\theta_1 \pm \theta_2$, $\theta_1$ and $\theta_2$, and $\rho = \frac12(3\theta_1 + \theta_2)$. The dimension formula gives $\frac21 \cdot \frac32 \cdot \frac53 \cdot 1 = 5$ for $\lambda = \theta_1$ and $1 \cdot \frac42 \cdot \frac53 \cdot 3 = 10$ for $\theta_1 + \theta_2$. These are the maximal weights of $\mathbb{C}^5$ and $\Lambda^2\mathbb{C}^5$, so $\mathbb{C}^5 = V(\theta_1)$ and $\Lambda^2\mathbb{C}^5 = V(\theta_1 + \theta_2)$.

Under $SO(4)$ we have $\mathbb{C}^5 = \mathbb{C}^4 \oplus \mathbb{C}$, so $5 = 4 + 1$. Moreover $\Lambda^2(\mathbb{C}^4 \oplus \mathbb{C}) = \Lambda^2\mathbb{C}^4 \oplus \mathbb{C}^4$. The weights of $\Lambda^2\mathbb{C}^4$ are $\pm\theta_1 \pm \theta_2$ and twice $0$. For $SO(4)$ both $\theta_1 + \theta_2$ and $\theta_1 - \theta_2$ are maximal weights, and by @exr:wint-dominant-lists both representations have the dimension $3$. So $10 = 3 + 3 + 4$.
:::

::: solution exr:wint-zero-weight
Let $\lambda = (a + b, b, 0)$, a weight of $U(3)$. On $SU(3)$ it is $a\omega_1 + b\omega_2$. A weight $\mu$ of $U(3)$ is $0$ on the torus of $SU(3)$ exactly if $\mu = (m, m, m)$, and then $3m = |\lambda| = a + 2b$. So the multiplicity is $0$ if $a - b$ is not divisible by $3$.

Now let $m = \frac13(a + 2b)$ be an integer, and first let $a \ge b$. We count the patterns with the rows $(a + b, b, 0)$, $(p, q)$, $(m)$ and $p + q = 2m$. The conditions are $a + b \ge p \ge b \ge q \ge 0$ and $p \ge m \ge q$. With $p = 2m - q$ all of them follow from $0 \le q \le b$: we have $q \le b \le m$, so $p \ge m \ge b$, and $p \le 2m \le a + b$, because $a + b - 2m = \frac13(a - b) \ge 0$. So there are $b + 1$ patterns. The dual of $V(a, b)$ is $V(b, a)$, and the weight $0$ has the same multiplicity there. So in general the multiplicity is $\min(a, b) + 1$.
:::

::: solution exr:wint-quotient-group
A representation of $G/Z$ is the same as a representation of $G$ on which $Z$ acts as the identity, with the same invariant subspaces. By Schur's lemma $z \in Z$ acts on $V(\lambda)$ by a number. By @cor:mtor-center $Z \subseteq T$, and on a vector of the weight $\lambda$ the number is $e^\lambda(z)$. So the condition is $e^\lambda = 1$ on $Z$. For the center of $SU(3)$ this is the third question of the check of Section 9.3: $a - b$ is divisible by $3$. The smallest examples have the dimensions $1$, $8$, $10$, $10$ and $27$.
:::

::: solution exr:wint-cartan-product
*Part 1.* The weights of the product are the sums $\kappa + \kappa'$ of a weight $\kappa \le \lambda$ and a weight $\kappa' \le \mu$. So all of them are $\le \lambda + \mu$, and $\lambda + \mu$ occurs only for $\kappa = \lambda$ and $\kappa' = \mu$, with the multiplicity $1 \cdot 1$. The highest weight $\nu$ of a part is a weight of the product, so $\nu \le \lambda + \mu$. The vector of the weight $\lambda + \mu$ lies in one part. The highest weight of this part is $\ge \lambda + \mu$, so it is $\lambda + \mu$. Each part $V(\lambda + \mu)$ uses this weight, so there is only one.

*Part 2.* The multiplicity of the trivial representation is $\int \chi_\lambda\chi_\mu \, dg = \int \overline{\chi_{V(\lambda)^*}}\,\chi_\mu \, dg$. By @cor:pewe-characters it is $1$ if $V(\mu) \cong V(\lambda)^*$, and $0$ otherwise. By Section 9.5 the first case means that $\mu$ is the dominant element of the orbit of $-\lambda$.
:::

::: solution exr:wint-multiplicity
Write $m(\kappa) = \dim V(\lambda)_\kappa$. The function $\chi_\lambda A_{\mu + \rho} = \sum_\nu n_\nu A_{\nu + \rho}$ is alternating, and by @lem:wint-alternating $n_\nu$ is its coefficient at $e^{\nu + \rho}$. The product is $\sum_{w, \kappa} \det(w)\,m(\kappa)\,e^{\kappa + w(\mu + \rho)}$. So
$$ n_\nu = \sum_{w \in W} \det(w)\,m\big( \nu + \rho - w(\mu + \rho) \big) = \sum_{w \in W} \det(w)\,m\big( w^{-1}(\nu + \rho) - (\mu + \rho) \big) , $$
because $W$ keeps the multiplicities. Now write $w$ for $w^{-1}$, which has the same determinant.

If all $\mu + \kappa$ are dominant, then in @eq:wint-tensor each term $A_{\mu + \kappa + \rho}$ belongs to a dominant weight, and different $\kappa$ give different ones. So $n_{\mu + \kappa} = m(\kappa)$.
:::

::: solution exr:wint-permutations
*Part 1.* For $n \ge k$ the weights in @eq:wint-paths are all partitions of $k$, because a partition of $k$ has at most $k$ parts. Consider the finite formal sums of partitions of all numbers. Let $U\lambda$ be the sum of the partitions that we get from $\lambda$ by adding $1$ to one part, where a new part $1$ is allowed. Let $D\lambda$ be the sum of those that we get by taking $1$ from one part. Then $U^k(0) = \sum_{|\lambda| = k} f^\lambda\lambda$.

Compare $DU\lambda$ and $UD\lambda$. If $\mu \ne \lambda$ occurs in one of them, then $\mu$ is $\lambda$ with $1$ added to one part and $1$ taken from another part. Let $e_i$ be the sequence with $1$ in the place $i$ and $0$ elsewhere, so $\mu = \lambda + e_i - e_j$ with $i \ne j$. Both orders of the two steps pass only through partitions. For if $\lambda + e_i$ is not a partition, then $\lambda_{i-1} = \lambda_i$, and in $\mu$ the entry $i$ would be larger than the entry $i - 1$. If $\lambda - e_j$ is not a partition, then $\lambda_{j+1} = \lambda_j$, and in $\mu$ the entry $j + 1$ would be larger than the entry $j$. So each $\mu \ne \lambda$ has the coefficient $1$ in both sums. The coefficient of $\lambda$ in $DU\lambda$ is the number of the places where we can add $1$. If $\lambda$ has $r$ different values of its positive parts, this is $r + 1$: at the first part of each value, and as a new part. The coefficient in $UD\lambda$ is $r$: at the last part of each value. So $DU - UD = 1$.

It follows by induction that $DU^k = U^kD + kU^{k-1}$. As $D(0) = 0$, we get $DU^k(0) = kU^{k-1}(0)$ and $D^kU^k(0) = k!\,(0)$. Take the partitions as an orthonormal basis. Then $D$ is the transpose of $U$, and
$$ \sum_{|\lambda| = k} (f^\lambda)^2 = \langle U^k(0), U^k(0) \rangle = \langle (0), D^kU^k(0) \rangle = k! . $$

*Part 2.* For $k = n + 1$ only one partition of $k$ has more than $n$ parts, namely $(1, \dots, 1)$, and $f^\lambda = 1$ for it. So the sum is $k! - 1$. This agrees with the theorem of Rains: only the identity has an increasing subsequence of length $k$.

*Part 3.* The map $U(1) \times SU(2) \to U(2)$, $(c, u) \mapsto cu$, is an onto homomorphism, so it takes the Haar measure of the product to the Haar measure of $U(2)$. As $|\operatorname{tr} cu| = |\operatorname{tr} u|$ and $\operatorname{tr} u$ is real, $M_k(2) = \int_{SU(2)} (\operatorname{tr} u)^{2k} \, du$. By @exr:sutw-catalan this is the Catalan number.
:::

::: solution exr:wint-power-traces
*Part 1.* On $T$ we have $p_j = \sum_i e^{j\theta_i}$. The group $W$ permutes the $\theta_i$, so $p_jA_\rho = \sum_{w, i} \det(w)\,e^{w\rho + jw\theta_i} = \sum_i A_{\rho + j\theta_i}$. As in the proof of @prop:wint-schur we may take $\delta = (n - 1, \dots, 1, 0)$ for $\rho$. In $\delta + j\theta_i$ the entry $n - i$ is replaced by $n - i + j$. If $n - i + j \le n - 1$, then this number is also another entry, a transposition fixes the vector, and the alternating sum is $0$. If $n - i + j \ge n$, then all entries are different, and the sum is $\pm A_\nu$ with the entries of $\nu$ in descending order. For different $i$ the $\nu$ are different, because exactly the entry of $\delta$ with the value $n - i$ is missing. The condition $i \le j$ holds for $\min(j, n)$ values of $i$. So by @lem:wint-alternating
$$ \int_{U(n)} |p_j|^2 \, dg = \frac{1}{|W|}\int_T |p_jA_\rho|^2 \, dt = \min(j, n) . $$

*Part 2.* For $c \in U(1)$ we have $p_j(cg) = c^jp_j(g)$. So the mean $m$ of $p_j\overline{p_k}$ satisfies $m = c^{j - k}m$ for all $c \in U(1)$, and $m = 0$ for $j \ne k$.

*Part 3.* The density of $Z$ is $\frac1\pi e^{-|z|^2}$. In polar coordinates with $s = |z|^2$ the mean of $|Z|^{2k}$ is $\int_0^\infty s^ke^{-s} \, ds = k!$. By part 1 of @exr:wint-permutations this is $M_k(n)$ for $n \ge k$.
:::

::: solution exr:wint-count
There are $292$. The function `Count` of `examples/G12/weyl` goes through all pairs $(a, b)$ with $\frac12(a + 1)(b + 1)(a + b + 2) \le 1000$. The dimension grows with $a$ and with $b$, so the search ends. For the bound $100$ the number is $50$.
:::

::: solution exr:wint-even
If $a$ or $b$ is odd, then $a + 1$ or $b + 1$ is even. If both are even, then $a + b + 2$ is even.

```lean
import Mathlib.Algebra.Group.Nat.Even
import Mathlib.Tactic.Tauto

example (a b : ℕ) : Even ((a + 1) * (b + 1) * (a + b + 2)) := by
  have h : Even 2 := ⟨1, rfl⟩
  simp only [Nat.even_mul, Nat.even_add, Nat.not_even_one, h]
  tauto
```
:::
