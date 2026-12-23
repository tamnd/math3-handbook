---
title: Solutions
---

## Check yourself

::: answer chk:grow-opening
1. For $H(\mathbb{Z})$ we get $\log_2 \frac{1793}{135} = 3.73$, and for $F_2$ we get $\log_2 \frac{13121}{161} = 6.35$. The number for $F_2$ grows without bound, since $b(2n)/b(n)$ is about $3^n$. The one for $H(\mathbb{Z})$ goes to $4$.
2. Yes. Each element has a reduced word of length at most $n$. There are at most $4 \cdot 3^{k-1}$ reduced words of length $k \geq 1$, since a letter does not follow its inverse.
:::

::: answer chk:grow-functions
1. $n^2$ and $5n^2 + 1$ have the same type. So have $2^n$ and $n^2 2^n$, since $n^2 2^n \leq 2^{3n}$. The type of $n^2 \log(n + 1)$ is different from these two: divided by $n^2$ it is not bounded, and it is smaller than $2^n$.
2. It can be less, since the rate is the infimum of the numbers $b(n)^{1/n}$. For this reason it cannot be more.
3. Yes, by @prop:grow-invariant. From $b_G(n) \leq C \, b_H(Cn)$ we get $\omega_G \leq \omega_H^C$, so $\omega_H > 1$.
:::

::: answer chk:grow-nilpotent
1. Two letters $x$ move over two letters $y$. So there are $4$ exchanges, and $y^2x^2 = x^2y^2z^{-4}$.
2. Here $r_1 = 3$ and $r_2 = 1$, so $D = 5$. For the proof take the generators of both factors. The ball of radius $2n$ contains all $(h, k)$ with $|h| \leq n$ and $|k| \leq n$, and the ball of radius $n$ contains only such elements. So $b(n) \leq b_H(n)(2n + 1)$ and $b(2n) \geq b_H(n)(2n + 1)$. By @prop:grow-heisenberg the type is $n^4 \cdot n = n^5$.
3. The letters of weight more than $c$ are $1$, and we delete them. In other groups the exchanges make new letters of each weight, and the sorting does not end with a fixed power of $n$.
:::

::: answer chk:grow-solvable
1. The proof uses $y_i = x^i y x^{-i} = yz^i$. From $y_1 = y_0z$ and $y_2 = y_0z^2$ we get $y_2 = y_1 y_0^{-1} y_1$. So $m = 2$, and $y_0, y_1$ generate all $y_i$ with $i \geq 0$.
2. By @lem:grow-kronecker it would be a root of unity $\lambda$. Then $\lambda + \bar\lambda = \frac65$ would be a sum of two roots of unity, so it would be a root of a polynomial with integer coefficients and leading coefficient $1$. A rational number of this kind is an integer.
3. Let $\pi$ send $t$ to $1$ and $a$ to $0$. By @prop:wmet-bs-normal the kernel consists of the maps $u \mapsto u + d$ with $d \in \mathbb{Z}[\frac12]$. Finitely many of these $d$ have a common denominator $2^i$, so they do not generate the group. By @lem:grow-milnor the growth is not subexponential.
:::

::: answer chk:grow-harmonic
1. $p^2 + q^2$ is not harmonic: the mean at the four neighbours is larger by $1$. $p^3 - 3pq^2$ is harmonic. The mean of $(p \pm 1)^3$ is $p^3 + 3p$, so the first term rises by $\frac12 \cdot 3p$, and the second one changes by $-3p \cdot \frac12$.
2. Only the constant ones, by @lem:grow-maximum, since there are finitely many values.
3. No. On $H(\mathbb{Z})$ the function $u = pr$ is harmonic: the two neighbours in the direction of $x$ have the mean $pr$, and so have the two in the direction of $y$. But $u(gy) = p(r + p) = pr + p^2$, and $p^2$ is not harmonic. For an abelian group the answer is yes.
:::

::: answer chk:grow-kleiner
1. $m = 0$ and the left side is $1 + 0 + 1 = 2$. On the right $|\nabla f|^2 = 2$ at each point, so the side is $2 \cdot 1 \cdot \frac53 \cdot 10 = \frac{100}{3}$.
2. Take $f(x) = (-1)^x$ and $R = 1$. The left side is $3 \cdot 8 = 24$, and the right side is $2 \cdot 7 = 14$. This $f$ is not harmonic, since the mean of the neighbours of $x$ is $-f(x)$.
3. The function $b$ can grow slowly for a long time and then quickly. The hypothesis bounds only the product of many quotients $b(8r)/b(r)$. So it bounds most of them and not each one.
:::

::: answer chk:grow-unitary
1. For $90°$ we get $\sin \frac{\gamma}{4} = \frac12$, so $\gamma = 120°$. For $180°$ we get $\sin \frac{\gamma}{4} = 1$, so $\gamma = 360°$ and $[g, h] = 1$. Two half turns about perpendicular axes commute.
2. $H(\mathbb{Z})$ has polynomial growth, so by @thm:grow-unitary such a subgroup would be virtually abelian. But $H(\mathbb{Z})$ is not. A subgroup of finite index contains $x^m$ and $y^m$ for some $m \geq 1$, and $[x^m, y^m] = z^{m^2} \neq 1$.
3. $q = 2^2 - 1 = 3$, and each $\epsilon$ with $0 < \epsilon \leq \frac{1}{48}$. The other condition is $\epsilon < 2 \sin \frac{\pi}{2} = 2$.
:::

::: answer chk:grow-gromov
1. By @ex:grow-harmonic $V$ has dimension $2$, with the classes of $p$ and $q$ as a basis. A translation changes them by constants, so $\Phi$ is trivial and $G' = G$. If $F = \alpha p + \beta q$, then $c(g) = F(g)$.
2. The existence of $F$ already: @thm:grow-harmonic-exists needs subexponential growth. The group $F_2$ has harmonic Lipschitz functions, for example its homomorphisms to $\mathbb{R}$. But @thm:grow-kleiner does not apply to them, since the balls grow faster than each power of $n$.
3. No subgroup of finite index in $G$ maps onto $\mathbb{Z}$, since the lemma needs $d \geq 1$. In fact $G$ is finite, since an infinite group has $b(n) \geq n + 1$.
:::

::: answer chk:grow-intermediate
1. $b(110) = 1\,c(10) = 11\,d(0) = 110$. Next, $b(010) = 0\,a(10) = 000$, so $a(b(010)) = 100$. Last, $abab = (c, a)(a, c) = (ca, ac)$.
2. The word $adadadad$ has an even number of letters $a$. Since $ada \cdot d = (b, 1)(1, b)$, its parts are $bb$ and $bb$. Both reduce to the empty word, so the answer is yes.
3. For $b = (a, c)$ the sum is $2$, for $d = (1, b)$ it is $1$, and for $abab = (ca, ac)$ it is $4$. The lengths are $1$, $1$ and $4$. A word with the letters $a$ and $b$ only does not become shorter in one step, since each $b$ gives two letters. Only a letter $d$ helps, and it can come late: $b$ gives $c$, then $c$ gives $d$, and $d$ gives $1$ and $b$.
:::

## Exercises

::: solution exr:grow-line-dihedral
In $\mathbb{Z}$ the ball consists of the integers from $-n$ to $n$, so $b(n) = 2n + 1$. In $\mathbb{Z}/2 * \mathbb{Z}/2$ each element has exactly one word in which the two generators take turns. For each length $k \geq 1$ there are two such words, since the first letter decides. So again $b(n) = 1 + 2n$.
:::

::: solution exr:grow-free-times-z
An element $(g, z^j)$ has the length $|g| + |j|$. With $b_{F_2}(m) = 2 \cdot 3^m - 1$ we get
$$ b(n) = \sum_{|j| \leq n} \big( 2 \cdot 3^{n - |j|} - 1 \big) = 2 \Big( 3^n + 2 \cdot \frac{3^n - 1}{2} \Big) - (2n + 1) = 4 \cdot 3^n - 2n - 3 . $$
For $n = 1$ this is $7$, as it must be. The $n$-th root goes to $3$, so the rate is $3$.
:::

::: solution exr:grow-short-ball
If there is an element of length $k \geq 1$, then a shortest word for it without its last letter gives an element of length $k - 1$. Suppose that each sphere of radius $0, 1, \dots, n$ contains an element. Then $b(n) \geq n + 1$, against the hypothesis. So the sphere of some radius $k \leq n$ is empty. Then all larger spheres are empty too, and $G = B(k)$ is finite.
:::

::: solution exr:grow-harmonic-line
For $S = \{ \pm 1 \}$ the equation is $f(x + 1) - f(x) = f(x) - f(x - 1)$. So the difference is a constant $\beta$, and $f(x) = \alpha + \beta x$. All these functions are Lipschitz.

For $S = \{ \pm 1, \pm 2 \}$ the equation is $f(x + 2) + f(x + 1) - 4f(x) + f(x - 1) + f(x - 2) = 0$. Four neighbouring values determine $f$, so the solutions have dimension $4$. The function $\mu^x$ is a solution exactly if
$$ \mu^4 + \mu^3 - 4\mu^2 + \mu + 1 = (\mu - 1)^2 (\mu^2 + 3\mu + 1) = 0 . $$
So the harmonic functions are $\alpha + \beta x + \gamma \mu^x + \delta \mu^{-x}$ with $\mu = \frac{-3 + \sqrt5}{2}$. These four functions are solutions, and they are linearly independent. Since $|\mu| < 1$, the last two terms are not Lipschitz for $\gamma \neq 0$ or $\delta \neq 0$: one of them grows like $|\mu|^{-|x|}$ in one direction. So the Lipschitz ones are again the $\alpha + \beta x$.
:::

::: solution exr:grow-z3-spheres
For a point $(p, q, r)$ with $|p| + |q| + |r| = n$ fix $r$. If $|r| = n$, then $p = q = 0$. If $|r| = n - j$ with $1 \leq j \leq n$, there are $4j$ pairs $(p, q)$. The value $r = 0$ occurs once, and the others occur twice. So the number is
$$ 2 + 4n + 2 \sum_{j=1}^{n-1} 4j = 2 + 4n + 4n(n - 1) = 4n^2 + 2 . $$
The sum over the spheres is
$$ b(n) = 1 + 2n + 4 \cdot \frac{n(n + 1)(2n + 1)}{6} = \frac{(2n + 1)(3 + 2n^2 + 2n)}{3} . $$
:::

::: solution exr:grow-free-subgroup
Let $L \geq 1$ be at least $|x|$ and $|y|$. There are $2^m$ words of length $m$ in $x$ and $y$. They give different elements of length at most $Lm$, so $b(Lm) \geq 2^m$. The root of order $Lm$ gives $\omega \geq 2^{1/L} > 1$. If $x$ and $y$ are free generators of a free subgroup, then two different words without inverses are two different reduced words. So they give different elements, and the first part applies.
:::

::: solution exr:grow-bs
For $\epsilon_0, \dots, \epsilon_n \in \{ 0, 1 \}$ take the element $a^{\epsilon_0} t \, a^{\epsilon_1} t \cdots a^{\epsilon_n} t$. Its length is at most $2n + 2$. The last letter acts first on $u$. So its map is
$$ u \mapsto \epsilon_0 + 2(\epsilon_1 + 2(\epsilon_2 + \dots + 2(\epsilon_n + 2u) \cdots )) = 2^{n+1}u + \sum_{i=0}^{n} \epsilon_i 2^i . $$
A number has only one binary expansion, so the $2^{n+1}$ maps are different. By @prop:wmet-bs-normal the elements are different. Hence $b(2n + 2) \geq 2^{n+1}$.
:::

::: solution exr:grow-bounded-harmonic
Let $s \in S$. The function $u(x) = f(x + s) - f(x)$ is harmonic, since $\mathbb{Z}^2$ is abelian, and it is bounded. Let $M$ be its supremum, and choose points $x_k$ with $u(x_k) \to M$. The functions $f_k(x) = f(x_k + x)$ are harmonic with the same bound as $f$. As in Step 3 of the proof of @thm:grow-harmonic-exists a subsequence converges at each point to a harmonic function $F$, which is bounded too. We have $F(x + s) - F(x) \leq M$ for all $x$, and for $x = 0$ there is equality. By @lem:grow-maximum the harmonic function $F(x + s) - F(x)$ is constant, so it is $M$. Then $F(js) = F(0) + jM$ for all $j \geq 1$. Since $F$ is bounded, $M = 0$.

So $f(x + s) \leq f(x)$ for all $x$ and all $s \in S$. With $x + s$ and $-s$ in place of $x$ and $s$ this gives $f(x) \leq f(x + s)$. So $f$ is constant.
:::

::: solution exr:grow-one-sequence
Say that $G$ has the property $P(d)$ if there is $C$ with $b(n) \leq Cn^d$ for infinitely many $n$. As before we may let $d$ be an integer.

*The property is inherited.* Let $b_H(n) \leq c \, b_G(cn)$ for all $n \geq 1$, and let $G$ have $P(d)$. If $b_G(n) \leq Cn^d$ and $n \geq c$, let $k = \lfloor n/c \rfloor$. Then $n \leq 2ck$ and $b_H(k) \leq c \, b_G(n) \leq cC(2ck)^d$. These $k$ are infinitely many. So by @prop:grow-invariant $P(d)$ does not depend on the generators, and it goes to finitely generated subgroups and to quotients. A group with $P(d)$ has subexponential growth, since $b(n)^{1/n}$ has a limit and the limit is $1$ for a subsequence. So @thm:grow-harmonic-exists, @lem:grow-milnor and @thm:grow-milnor-wolf hold for it without change.

*Kleiner's theorem.* Only Step 3 of its proof uses the power. Let $b(n) \leq Cn^d$ and $2^J \leq n < 2^{J+1}$. Then $u_J \leq d(J + 1) + \log_2 C$, and the bound for the entries of the matrix of $Q_R$ with $R = 2^J$ gives $v_J \leq (d + 2)J + c'$. This holds for infinitely many $J$. Let $w_j$ be nondecreasing with $w_J \leq eJ + c''$ for these $J$. The sum of $w_{j+p} - w_j$ over $j_0 \leq j \leq J - p$ is at most $p(w_J - w_{j_0})$, so at most $peJ$ plus a constant. For large $J$ the part of these $j$ with $w_{j+p} - w_j > 4p(e + 1)$ is again less than $\frac14$. So there is a scale $j$ with the three bounds, for the same constants. The rest does not change.

*The unitary theorem.* Let $\Gamma$ have $P(d)$ with an integer $d \geq 1$. By the first remark $\Gamma_\epsilon$ and its quotients in Step 2 have it. In Step 5 there are infinitely many $k$ with $b(k) \leq C'k^d$ for the generators $S'$. For large $k$ of this kind choose $m$ with $3q \cdot 2^m \leq k < 6q \cdot 2^m$. Then $2^{(d+1)m} \leq b(k) \leq C'(6q \cdot 2^m)^d$, so $2^m \leq C'(6q)^d$. This is false for large $m$.

*The kernel.* In @lem:grow-kernel let $b_G(k) \leq Ck^d$ with $k \geq 2$, and let $n = \lfloor k/2 \rfloor$. Then $(n + 1) \, b_K(n) \leq b_G(2n) \leq b_G(k) \leq C(2n + 1)^d \leq 3^d Cn^d$. So $b_K(n) \leq 3^d C n^{d-1}$ for infinitely many $n$, and $K$ has $P(d - 1)$.

*Gromov's theorem.* The claim of the induction is that a finitely generated group with $P(d)$ is virtually nilpotent. For $d = 0$ the function $b$ is at most $C$ at infinitely many places. It is nondecreasing, so $G$ is finite. For $d \geq 1$ the three steps are the same, with the four parts above.
:::

::: solution exr:grow-square-root
*The parts.* We have $aca = (d, a)$, $d = (1, b)$, $b = (a, c)$ and $c = (a, d)$. These are the images of $a, b, c, d$. So $\sigma$ respects products in both parts. The second part of $\sigma(w)$ is $w$, and the first part is the word in which $a, b, c, d$ are replaced by $d, 1, a, a$. It lies in $\langle a, d \rangle$. This group has at most $8$ elements, since $a^2 = d^2 = (ad)^4 = 1$, and it has $8$ since $ad$ has the order $4$ and $a$ is no power of $ad$.

*The lengths.* Let $w$ be a reduced word of length at most $n$. It has at most $\frac12(n + 1)$ letters $a$, and each of them becomes three letters. So $\sigma(w)$ has at most $n + (n + 1) = 2n + 1$ letters.

*The inequality.* For each $u \in B(n)$ choose a reduced word of length at most $n$, and let $\sigma(u) = (x_u, u)$ be the element of its image. For $u, v \in B(n)$ let
$$ g = \sigma(u) \cdot a \, \sigma(v) \, a = (x_u, u)(v, x_v) = (x_u v, \, u x_v) . $$
Its length is at most $2(2n + 1) + 2 = 4n + 4$. If we know $g$, $x_u$ and $x_v$, then we know $u$ and $v$. There are $64$ pairs $(x_u, x_v)$. So at most $64$ pairs $(u, v)$ give the same $g$, and $b(n)^2 \leq 64 \, b(4n + 4)$.

*The bound.* Let $\beta(n) = b(n)/64$. Then $\beta(4n + 4) \geq \beta(n)^2$. By the table in @sec:grow-opening $b(7) = 176$, so $\beta(7) \geq 2$. Let $n_0 = 7$ and $n_{i+1} = 4n_i + 4$. Then $\beta(n_i) \geq 2^{2^i}$, and $n_i + \frac43 = 4^i \cdot \frac{25}{3}$. For $n \geq 7$ choose $i$ with $n_i \leq n < n_{i+1}$. Then $n < 4^{i+1} \cdot \frac{25}{3}$, so $2^i > \frac{\sqrt{3n}}{10}$ and
$$ b(n) \geq b(n_i) \geq 2^{2^i} \geq 2^{0.17 \sqrt n} . $$
:::

::: solution exr:grow-abac
By @eq:grow-parts and @ex:grow-orders
$$ \begin{aligned} abac &= (c, a)(a, d) = (ca, ad) , \\ abad &= (c, a)(1, b) = (c, ab) , \\ acad &= (d, a)(1, b) = (d, ab) . \end{aligned} $$
The order of a pair is the least common multiple of the two orders. $ca$ is the inverse of $ac$, so it has the order $8$, and $ad$ has the order $4$. So $abac$ has the order $8$. The orders of $c$ and $d$ are $2$, and the order of $ab$ is $16$. So $abad$ and $acad$ have the order $16$.
:::

::: solution exr:grow-linear
Let $s(j)$ be the number of elements of length $j$.

*A short sphere.* There are at least $\frac{n}{2}$ integers $k$ with $\frac{n}{2} < k \leq n$, and the sum of their $s(k)$ is at most $b(n) \leq Cn$. So one of these $k$ has $s(k) \leq 2C$. Also $k > \frac{n}{2} \geq 4C^2 \geq 2C$, so $s(k) \leq k$.

*An infinite word.* Order the set $S$. For each $g \in G$ let $w(g)$ be the first one of the shortest words for $g$ in the order of a dictionary. If a part of $w(g)$ could be replaced by a word of the same length for the same element that comes earlier, then $w(g)$ would not be the first. So each part of $w(g)$ is again a word $w(h)$. There are infinitely many words $w(g)$, and $S$ is finite. So some first letter $s_1$ occurs infinitely often, among these words some second letter $s_2$ occurs infinitely often, and so on. This gives an infinite word $\xi = s_1s_2s_3 \cdots$ such that each finite part of it is a word $w(h)$.

*The word becomes periodic.* Let $p(j)$ be the number of different parts of length $j$ in $\xi$. Different parts are words $w(h)$ of different elements $h$ of length $j$, so $p(k) \leq s(k) \leq k$. Each part can be continued on the right, so $p$ is nondecreasing. If $p(1) = 1$, then $\xi$ has only one letter, and it is periodic with a period of length $1$. If $p(1) \geq 2$, then $p(j) = p(j + 1)$ for some $j < k$, since otherwise $p(k) \geq k + 1$. For this $j$ each part of length $j$ has only one letter that can follow it. Two of the first $p(j) + 1$ places in $\xi$ begin with the same part of length $j$, and from there $\xi$ goes on in the same way. So $\xi$ ends in $vvv \cdots$ with a word $v$ of length $l \leq p(j) \leq p(k) \leq 2C$.

*The subgroup.* Each part of $\xi$ is a shortest word, so $|v^i| = il$ for $i \geq 1$. So $v$ has infinite order. Let $Z = \langle v \rangle$, and let $m$ be the number of cosets $Zg$, or $m = \infty$. The graph with the cosets as vertices and the edges from $Zg$ to $Zgs$ is connected. So there is a coset for each distance from $Z$ up to the largest one, and at least $\min(m, \lfloor \frac{n}{2} \rfloor + 1)$ cosets have a distance of at most $\frac{n}{2}$. In each of them take an element $g$ with $|g| \leq \frac{n}{2}$. The elements $v^ig$ with $|i| \, l \leq \frac{n}{2}$ are different for different $i$ and cosets, and they lie in $B(n)$. The number of these $i$ is $2 \lfloor \frac{n}{2l} \rfloor + 1 \geq \frac{n}{2l} \geq \frac{n}{4C}$. So
$$ \frac{n}{4C} \cdot \min \Big( m, \Big\lfloor \frac{n}{2} \Big\rfloor + 1 \Big) \leq b(n) \leq Cn , $$
and the minimum is at most $4C^2$. Since $\lfloor \frac{n}{2} \rfloor + 1 > \frac{n}{2} \geq 4C^2$, the minimum is $m$. So $m \leq 4C^2$.

*Remark.* The source [@wilkievandendries1984] has a condition on one sphere and another bound for the index.
:::

::: solution exr:grow-harmonic-dimension
The number $E_n(f)$ is the square of a norm that comes from a scalar product on $\mathcal{H}_n$, since a function with $E_n(f) = 0$ is constant. For $|y| \leq 2$ the linear map $f \mapsto f(y) - f(1)$ on $\mathcal{H}_n$ is the product with one element $u_y \in \mathcal{H}_n$. Let $M$ be the symmetric matrix with the entries $u_y(x) - u_y(1)$, which are the products of $u_x$ and $u_y$. The map from $\mathcal{H}_n$ to $\mathbb{R}^{B(2)}$ with the coordinates $f(y) - f(1)$ has $M$ as the product with its adjoint. So the eigenvalues of $M$ are the values of $\sum_{|x| \leq 2}(f(x) - f(1))^2$ on orthogonal directions with $E_n(f) = 1$, and the largest eigenvalue is the maximum. A function on $B(n)$ that is $0$ on the sphere is orthogonal to $\mathcal{H}_n$ for $E_n$. So $u_y$ is the difference of two solutions of linear equations, one on the whole ball and one with the values $0$ on the sphere. The program finds both with conjugate gradients.

| | $n = 3$ | $n = 5$ | $n = 9$ |
| --- | --- | --- | --- |
| $\mathbb{Z}^2$, first and second | $20.34$ | $18.30$ | $16.99$ |
| $\mathbb{Z}^2$, third | $8.10$ | $2.86$ | $0.86$ |
| $H(\mathbb{Z})$, first and second | $232.4$ | $137.9$ | $115.4$ |
| $H(\mathbb{Z})$, third | $232.4$ | $50.9$ | $15.1$ |

In both groups two eigenvalues stay large and the third one becomes small. A harmonic function $f$ with $\operatorname{Lip}(f) \leq 1$ has $E_n(f) \leq |S|$ for all $n$. If three of them had independent restrictions to $B(2)$, up to constants, then three eigenvalues would stay above a positive bound. So the numbers suggest that the harmonic Lipschitz functions have dimension $2$ up to constants in both groups. For $\mathbb{Z}^2$ we proved this in @ex:grow-harmonic. They are the combinations of $p$ and $q$.
:::

::: solution exr:grow-lean-submultiplicative
We use induction on $n$. The step takes the inequality for $n$ and $1$.

```lean
example (b : ℕ → ℕ) (k : ℕ) (h0 : b 0 = 1) (h1 : b 1 = 2 * k + 1)
    (hb : ∀ m n, b (m + n) ≤ b m * b n) (n : ℕ) :
    b n ≤ (2 * k + 1) ^ n := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    calc b (n + 1) ≤ b n * b 1 := hb n 1
      _ ≤ (2 * k + 1) ^ n * (2 * k + 1) := by
        rw [h1]
        exact Nat.mul_le_mul_right _ ih
      _ = (2 * k + 1) ^ (n + 1) := (pow_succ _ n).symm
```
:::
