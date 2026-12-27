---
title: Solutions
---

## Check yourself

::: answer chk:gelf-examples
1. $\cos^2 t = \frac12 + \frac14 e^{2 i t} + \frac14 e^{-2 i t}$, so $c_0 = \frac12$, $c_{\pm 2} = \frac14$, the other coefficients are $0$, and the norm is $1$.
2. Take $f(t) = 1 - e^{i t} + e^{-i t} = 1 - 2 i \sin t$. Then $\lVert f \rVert_W = 3$, and $|f(t)| = \sqrt{1 + 4 \sin^2 t} \le \sqrt5$, so $\lVert f \rVert_\infty = \sqrt5 \approx 2.236$.
3. The mean is the coefficient $c_0$ of $1/(2 + \cos t)$, which is $\frac{1}{\sqrt3}$.
:::

::: answer chk:gelf-algebras
1. $(1 - a)^{-1} - 1 = \sum_{n \ge 1} a^n$, and $\lVert \sum_{n \ge 1} a^n \rVert \le \sum_{n \ge 1} \lVert a \rVert^n = \lVert a \rVert / (1 - \lVert a \rVert)$.
2. $z - f$ is invertible in $C[-1, 2]$ exactly when it has no zero, so $\sigma(f) = f([-1, 2]) = [0, 4]$ and $r(f) = 4$. Also $\lVert f^n \rVert^{1/n} = (4^n)^{1/n} = 4$.
3. $N^2 = 0$. For $z \ne 0$, $(z - N)^{-1} = (z + N) / z^2$, and $N$ is not invertible. So $\sigma(N) = \{0\}$ and $r(N) = 0$, while $\lVert N \rVert = 1$.
:::

::: answer chk:gelf-characters
1. Let $\varphi$ be a character. Then $\varphi(1) = 1$, so $\ker \varphi$ is a subspace of codimension $1$ that does not contain $1$. Its closure is a subspace that contains $\ker \varphi$. It does not contain $1$, since each $a$ with $\lVert 1 - a \rVert < 1$ is invertible and so $\varphi(a) \ne 0$. So the closure is $\ker \varphi$.
2. The ideal $\{ f : f(\frac12) = 0 \}$, the kernel of $\delta_{1/2}$.
3. No. It is a proper ideal, and it lies in the ideal $\{ f : f(0) = 0 \}$. It is smaller, since $f(s) = s$ lies in the second ideal and not in the first.
:::

::: answer chk:gelf-transform
1. $\hat{x}(e^{i t}) = e^{i t} + e^{-i t} = 2 \cos t$, so $\sigma(x) = [-2, 2]$.
2. No. The transform $1 + w + w^2$ vanishes at $w = e^{2 \pi i / 3} \in \mathbb{T}$.
3. By @prop:gelf-disc and part 3 of @thm:gelf-transform, $r(x) = \max_{|w| \le 1} |\sum_n x_n w^n| \ge \sum_n x_n = \lVert x \rVert_1$, with $w = 1$. Also $r(x) \le \lVert x \rVert_1$.
:::

::: answer chk:gelf-c-star
1. $\lVert u \rVert^2 = \lVert u^* u \rVert = \lVert 1 \rVert = 1$, and in the same way $\lVert u^* \rVert = 1$. Let $z \in \sigma(u)$. Then $|z| \le 1$, and $z \ne 0$ since $u$ is invertible. From $z^{-1} - u^{-1} = z^{-1} u^{-1} (u - z)$, $z^{-1} \in \sigma(u^{-1})$, so $|z^{-1}| \le \lVert u^* \rVert = 1$. Hence $|z| = 1$.
2. $\lVert a \rVert^2 = \lVert a^* a \rVert \le \lVert a^* \rVert \lVert a \rVert$, so $\lVert a \rVert \le \lVert a^* \rVert$. Apply this to $a^*$, with $(a^*)^* = a$.
3. $h^2 = I$, and $h$ has the eigenvalues $1$ and $-1$, so $\sigma(h) = \{1, -1\}$ and $r(h) = 1$. Since $h$ permutes the coordinates, $\lVert h \rVert = 1 = r(h)$.
:::

::: answer chk:gelf-functional-calculus
1. $f(T) = \frac16 P_1 + P_2 = \frac{1}{30} \begin{pmatrix} 10 & -10 \\ -10 & 25 \end{pmatrix}$, with the rows $(\frac13, -\frac13)$ and $(-\frac13, \frac56)$. Since $\det T = 6$, $T^{-1} = \frac16 \begin{pmatrix} 2 & -2 \\ -2 & 5 \end{pmatrix}$, the same matrix.
2. On $\sigma(T) \subseteq \mathbb{R}$, $\overline{u} = u$. So $T^* = \overline{u}(T) = u(T) = T$.
3. Index $\ell^2$ from 1 as in Chapter 3. Then $(S^*)^* S^* = S S^* = P$, the orthogonal projection onto $\{ x : x_1 = 0 \}$ (@prop:bop-shift-isometry). $P$ is positive with $P^2 = P$, so $|S^*| = P$. The range of $P$ is closed, $U (P x) = S^* x$ there, and $U e_1 = 0$. Since $S^* e_1 = 0$, $U = S^*$, which is not unitary.
:::

::: answer chk:gelf-applications
1. $\sigma(T_g) = g([0, 1]) = [0, \frac14]$.
2. $M_g^* M_g = M_{|g|^2} = I$ and $M_g M_g^* = I$, so $M_g$ is unitary. By @cor:gelf-multiplication, $\sigma(M_g) = \{ e^{i \theta} : 0 \le \theta \le \pi \}$, the upper half of the circle.
3. $(f * f)(x)$ is the length of $[0, 1] \cap [x - 1, x]$: it is $x$ on $[0, 1]$, $2 - x$ on $[1, 2]$ and $0$ elsewhere. Also $\varphi_\xi(f) = (1 - e^{-i \xi}) / (i \xi)$. Integration by parts gives $\varphi_\xi(f * f) = (2 e^{-i \xi} - 1 - e^{-2 i \xi}) / \xi^2 = - (1 - e^{-i \xi})^2 / \xi^2$, which is $\varphi_\xi(f)^2$.
:::

## Exercises

::: solution exr:gelf-inverse-l1
1. $\lVert \frac12 e_1 \rVert_1 = \frac12 < 1$ and $e_1^n = e_n$. By @prop:gelf-units-open, the inverse is $\sum_{n \ge 0} 2^{-n} e_n$. Indeed $(e_0 - \frac12 e_1) * \sum_n 2^{-n} e_n = \sum_n 2^{-n} e_n - \sum_n 2^{-n-1} e_{n+1} = e_0$.
2. In $\ell^1(\mathbb{Z})$, $e_1 - \frac12 e_0 = e_1 * (e_0 - \frac12 e_{-1})$. Here $e_1$ has the inverse $e_{-1}$, and $e_0 - \frac12 e_{-1}$ has the inverse $\sum_{n \ge 0} 2^{-n} e_{-n}$ as in part 1. So the inverse is $\sum_{n \ge 0} 2^{-n} e_{-n-1}$. In $\ell^1(\mathbb{N})$ the character $\varphi_{1/2}$ of @prop:gelf-disc gives $\varphi_{1/2}(e_1 - \frac12 e_0) = 0$. An invertible $a$ has $\varphi(a) \varphi(a^{-1}) = 1$ for each character, so $e_1 - \frac12 e_0$ is not invertible there.
:::

::: solution exr:gelf-c2
1. Let $\epsilon_1 = (1, 0)$ and $\epsilon_2 = (0, 1)$. For a character $\varphi$, $\varphi(\epsilon_j)^2 = \varphi(\epsilon_j)$, $\varphi(\epsilon_1) \varphi(\epsilon_2) = \varphi(0) = 0$, and $\varphi(\epsilon_1) + \varphi(\epsilon_2) = \varphi(1) = 1$. So one of the values is $1$ and the other $0$, and $\varphi(a) = a_1$ or $\varphi(a) = a_2$. Both maps are characters, so $\Delta(\mathbb{C}^2)$ has two points, and $\sigma(a) = \{a_1, a_2\}$ by part 2 of @thm:gelf-transform.
2. Let $E_{j k}$ be the matrix units, and let $\varphi$ be a character. Since $E_{1 2}^2 = 0$, $\varphi(E_{1 2}) = 0$, and in the same way $\varphi(E_{2 1}) = 0$. Then $\varphi(E_{1 1}) = \varphi(E_{1 2}) \varphi(E_{2 1}) = 0$, $\varphi(E_{2 2}) = \varphi(E_{2 1}) \varphi(E_{1 2}) = 0$, and $\varphi(I) = \varphi(E_{1 1} + E_{2 2}) = 0$. But $\varphi(I) = 1$ for a character.
:::

::: solution exr:gelf-c-star-ck
1. $f \mapsto \overline{f}$ is conjugate linear, $\overline{\overline{f}} = f$ and $\overline{f g} = \overline{g} \, \overline{f}$. Also $\lVert \overline{f} f \rVert_\infty = \max |f|^2 = \lVert f \rVert_\infty^2$.
2. The map is conjugate linear, and $(x^*)^* = x$. For the product, $((x * y)^*)_n = \sum_k \overline{x_k} \, \overline{y_{-n-k}} = \sum_k (x^*)_{-k} (y^*)_{n+k} = (y^* * x^*)_n$. The norm is kept, since $x^*$ has the same moduli as $x$. For $x = e_0 + e_1 - e_2$, $x^* = e_0 + e_{-1} - e_{-2}$. The product of $1 + w - w^2$ and $1 + w^{-1} - w^{-2}$ is $3 - w^2 - w^{-2}$, so $x^* x = 3 e_0 - e_2 - e_{-2}$. Then $\lVert x^* x \rVert_1 = 5$ and $\lVert x \rVert_1^2 = 9$. So $\ell^1(\mathbb{Z})$ is not a C*-algebra with this involution.
:::

::: solution exr:gelf-weighted
1. The map $x \mapsto (2^{|n|} x_n)$ is an isometry of $\ell^1_\omega(\mathbb{Z})$ onto $\ell^1(\mathbb{Z})$, so the space is complete. Since $2^{|n|} \le 2^{|k|} \, 2^{|n - k|}$, the computation of Section 11.1 gives $\lVert x * y \rVert_\omega \le \lVert x \rVert_\omega \lVert y \rVert_\omega$. The unit is $e_0$, with norm $1$.
2. Let $\varphi$ be a character and $w = \varphi(e_1)$. Then $w \ne 0$, since $e_1$ has the inverse $e_{-1}$. By @lem:gelf-character-norm, $|w|^n = |\varphi(e_n)| \le \lVert e_n \rVert_\omega = 2^{|n|}$ for each $n \in \mathbb{Z}$. With $n \to \infty$ this gives $|w| \le 2$, and with $n \to -\infty$ it gives $|w| \ge \frac12$. The finite sequences are dense and $\varphi$ is continuous, so $\varphi(x) = \sum_n x_n w^n$. Conversely, for $\frac12 \le |w| \le 2$ we have $|w^n| \le 2^{|n|}$, so the series converges absolutely, and it is multiplicative by the grouping of Section 11.1. By part 2 of @thm:gelf-transform, $\sigma(e_1) = \{ w : \frac12 \le |w| \le 2 \}$.
3. The transform $2 - w$ vanishes at $w = 2$, so $2 e_0 - e_1$ is not invertible in $\ell^1_\omega(\mathbb{Z})$. On $\mathbb{T}$, $2 - w$ has no zero, so it is invertible in $\ell^1(\mathbb{Z})$, with the inverse $\sum_{n \ge 0} 2^{-n-1} e_n$. This inverse has $\lVert \cdot \rVert_\omega = \sum_n \frac12 = \infty$.
:::

::: solution exr:gelf-bidisc
1. The proof for $\ell^1(\mathbb{N})$ works with pairs of indices: the double sums converge absolutely and may be regrouped. The unit is $e_{0 0}$.
2. Let $\varphi$ be a character, $w_1 = \varphi(e_{1 0})$ and $w_2 = \varphi(e_{0 1})$. Since $e_{1 0}^n = e_{n 0}$ has norm $1$, $|w_1|^n \le 1$ and $|w_1| \le 1$, and in the same way $|w_2| \le 1$. As $e_{j k} = e_{1 0}^j e_{0 1}^k$, $\varphi(e_{j k}) = w_1^j w_2^k$, and continuity gives the formula. Conversely, each point of the closed bidisc gives a character, by absolute convergence and regrouping. The map from the bidisc to $\Delta$ is one to one, since $\varphi(e_{1 0})$ and $\varphi(e_{0 1})$ recover the point. It is continuous for the weak-star topology, since each $\varphi(x)$ is a uniform limit of polynomials in $w_1$ and $w_2$. By @thm:tcpt-homeomorphism it is a homeomorphism.
3. No. Its transform $1 - \frac12 w_1 - \frac12 w_2$ vanishes at $(1, 1)$.
:::

::: solution exr:gelf-cos-squared
1. $(2 + \cos t)^2$ lies in $W$ and has no zero, so $f \in W$ by @thm:gelf-wiener. Also $f$ is the product of $1/(2 + \cos t)$ with itself, which lies in $W$ by @eq:gelf-two-plus-cos, and $W$ is closed under products by @eq:gelf-product.
2. By @eq:gelf-product, $c_n = \frac13 \sum_k (-r)^{|k| + |n - k|}$. Let $n \ge 0$. For $0 \le k \le n$ the exponent is $n$, with $n + 1$ such $k$. For $k = -j$ and $k = n + j$ with $j \ge 1$ it is $n + 2 j$. So
$$ c_n = \frac13 (-r)^n \Big( n + 1 + \frac{2 r^2}{1 - r^2} \Big) = \frac13 (-r)^n \Big( n + \frac{1 + r^2}{1 - r^2} \Big) . $$
Here $1 + r^2 = 8 - 4 \sqrt3 = 4 r$ and $1 - r^2 = 4 \sqrt3 - 6 = 2 \sqrt3 \, r$, so the fraction is $\frac{2}{\sqrt3}$. This gives the formula for $n \ge 0$, and $c_{-n} = c_n$ since $f$ is even. Numerically $c_0 = 0.384900$, $c_1 = -0.192450$ and $c_2 = 0.075499$.
3. $(-1)^n c_n = |c_n|$, so $\lVert f \rVert_W = \sum_n (-1)^n c_n = f(\pi) = 1$.
:::

::: solution exr:gelf-not-dense
1. $\hat{x}(e^{i t}) = \sum_n x_n e^{i n t}$ converges uniformly, and $\frac{1}{2 \pi} \int_0^{2 \pi} e^{i n t} \, dt = 0$ for $n \ge 1$. So the mean is $x_0 = \hat{x}(0)$.
2. Suppose that $\lVert \hat{x} - g \rVert_\infty < \frac12$. Since $g(0) = 0$, $|\hat{x}(0)| < \frac12$. On the circle $g = 1$, so $\operatorname{Re} \hat{x}(e^{i t}) > \frac12$, and the mean of part 1 has real part $> \frac12$. This contradicts $|\hat{x}(0)| < \frac12$. So $g \in C(\overline{\mathbb{D}})$ has the distance at least $\frac12$ from the range.
:::

::: solution exr:gelf-c1
1. $(f g)' = f' g + f g'$, so $\lVert f g \rVert \le \lVert f \rVert_\infty \lVert g \rVert_\infty + \lVert f' \rVert_\infty \lVert g \rVert_\infty + \lVert f \rVert_\infty \lVert g' \rVert_\infty \le \lVert f \rVert \lVert g \rVert$. If $(f_n)$ is a Cauchy sequence, then $f_n \to f$ and $f_n' \to h$ uniformly, and $f_n(x) = f_n(0) + \int_0^x f_n'$ gives $f(x) = f(0) + \int_0^x h$. So $f \in A$, $f' = h$ and $f_n \to f$ in $A$. The unit is $1$, with norm $1$.
2. Each $\delta_s$ is a character. Let $\varphi$ be a character and $s = \varphi(u)$. For $z \notin [0, 1]$, $z - u$ has the inverse $1/(z - x)$ in $A$, so $\varphi(u) \ne z$ and $s \in [0, 1]$. Then $\varphi(p) = p(s)$ for each polynomial $p$. Polynomials are dense in $A$: given $f$ and $\varepsilon > 0$, take a polynomial $q$ with $\lVert f' - q \rVert_\infty < \varepsilon$ (@thm:sw-stone-weierstrass), and $p(x) = f(0) + \int_0^x q$. Then $\lVert f - p \rVert < 2 \varepsilon$. Since $\varphi$ is continuous (@lem:gelf-character-norm), $\varphi = \delta_s$.
3. $\hat{u} = u$ on $[0, 1]$, so $r(u) = \lVert \hat{u} \rVert_\infty = 1$, while $\lVert u \rVert = 1 + 1 = 2$.
:::

::: solution exr:gelf-exponential
1. $\sum_n \lVert a^n \rVert / n! \le e^{\lVert a \rVert}$, so the series converges absolutely. The Cauchy product of two absolutely convergent series and the binomial formula, which holds since $a b = b a$, give $e^a e^b = \sum_n \sum_k \frac{a^k b^{n-k}}{k! \, (n - k)!} = e^{a + b}$. So $e^a e^{-a} = e^0 = 1$.
2. For a character $\varphi$, continuity gives $\varphi(e^a) = \sum_n \varphi(a)^n / n! = e^{\varphi(a)}$. By part 2 of @thm:gelf-transform, $\sigma(e^a) = \{ e^{\varphi(a)} : \varphi \in \Delta(A) \} = \{ e^z : z \in \sigma(a) \}$.
3. The involution keeps the norm (@chk:gelf-c-star), so it is continuous, and $(e^{i h})^* = \sum_n (-i h)^n / n! = e^{-i h}$. The closed subalgebra generated by $1$ and $h$ is commutative, and part 1 there gives $e^{i h} e^{-i h} = 1 = e^{-i h} e^{i h}$.
:::

::: solution exr:gelf-polar
1. $T^* T$ is the diagonal matrix with the entries $0$ and $1$, a projection, so $|T| = T^* T$. Its range is spanned by $e_2$, with $U e_2 = T e_2 = e_1$, and $U e_1 = 0$. So $U = T$, and $T = T |T|$.
2. $M_g^* M_g = M_{|g|^2}$, and $M_{|g|}$ is positive with this square, so $|M_g| = M_{|g|}$ by part 1 of @prop:gelf-square-root. Let $Z = \{ g = 0 \}$, and let $v = g / |g|$ off $Z$ and $v = 0$ on $Z$. Then $U = M_v$. Indeed $M_v M_{|g|} = M_g$. The closure of the range of $M_{|g|}$ is the set of the $f$ with $f = 0$ on $Z$: for such $f$, $f_n = f \, \mathbf{1}_{\{|g| > 1/n\}} / |g|$ gives $M_{|g|} f_n \to f$. On it $M_v$ keeps the norm, and $M_v = 0$ on its orthogonal complement.
3. Let $T$ be normal. Then $T^* T$ is normal, and $|T| = f(T^* T)$ lies in $C^*(T)$, which is commutative. So $|T|$ commutes with $T$ and with $|T|^{-1}$, and $|T| U = |T| T |T|^{-1} = T = U |T|$. Conversely, let $U |T| = |T| U$, with $U$ unitary by part 3 of @prop:gelf-square-root. Taking adjoints, $|T| U^* = U^* |T|$. Then $T T^* = U |T| \, |T| U^* = |T| U U^* |T| = |T|^2 = T^* T$.
:::

::: solution exr:gelf-real-mazur
1. The product is associative, commutative and complex bilinear, with $i (x + i y) = - y + i x$ and the unit $1 + i 0$. Let $\lVert x + i y \rVert_0 = \lVert x \rVert + \lVert y \rVert$. Then $\lVert z w \rVert_0 \le \lVert z \rVert_0 \lVert w \rVert_0$ by the triangle inequality. The vector $e^{i \theta} (x + i y)$ is $(x \cos \theta - y \sin \theta) + i (x \sin \theta + y \cos \theta)$, so $\lVert z \rVert_1 = \sup_\theta \lVert e^{i \theta} z \rVert_0$. Hence $\lVert \lambda z \rVert_1 = |\lambda| \lVert z \rVert_1$ for $\lambda \in \mathbb{C}$, and $\lVert z \rVert_0 \le \lVert z \rVert_1 \le 2 \lVert z \rVert_0$, so the norm is complete. Also $\lVert e^{i \theta} z w \rVert_0 \le \lVert e^{i \theta} z \rVert_0 \lVert w \rVert_0 \le \lVert z \rVert_1 \lVert w \rVert_1$. The norm $\lVert z \rVert_2 = \sup \{ \lVert z w \rVert_1 : \lVert w \rVert_1 \le 1 \}$ is submultiplicative, has $\lVert 1 \rVert_2 = 1$, and satisfies $\lVert z \rVert_1 / \lVert 1 \rVert_1 \le \lVert z \rVert_2 \le \lVert z \rVert_1$.
2. Let $z = \alpha + i \beta$ and $q = a^2 - 2 \alpha a + \alpha^2 + \beta^2 \in A$. Then $q = (a - z)(a - \overline{z})$ in $B$. If $q \ne 0$, then $q$ has an inverse in $A$, hence in $B$, and $a - z$ is invertible in $B$, since $B$ is commutative. This contradicts $z \in \sigma_B(a)$. So $q = 0$. The spectrum $\sigma_B(a)$ is not empty by @prop:gelf-spectrum.
3. Let $a \in A$ and $\alpha + i \beta \in \sigma_B(a)$. If $\beta = 0$, then $(a - \alpha)^2 = 0$, and $a = \alpha 1$, since $A$ has no zero divisors. If $\beta \ne 0$, then $j = (a - \alpha) / \beta$ satisfies $j^2 = -1$. So either $A = \mathbb{R} 1$, or $A$ contains some $j$ with $j^2 = -1$. In the second case, each $a \notin \mathbb{R} 1$ is $\alpha + \beta j'$ with $j'^2 = -1$. Then $(j' - j)(j' + j) = 0$, so $j' = \pm j$, and $A = \mathbb{R} 1 + \mathbb{R} j$, which is isomorphic to $\mathbb{C}$.
:::

::: solution exr:gelf-isometric-transform
1. If the transform keeps the norm, then $\lVert a^2 \rVert = \lVert \hat{a}^2 \rVert_\infty = \lVert \hat{a} \rVert_\infty^2 = \lVert a \rVert^2$. Conversely, induction gives $\lVert a^{2^k} \rVert = \lVert a \rVert^{2^k}$. So $r(a) = \lim_k \lVert a^{2^k} \rVert^{2^{-k}} = \lVert a \rVert$ by @prop:gelf-radius, and $\lVert \hat{a} \rVert_\infty = r(a)$ by part 3 of @thm:gelf-transform.
2. For $u(x) = x$, $\lVert u^2 \rVert = 1 + 2 = 3$, and $\lVert u \rVert^2 = 4$.
:::

::: solution exr:gelf-wiener-two
Use $\ell^1(\mathbb{Z}^2)$, the families $(x_{m n})$ with $\sum |x_{m n}| < \infty$ and the product $(x * y)_{m n} = \sum_{j, k} x_{j k} \, y_{m - j, \, n - k}$. As in Section 11.1, it is a commutative Banach algebra with the unit $e_{0 0}$. Let $\varphi$ be a character, $w_1 = \varphi(e_{1 0})$ and $w_2 = \varphi(e_{0 1})$. Since $e_{1 0}$ and its inverse $e_{-1, 0}$ have norm $1$, $|w_1| \le 1$ and $|w_1^{-1}| \le 1$, so $|w_1| = 1$, and $|w_2| = 1$ in the same way. By continuity, $\varphi(x) = \sum x_{m n} w_1^m w_2^n$, and each point of $\mathbb{T}^2$ gives a character. With $w_1 = e^{i s}$ and $w_2 = e^{i t}$, the transform of $x = (c_{m n})$ is $f(s, t) \ne 0$. By part 4 of @thm:gelf-transform, $x$ has an inverse $y$. Applying the character at $(s, t)$ to $x * y = e_{0 0}$ gives $f(s, t) \sum y_{m n} e^{i (m s + n t)} = 1$.
:::

::: solution exr:gelf-c-star-norm
1. If $z - a$ has the inverse $b$, then $\pi(b)$ is the inverse of $z - \pi(a)$, since $\pi(1) = 1$. So $\sigma(\pi(a)) \subseteq \sigma(a)$, and $r(\pi(a)) \le r(a)$.
2. $a^* a$ and $\pi(a^* a) = \pi(a)^* \pi(a)$ are self-adjoint. By @eq:gelf-c-star and part 2 of @prop:gelf-self-adjoint-real, $\lVert \pi(a) \rVert^2 = \lVert \pi(a^* a) \rVert = r(\pi(a^* a)) \le r(a^* a) = \lVert a^* a \rVert = \lVert a \rVert^2$.
3. If two norms make the algebra a C*-algebra, the identity map is a map as in part 2 in both directions. So each norm is at most the other.
:::

::: solution exr:gelf-gelfand1941
1. By part 1 of @prop:gelf-maximal, the maximal ideals are the kernels of the characters. So $a$ lies in the radical exactly when $\varphi(a) = 0$ for each character, that is, when $\hat{a} = 0$. By part 3 of @thm:gelf-transform and @prop:gelf-radius, this holds exactly when $\lVert a^n \rVert^{1/n} \to 0$.
2. The substitution $y \mapsto x - y$ gives $f * g = g * f$. By Fubini's theorem, $\int_0^1 |f * g| \le \int_0^1 |g(y)| \int_y^1 |f(x - y)| \, dx \, dy \le \lVert f \rVert_1 \lVert g \rVert_1$. Associativity follows in the same way.
3. By induction, $|f^{* n}(x)| \le \lVert f \rVert_\infty^n x^{n-1} / (n - 1)!$: the step is $\int_0^x \lVert f \rVert_\infty \lVert f \rVert_\infty^n y^{n-1} / (n - 1)! \, dy = \lVert f \rVert_\infty^{n+1} x^n / n!$. Integrate over $[0, 1]$.
4. The norm is submultiplicative, since $\lVert f * g + \lambda g + \mu f \rVert_1 + |\lambda \mu| \le (\lVert f \rVert_1 + |\lambda|)(\lVert g \rVert_1 + |\mu|)$, and the unit is $(0, 1)$. Let $\varphi$ be a character. For bounded $f$, part 3 and @lem:gelf-character-norm give $|\varphi(f, 0)|^n = |\varphi(f^{* n}, 0)| \le \lVert f \rVert_\infty^n / n!$. So $|\varphi(f, 0)| \le \lVert f \rVert_\infty (n!)^{-1/n} \to 0$. The bounded functions are dense in $L^1[0, 1]$ and $\varphi$ is continuous, so $\varphi(f, 0) = 0$ for each $f$, and $\varphi(f, \lambda) = \lambda$. The radical is the kernel of this one character, $L^1[0, 1] \times \{0\}$. A character $\psi$ of $L^1[0, 1]$ would give the character $(f, \lambda) \mapsto \psi(f) + \lambda$ of $A_1$, which is not of this form. So $L^1[0, 1]$ has no characters at all.
:::

::: solution exr:gelf-gelfandnaimark1943
1. For $h = h^*$ and real $t$, $\lVert h + i t \rVert^2 = \lVert (h - i t)(h + i t) \rVert = \lVert h^2 + t^2 \rVert \le \lVert h \rVert^2 + t^2$. Write $\omega(h) = \alpha + i \beta$. Then $\alpha^2 + (\beta + t)^2 = |\omega(h + i t)|^2 \le \lVert h \rVert^2 + t^2$, so $2 \beta t \le \lVert h \rVert^2$ for all $t$, and $\beta = 0$. For $p = a^* a$ with $\lVert p \rVert \le 1$, $\sigma(p) \subseteq [0, 1]$, so $\lVert 1 - p \rVert = r(1 - p) \le 1$ by part 2 of @prop:gelf-self-adjoint-real. Then $1 - \omega(p) = \omega(1 - p) \le 1$, and $\omega(p) \ge 0$. Scaling gives $\omega(a^* a) \ge 0$ for each $a$.
2. $\omega((a + \lambda b)^* (a + \lambda b)) \ge 0$ for all $\lambda \in \mathbb{C}$. With $\lambda = 1$ and $\lambda = i$ this gives $\omega(b^* a) = \overline{\omega(a^* b)}$, and then the proof of the Cauchy-Schwarz inequality gives $|\omega(a^* b)|^2 \le \omega(a^* a) \, \omega(b^* b)$. By this inequality, $N$ is the set of the $a$ with $\omega(c^* a) = 0$ for each $c \in A$, so it is a subspace. For $a \in N$ and $b \in A$, $\omega((b a)^* (b a)) = \omega((b^* b a)^* a) = 0$.
3. $\sigma(a^* a) \subseteq [0, \lVert a \rVert^2]$, since $r(a^* a) = \lVert a^* a \rVert = \lVert a \rVert^2$. Let $C$ be the closed subalgebra generated by $1$ and $a^* a$, a commutative C*-algebra, and $k = \lVert a \rVert^2 - a^* a$. The proof of @lem:gelf-permanence works in $A$ in place of $B(H)$, so $\sigma_C(k) = \sigma(k) \subseteq [0, \lVert a \rVert^2]$. By @thm:gelf-naimark there is a self-adjoint $c \in C$ with $\hat{c} = \sqrt{\hat{k}}$, so $c^2 = k$. Then $\lVert a \rVert^2 b^* b - b^* a^* a b = (c b)^* (c b)$, and part 1 gives the inequality.
4. By part 3, $\lVert [a b] \rVert^2 = \omega(b^* a^* a b) \le \lVert a \rVert^2 \lVert [b] \rVert^2$. So $\pi_\omega(a)$ is well defined on $A / N$, bounded by $\lVert a \rVert$, and extends to $H_\omega$. It is linear and multiplicative in $a$. Also $\langle [c], \pi_\omega(a) [b] \rangle = \omega(c^* a b) = \langle \pi_\omega(a^*) [c], [b] \rangle$, and $\langle [1], \pi_\omega(a) [1] \rangle = \omega(a)$.
5. The transform of $a^* a$ in $C$ takes the value $\lVert a^* a \rVert = \lVert a \rVert^2$ at some character $\psi$ of $C$, since $\sigma(a^* a) \subseteq [0, \lVert a \rVert^2]$ contains $r(a^* a)$. Here $\lVert \psi \rVert = 1 = \psi(1)$ by @lem:gelf-character-norm. By the complex form of @thm:hahn-norming (part 3 of @exr:hahn-complex-real), $\psi$ extends to a linear map $\omega$ on $A$ with $\lVert \omega \rVert = 1$, a state. Then $\lVert \pi_\omega(a) [1] \rVert^2 = \omega(a^* a) = \lVert a \rVert^2$ and $\lVert [1] \rVert^2 = \omega(1) = 1$, so $\lVert \pi_\omega(a) \rVert \ge \lVert a \rVert$. With part 4, the direct sum $\pi(a) = \bigoplus_\omega \pi_\omega(a)$ on $\bigoplus_\omega H_\omega$ has $\lVert \pi(a) \rVert = \sup_\omega \lVert \pi_\omega(a) \rVert = \lVert a \rVert$.
:::

::: solution exr:gelf-fft-aliasing
1. As in Section 11.1, with $s = \sqrt{a^2 - 1}$ and $r = a - s$, the roots of $z^2 + 2 a z + 1$ are $-r$ and $-1/r$, and $1/r - r = 2 s$. So $\frac{1}{a + \cos t} = \frac{1}{s} \sum_n (-r)^{|n|} e^{i n t}$.
2. Call `Inverse(Seq{Lo: -1, C: []float64{0.5, 2, 0.5}}, N)` and compare the entry for $n = 0$ with $1/\sqrt3$. The error is $\sum_{m \ne 0} d_{m N} = \frac{2}{\sqrt3} \frac{r^N}{1 - r^N}$, since $N$ is even.

| $N$ | error in $d_0$ | formula |
| --- | --- | --- |
| $4$ | $5.983064 \cdot 10^{-3}$ | $5.983064 \cdot 10^{-3}$ |
| $8$ | $3.068319 \cdot 10^{-5}$ | $3.068319 \cdot 10^{-5}$ |
| $16$ | $8.15283 \cdot 10^{-10}$ | $8.15283 \cdot 10^{-10}$ |
| $32$ | $0$ | $5.76 \cdot 10^{-19}$ |

For $N = 32$ the error is below the rounding of double precision.

3. For $a = 1.01$, $s = 0.141774$ and $r = 0.868226$. The error is $\frac{2}{s} \frac{r^N}{1 - r^N}$: it is $1.97 \cdot 10^{-7}$ for $N = 128$ and $2.75 \cdot 10^{-15}$ for $N = 256$. So $N = 256$. The zeros $-r$ and $-1/r$ are now close to the circle, so the coefficients decay slowly, and the factor $1/s \approx 7.05$ is large.
:::

::: solution exr:gelf-lean
```lean
import Mathlib.Analysis.Normed.Algebra.GelfandFormula
import Mathlib.Analysis.Complex.Basic

open Filter Topology ENNReal

example {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] (a : A) :
    Tendsto (fun n : ℕ => (‖a ^ n‖₊ : ℝ≥0∞) ^ (1 / n : ℝ)) atTop
      (𝓝 (spectralRadius ℂ a)) :=
  spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius a

example {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] [NormOneClass A]
    (a : A) (n : ℕ) :
    spectralRadius ℂ a ≤ (‖a ^ (n + 1)‖₊ : ℝ≥0∞) ^ (1 / (n + 1) : ℝ) := by
  simpa using spectrum.spectralRadius_le_pow_nnNorm_pow_one_div ℂ a n
```

Mathlib takes the spectral radius in `ℝ≥0∞`, so the norms are cast there. The second statement is the inequality $r(a) \le \lVert a^{n+1} \rVert^{1/(n+1)}$, which follows from $z^{n+1} \in \sigma(a^{n+1})$ for $z \in \sigma(a)$, and `NormOneClass A` is the condition $\lVert 1 \rVert = 1$ of @def:gelf-banach-algebra.
:::
