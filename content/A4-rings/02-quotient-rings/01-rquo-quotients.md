---
title: Quotient rings
---

In this chapter a ring has a $1$, as in Chapter 1, but it need not be commutative until @sec:rquo-prime-maximal. Let $I$ be an [[ideal]] of a [[ring]] $R$. Then $I$ is a subgroup of the abelian group $(R, +)$, and every subgroup of an abelian group is normal. So A3 gives the [[quotient-group|quotient group]] $R/I$. Its elements are the cosets
$$ a + I = \{a + x : x \in I\}, $$
and its sum is $(a + I) + (b + I) = (a + b) + I$. Two cosets $a + I$ and $b + I$ are equal exactly when $a - b \in I$. We also write $\bar a$ for $a + I$ when the ideal is clear, and we call $a$ a representative of the class $\bar a$.

## The product of two classes

The ring $R$ has a second operation, and we want the classes to inherit it. The natural rule is
$$ (a + I)(b + I) = ab + I . $$ {#eq:rquo-product}
The rule must not depend on the representatives. This is where the ideal comes in.

::: proposition prop:rquo-well-defined (The product is well defined)
Let $I$ be a subgroup of $(R, +)$. The rule @eq:rquo-product is well defined for all $a$ and $b$ in $R$ exactly when $I$ is a two-sided ideal of $R$.
:::

::: proof
Suppose that $I$ is an ideal, and let $a' = a + x$ and $b' = b + y$ with $x$, $y$ in $I$. Then
$$ a'b' = ab + ay + xb + xy . $$
The terms $ay$, $xb$ and $xy$ lie in $I$, since $I$ absorbs products from both sides. So $a'b' - ab \in I$, and $a'b' + I = ab + I$.

Conversely, suppose that the rule is well defined, and let $x \in I$ and $r \in R$. Then $x + I = 0 + I$. The rule gives $(x + I)(r + I) = xr + I$ and also $(0 + I)(r + I) = 0 + I$, so $xr \in I$. In the same way $(r + I)(x + I) = (r + I)(0 + I)$ gives $rx \in I$. So $I$ is an ideal.
:::

::: lean prop:rquo-well-defined
:::

The proof is the proof of @prop:hom-quotient-group in A3, with a product in place of the group law. There, normality made the product of cosets well defined. Here, the absorbing property of @def:rng-ideal does the same job.

::: definition def:rquo-quotient-ring (Quotient ring)
Let $I$ be an ideal of $R$. The set $R/I$ of the cosets $a + I$, with the sum $(a + I) + (b + I) = (a + b) + I$ and the product @eq:rquo-product, is the **quotient ring** of $R$ by $I$, read "$R$ modulo $I$". The map $\pi : R \to R/I$, $\pi(a) = a + I$, is the quotient map.
:::

::: lean def:rquo-quotient-ring
:::

The ring axioms hold in $R/I$ because they hold for the representatives: for example, $(\bar a \bar b)\bar c = \overline{(ab)c} = \overline{a(bc)} = \bar a(\bar b \bar c)$. The zero of $R/I$ is $\bar 0 = I$ and its one is $\bar 1$. If $R$ is commutative, so is $R/I$. The quotient map $\pi$ is a ring homomorphism, by the definition of the operations, and it is onto. Its kernel is the set of $a$ with $a + I = I$, which is $I$. So every ideal is the kernel of a ring homomorphism. Together with @thm:rng-kernel-ideal this gives the following fact.

::: proposition prop:rquo-ideals-kernels (Ideals are kernels)
A subset of $R$ is an ideal exactly when it is the [[ring-kernel|kernel]] of a [[ring-homomorphism|ring homomorphism]] from $R$.
:::

::: lean prop:rquo-ideals-kernels
:::

The quotient $R/R$ is the zero ring, and $R/\{0\}$ is a copy of $R$.

## The integers modulo n

For $R = \mathbb{Z}$ and $I = n\mathbb{Z}$ with $n \geq 1$, the classes are the [[residue-class|residue classes]] modulo $n$ of the companion volume on proofs. There are $n$ of them, with the representatives $0, 1, \dots, n - 1$, and the operations of $\mathbb{Z}/n\mathbb{Z}$ are the operations of $\mathbb{Z}/n$ in A3 and in Chapter 1. So the ring $\mathbb{Z}/n$ is a quotient ring. @fig:rquo-cosets-z draws the five classes for $n = 5$.

::: figure fig:rquo-cosets-z {fig=a4-rquo-cosets-z width=0.95}
The integers from $-7$ to $12$, each marked by its class modulo 5. Each lower line holds one class $r + 5\mathbb{Z}$. The five lines cover the top line, and no integer is on two lines.
:::

## Computing with representatives

To compute in a quotient we need a set of representatives, one for each class, and a way to find the representative of any element. For $\mathbb{Z}/n$ the remainder on division by $n$ does both. For polynomials, division with remainder does the same.

::: example ex:rquo-reals-mod-x2 (Real polynomials modulo $x^2 + 1$)
Let $R = \mathbb{R}[x]$ and $I = (x^2 + 1)$, the multiples of $x^2 + 1$. By division with remainder (@prop:minp-division), each $f$ in $\mathbb{R}[x]$ is $q(x^2 + 1) + a + bx$ for one pair of reals $a$, $b$. So each class has exactly one representative $a + bx$ of degree less than 2. Write $\alpha$ for the class of $x$. Then $\alpha^2 + 1 = \bar 0$, that is, $\alpha^2 = -1$, and the product of two classes is
$$ (a + b\alpha)(c + d\alpha) = ac + (ad + bc)\alpha + bd\alpha^2 = (ac - bd) + (ad + bc)\alpha . $$
This is the product of the complex numbers $a + bi$ and $c + di$. @sec:rquo-first makes this precise.
:::

The same method works for any polynomial $f$ of degree $n \geq 1$ over a field $F$. The classes of $F[x]/(f)$ have exactly one representative of degree less than $n$, the remainder on division by $f$. A2 proved this as @prop:quo-polys-mod-p, where $F[x]/(f)$ was a quotient space: the classes of $1, x, \dots, x^{n - 1}$ form a basis. Now the quotient has a product too.

::: example ex:rquo-gaussian-mod-3 (Gaussian integers modulo 3)
Let $R = \mathbb{Z}[i]$ and $I = (3)$, the multiples $3(c + di) = 3c + 3di$. So $a + bi$ and $a' + b'i$ are in one class exactly when $3$ divides both $a - a'$ and $b - b'$. Each class has one representative $a + bi$ with $a$ and $b$ in $\{0, 1, 2\}$, and $\mathbb{Z}[i]/(3)$ has nine elements (@fig:rquo-gaussian-classes). For example, the product $(1 + i)(1 + 2i) = -1 + 3i$ has the representative $2$. @sec:rquo-adjoin shows that this ring is a field.
:::

::: figure fig:rquo-gaussian-classes {fig=a4-rquo-gaussian-classes width=0.85}
The nine classes of $\mathbb{Z}[i]$ modulo 3. The shaded tile holds the nine representatives $a + bi$ with $0 \le a, b \le 2$. The arrows $3$ and $3i$ move the tile onto its neighbours, and every tile holds one point of each class.
:::

## Ideals on one side are not enough

The proof of @prop:rquo-well-defined uses both sides of the ideal. A left ideal that is not a right ideal does not give a ring.

::: pitfall pit:rquo-one-sided (A left ideal gives no quotient ring)
In $M_2(\mathbb{R})$ let $L$ be the set of matrices whose second column is zero. Then $L$ is a left ideal: $AX$ has a zero second column when $X$ has one. It is not a right ideal, and the product of classes is not well defined. Take $E = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ in $L$, so that $E + L = 0 + L$. With $B = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ we get $EB = B$, which is not in $L$, while $0 \cdot B = 0$. So $(E + L)(B + L)$ would be both $B + L$ and $0 + L$, which are different classes.
:::

For a commutative ring there is no difference between left, right and two-sided ideals, and the pitfall cannot occur. By @prop:rng-matrix-ideals the ring $M_n(F)$ has only the two-sided ideals $\{0\}$ and $M_n(F)$, so its only quotients are itself and the zero ring.

::: check chk:rquo-quotients
1. In $\mathbb{Z}/7$, find $\overline{100} \cdot \overline{45}$ by reducing first.
2. In $\mathbb{R}[x]/(x^2 + 1)$, write the class of $x^3 + 2x^2 + 3$ as $a + b\alpha$.
3. In $\mathbb{Z}[i]/(3)$, find the representative of $(2 + i)^2$.
4. In $\mathbb{Q}$ the set $2\mathbb{Z}$ is a subgroup but not an ideal. Show with two representatives of one class that the rule $(a + 2\mathbb{Z})(b + 2\mathbb{Z}) = ab + 2\mathbb{Z}$ is not well defined.
:::
