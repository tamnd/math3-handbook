---
title: The area formula
---

We prove that $\int_A Jf$ is the area of the image, counted with multiplicity. The plan is to cut $A$ into pieces on which $f$ is nearly linear, and to use @prop:arco-linear on each piece. First we must see that the right side of the formula has a meaning.

## Images and multiplicities

For $A \subset \mathbb{R}^m$ and $y \in \mathbb{R}^N$ the number of points $x \in A$ with $f(x) = y$ is $\mathcal{H}^0(A \cap f^{-1}(y)) \in \{0, 1, \dots, \infty\}$.

::: lemma lem:arco-images (Images are measurable)
Let $1 \le m \le N$, and let $f \colon \mathbb{R}^m \to \mathbb{R}^N$ have the constant $L$.

1. For every set $A \subset \mathbb{R}^m$, $\mathcal{H}^m(f(A)) \le L^m |A|$. In particular $f$ maps sets of measure $0$ to sets with $\mathcal{H}^m$-measure $0$.
2. If $A$ is Lebesgue measurable, then $f(A)$ is $\mathcal{H}^m$-measurable, and so is the function $y \mapsto \mathcal{H}^0(A \cap f^{-1}(y))$.
:::

::: proof
Part 1 is @prop:haus-lipschitz together with $\mathcal{H}^m(A) = |A|$ (@thm:hcov-lebesgue).

For part 2 write $A = K_1 \cup K_2 \cup \dots \cup Z$ with compact sets $K_j$ and $|Z| = 0$. The sets $f(K_j)$ are compact, and $\mathcal{H}^m(f(Z)) = 0$. So $f(A)$ is measurable.

For $i \in \mathbb{N}$ let $\mathcal{Q}_i$ be the half-open dyadic cubes of $\mathbb{R}^m$ with side $2^{-i}$. The function
$$ N_i(y) = \sum_{Q \in \mathcal{Q}_i} 1_{f(A \cap Q)}(y) $$ {#eq:arco-counting}
is measurable by what we have shown. It is the number of the cubes of $\mathcal{Q}_i$ that contain a point of $A$ above $y$. If we divide a cube, this number does not become smaller. If there are $q$ different points of $A$ above $y$, then for large $i$ they lie in different cubes, so $N_i(y) \ge q$. Hence $N_i(y)$ increases to $\mathcal{H}^0(A \cap f^{-1}(y))$, which is therefore measurable.
:::

## The theorem

::: theorem thm:arco-area (Area formula)
Let $1 \le m \le N$, let $f \colon \mathbb{R}^m \to \mathbb{R}^N$ be Lipschitz, and let $A \subset \mathbb{R}^m$ be Lebesgue measurable. Then
$$ \int_A Jf(x) \, dx = \int_{\mathbb{R}^N} \mathcal{H}^0 \big( A \cap f^{-1}(y) \big) \, d\mathcal{H}^m(y) . $$ {#eq:arco-area}
Both sides can be infinite, and then they are infinite together.
:::

This is the **area formula**. If $f$ is injective on $A$, the right side is $\mathcal{H}^m(f(A))$.

::: proof
Call the right side $\mu(A)$. If $A$ is the disjoint union of measurable sets $A_1, A_2, \dots$, then the numbers of points add up, and $\mu(A) = \sum_j \mu(A_j)$ by monotone convergence. The left side has the same property. If $|A| = 0$, both sides are $0$: the function under the integral on the right vanishes outside $f(A)$, a set of measure $0$ by @lem:arco-images. So we can leave out the null set where $f$ is not differentiable. The rest of $A$ is the union of a set where $Df$ is injective and a set where it is not. We treat them one after the other.

*Step 1: $Df(x)$ is injective for all $x \in A$.* Let $t > 1$. We take the Borel sets $E_i$ and the matrices $T_i$ of @lem:lipf-linearization and put $A_i = A \cap E_i$ (@fig:arco-pieces). The map $f$ is injective on $E_i$, so $\mu(A_i) = \mathcal{H}^m(f(A_i))$. By @eq:lipf-linearization the map $f \circ T_i^{-1}$ on the set $T_i(A_i)$ has the constant $t$, and so has its inverse. With @prop:haus-lipschitz and $\mathcal{H}^m(T_i(A_i)) = \det T_i \, |A_i|$ we get
$$ t^{-m} \det T_i \, |A_i| \le \mu(A_i) \le t^m \det T_i \, |A_i| . $$ {#eq:arco-piece-image}
Now let $x \in A_i$ and $M = Df(x) \, T_i^{-1}$. By @eq:lipf-linearization-derivative $\frac1t |w| \le |Mw| \le t|w|$ for all $w$. So the eigenvalues of $M^{\mathsf T} M$ lie between $t^{-2}$ and $t^2$, and $t^{-m} \le J_M \le t^m$. Since $J_M = Jf(x) / \det T_i$, integration over $A_i$ gives
$$ t^{-m} \det T_i \, |A_i| \le \int_{A_i} Jf \, dx \le t^m \det T_i \, |A_i| . $$ {#eq:arco-piece-integral}
Hence $t^{-2m} \int_{A_i} Jf \le \mu(A_i) \le t^{2m} \int_{A_i} Jf$. The sum over $i$ is the same inequality for $A$. The numbers $\int_A Jf$ and $\mu(A)$ do not depend on $t$. For $t \to 1$ they are equal.

*Step 2: $Df(x)$ is not injective for any $x \in A$.* Then $Jf = 0$ on $A$, and we must show $\mu(A) = 0$. It is enough to show $\mathcal{H}^m(f(A)) = 0$, and we can assume $|A| < \infty$. For $0 < \varepsilon \le 1$ let
$$ F(x) = (f(x), \varepsilon x) \in \mathbb{R}^N \times \mathbb{R}^m . $$ {#eq:arco-epsilon-map}
This map is Lipschitz and injective, and $DF(x)$ is injective for $x \in A$. We have $DF^{\mathsf T} DF = Df^{\mathsf T} Df + \varepsilon^2 I$. The smallest eigenvalue of this matrix is $\varepsilon^2$, since $Df(x)$ has a kernel. The others are at most $L^2 + \varepsilon^2$, where $L$ is a constant of $f$. So $JF \le \varepsilon \, (L^2 + 1)^{(m-1)/2}$ on $A$, and Step 1 for $F$ gives
$$ \mathcal{H}^m(F(A)) = \int_A JF \, dx \le \varepsilon \, (L^2 + 1)^{(m-1)/2} |A| . $$
The projection $(y, z) \mapsto y$ has the constant $1$ and maps $F(A)$ onto $f(A)$. So $\mathcal{H}^m(f(A))$ has the same bound. For $\varepsilon \to 0$ it is $0$.
:::

::: figure fig:arco-pieces {fig=n20-arco-pieces width=0.95}
(a) The rectangle $1 \le r \le 2$, $0 \le \theta \le \frac\pi2$ in $24$ pieces. (b) Their images under $f(r, \theta) = (r \cos \theta, r \sin \theta)$. The image of each piece is close to its image under one linear map (dashed). In this example the area of each dashed rectangle is exactly the area of the piece of the ring.
:::

Step 2 says that the set of critical points has a small image: *if $f \colon \mathbb{R}^m \to \mathbb{R}^N$ is Lipschitz and $m \le N$, then the image of $\{Jf = 0\}$ has $\mathcal{H}^m$-measure $0$*. For $m = N$ this is Sard's theorem for maps that are only Lipschitz.

## Maps on open sets

Let $U \subset \mathbb{R}^m$ be open, and let $f \colon U \to \mathbb{R}^N$ be Lipschitz on each compact subset of $U$. Then @eq:arco-area holds for all measurable $A \subset U$. Indeed $U$ is a countable union of open balls $B_j$ with closures in $U$. By @thm:lipf-kirszbraun there are Lipschitz maps $f_j$ on $\mathbb{R}^m$ with $f_j = f$ on $B_j$, and so $Jf_j = Jf$ on $B_j$. Cut $A$ into disjoint measurable sets $A_j \subset B_j$, use the theorem for $f_j$ and $A_j$, and add. The other results of this section and of @sec:arco-coarea hold for such maps in the same way, with one care. The Jacobian of $f$ on $U$ can be unbounded, so for a function $g$ with both signs we must know that $g \, Jf$ is integrable. The integrability of $g$ is not enough. The estimate in part 1 of @lem:arco-images needs one constant $L$ on all of $A$. We use this without further mention. Every map of class $C^1$ on an open set is of this kind.

## Change of variables

::: corollary cor:arco-change (Change of variables)
Let $1 \le m \le N$, and let $f \colon \mathbb{R}^m \to \mathbb{R}^N$ be Lipschitz. For every Lebesgue measurable function $g \colon \mathbb{R}^m \to [0, \infty]$
$$ \int_{\mathbb{R}^m} g(x) \, Jf(x) \, dx = \int_{\mathbb{R}^N} \Big( \sum_{x \in f^{-1}(y)} g(x) \Big) d\mathcal{H}^m(y) . $$ {#eq:arco-change}
If $g$ is real and measurable and $g \, Jf$ is integrable, then the sum converges absolutely for $\mathcal{H}^m$-almost every $y$, and the formula holds. If $f$ is injective on the measurable set $A$, then for every function $h \colon \mathbb{R}^N \to [0, \infty]$ such that $h \circ f$ is measurable on $A$, for example for every Borel function,
$$ \int_A h(f(x)) \, Jf(x) \, dx = \int_{f(A)} h \, d\mathcal{H}^m . $$ {#eq:arco-change-injective}
:::

::: proof
Write $g = \sum_j c_j 1_{A_j}$ with $c_j > 0$ and measurable sets $A_j$. This is possible for every measurable $g \ge 0$, since $g$ is the limit of an increasing sequence of simple functions. Multiply @eq:arco-area for $A_j$ by $c_j$ and add. On the right the sum over $j$ of $c_j \, \mathcal{H}^0(A_j \cap f^{-1}(y))$ is the sum of $g(x)$ over the points $x \in f^{-1}(y)$. This is @eq:arco-change.

For a real function $g$ use the result for the positive part $g^+$ and the negative part $g^-$. Both integrals are finite. So both sums are finite for almost every $y$, and we can subtract. For the last formula take $g = 1_A \cdot (h \circ f)$. Over $y \in f(A)$ the sum has the single term $h(y)$, and over other points it is $0$.
:::

For $m = N$ and a diffeomorphism $f$ this is @thm:cvar-change-of-variables. Now $f$ need not be smooth or injective, and the points where $\det Df = 0$ do no harm.

::: example ex:arco-square-map (A map that counts twice)
Let $f(z) = z^2$ on the unit disc $D$ and let $h \ge 0$ be a Borel function on $D$. Each $y \in D$, $y \ne 0$, has the two points $\pm z$ above it (@fig:arco-multiplicity). So @eq:arco-change with $g = h \circ f$ gives
$$ \int_D h(z^2) \, 4 |z|^2 \, dz = 2 \int_D h(y) \, dy . $$
With $h(y) = |y|^{-1}$ the left side is $4 \, |D| = 4\pi$. So $\int_D |y|^{-1} dy = 2\pi$, as polar coordinates confirm.
:::

::: figure fig:arco-multiplicity {fig=n20-arco-multiplicity width=0.95}
The map $z \mapsto z^2$ on the unit disc. (a) Two opposite sectors and the points $z$ and $-z$. (b) Both sectors have the same image, a sector with twice the angle, and both points are above the point $z^2$. The number of points above $y$ is $2$ for every $y \ne 0$ in the disc.
:::

::: check chk:arco-area
1. Why is $N_i$ in @eq:arco-counting smaller than the number of points above $y$ in general?
2. Let $f \colon \mathbb{R} \to \mathbb{R}$ be Lipschitz and constant on $[0, 1]$. What does the area formula say for $A = [0, 1]$? How large is $\mathcal{H}^0(A \cap f^{-1}(y))$?
3. Where does the proof use that $f$ is differentiable almost everywhere?
:::
