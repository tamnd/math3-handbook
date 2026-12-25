---
title: Wedderburn's little theorem
---

Over $\mathbb{R}$ there is a division algebra that is not commutative, the quaternions. Over a finite field there is none. This section proves it twice, with the class equation and with maximal subfields, and then splits each quaternion algebra over $\mathbb{F}_p$ by an algorithm.

::: theorem thm:csa-little-wedderburn (Wedderburn's little theorem)
Each finite division ring is commutative, so it is a field.
:::

::: lean thm:csa-little-wedderburn
:::

This is **Wedderburn's little theorem** [@wedderburn1905]. A4 gave a guided proof as @exr:rng-wedderburn, and the proof below follows the same path.

## A proof by counting

Let $D$ be a finite division ring with center $Z$. Then $Z$ is a field with $q \geq 2$ elements, and $D$ is a vector space over $Z$ of some dimension $n$, so $|D| = q^n$. For $x \in D$, the centralizer $C_D(x) = \{ y \in D : xy = yx \}$ is a division ring that contains $Z$, so $|C_D(x)| = q^{d}$ for some $d = d(x)$. If $x \notin Z$, then $C_D(x)$ contains $Z$ and $x$, so $d > 1$. Also $d < n$, since $x$ is not central.

**Step 1: $d$ divides $n$.** The ring $D$ is a left vector space over the division ring $C_D(x)$, of some dimension $e$. So $q^n = (q^d)^e$, and $n = de$.

**Step 2: the class equation.** Apply @thm:act-class-equation to the group $G = D^\times$. Its center is $Z^\times$, with $q - 1$ elements, and the centralizer of $x$ in $G$ is $C_D(x)^\times$. So
$$ q^n - 1 = (q - 1) + \sum_{i=1}^{m} \frac{q^n - 1}{q^{d_i} - 1} , $$ {#eq:csa-class-equation}
where each $d_i$ divides $n$ and $1 < d_i < n$.

**Step 3: a polynomial that divides each term.** For $n \geq 1$ let
$$ \Phi_n(t) = \prod_{\zeta} (t - \zeta) , $$
the product over the complex numbers $\zeta$ of order exactly $n$ under the product. Each root of $t^n - 1$ has an order that divides $n$, so $t^n - 1 = \prod_{e \mid n} \Phi_e(t)$. By induction on $n$, $\Phi_n$ has integer coefficients: it is $t^n - 1$ divided by the monic integer polynomial $\prod_{e \mid n,\, e < n} \Phi_e$, and long division by a monic polynomial stays in $\mathbb{Z}[t]$. For a prime $p$, $\Phi_p(t) = t^{p-1} + \dots + t + 1$, as in @prop:irrt-cyclotomic-prime.

Let $d \mid n$ with $d < n$. The factors $\Phi_e$ of $t^d - 1$ have $e \mid d$, so they appear among the factors of $t^n - 1$ other than $\Phi_n$. Hence
$$ \frac{t^n - 1}{t^d - 1} = \Phi_n(t) \cdot \prod_{e \mid n,\ e \nmid d,\ e < n} \Phi_e(t) , $$
and $\Phi_n(q)$ divides the integer $(q^n - 1)/(q^d - 1)$. It also divides $q^n - 1$. By @eq:csa-class-equation, the integer $\Phi_n(q)$ divides $q - 1$.

**Step 4: the bound.** Let $n \geq 2$, and let $\zeta \neq 1$ have $|\zeta| = 1$. Then $\operatorname{Re} \zeta < 1$, and $|q - \zeta|^2 = q^2 - 2q \operatorname{Re}\zeta + 1 > (q - 1)^2$. So $|\Phi_n(q)|$ is a product of factors larger than $q - 1 \geq 1$, and $|\Phi_n(q)| > q - 1$. This contradicts Step 3. So $n = 1$ and $D = Z$.

::: example ex:csa-class-equation (A class equation that cannot hold)
Suppose a division ring had center $\mathbb{F}_2$ and $2^6 = 64$ elements. The possible $d_i$ are $2$ and $3$, so @eq:csa-class-equation would read $63 = 1 + 21a + 9b$ with integers $a, b \geq 0$. Here $\Phi_6(t) = t^2 - t + 1$ and $\Phi_6(2) = 3$. The number $3$ divides $63$, $21$ and $9$, so it would divide $1$. No such ring exists.
:::

@fig:csa-class-equation compares $|\Phi_n(q)|$ with $q - 1$ for $q = 2, 3$ and small $n$.

::: figure fig:csa-class-equation {fig=a6-csa-class-equation width=0.95}
The values $\Phi_n(q)$ for $n = 2, \dots, 6$, with $q = 2$ on the left and $q = 3$ on the right, on a scale of logarithms. The dashed line is $q - 1$. Each value lies above the line: for $q = 2$ the values are $3, 7, 5, 31, 3$, and for $q = 3$ they are $4, 13, 10, 121, 7$.
:::

## A proof by maximal subfields

Let $D$ and $Z = \mathbb{F}_q$ be as above. By @prop:csa-dimension-square, $\dim_Z D = n^2$. Each $x \in D$ lies in a maximal subfield, since $Z[x]$ is a field (as in the proof of @prop:csa-maximal-subfield) and a subfield of largest dimension that contains it is maximal. Each maximal subfield $K$ has $[K : Z] = n$ by @prop:csa-maximal-subfield. So two of them, $K$ and $K'$, are splitting fields of $t^{q^n} - t$ over $Z$, and they are isomorphic over $Z$. By @thm:csa-skolem-noether, $K' = uKu^{-1}$ for a unit $u$. So the group $G = D^\times$ is the union of the conjugates of its subgroup $H = K^\times$.

If $n \geq 2$, then $H$ has some index $m \geq 2$ in $G$. The conjugate $uHu^{-1}$ depends only on the coset $uH$, so there are at most $m$ conjugates, each with $|H|$ elements, all containing $1$. Their union has at most $m(|H| - 1) + 1 = |G| - m + 1 < |G|$ elements, a contradiction. So $n = 1$ and $D = Z$.

## The Brauer group of a finite field

A central division algebra over $\mathbb{F}_q$ is a finite division ring, so it is a field by @thm:csa-little-wedderburn, and it equals its center $\mathbb{F}_q$. Thus
$$ \operatorname{Br}(\mathbb{F}_q) = 0 , $$
and each central simple algebra over $\mathbb{F}_q$ is a matrix ring $M_n(\mathbb{F}_q)$. For $q = p$ odd, each $(a, b)_{\mathbb{F}_p}$ is $M_2(\mathbb{F}_p)$. The norm of $x + yi + j$ is $x^2 - ay^2 - b$ by @eq:csa-norm. The squares $x^2$ with $x \in \mathbb{F}_p$ take $(p + 1)/2$ values, and so do the elements $b + ay^2$. Since $(p + 1)/2 + (p + 1)/2 > p$, the two sets meet, and the norm has a zero. The next algorithm turns it into matrices.

::: algorithm alg:csa-split (Splitting a quaternion algebra over a prime field) {lean="none: the method needs a solution of a quadratic equation over a prime field and explicit matrices with the quaternion relations, a long computation that is not in Lean yet"}
Input: an odd prime $p$ and $a, b \in \mathbb{F}_p$ with $a, b \neq 0$. Output: $x, y \in \mathbb{F}_p$ with $x^2 - ay^2 = b$, and matrices $I, J \in M_2(\mathbb{F}_p)$ that give an isomorphism $(a, b)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$ with $i \mapsto I$, $j \mapsto J$.

1. for $x = 0, 1, \dots, p - 1$ and $y = 0, 1, \dots, p - 1$: stop at the first pair with $x^2 - ay^2 = b$
2. put $I = \begin{bmatrix} 0 & a \\ 1 & 0 \end{bmatrix}$ and $J = \begin{bmatrix} x & -ay \\ y & -x \end{bmatrix}$
3. check $I^2 = a$, $J^2 = b$ and $IJ = -JI$; return $x, y, I, J$
:::

Step 1 ends by the counting argument, after at most $p^2$ trials. In step 2, $J^2 = (x^2 - ay^2) \cdot 1 = b$, and $IJ = \begin{bmatrix} ay & -ax \\ x & -ay \end{bmatrix} = -JI$. So @lem:csa-quaternion-maps gives the map, and it is injective by @prop:csa-quaternion-simple. For $a = b = -1$ the matrices are those of @eq:csa-fp-matrices. The function `Split` of `examples/A6/quaternion` follows the algorithm.

Its tests run it for each odd prime $p < 60$ and many pairs $a, b$, and give its check a wrong $I$, a wrong $J$ and a wrong zero, to see each test of the check fail. @exr:csa-compute-split asks for the table of zeros for $p < 50$.

::: check chk:csa-little-wedderburn
1. Find $\Phi_4(t)$ and $\Phi_4(3)$.
2. Write the class equation @eq:csa-class-equation that a division ring with center $\mathbb{F}_3$ and dimension $4$ would have, and show it fails.
3. Find $x, y \in \mathbb{F}_5$ with $x^2 - 2y^2 = 3$.
:::
