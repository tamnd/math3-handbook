---
title: Solutions
---

## Check yourself

::: answer chk:unth-opening
1. The even powers, because $\operatorname{N}(1 + \sqrt2) = -1$. We have $(1 + \sqrt2)^3 = 7 + 5\sqrt2$, and its inverse is $5\sqrt2 - 7$.
2. $2 + \sqrt3$, with norm $4 - 3 = 1$.
3. $\sqrt[3]3 - 1$ is a root of $(x + 1)^3 - 3$, so its norm is $2$ and it is not a unit. $\sqrt[3]9 - 2$ is a root of $(x + 2)^3 - 9$, so its norm is $1$ and it is a unit.
:::

::: answer chk:unth-log
1. $\operatorname{Log}_K(\eta) = (0.881\ldots, -0.881\ldots)$. $H$ is the line $x_1 + x_2 = 0$, and $\Lambda_K$ consists of the integer multiples of this vector.
2. There is one pair of complex embeddings, so $\operatorname{Log}_K(1 + i) = 2\log\sqrt2 = \log2$. The sum of the coordinates is $\log\lvert\operatorname{N}(\alpha)\rvert$, and it is $0$ only for elements of norm $\pm1$.
3. The first is not a group: for $\alpha = 2$ the negative of the image would belong to an integer of norm $\pm2^{-n}$. The second is the set of all $\log\lvert x\rvert$ with $x \in \mathbb{Q}^{\times}$. It is dense in $\mathbb{R}$, so it is not discrete.
:::

::: answer chk:unth-dirichlet
1. The signatures are $(2, 1)$, $(0, 2)$ and $(n, 0)$. The ranks are $2$, $1$ and $n - 1$.
2. Here $r = 0$, and there is no index $i \neq k$. The sequence need not become smaller anywhere, and the quotient of two generators of one ideal is a unit of absolute value $1$.
3. For example the matrix with the rows $(1, -1)$ and $(-1, 1)$. In the last step $\sum_ja_{ij} > 0$ fails, and $x = (1, 1)$ is a solution of $Ax = 0$.
:::

::: answer chk:unth-regulator
1. $R_K = \log(2 + \sqrt3) = 1.316\ldots$. Since $7 + 4\sqrt3 = (2 + \sqrt3)^2$, the index is $2$.
2. The logarithms are $kv_1 + v_2$ and $lv_1 + v_2$. The determinant of the coefficients is $k - l$. So the condition is $k - l = \pm1$.
3. $(-0.809\ldots)(-0.220\ldots) - (0.588\ldots)(-0.588\ldots) = 0.178\ldots + 0.346\ldots = 0.525\ldots$, as before.
:::

::: answer chk:unth-finding
1. The norms are $6$ and $-6$. The quotient is $\frac{4 + \sqrt{10}}{2 + \sqrt{10}} = \frac{(4 + \sqrt{10})(\sqrt{10} - 2)}{6} = \frac{1 + \sqrt{10}}3$, which is not in the ring. So the two ideals are different. The conjugate $2 - \sqrt{10}$ also has norm $-6$, and $\frac{4 + \sqrt{10}}{2 - \sqrt{10}} = -(3 + \sqrt{10})$ is a unit.
2. $(\sqrt[3]9 - 2)^{-1} = 4 + 3\sqrt[3]3 + 2\sqrt[3]9 = 12.48\ldots$. Here $A_K = (219/4)^{1/3} = 3.79\ldots$ and $A_K^2 = 14.41\ldots$ is larger. So the inverse of $\sqrt[3]9 - 2$ is the fundamental unit.
3. $A_K = 44^{1/3} = 3.53\ldots$, $A_K^2 = 12.4\ldots$ and $A_K^3 = 44$. So $k \leq 2$: the unit $u$ is $\varepsilon_1$ or $\varepsilon_1^2$.
:::

::: answer chk:unth-cm
1. $\mathbb{Q}(\sqrt{-5})$ with $K^+ = \mathbb{Q}$, $\mathbb{Q}(\zeta_7)$ with $K^+ = \mathbb{Q}(\zeta_7 + \zeta_7^{-1})$ and $\mathbb{Q}(\sqrt2, \sqrt{-3})$ with $K^+ = \mathbb{Q}(\sqrt2)$. The field $\mathbb{Q}(\sqrt[4]2)$ has real embeddings.
2. $1 + \zeta_5 = \zeta_5^3(\zeta_5^{-3} + \zeta_5^{-2}) = \zeta_5^3 \cdot 2\cos(4\pi/5) = -\zeta_5^3\varphi$, because $2\cos(\pi/5) = \varphi$.
3. $m = 2$, the index is $2$ and the fundamental unit of $\mathbb{Q}(\sqrt3)$ is $2 + \sqrt3$. By @eq:unth-cm-regulator $R_K = \log(2 + \sqrt3) = 1.316\ldots$.
:::

::: answer chk:unth-s-units
1. There is one prime over $2$, because $x^3 - 2 \equiv x^3 \pmod 2$. Modulo $5$ the polynomial $x^3 - 2$ is $(x - 3)$ times an irreducible quadratic polynomial, so there are two primes over $5$. The rank is $1 + 3 = 4$.
2. The primes over $3$ are $\mathfrak{p}_3 = (3, 1 + \sqrt{-5})$ and its conjugate $\bar{\mathfrak{p}}_3$. Neither is principal, because $x^2 + 5y^2 = 3$ has no solution. The class number is $2$, so $\mathfrak{p}_3^2$ and $\mathfrak{p}_3\bar{\mathfrak{p}}_3 = (3)$ are principal. We have $\mathfrak{p}_3^2 = (2 - \sqrt{-5})$: the norm of $2 - \sqrt{-5}$ is $9$, it lies in $\mathfrak{p}_3$ because $2 - \sqrt{-5} = 3 - (1 + \sqrt{-5})$, and it is not divisible by $3$. An $S$-unit has exponents $(k, l)$ with $k + l$ even, and $(2, 0)$, $(1, 1)$ are a basis of these pairs. So $-1$, $3$ and $2 - \sqrt{-5}$ are generators.
3. From $1 + 1 = 2$ come the three solutions of @ex:unth-two. From $1 + 2 = 3$ come $(\frac13, \frac23)$, $(\frac23, \frac13)$, $(3, -2)$, $(-2, 3)$, $(\frac32, -\frac12)$ and $(-\frac12, \frac32)$.
:::

::: answer chk:unth-norm-equations
1. $E_1 = \{1, -1, i, -i\}$, because norms of nonzero elements are positive. The ideals of norm $5$ are $(2 + i)$ and $(2 - i)$. So there are two classes with four elements each: $\pm(2 + i), \pm(1 - 2i)$ and $\pm(2 - i), \pm(1 + 2i)$.
2. No, because a square is never $2$ modulo $3$. The ideal $(1)$ is the only ideal of norm $1$. It gives one class for $x^2 - 3y^2 = 1$ and no class for $x^2 - 3y^2 = -1$.
3. $\varphi^2 = (3 + \sqrt5)/2$ and $\varphi^3 = 2 + \sqrt5$. So $k = 3$.
:::

## Exercises

::: solution exr:unth-ranks
$\mathbb{Q}(\zeta_7)$ has degree $6$ and no real embedding, since a real field contains only the roots of unity $\pm1$. So the signature is $(0, 3)$ and $r = 2$. $\mathbb{Q}(\sqrt[3]2)$ has the signature $(1, 1)$ and $r = 1$. $\mathbb{Q}(\sqrt2, \sqrt3)$ has the signature $(4, 0)$ and $r = 3$.
:::

::: solution exr:unth-minus-three
The integers are $u = (a + b\sqrt{-3})/2$ with $a \equiv b \pmod 2$, and the norm $(a^2 + 3b^2)/4$ is positive. So $u$ is a unit exactly when $a^2 + 3b^2 = 4$. The solutions are $a = \pm2$, $b = 0$ and $a = \pm1$, $b = \pm1$. These are the six numbers $\pm1$, $(\pm1 \pm \sqrt{-3})/2$.
:::

::: solution exr:unth-not-square
Both numbers have norm $1 - 2 = -1$, because $\operatorname{N}(-1) = 1$ in a quadratic field. The norm of a square $\beta^2$ is $\operatorname{N}(\beta)^2 \geq 0$. So neither is a square.
:::

::: solution exr:unth-finite
By @thm:unth-dirichlet the unit group is finite exactly when $r_1 + r_2 = 1$. So $(r_1, r_2)$ is $(1, 0)$ or $(0, 1)$, and the degree $r_1 + 2r_2$ is $1$ or $2$. In the first case $K = \mathbb{Q}$. In the second case $K$ is quadratic without a real embedding, so it is imaginary quadratic.
:::

::: solution exr:unth-fundamental
By @thm:unth-dirichlet the lattice $\Lambda_K$ has a basis $v_1, \dots, v_r$. Choose units $\varepsilon_i$ with $\operatorname{Log}_K(\varepsilon_i) = v_i$. Then @eq:unth-form with $s = r$ is the claim.

Now let $\varepsilon_1, \dots, \varepsilon_r$ be any units, and $w_i = \operatorname{Log}_K(\varepsilon_i)$. If every unit has a form $\zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$, then $\operatorname{Log}_K$ of it is $\sum_ik_iw_i$, so the $w_i$ generate $\Lambda_K$. Conversely, let the $w_i$ generate $\Lambda_K$. They span the $r$-dimensional space $H$, so they are linearly independent. For a unit $u$ there are unique integers $k_i$ with $\operatorname{Log}_K(u) = \sum_ik_iw_i$. Then $\zeta = u\varepsilon_1^{-k_1}\cdots\varepsilon_r^{-k_r}$ is in the kernel $\mu_K$ of $\operatorname{Log}_K$, and it is determined by $u$ and the $k_i$.
:::

::: solution exr:unth-regulator
Let $w_1, \dots, w_r$ be the rows of $M$, and let $N$ be the $(r + 1) \times (r + 1)$ matrix with the rows $w_1, \dots, w_r$ and $e = (1, \dots, 1)/\sqrt{r + 1}$.

Parts 1 and 3. Choose a column $j$ and add all other columns to it. The determinant of $N$ does not change. The coordinates of each $w_i$ have the sum $0$, so column $j$ is now $0$ in the first $r$ rows, and in the last row it is $(r + 1)/\sqrt{r + 1} = \sqrt{r + 1}$. We expand along column $j$ and get
$$ \lvert\det N\rvert = \sqrt{r + 1}\,\lvert\det M_j\rvert , $$
where $M_j$ is $M$ without column $j$. The left side does not depend on $j$, which is part 1. The vector $e$ has length $1$ and is orthogonal to $H$. So $\lvert\det N\rvert$, the volume of the cell of $w_1, \dots, w_r, e$, is the volume of the cell of $w_1, \dots, w_r$ in $H$ times $1$. This is part 3.

Part 2. For a system of fundamental units the $w_i$ generate $\Lambda_K$, so they are a basis of $H$. With $e$ they are a basis of $\mathbb{R}^{r+1}$. So $\det N \neq 0$, and the number is positive. If $w_1', \dots, w_r'$ belong to a second system, both are bases of the free abelian group $\Lambda_K$. So $M' = BM$ with an integer matrix $B$ of determinant $\pm1$ (A3, @prop:fab-unimodular). We delete the last column on both sides and get $\lvert\det M_{r+1}'\rvert = \lvert\det B\rvert\lvert\det M_{r+1}\rvert = \lvert\det M_{r+1}\rvert$.
:::

::: solution exr:unth-minus-23
1. By @prop:nrmd-trinomial with $n = 3$ the discriminant of $x^3 - x - 1$ is $-(27 - 4) = -23$. It is squarefree, so $\mathcal{O}_K = \mathbb{Z}[a]$ and $d_K = -23$ (@cor:nrmd-squarefree). From $a^3 - a = 1$ we get $a(a^2 - 1) = 1$, so $a^2 - 1 = a^{-1}$.
2. The unit $\varepsilon$ is real and not $\pm1$, so it has degree $3$. Since $d_K < 0$, the other conjugates are $z$ and $\bar z$, and $\varepsilon\lvert z\rvert^2$ is the norm. It is positive, so it is $1$ and $\lvert z\rvert = \varepsilon^{-1/2}$. The trace is $s = \varepsilon + 2\operatorname{Re}z \geq \varepsilon - 2\varepsilon^{-1/2} > 1 - 2 = -1$. It is an integer, so $s \geq 0$.

The polynomial $g$ has $\varepsilon$ as its only real root, so $g(y) < 0$ for real $y < \varepsilon$ and $g(y) > 0$ for $y > \varepsilon$. Now $g(1) = t - s < 0$, so $t \leq s - 1$. With $a^3 - 1 = a$ we get
$$ g(a) = a - sa^2 + ta \leq a - sa^2 + (s - 1)a = -sa(a - 1) \leq 0 . $$
But $a \geq \varepsilon$ gives $g(a) \geq 0$. So $g(a) = 0$, and $a = \varepsilon$. Hence no unit lies strictly between $1$ and $a$, and $a$ is fundamental.
:::

::: solution exr:unth-sqrt-ten
Since $10 \equiv 2 \pmod 4$, $\mathcal{O}_K = \mathbb{Z}[\sqrt{10}]$. Let $u = x + y\sqrt{10} > 1$ be a unit. Then $\lvert u'\rvert = 1/u < 1$, so $2x = u + u' > 0$ and $2y\sqrt{10} = u - u' > 0$. Hence $x, y \geq 1$ and $x^2 = 10y^2 \pm 1$. For $y = 1$ this gives $x = 3$, and for larger $y$ also $x$ is larger. So $3 + \sqrt{10}$, of norm $-1$, is the smallest unit larger than $1$. It is the fundamental unit, and $R_K = \log(3 + \sqrt{10}) = 1.818\ldots$.
:::

::: solution exr:unth-gauss-s-units
The primes are $(1 + i)$, $(2 + i)$ and $(2 - i)$, all principal. Here $r = 0$, so the rank is $3$, and the $S$-units are $i^k(1 + i)^a(2 + i)^b(2 - i)^c$ with $0 \leq k \leq 3$ and $a, b, c \in \mathbb{Z}$.

We have $\operatorname{N}(3 + i) = 10$ and $3 + i = (1 + i)(2 - i)$. Moreover $10 = 2 \cdot 5 = -i(1 + i)^2(2 + i)(2 - i)$. So
$$ \frac{3 + i}{10} = \frac{1}{-i(1 + i)(2 + i)} = i\,(1 + i)^{-1}(2 + i)^{-1} . $$
:::

::: solution exr:unth-finite-index
Let $\varepsilon_1, \dots, \varepsilon_r$ be fundamental units, and $\eta_i = \zeta_i\prod_j\varepsilon_j^{a_{ij}}$ with $\zeta_i \in \mu_K$ and an integer matrix $A = (a_{ij})$. The map $\zeta\prod_j\varepsilon_j^{k_j} \mapsto (k_1, \dots, k_r)$ is a homomorphism from $\mathcal{O}_K^{\times}$ onto $\mathbb{Z}^r$ with kernel $\mu_K$. It sends $\mu_K\langle\eta_1, \dots, \eta_r\rangle$ to the group generated by the rows of $A$. So the index of the subgroup is the index of the row group of $A$ in $\mathbb{Z}^r$.

Let $D$ and $D_0$ be the determinants of the logarithms of the $\eta_i$ and of the $\varepsilon_j$, with the last column deleted. The matrix of the first is $A$ times the matrix of the second, so $D = \det A \cdot D_0$ and $\lvert D_0\rvert = R_K$. The vectors $\operatorname{Log}_K(\eta_i)$ are linearly independent, so $D \neq 0$, by the computation for part 3 of @prop:unth-regulator. Hence $\det A \neq 0$, and the index is $\lvert\det A\rvert = \lvert D\rvert/R_K$ (A3, @prop:fab-index-det).
:::

::: solution exr:unth-artin
1. The real number $u \neq \pm1$ is a unit, so it is not rational, and it has degree $3$. So $1, u, u^2$ is a basis of $K$, and by @thm:nrmd-index the index of $\mathbb{Z}[u]$ is finite and $\lvert\operatorname{disc}\mathbb{Z}[u]\rvert \geq \lvert d_K\rvert$. Since $d_K < 0$, the other conjugates $z, \bar z$ are not real. The norm $u\lvert z\rvert^2$ is positive, so it is $1$, and $\lvert z\rvert = u^{-1/2} = x^{-1}$. Write $z = x^{-1}e^{i\varphi}$. Then
$$ \lvert u - z\rvert^2 = x^4 - 2xc + x^{-2} = 2x(\xi - c), \qquad \lvert z - \bar z\rvert^2 = 4x^{-2}(1 - c^2) . $$
The discriminant is $(u - z)^2(u - \bar z)^2(z - \bar z)^2$. Its absolute value is $4x^2(\xi - c)^2 \cdot 4x^{-2}(1 - c^2) = 16(1 - c^2)(\xi - c)^2$.
2. Since $x > 1$ we have $x^3 + x^{-3} > 2$, so $\xi > 1$. Let $g(c) = (1 - c^2)(\xi - c)^2$ and $h(c) = 2c^2 - \xi c - 1$. Then
$$ g'(c) = -2c(\xi - c)^2 - 2(1 - c^2)(\xi - c) = 2(\xi - c)h(c) . $$
We have $h(-\frac12) = \frac12(\xi - 1) > 0$, $h(0) = -1 < 0$ and $h(1) = 1 - \xi < 0$. The graph of $h$ is a parabola that opens upward. So $h$ has one zero $c_0$ in $(-\frac12, 0)$, it is positive on $[-1, c_0)$ and negative on $(c_0, 1]$. Hence $g$ has its maximum at $c_0$. There $\xi c_0 = 2c_0^2 - 1$, so $(\xi - c_0)^2 = \xi^2 + 2 - 3c_0^2$ and $c_0^2\xi^2 = 4c_0^4 - 4c_0^2 + 1$. This gives
$$ g(c_0) = (1 - c_0^2)(\xi^2 + 2 - 3c_0^2) = \xi^2 + 1 - c_0^2 - c_0^4 . $$
3. Let $c_1 = -\frac1{2x^3}$, a number in $(-\frac12, 0)$. Then
$$ h(c_1) = \frac{x^{-6}}2 + \frac{1 + x^{-6}}4 - 1 = \frac34(x^{-6} - 1) < 0 . $$
So $c_0 < c_1 < 0$, and $4c_0^2 > 4c_1^2 = x^{-6} = u^{-3}$. Now $16\xi^2 = 4(x^3 + x^{-3})^2 = 4u^3 + 8 + 4u^{-3}$. Together
$$ \lvert d_K\rvert \leq \lvert\operatorname{disc}\mathbb{Z}[u]\rvert \leq 4u^3 + 24 + 4u^{-3} - 16c_0^2 - 16c_0^4 < 4u^3 + 24 . $$
:::

::: solution exr:unth-cm
1. Let $w = u/\bar u$. The number $\bar u = c(u)$ is a unit too, so $w$ is an algebraic integer. For every embedding $\sigma$ of $K$ we have $\lvert\sigma(\bar u)\rvert = \lvert\overline{\sigma(u)}\rvert = \lvert\sigma(u)\rvert$ by @eq:unth-conjugation. So all conjugates of $w$ have absolute value $1$, and $w$ is a root of unity (@thm:nfld-kronecker).
2. By part 1 the map $\phi \colon E \to \mu_K$, $\phi(u) = u/\bar u$, is a homomorphism. Its kernel consists of the units with $\bar u = u$, which lie in $K^+$. So the kernel is $E^+$. For $\zeta \in \mu_K$ we have $\bar\zeta = \zeta^{-1}$, so $\phi(\zeta) = \zeta^2$. Hence $\phi(\mu_KE^+) = \mu_K^2$. If $\phi(u) = \zeta^2$ for some $\zeta \in \mu_K$, then $\phi(u\zeta^{-1}) = 1$, so $u\zeta^{-1} \in E^+$ and $u \in \mu_KE^+$. So $\mu_KE^+$ is the set of all $u$ for which $\phi(u)$ is in $\mu_K^2$. It is the kernel of the homomorphism $E \to \mu_K/\mu_K^2$. The group $\mu_K$ is cyclic of even order (@prop:nfld-roots-of-unity), so $\mu_K/\mu_K^2$ has order $2$. Hence the index is $1$ or $2$, and it is $2$ exactly when some $\phi(u)$ is not in $\mu_K^2$.
:::

::: solution exr:unth-cyclic-cubic
All embeddings of $K$ have the same image. The degree is odd, so there is a real embedding, and all three are real. If $\sigma_1$ is one of them, the others are $\sigma_1\sigma$ and $\sigma_1\sigma^2$. So for $v = \operatorname{Log}_K(u) = (l_1, l_2, l_3)$ in this order, $\operatorname{Log}_K(\sigma(u)) = (l_2, l_3, l_1) = Tv$ with a linear map $T$ and $T^3 = 1$. The roots of unity in $K$ are $\pm1$, so $v \neq 0$.

Suppose that $v$ and $Tv$ are linearly dependent. Then $Tv = cv$ with $c \in \mathbb{R}$, and $v = T^3v = c^3v$, so $c = 1$. Then $l_1 = l_2 = l_3$, and the sum $0$ gives $v = 0$, a contradiction. So they are independent, and @exr:unth-finite-index with $r = 2$ gives the finite index. The same holds for $\sigma^2$, which also generates the group.

In a real quadratic field $u\sigma(u) = \pm1$. So $\operatorname{Log}_K(\sigma(u)) = -\operatorname{Log}_K(u)$, and the two are always dependent, for example for $u = 1 + \sqrt2$.
:::

::: solution exr:unth-zeta-8
The number $\zeta = (1 + i)/\sqrt2$ is a primitive eighth root of unity, and $K = \mathbb{Q}(\zeta)$ with the minimal polynomial $x^4 + 1$. Let $w$ be the order of $\mu_K$. Then $8$ divides $w$, and the value $\varphi(w)$ of Euler's function divides $4$ (@prop:nfld-roots-of-unity), so $w = 8$. The norm of $\lambda = 1 - \zeta$ is the value $2$ of $x^4 + 1$ at $1$, and $\lambda/\bar\lambda = -\zeta = \zeta^5$.

Suppose the index is $2$. By @prop:unth-cm there is a unit $u$ with $u/\bar u = \zeta^k$ and odd $k$. Then $\beta = u/\lambda$ has $\beta/\bar\beta = \zeta^{k-5}$ with an even exponent $k - 5 = 2j$. So $\gamma = \zeta^{-j}\beta$ satisfies $\gamma = \bar\gamma$, and $\gamma \in K^+ = \mathbb{Q}(\sqrt2)$. Hence $\operatorname{N}_{K/\mathbb{Q}}(\gamma) = \operatorname{N}_{K^+/\mathbb{Q}}(\gamma)^2$ is the square of a rational number. On the other hand norms from $K$ are positive, so $\operatorname{N}_{K/\mathbb{Q}}(\gamma) = 1/\operatorname{N}_{K/\mathbb{Q}}(\lambda) = \frac12$. This is not a square, a contradiction. So the index is $1$. By @eq:unth-cm-regulator with $m = 2$ we get $R_K = 2\log(1 + \sqrt2) = 1.762\ldots$.
:::

::: solution exr:unth-two-three
Let $x + y = 1$ be a solution. Write $x = p/q$ and $y = p'/q$ with integers $p, p', q$ without a common factor. Then $p + p' = q$, so any two of the three are coprime. For every prime $\ell \neq 2, 3$ we have $v_\ell(p) = v_\ell(p') = v_\ell(q)$. So no such prime divides one of them, and each is $\pm2^a3^b$. In $p + p' - q = 0$ the term of largest absolute value is the sum of the other two absolute values. So the absolute values are $A \leq B < C$ with $A + B = C$.

At most one of $A, B, C$ is divisible by $2$, and at most one by $3$. So one of them is $1$, and this is $A$. If $B = 1$, then $C = 2$. If $B > 1$, then $B$ and $C$ are coprime numbers $2^a3^b$ that are larger than $1$. So one is $2^a$ and the other is $3^b$ with $a, b \geq 1$, and $2^a - 3^b = \pm1$.

*Case* $2^a = 3^b + 1$. Then $2^a \equiv 1 \pmod 3$, so $a = 2c$ is even and $3^b = (2^c - 1)(2^c + 1)$. Both factors are powers of $3$, and their difference is $2$. So they are $1$ and $3$, and $4 = 3 + 1$.

*Case* $3^b = 2^a + 1$. For $a = 1$ this is $3 = 2 + 1$. For $a \geq 2$ we have $3^b \equiv 1 \pmod 4$, so $b = 2c$ is even and $2^a = (3^c - 1)(3^c + 1)$. Both factors are powers of $2$, and their difference is $2$. So they are $2$ and $4$, and $9 = 8 + 1$.

So $(A, B, C)$ is $(1, 1, 2)$, $(1, 2, 3)$, $(1, 3, 4)$ or $(1, 8, 9)$. Conversely $A + B = C$ gives the solutions
$$ \frac AC + \frac BC = 1, \qquad \frac CA - \frac BA = 1, \qquad \frac CB - \frac AB = 1 , $$
each with the two orders of the terms. These are $6$ solutions for each triple with $A \neq B$. For $A = B = 1$ the first solution is the same in both orders, and the second and the third are equal, so there are $3$. A solution $(x, y)$ determines $p, p', q$ up to a common sign, so it determines the triple. The total number is $3 + 3 \cdot 6 = 21$.
:::

::: solution exr:unth-remak
1. Let $\varepsilon > 1$ be the fundamental unit, so $R = R_K = \log\varepsilon$ and $\varepsilon' = \pm\varepsilon^{-1}$. Since $\mathcal{O}_K = \mathbb{Z}[(d_K + \sqrt{d_K})/2]$, we can write $\varepsilon = (x + y\sqrt{d_K})/2$ with integers $x, y$. Then $y\sqrt{d_K} = \varepsilon - \varepsilon' > 0$, so $y \geq 1$ and
$$ \sqrt{d_K} \leq \varepsilon - \varepsilon' \leq \varepsilon + \varepsilon^{-1} = 2\cosh R . $$
Equality holds exactly when $y = 1$ and $\varepsilon' = -\varepsilon^{-1}$. Then $\operatorname{N}(\varepsilon) = (x^2 - d_K)/4 = -1$ and $d_K = x^2 + 4$, where $x = \varepsilon + \varepsilon' > 0$. Conversely, let $d_K = x^2 + 4$ with $x \geq 1$. Then $\eta = (x + \sqrt{d_K})/2$ is a unit with $\eta + \eta^{-1} = \sqrt{d_K}$. Every unit $u > 1$ satisfies $u + u^{-1} \geq u - u' \geq \sqrt{d_K}$ as before, and $t + t^{-1}$ increases for $t \geq 1$. So $\eta$ is the fundamental unit, and equality holds. Examples are $d_K = 5, 8, 13, 29$.
2. Let $\varepsilon > 1$ be the fundamental unit in the real embedding. Then $r = 1$ and $R_K = \log\varepsilon$, and @lem:unth-artin gives $\lvert d_K\rvert < 4\varepsilon^3 + 24 = 4e^{3R_K} + 24$.
3. Let $K_q = \mathbb{Q}(\sqrt2, \sqrt{-q})$. It is a CM field with real subfield $\mathbb{Q}(\sqrt2)$, whose regulator is $\log(1 + \sqrt2)$. By @eq:unth-cm-regulator with $m = 2$ its regulator is $2\log(1 + \sqrt2)$ or $\log(1 + \sqrt2)$. The quadratic subfields of $K_q$ are $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt{-q})$ and $\mathbb{Q}(\sqrt{-2q})$. So the fields $K_q$ are different for different $q$. By Hermite's theorem (@thm:geon-hermite) only finitely many of them have $\lvert d_K\rvert \leq X$, for each $X$. So their discriminants are not bounded, although the regulators are.
:::

::: solution exr:unth-pure-table
The search of @alg:unth-cubic gives the unit for every $m$ except $23$ and $29$. For these two we found a unit in another way, and we check below that it is no power. With $\theta = \sqrt[3]m$ the results are as follows.

| $m$ | $\varepsilon$ | $R_K$ |
|---|---|---|
| $2$ | $1 + \theta + \theta^2$ | $1.347\ldots$ |
| $3$ | $4 + 3\theta + 2\theta^2$ | $2.524\ldots$ |
| $5$ | $41 + 24\theta + 14\theta^2$ | $4.811\ldots$ |
| $6$ | $109 + 60\theta + 33\theta^2$ | $5.789\ldots$ |
| $7$ | $4 + 2\theta + \theta^2$ | $2.441\ldots$ |
| $10$ | $(23 + 11\theta + 5\theta^2)/3$ | $3.148\ldots$ |
| $11$ | $89 + 40\theta + 18\theta^2$ | $5.587\ldots$ |
| $12$ | $55 + 24\theta + \tfrac{21}2\theta^2$ | $5.105\ldots$ |
| $13$ | $94 + 40\theta + 17\theta^2$ | $5.642\ldots$ |
| $14$ | $29 + 12\theta + 5\theta^2$ | $4.465\ldots$ |
| $15$ | $5401 + 2190\theta + 888\theta^2$ | $9.692\ldots$ |
| $17$ | $324 + 126\theta + 49\theta^2$ | $6.879\ldots$ |
| $19$ | $(14 + 5\theta + 2\theta^2)/3$ | $2.629\ldots$ |
| $20$ | $11 + 4\theta + \tfrac32\theta^2$ | $3.493\ldots$ |
| $21$ | $1705 + 618\theta + 224\theta^2$ | $8.539\ldots$ |
| $22$ | $793 + 283\theta + 101\theta^2$ | $7.774\ldots$ |
| $23$, see below | $2166673601 + 761875860\theta + 267901370\theta^2$ | $22.595\ldots$ |
| $26$ | $9 + 3\theta + \theta^2$ | $3.283\ldots$ |
| $28$ | $(10 + 4\theta + \theta^2)/6$ | $1.654\ldots$ |
| $29$ | see below | $40.270\ldots$ |
| $30$ | $811 + 261\theta + 84\theta^2$ | $7.796\ldots$ |

The other four numbers give fields that are already in the table, since $\sqrt[3]4 = \sqrt[3]2^{\,2}$, $\sqrt[3]9 = \sqrt[3]3^{\,2}$, $\sqrt[3]{18} = \sqrt[3]{12}^{\,2}/2$ and $\sqrt[3]{25} = \sqrt[3]5^{\,2}$. The smallest regulator is $1.347\ldots$ for $m = 2$ and $m = 4$. The largest is $40.270\ldots$ for $m = 29$.

For $m = 23$ the search would need $267901370$ steps, and for $m = 29$ about $10^{16}$. There we use lattices. For $s \geq 0$ give $\alpha \in \mathcal{O}_K$ the length
$$ q_s(\alpha) = e^{-2s}\alpha^2 + 2e^s\lvert\sigma_2(\alpha)\rvert^2 . $$
By the inequality of the arithmetic and the geometric mean $q_s(\alpha) \geq 3\lvert\operatorname{N}(\alpha)\rvert^{2/3} \geq 3$ for $\alpha \neq 0$. For $s = \log\varepsilon$ we have $q_s(\varepsilon) = 3$, so $\varepsilon$ is a shortest vector. Let $s$ grow in small steps. Reduce the basis of the last step again for the new $q_s$, and test the short vectors for the norm $1$. For $m = 29$ this gives after about $160$ steps of size $1/4$
$$ \varepsilon = 102866541757601689 + 33481749309704842\,\theta + 10897883001448120\,\theta^2 . $$

The number $\varepsilon$ of the table for $m = 23$ comes from the same method. It remains to show that both units are fundamental, first for $m = 29$. If $\varepsilon = \varepsilon_1^k$, then $k \leq \log\varepsilon/\log A_K = 13.9\ldots$. So it is enough that $\varepsilon$ is not an $n$-th power for the primes $n \leq 13$. As in @ex:unth-pure-cubics we take a prime $p \equiv 1 \pmod n$ and an integer $t$ with $t^3 \equiv 29 \pmod p$. The map $\theta \mapsto t$ sends $\varepsilon$ to a class $w$ modulo $p$. If $w^{(p-1)/n} \not\equiv 1$, then $\varepsilon$ is not an $n$-th power.

| $n$ | $2$ | $3$ | $5$ | $7$ | $11$ | $13$ |
|---|---|---|---|---|---|---|
| $p$ | $5$ | $7$ | $11$ | $71$ | $23$ | $53$ |
| $t$ | $4$ | $1$ | $6$ | $40$ | $8$ | $40$ |
| $w$ | $2$ | $2$ | $7$ | $2$ | $8$ | $4$ |
| $w^{(p-1)/n}$ | $4$ | $4$ | $5$ | $30$ | $18$ | $44$ |

For $m = 23$ the norm of $\varepsilon$ is $1$ and $\log\varepsilon/\log A_K = 8.28\ldots$. So the primes $n \leq 7$ are enough, now with $t^3 \equiv 23 \pmod p$.

| $n$ | $2$ | $3$ | $5$ | $7$ |
|---|---|---|---|---|
| $p$ | $11$ | $31$ | $11$ | $29$ |
| $t$ | $1$ | $12$ | $1$ | $25$ |
| $w$ | $2$ | $3$ | $2$ | $20$ |
| $w^{(p-1)/n}$ | $10$ | $25$ | $4$ | $7$ |

The bound $\varepsilon \leq A_K^2$ proves at once that the unit is fundamental for $m = 2, 3, 4, 7, 9, 14, 19, 20, 26, 28$. The closest case is $m = 3$ with $\varepsilon = 12.48\ldots$ and $A_K^2 = 14.41\ldots$. For the other $m$ we need the argument of the search or a test with residues.
:::

::: solution exr:unth-lean
```lean
import Mathlib.NumberTheory.Zsqrtd.Basic

example (k : ℕ) : IsUnit ((⟨1, 1⟩ : ℤ√2) ^ k) := by
  have h : (⟨1, 1⟩ : ℤ√2) * ⟨-1, 1⟩ = 1 := by
    ext <;> simp
  exact (IsUnit.of_mul_eq_one _ h).pow k
```
:::
