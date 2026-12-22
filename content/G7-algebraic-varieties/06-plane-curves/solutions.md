---
title: Solutions
---

## Check yourself

::: answer chk:pcrv-opening
1. The lowest part of $x^3 + y^3 - 3xy$ is $-3xy$. For the second curve we compute $(1 + x)^2 + (1 + y)^2 - 2 = 2x + 2y + x^2 + y^2$, so the lowest part is $2x + 2y$.
2. We get $ty = t^2x^2 + t^3x^3$, that is, $y = tx^2 + t^2x^3$. For small $t$ we see the line $y = 0$.
3. Over $\mathbb{C}$ we have $x^2 + y^2 = (y - ix)(y + ix)$. These are two lines that cross at the origin, and the origin is their only real point.
:::

::: answer chk:pcrv-curves
1. The form is $x^2z(y - z)(y + z)$. The component $x$ has multiplicity $2$, and $z$, $y - z$ and $y + z$ have multiplicity $1$. In characteristic $2$ the form is $x^2z(y + z)^2$. Then there are three components, and $x$ and $y + z$ have multiplicity $2$.
2. By @eq:pcrv-dimension it is $5 \cdot 8/2 = 20$.
3. For $z = 0$ we get $x^3 + y^3 = 0$. So the points are $[1 : -\varepsilon : 0]$ with $\varepsilon^3 = 1$, three points.
:::

::: answer chk:pcrv-multiplicity
1. The lowest part is $x^3 - xy^2 = x(x - y)(x + y)$. The multiplicity is $3$, and the tangent lines are $x = 0$, $y = x$ and $y = -x$. They are different because $\operatorname{char} k \ne 2$. So the origin is an ordinary triple point.
2. The lowest part of $L^3$ is the third power of the equation of $L$. So the multiplicity is $3$, and $L$ is the only tangent line, with multiplicity $3$.
3. Put $p = [0 : 0 : 1]$. The polynomial $F(x, y, 1)$ is not $0$ and has degree at most $d$, so its lowest part has degree at most $d$. We have $m_p(F) = d$ exactly when all terms of $F(x, y, 1)$ have degree $d$. This means that $F$ is a form in $x$ and $y$ only, so it is a product of $d$ lines through $p$.
:::

::: answer chk:pcrv-order
1. The tangent is $y = 0$ and $x$ is a uniformizer. On the parabola $y = x^2$, so $y$ has order $2$. The function $y - x = x(x - 1)$ has order $1$, and $y^3 - x^5 = x^5(x - 1)$ has order $5$.
2. Let $L$ be the line through the two triple points. Since $3 + 3 > 4$, $L$ is a component by the third part of @prop:pcrv-lines.
3. Here $f = y^2 - x^3$ lies in $\mathfrak{n}^2$, so its class in $\mathfrak{n}/\mathfrak{n}^2$ is $0$. The maximal ideal of $R/(f)$ still needs two generators, and $R/(f)$ is not regular.
:::

::: answer chk:pcrv-double
1. For $f = y^2 - x^2y - x^3$ the zero of $f_y = 2y - x^2$ is $a = \frac{1}{2}x^2$, and $g = -x^3 - \frac{1}{4}x^4$ has order $3$. So the type is $A_2$. For $f = y^2 - 2x^3y$ we get $a = x^3$ and $g = -x^6$, so the type is $A_5$.
2. In @eq:pcrv-normal the unit $w$ stays in front of $s^2y^2 - x^{n + 1}$. Without a unit in the definition we would also have to change $x$ by a root of $w$ of order $n + 1$. Such a root need not exist if $\operatorname{char} k$ divides $n + 1$.
3. Formally equivalent points have equally many tangent lines. The curve $xy = 0$ has two. In characteristic $2$ the lowest part of $y^2 - x^2$ is $(y - x)^2$, and for $n \ge 2$ the lowest part of $y^2 - x^{n + 1}$ is $y^2$. So these curves have only one. The proof of @lem:pcrv-square fails, because the derivative of $f_y$ has the value $2c = 0$, and Hensel's lemma does not apply.
:::

::: answer chk:pcrv-hessian
1. For $d = 2$ the matrix $H = H(F)$ is constant, and @eq:pcrv-euler-second says $\nabla F = a^{\mathsf{T}}H$ at the point $[a]$. If $\det H = 0$, there is an $a \ne 0$ with $a^{\mathsf{T}}H = 0$. Then $2F(a) = \nabla F \cdot a = 0$, and $[a]$ is a singular point. So for a smooth conic $h_F$ is a constant different from $0$. By @thm:pcrv-hessian there is no flex.
2. For $F = yz^2 - x^3$ the Hessian is $h_F = 24xz^2$. On the curve $x = 0$ gives $yz^2 = 0$, and $z = 0$ gives $x = 0$. So $h_F = 0$ only at $[0 : 0 : 1]$ and $[0 : 1 : 0]$. In the part $z = 1$ the curve is $y = x^3$, so $[0 : 0 : 1]$ is a smooth point and a flex. In the part $y = 1$ it is $z^2 = x^3$, so $[0 : 1 : 0]$ is singular. There is one flex, and the curve is not smooth.
3. A smooth point of $F$ on $L$ has the tangent $L$ by @prop:pcrv-lines, so it is a flex and $h_F = 0$ there. At the singular points of $F$ on $L$ the Hessian is also $0$. So $h_F$ vanishes on the line $L$, and the equation of $L$ divides $h_F$.
:::

::: answer chk:pcrv-cubics
1. We need $4 \cdot (-27) + 27b^2 \ne 0$, that is, $b \ne 2$ and $b \ne -2$.
2. Yes. As in the proof of the theorem, a singular point would come from a multiple root of $c(x) = x^3 + x^2 + 1$. The zeros of $c' = x(3x + 2)$ are $0$ and $-\frac{2}{3}$, and $c(0) = 1$, $c(-\frac{2}{3}) = \frac{31}{27}$. So there is no multiple root, and the only point at infinity is smooth.
3. A reducible cubic contains a line. If it contains a repeated line, then the point where the other line meets it is triple, or the cubic is $L^3$. So the examples have no repeated component. They are the smooth conics with a secant line or with a tangent line, and three lines that do not pass through one point. The first has two singular points and the last has three, so they are not projectively equivalent.
:::

::: answer chk:pcrv-systems
1. The space $S_5$ has dimension $21$. A triple point costs $6$ conditions. So $\dim W = 15$, and the linear system has dimension $14$.
2. Yes. Every form $sx^2 + ty^2$ is a product of two linear forms in $x$ and $y$. So each curve of the pencil has a double point at $[0 : 0 : 1]$.
3. Here $A = y^2$ and $B = -x^3$. So $\varphi([s : t]) = [st^2 : t^3 : s^3]$. As a check, $t^6 \cdot s^3 = (st^2)^3$.
:::

## Exercises

::: solution exr:pcrv-folium
If $\operatorname{char} k \ne 3$, the lowest part is $-3xy$. The origin is a double point with the two tangent lines $x = 0$ and $y = 0$, so it is a node. In characteristic $3$ the equation is $x^3 + y^3 = (x + y)^3 = 0$. This is a line with multiplicity $3$. So the origin and all other points of the line are triple points with the only tangent line $x + y = 0$.
:::

::: solution exr:pcrv-singular-points
The form is $F = y^2z - x^3 + x^2z$. For $z = 0$ we get $x = 0$. At $[0 : 1 : 0]$ the derivative $\partial F/\partial z = y^2 + x^2$ is $1$, so this point is smooth.

Now let $z = 1$. The derivatives in $x$, $y$ and $z$ are $2x - 3x^2$, $2y$ and $y^2 + x^2$. If $\operatorname{char} k \ne 2$, then $y = 0$, and $y^2 + x^2 = 0$ gives $x = 0$. If $\operatorname{char} k = 2$, then $x^2 = 0$, and again $y = 0$. So the origin is the only singular point. Its lowest part is $y^2 + x^2$. For $\operatorname{char} k \ne 2$ this is $(y - ix)(y + ix)$ with two tangent lines. For $\operatorname{char} k = 2$ it is $(y + x)^2$ with one tangent line.
:::

::: solution exr:pcrv-quartics
By @eq:pcrv-dimension the dimension is $4 \cdot 7/2 = 14$. The quartics that contain $L$ are the products $LG$ with a cubic $G$. The space of these forms is isomorphic to $S_3$, which has dimension $10$. So the linear system has dimension $9$.
:::

::: solution exr:pcrv-infinity
The form is $y^2z^3 - x^5$. For $z = 0$ we get $x = 0$, so $[0 : 1 : 0]$ is the only point at infinity. In the part $y = 1$ the equation is $z^3 - x^5 = 0$ with the lowest part $z^3$. So the point has multiplicity $3$, and its only tangent line is the line at infinity $z = 0$, with multiplicity $3$.
:::

::: solution exr:pcrv-one-tangent
1. Choose affine coordinates in which $p$ is the origin and $L$ is $y = 0$. Then $f = cy^2 + (\text{terms of degree at least } 3)$ with $c \ne 0$. Let $a$ and $g$ be as in @lem:pcrv-square. Write $f(x, y) = f(x, 0) + yb(x) + y^2(\cdots)$. All terms of $yb(x)$ have degree at least $3$, so $b \in (x^2)$. We have $f_y(x, 0) = b(x)$ and $f_y(x, y) = b(x) + y\,(2c + \cdots)$, so $a \in (x^2)$ too. Hence
$$ g = f(x, a) = f(x, 0) + a\,b + a^2(\cdots) \in f(x, 0) + (x^4) . $$
Both $g$ and $f(x, 0)$ lie in $(x^3)$. So $g$ has order $3$ exactly when $f(x, 0)$ has order $3$. The first condition means type $A_2$ by the proof of @thm:pcrv-double-points: for $g = 0$ the point is not a cusp, and otherwise its type is $A_n$ with $n + 1 = \operatorname{ord}(g)$. The second condition is the one for $F|_L$.
2. Take $F = y^2z(z - y) - x^4$. As a polynomial in $x$ over $k[y, z]$ it is $-(x^4 - y^2z(z - y))$. The prime element $z$ divides the constant term and $z^2$ does not. So $F$ is irreducible by the criterion of Eisenstein. In the part $z = 1$ the equation is $y^2 - y^3 - x^4 = 0$. The origin is a double point with the only tangent $y = 0$, and $f(x, 0) = -x^4$ has order $4$. So it is not a cusp.
:::

::: solution exr:pcrv-product
1. Move $p$ to the origin of an affine part. Let $f = f_m + \cdots$ and $g = g_n + \cdots$ be the equations with their lowest parts. Then $fg = f_mg_n + (\text{terms of degree more than } m + n)$. The product $f_mg_n$ is not $0$, because $k[x, y]$ is a domain. So $m_p(FG) = m + n$. The linear factors of $f_mg_n$ are those of $f_m$ and those of $g_n$. So the tangent lines of $FG$ are the tangent lines of $F$ and of $G$, and their multiplicities add.
2. Let $F = GH$ with forms $G$ and $H$ of positive degree. These are two forms on $\mathbb{P}^2$, and $2 \le \dim \mathbb{P}^2$. So they have a common zero $p$ (@cor:vdim-many-equations). Then $m_p(F) = m_p(G) + m_p(H) \ge 2$, and $F$ is singular at $p$.
:::

::: solution exr:pcrv-invariant
Write $f = f_m + f_{m + 1} + \cdots$ and $X = X_1 + X'$, $Y = Y_1 + Y'$ with $X', Y' \in M^2$, where $M = (x, y)$. For a monomial of degree $j$ we have
$$ X^iY^{j - i} - X_1^iY_1^{j - i} \in M^{j + 1} , $$
since each term of the expansion contains $j$ factors from $M$, and at least one of them is $X'$ or $Y'$ in $M^2$. So $f_j(X, Y)$ is $f_j(X_1, Y_1)$ up to an element of $M^{j + 1}$. For $j > m$ all of $f_j(X, Y)$ lies in $M^{m + 1}$. Together we get $f(X, Y) - f_m(X_1, Y_1) \in M^{m + 1}$.

The form $f_m(X_1, Y_1)$ has degree $m$ or is $0$. It comes from $f_m$ by an invertible linear substitution, because $X_1$ and $Y_1$ are linearly independent. The inverse substitution gives $f_m \ne 0$ back, so $f_m(X_1, Y_1) \ne 0$. Hence it is the lowest part of $f(X, Y)$, and the order is $m$.
:::

::: solution exr:pcrv-hyperflex
The form is $F = yz^3 - x^4$. The second derivatives different from $0$ are $F_{xx} = -12x^2$, $F_{yz} = 3z^2$ and $F_{zz} = 6yz$. So
$$ h_F = \det \begin{pmatrix} -12x^2 & 0 & 0 \\ 0 & 0 & 3z^2 \\ 0 & 3z^2 & 6yz \end{pmatrix} = 108\,x^2z^4 . $$
For $z = 0$ the only point of $F$ is $[0 : 1 : 0]$. There the equation is $z^3 = x^4$, so the point is singular. For $z \ne 0$ the condition is $x = 0$. So the origin is the only flex. There $x$ is a uniformizer. The Hessian has the order $2$, and the tangent line $y = 0$ has the order $4$, since $y = x^4$ on the curve.
:::

::: solution exr:pcrv-node-parameter
Here $F = z(y^2 - x^2) - x^3$, so $A = y^2 - x^2$ and $B = -x^3$ in @eq:pcrv-monoid. This gives
$$ \varphi([s : t]) = [\,s(t^2 - s^2) : t(t^2 - s^2) : s^3\,] . $$
If $t = \pm s$, the image is the node $[0 : 0 : 1]$, and no other $[s : t]$ gives the node. Now let $[a : b : c]$ be another point of the curve. Then $(a, b) \ne (0, 0)$, and $b^2 = a^2$ would give $a^3 = 0$ and $a = b = 0$. So $A(a, b) \ne 0$. The point lies on the line through the node in the direction $(a, b)$, and this line contains only one point of the curve besides the node. So the point is $\varphi([a : b])$, and it is hit only by $[a : b]$. Hence $\varphi$ is surjective, and only the node is hit twice.

The map and its inverse $[a : b : c] \mapsto [a : b]$ are given over $\mathbb{F}_q$. So the points over $\mathbb{F}_q$ outside the node correspond to the $q + 1$ points of $\mathbb{P}^1(\mathbb{F}_q)$ without $[1 : 1]$ and $[1 : -1]$. With the node we get $q - 1 + 1 = q$ points.
:::

::: solution exr:pcrv-parabola
1. Let $f = (y - x^2)^2 - x^m$ with $m = 5$ or $6$. Then $f_y = 2(y - x^2)$, so $a = x^2$ and $g = -x^m$. The type is $A_{m - 1}$, that is, $A_4$ and $A_5$.
2. Take $f = (y - x^2)^2 - xy^3$. It has degree $4$, and the lowest part at the origin is $y^2$. The equation $f_y = 2(y - x^2) - 3xy^2 = 0$ with $y = a \in (x)$ gives first $a \in (x^2)$ and then $a - x^2 = \frac{3}{2}xa^2 \in (x^5)$. So
$$ g = (a - x^2)^2 - xa^3 = -x^7 + (\text{terms of degree at least } 8) . $$
The order is $7$, and the type is $A_6$. No repeated factor vanishes at the origin, since otherwise $g$ would be $0$.
:::

::: solution exr:pcrv-several
We use induction on $r$. For $r = 1$ the claim is the second part of @prop:pcrv-conditions. Let $r \ge 2$, and let $W' \subseteq S_d$ be the space for the conditions at $p_2, \dots, p_r$. By induction its codimension is $\sum_{i \ge 2} \frac{1}{2}m_i(m_i + 1)$. We show that $W$ has the codimension $\frac{1}{2}m_1(m_1 + 1)$ in $W'$.

Choose an affine part with $p_1$ as the origin, and let $M = (x, y) \subset k[x, y]$. Then $W$ is the kernel of the linear map
$$ \rho : W' \to k[x, y]/M^{m_1} , \qquad F \mapsto F(x, y, 1) \bmod M^{m_1} . $$
The target has dimension $\frac{1}{2}m_1(m_1 + 1)$. So it is enough that $\rho$ is surjective. For $j \ge 2$ let $L_j$ be a line through $p_j$ that does not contain $p_1$. Put $G = \prod_{j \ge 2} L_j^{m_j}$, a form of degree $s = m_2 + \cdots + m_r$ with $G(p_1) \ne 0$. For each form $H$ of degree $d - s$ the product $GH$ lies in $W'$. By assumption $d - s \ge m_1 - 1$. So the polynomials $H(x, y, 1)$ are all polynomials of degree at most $d - s$, and they give all classes modulo $M^{m_1}$. The class of $G(x, y, 1)$ is a unit in $k[x, y]/M^{m_1}$, because its constant term is not $0$. So the classes of the products $GH$ are also all classes, and $\rho$ is surjective.

For the bound take two points with $m_1 = m_2 = 2$. The bound is $d \ge 3$, and for $d = 2$ the codimension is $5$ and not $6$ by @pit:pcrv-dependent.
:::

::: solution exr:pcrv-hesse
Let $F = x^3 + y^3 + z^3 + 3\lambda xyz$. Since $3 \ne 0$, a point is singular exactly when
$$ x^2 = -\lambda yz , \qquad y^2 = -\lambda zx , \qquad z^2 = -\lambda xy . $$
If one coordinate is $0$, say $x = 0$, then $y^2 = z^2 = 0$, which is not possible. So $xyz \ne 0$. The product of the three equations is $(xyz)^2 = -\lambda^3(xyz)^2$, and so $\lambda^3 = -1$.

Conversely let $\lambda^3 = -1$. Then $[1 : 1 : \lambda^2]$ is a singular point: $-\lambda \cdot \lambda^2 = 1$ and $\lambda^4 = -\lambda$. This proves the claim.

The curves of the pencil are the curves $F$ for all $\lambda \in k$ and the curve $xyz$, which has three singular points. For $\lambda^3 = -1$ put $z' = -\lambda z$. Then $z'^3 = z^3$ and $F = x^3 + y^3 + z'^3 - 3xyz'$. With a root $\omega \neq 1$ of $\omega^3 = 1$ this is
$$ (x + y + z')(x + \omega y + \omega^2z')(x + \omega^2y + \omega z') . $$
So the pencil has four singular curves, and each of them consists of three lines that do not pass through one point. For the last statement note that the matrix of the coefficients of the three factors is a Vandermonde matrix with determinant different from $0$.
:::

::: solution exr:pcrv-hermitian
The first derivatives are $(p + 1)x^p = x^p$, $y^p$ and $z^p$. They have no common zero in $\mathbb{P}^2$, so $F$ is smooth. The derivatives of $x^p$, $y^p$, $z^p$ are all $0$. So $H(F) = 0$ and $h_F = 0$.

Let $[a]$ be a point of $F$ and $[v]$ another point of its tangent line. So $\sum a_i^pv_i = 0$. Since $(a_i + tv_i)^p = a_i^p + t^pv_i^p$, we get
$$ F(a + tv) = \sum_i (a_i^p + t^pv_i^p)(a_i + tv_i) = F(a) + t\sum_i a_i^pv_i + t^p\sum_i v_i^pa_i + t^{p + 1}F(v) . $$
The first two terms are $0$. So the tangent line has order at least $p \ge 3$ at $[a]$, or it lies in the curve. Hence $[a]$ is a flex. The proof of @thm:pcrv-hessian does not apply here, because $d - 1 = p$ is $0$ in $k$. For $p = 2$ a point is a flex only if $\sum v_i^2a_i = 0$ or the line lies in the curve.
:::

::: solution exr:pcrv-fourfold
Let the origins on $f_\lambda$ and $f_\mu$ be formally equivalent, so $\varphi(f_\lambda) = uf_\mu$. By the third part of @prop:pcrv-invariant, which also holds for power series, the lowest part of the left side is $f_\lambda(X_1, Y_1)$ with linearly independent linear forms $X_1, Y_1$. The lowest part of the right side is $u(0)f_\mu$. So an invertible linear map carries the four lines $f_\mu = 0$ to the four lines $f_\lambda = 0$.

A line through the origin is a point of $\mathbb{P}^1$. With the coordinate $x/y$ the four lines of $f_\lambda$ are $0, \infty, 1, \lambda$. So there is a change of coordinates $T$ of $\mathbb{P}^1$ that carries $\{0, \infty, 1, \mu\}$ to $\{0, \infty, 1, \lambda\}$. There are $24$ possible orders for the images of $0, \infty, 1, \mu$. The images of $0, \infty, 1$ determine $T$ (@prop:pvar-frames), and then $\mu$ is the inverse image of the fourth point. So there are at most $24$ values $\mu$. Since $k$ is infinite, there are infinitely many classes.

For ordinary triple points, the three tangent lines are three points of $\mathbb{P}^1$. By @prop:pvar-frames all triples of different points are equivalent. So the lowest part gives no number that could distinguish them.
:::

::: solution exr:pcrv-bitangents
We prove the statement for $F = x^4 + y^4 + z^4$ completely. For all smooth quartics in characteristic $0$ the number $28$ is due to Plücker [@plucker1839], and we do not prove it here.

Since $4 \ne 0$, $F$ is smooth. A line is given by $ux + vy + wz = 0$. First note that $x^4 + ey^4$ with $e \ne 0$ is not a square of a form, because it has four different linear factors.

*Lines with $uvw = 0$.* By symmetry let $w = 0$. If also $u = 0$ or $v = 0$, the line is $y = 0$ or $x = 0$, and $F$ restricts to $x^4 + z^4$ or $y^4 + z^4$, which is no square. Otherwise the line is $y = ax$ with $a \ne 0$, and $F|_L = (1 + a^4)x^4 + z^4$. This is a square exactly when $a^4 = -1$. Then $F|_L = z^4$, so the line has contact of order $4$ at the one point with $z = 0$. We get $4$ lines, and with the cases $u = 0$ and $v = 0$ together $12$ lines.

*Lines with $uvw \ne 0$.* The line is $z = ax + by$ with $ab \ne 0$, and
$$ F|_L = (1 + a^4)x^4 + 4a^3b\,x^3y + 6a^2b^2\,x^2y^2 + 4ab^3\,xy^3 + (1 + b^4)y^4 . $$
Let this be $(\alpha x^2 + \beta xy + \gamma y^2)^2$. Comparing coefficients we get
$$ \alpha^2 = 1 + a^4 , \quad \alpha\beta = 2a^3b , \quad \beta^2 + 2\alpha\gamma = 6a^2b^2 , \quad \beta\gamma = 2ab^3 , \quad \gamma^2 = 1 + b^4 . $$
So $\alpha, \beta, \gamma$ are not $0$, and $\alpha/\gamma = a^2/b^2$. Write $\alpha = \delta a^2$ and $\gamma = \delta b^2$ with $\delta \ne 0$. Then $\beta = 2ab/\delta$, and the third equation becomes $4/\delta^2 + 2\delta^2 = 6$, that is,
$$ (\delta^2 - 1)(\delta^2 - 2) = 0 . $$
If $\delta^2 = 1$, then $\alpha^2 = a^4$, which contradicts $\alpha^2 = 1 + a^4$. So $\delta^2 = 2$, and $2a^4 = 1 + a^4$ gives $a^4 = 1$. In the same way $b^4 = 1$. Conversely, for $a^4 = b^4 = 1$ and $\delta^2 = 2$ all five equations hold. These are $16$ lines.

For them $\beta = 2ab/\delta = \delta ab$, and the quadratic form is $\delta(a^2x^2 + abxy + b^2y^2)$. Its discriminant is $\delta^2(a^2b^2 - 4a^2b^2) = -6a^2b^2$. It is not $0$ since $\operatorname{char} k \ne 2, 3$. So these lines have two points of contact.

Together there are $12 + 16 = 28$ bitangents, and $12$ of them have only one point of contact.
:::

::: solution exr:pcrv-harnack
The following proof is complete up to the two facts from topology in the exercise. The bound is due to Harnack [@harnack1876].

*Step 1: a bound for the orders.* Over $\mathbb{C}$ let $F$ be the smooth curve and $G$ a form of degree $e$ that $F$ does not divide. By @exr:pcrv-product $F$ is irreducible. So $F$ and $G$ have only finitely many common points, and after a change of coordinates none of them has $z = 0$. Let $f$ and $g$ be the dehomogenizations and $B = \mathbb{C}[x, y]/(f, g)$. Let $S_n = 0$ for $n < 0$. For $n \ge d + e$ the kernel of
$$ S_{n - d} \oplus S_{n - e} \to S_n , \qquad (P, Q) \mapsto PF + QG $$
consists of the pairs $(RG, -RF)$ with $R \in S_{n - d - e}$, because $F$ and $G$ have no common factor. So its cokernel has the dimension $\dim S_n - \dim S_{n - d} - \dim S_{n - e} + \dim S_{n - d - e} = de$. The polynomials of degree at most $n$ are the dehomogenizations of the forms in $S_n$. So their image in $B$ has dimension at most $de$. This holds for all large $n$, so $\dim B \le de$.

The ring $B$ has finite dimension, so it is the product of its localizations at the common zeros $p$. By @prop:pcrv-local-ring the localization at $p$ is $\mathcal{O}_{C, p}/(g)$. It has dimension $\operatorname{ord}_p(G)$, since $\mathcal{O}_{C, p}$ is a discrete valuation ring with residue field $\mathbb{C}$. So
$$ \sum_p \operatorname{ord}_p(G) = \dim B \le de . $$

*Step 2: parity.* Let $O$ be a component of the real curve. We call $O$ an oval if it lifts to a closed curve $\widetilde{O}$ on $S^2$. Let $G$ be a real form that $F$ does not divide. We claim that the sum of $\operatorname{ord}_p(G)$ over the points $p \in O$ is even if $O$ is an oval.

Near a point $p \in O$ choose a real line $\ell$ through $p$ that is not the tangent. By the implicit function theorem the real curve has near $p$ a real analytic parametrization $\gamma(t)$ in an affine part, with $\gamma(0) = p$ and $\gamma'(0) \ne 0$. The linear part of $f$ at $p$ vanishes on $\gamma'(0)$, because $f(\gamma(t)) = 0$. So $\gamma'(0)$ is the direction of the tangent line, and $\ell(\gamma(t))$ has a simple zero at $t = 0$. The function $\ell$ is a uniformizer, so $g = u\ell^r$ with $r = \operatorname{ord}_p(G)$ and $u(p) \ne 0$. Hence $g(\gamma(t))$ has a zero of order exactly $r$ at $t = 0$. So $G$ changes its sign on $\widetilde{O}$ at $p$ if and only if $r$ is odd. On a closed curve the number of sign changes of a continuous function with finitely many zeros is even. The lift maps $\widetilde{O}$ bijectively to $O$. So the number of the points $p \in O$ with odd order is even, and the claim follows.

*Step 3: the bound.* Let $c = \frac{1}{2}(d - 1)(d - 2)$ and suppose that there are at least $c + 2$ components. Different components do not meet. So by the second fact at most one of them is not an oval. Choose ovals $O_1, \dots, O_{c + 1}$ and one more component $O'$. Choose one point on each $O_i$ and $d - 3$ points on $O'$. The number of these points is
$$ c + 1 + d - 3 = \tfrac{1}{2}d(d - 1) - 1 = \dim S_{d - 2} - 1 . $$
Each real point gives one linear condition with real coefficients. So there is a real form $G \ne 0$ of degree $d - 2$ that vanishes at all of them. Since $d - 2 < d$, the form $F$ does not divide $G$. On each oval $O_i$ the sum of the orders is even and not $0$, so it is at least $2$. With the points on $O'$ we get
$$ \sum_p \operatorname{ord}_p(G) \ge 2(c + 1) + (d - 3) = d(d - 2) + 1 . $$
This contradicts the bound $de$ of step 1 with $e = d - 2$. So there are at most $c + 1$ components.
:::

::: solution exr:pcrv-compute
A singular point of $y^2 = f(x)$ is a point $(r, 0)$ with a multiple root $r$ of $f$, because $2 \neq 0$ in $\mathbb{F}_7$. Move $r$ to $0$. Then $a = 0$ and $g = -f$ in @lem:pcrv-square. So the type is $A_{m - 1}$, where $m \ge 2$ is the multiplicity of the root. The program finds the same types, and the numbers of pairs are as follows.

| Type | $A_1$ | $A_2$ | $A_3$ | $A_4$ | $A_5$ |
| --- | --- | --- | --- | --- | --- |
| Number of pairs | $14406$ | $2058$ | $294$ | $42$ | $7$ |

For the formula write $f = (x - r)^mh$ with a monic $h$ of degree $6 - m$ and $h(r) \ne 0$. There are $7$ choices for $r$. For $m < 6$ the values $h(r)$ of the $7^{6 - m}$ monic polynomials $h$ are equally distributed, because the constant term is free. So $6 \cdot 7^{5 - m}$ of them have $h(r) \ne 0$. This gives $7 \cdot 6 \cdot 7^{5 - m} = 6 \cdot 7^{6 - m}$ pairs for the type $A_{m - 1}$. For $m = 6$ we have $h = 1$ and $7$ pairs.
:::

::: solution exr:pcrv-lean
A monic polynomial of degree $2$ or $3$ over a domain is irreducible if and only if it has no root. A root $g \in k[x]$ would satisfy $g^2 = x^3$, and then $2\deg g = 3$.

```lean
import Mathlib.Algebra.Polynomial.SpecificDegree

open Polynomial

example {k : Type*} [Field k] :
    Irreducible (X ^ 2 - C (X ^ 3) : k[X][X]) := by
  have hm : (X ^ 2 - C (X ^ 3) : k[X][X]).Monic :=
    monic_X_pow_sub_C _ two_ne_zero
  have hd : (X ^ 2 - C (X ^ 3) : k[X][X]).natDegree = 2 :=
    natDegree_X_pow_sub_C _
  rw [hm.irreducible_iff_roots_eq_zero_of_degree_le_three hd.ge (by omega)]
  refine Multiset.eq_zero_of_forall_notMem fun g hg => ?_
  have h : g ^ 2 = X ^ 3 := by
    simpa [IsRoot, sub_eq_zero] using isRoot_of_mem_roots hg
  have h2 := congrArg natDegree h
  rw [natDegree_pow, natDegree_X_pow] at h2
  omega
```
:::
