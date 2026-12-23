---
title: Functions on the sphere
---

$SO(3)$ acts on the functions on $\mathbb{R}^3$ and on the unit sphere $S^2$ by $(gf)(v) = f(g^{-1}v)$. We begin with polynomials with complex coefficients. Let $\mathcal{P}_l$ be the space of the homogeneous polynomials of degree $l$ on $\mathbb{R}^3$, together with $0$. Its dimension is $\frac12(l + 1)(l + 2)$. We write
$$ L = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2} , \qquad |v|^2 = x^2 + y^2 + z^2 \quad \text{for } v = (x, y, z) . $$
$L$ is the [[laplacian|Laplacian]]. For an orthogonal matrix $g$ the chain rule gives $L(gf) = g(Lf)$.

::: definition def:sutw-harmonic-polynomial (Harmonic polynomial)
A **harmonic polynomial** of degree $l$ is a homogeneous polynomial $p \in \mathcal{P}_l$ with $Lp = 0$. The space of these is $\mathcal{H}_l$.
:::

As $L$ commutes with $SO(3)$, the space $\mathcal{H}_l$ is invariant. All constants and all linear functions are harmonic. In degree $2$ the condition is that the matrix of the form has trace $0$, and a basis of $\mathcal{H}_2$ is
$$ xy , \quad yz , \quad xz , \quad x^2 - y^2 , \quad 2z^2 - x^2 - y^2 . $$
@fig:sutw-harmonics shows a basis for each degree up to $3$.

::: figure fig:sutw-harmonics {fig=g12-sutw-harmonics width=1.0}
Harmonic polynomials on the sphere, one row for each degree $l = 0, 1, 2, 3$. They are positive on the shaded part. Row $l$ has $2l + 1$ functions, which form a basis of $\mathcal{H}_l$. The $z$-axis points up.
:::

## The decomposition

::: theorem thm:sutw-harmonics (Harmonic polynomials)
1. $\mathcal{P}_l = \mathcal{H}_l \oplus |v|^2\mathcal{H}_{l-2} \oplus |v|^4\mathcal{H}_{l-4} \oplus \cdots$, where the last term is $|v|^l\mathcal{H}_0$ or $|v|^{l-1}\mathcal{H}_1$.
2. $\dim\mathcal{H}_l = 2l + 1$, and $\mathcal{H}_l$ is irreducible under $SO(3)$ and isomorphic to $V_{2l}$.
3. The restriction of $\mathcal{H}_l$ to $S^2$ is injective. For $k \ne l$ the restrictions of $\mathcal{H}_k$ and $\mathcal{H}_l$ are orthogonal in $L^2(S^2)$. Their sum over all $l$ is dense, so each $f \in L^2(S^2)$ has a unique expansion $f = \sum_l f_l$ with $f_l \in \mathcal{H}_l$, which converges in $L^2$.
:::

::: proof
*Part 1.* For $p, q \in \mathcal{P}_l$ let $\langle p, q \rangle = \bar p(\partial)q$: replace $x, y, z$ in $\bar p$ by the partial derivatives and apply the operator to $q$. For monomials $\langle x^ay^bz^c, x^ay^bz^c \rangle = a!\,b!\,c!$, and different monomials of the same degree give $0$. So this is a scalar product. The factor $|v|^2$ becomes the operator $L$, hence
$$ \langle |v|^2p, q \rangle = \langle p, Lq \rangle \qquad \text{for } p \in \mathcal{P}_{l-2} , \; q \in \mathcal{P}_l . $$ {#eq:sutw-adjoint}
So $Lq = 0$ holds exactly if $q$ is orthogonal to $|v|^2\mathcal{P}_{l-2}$. This means $\mathcal{P}_l = \mathcal{H}_l \oplus |v|^2\mathcal{P}_{l-2}$. Repeat this for $\mathcal{P}_{l-2}$.

*Part 2.* Multiplication by $|v|^2$ is injective. So
$$ \dim\mathcal{H}_l = \tfrac12(l + 1)(l + 2) - \tfrac12(l - 1)l = 2l + 1 . $$
The polynomial $(x - iy)^l$ is harmonic, because its second derivatives in $x$ and in $y$ have the sum $l(l - 1)(1 + i^2)(x - iy)^{l-2} = 0$. The turn by $\theta = 2t$ about the $z$-axis takes $x - iy$ to $e^{i\theta}(x - iy)$ (@ex:sutw-small). So as a representation of $SU(2)$ the space $\mathcal{H}_l$ has a vector of the weight $2l$. It is a sum of spaces $V_m$, and one of them has the weight $2l$. This one has $m \ge 2l$ and dimension at least $2l + 1 = \dim\mathcal{H}_l$. So $\mathcal{H}_l \cong V_{2l}$.

*Part 3.* If $p \in \mathcal{H}_l$ is $0$ on $S^2$, then $p(v) = |v|^lp(v/|v|) = 0$ for all $v \ne 0$. The surface measure of $S^2$ is invariant under rotations (@thm:cvar-polar), so the scalar product of $L^2(S^2)$ is invariant. The restrictions of $\mathcal{H}_k$ and $\mathcal{H}_l$ are irreducible, and they have different dimensions. So they are orthogonal by @lem:sutw-orthogonal.

On $S^2$ we have $|v|^2 = 1$. By part 1 the restriction of each polynomial is a sum of harmonic ones. The polynomials with complex coefficients form an algebra of continuous functions on the compact set $S^2$. It contains the constants and the complex conjugate of each of its elements, and it separates points. So it is dense in $C(S^2)$ for the maximum norm (@thm:sw-complex). The continuous functions are dense in $L^2(S^2)$ (@thm:rmk-cc-dense), and the maximum norm times $\sqrt{4\pi}$ bounds the norm of $L^2$. So the sum of the $\mathcal{H}_l$ is dense. Let $f_l$ be the orthogonal projection of $f$ on $\mathcal{H}_l$. Then $f_0 + \dots + f_n$ is the best approximation of $f$ in $\mathcal{H}_0 \oplus \dots \oplus \mathcal{H}_n$, so it converges to $f$.
:::

The group acts on $L^2(S^2)$ by unitary maps, and this is a representation in the sense of @def:sutw-representation. For a continuous $f$ the functions $gf$ converge to $f$ uniformly as $g \to e$, because $f$ is uniformly continuous. For $f \in L^2(S^2)$ choose a continuous $f'$ with $\|f - f'\| < \varepsilon$. Then $\|gf - f\| \le 2\varepsilon + \|gf' - f'\|$, which is less than $3\varepsilon$ for $g$ near $e$.

::: example ex:sutw-cubic (Cubic forms)
For degree $3$ part 1 is $\mathcal{P}_3 = \mathcal{H}_3 \oplus |v|^2\mathcal{H}_1$, so $10 = 7 + 3$. How do we find the parts of $p$? Write $p = h + |v|^2q$ with $q \in \mathcal{H}_1$. As $L(|v|^2q) = 6q + 4q = 10q$, we get $q = \frac{1}{10}Lp$. For $p = x^3$ this is $q = \frac35x$, and
$$ x^3 = \big( x^3 - \tfrac35x|v|^2 \big) + \tfrac35x|v|^2 . $$
:::

::: example ex:sutw-sum (Partial sums for $|z|$)
Let $f = |z|$ on $S^2$. By symmetry only even $l$ occur. On $S^2$ the first terms are
$$ f_0 = \tfrac12 , \qquad f_2 = \tfrac{5}{16}(3z^2 - 1) , \qquad f_4 = -\tfrac{3}{128}(35z^4 - 30z^2 + 3) . $$
The mean of $|f|^2$ over the sphere is $\frac13$. The means of $f_0^2$, $f_2^2$ and $f_4^2$ are $\frac14$, $\frac{5}{64}$ and $\frac{1}{256}$. So the mean square error of $f_0 + f_2 + f_4$ is $\frac13 - \frac14 - \frac{5}{64} - \frac{1}{256} = \frac{1}{768}$, and its root is about $0.036$ (@fig:sutw-sum).
:::

::: figure fig:sutw-sum {fig=g12-sutw-sum width=1.0}
The function $|z|$ on the sphere and the partial sums up to the degrees $0$, $2$ and $4$. A darker tone is a larger value. Below, the same functions of the height $z$: the dashed line is $|z|$.
:::

## The Casimir element

Let $X_1, X_2, X_3 \in \mathfrak{su}(2)$ be the elements whose exponentials $\exp(\theta X_k)$ go to the turns by $\theta$ about the $x$-, $y$- and $z$-axis. By @eq:sutw-rotation
$$ X_1 = \tfrac{i}{2}(E + F) , \qquad X_2 = \tfrac12(F - E) , \qquad X_3 = \tfrac{i}{2}H . $$ {#eq:sutw-generators}
In a representation we form $C = X_1^2 + X_2^2 + X_3^2$. This is the [[casimir-element|Casimir element]] of @def:ssla-casimir for the invariant form $\beta(X, Y) = -2\operatorname{tr}(XY)$, because $X_1, X_2, X_3$ are orthonormal for $\beta$. So $C$ commutes with the algebra (@prop:ssla-casimir-commutes), and it acts on $V_m$ by a number.

::: proposition prop:sutw-casimir (The Casimir element and the sphere)
1. $C$ acts on $V_m$ by $-\frac14m(m + 2)$, so on $V_{2l}$ by $-l(l + 1)$.
2. For each smooth function $f$ on $S^2$, $Cf = L_Sf$, where $L_S$ is the [[laplace-beltrami|Laplace-Beltrami operator]] of $S^2$ with the metric of $\mathbb{R}^3$. In particular $L_Sf = -l(l + 1)f$ for $f \in \mathcal{H}_l$.
:::

::: proof
*Part 1.* From @eq:sutw-generators
$$ C = -\tfrac14(E + F)^2 + \tfrac14(F - E)^2 - \tfrac14H^2 = -\tfrac14\big( H^2 + 2EF + 2FE \big) . $$ {#eq:sutw-casimir}
We apply this to $p_0$. Here $Hp_0 = mp_0$, $Ep_0 = 0$ and $EFp_0 = mp_0$ by @eq:sutw-ladder. So the number is $-\frac14(m^2 + 2m)$.

*Part 2.* Let $Y_k$ be the vector field $Y_k(v) = \mathbf{e}_k \times v$ on $S^2$. Its flow is the turn about the $k$-th axis. As $(\exp(\theta X_k)f)(v)$ is $f$ at the point turned by $-\theta$, we have $X_kf = -Y_kf$ and $Cf = \sum_k Y_k(Y_kf)$. For a tangent vector $u$ at $v \in S^2$,
$$ \sum_k \langle Y_k(v), u \rangle Y_k(v) = \sum_k \langle \mathbf{e}_k, v \times u \rangle \, \mathbf{e}_k \times v = (v \times u) \times v = u . $$
We take $u = \operatorname{grad} f$ and get $\operatorname{grad} f = \sum_k (Y_kf)Y_k$. The flow of $Y_k$ keeps the area form, so $\operatorname{div} Y_k = 0$ (@eq:stk-divergence). The product rule $\operatorname{div}(hY) = Yh + h\operatorname{div} Y$ follows from @eq:stk-divergence-chart. So $L_Sf = \operatorname{div}\operatorname{grad} f = \sum_k Y_k(Y_kf) = Cf$.
:::

Other books use other invariant forms, and then the number changes by a factor. The trace form $\operatorname{tr}(XY)$ gives the element $c = -2C$ of @eq:sltw-c, with the value $\frac12m(m + 2)$.

::: check chk:sutw-harmonics
1. Find the dimension of the space of the homogeneous polynomials of degree $4$ on $\mathbb{R}^3$ and of its irreducible parts.
2. Write $x^2$ as a harmonic polynomial plus a multiple of $|v|^2$.
3. Is there a harmonic polynomial of degree $4$ that all turns about the $z$-axis keep? How many up to a factor?
:::
