---
title: Groups of numbers and matrices
---

Groups were found in many places before they had a name: in numbers, in residues, in matrices. This section collects the examples that the rest of the book uses again and again. For each one we check closure, associativity, an identity and inverses.

## Numbers under addition and multiplication

The integers $\mathbb{Z}$, the rationals $\mathbb{Q}$, the reals $\mathbb{R}$ and the complex numbers $\mathbb{C}$ are abelian groups under addition. The identity is $0$ and the inverse of $a$ is $-a$. Associativity and commutativity are rules of arithmetic. These groups are infinite.

Under multiplication, $0$ has no inverse. Leave it out. The nonzero rationals $\mathbb{Q}^\times$, the nonzero reals $\mathbb{R}^\times$ and the nonzero complex numbers $\mathbb{C}^\times$ are abelian groups under multiplication, with the identity $1$ and the inverse $1/a$. The product of two nonzero numbers is nonzero, so closure holds. The positive reals $\mathbb{R}_{>0}$ form a group under multiplication too, and so does the set $\{1, -1\}$. The nonzero integers do not: $2$ has no inverse among them.

## The integers modulo n

Let $n \geq 1$. F1 built the set $\mathbb{Z}_n$ of the residue classes $[0], [1], \dots, [n - 1]$ of the integers modulo $n$ (@def:residue-class), and it showed that the rules
$$ [a] + [b] = [a + b], \qquad [a] \cdot [b] = [ab] $$
do not depend on the representatives (@ex:rel-addition-mod-n). In this book we write $\mathbb{Z}/n$ for this set. We often drop the brackets and write the class $[a]$ as the number $a$ in $\{0, 1, \dots, n - 1\}$.

::: example ex:grp-integers-mod-n (The group Z/n)
The classes modulo $n$ form an abelian group of order $n$ under addition. Associativity and commutativity hold because they hold for the representatives: $([a] + [b]) + [c] = [(a + b) + c] = [a + (b + c)] = [a] + ([b] + [c])$. The identity is $[0]$, and the inverse of $[a]$ is $[-a] = [n - a]$. The sum of two classes is the remainder of the sum on division by $n$.
:::

On a clock, the hours form $\mathbb{Z}/12$: eight hours after 7 o'clock it is 3 o'clock, since $7 + 8 = 15 = 12 + 3$. @fig:grp-clock draws this sum. The group $\mathbb{Z}/12$ is the group of the twelve turns of a clock hand that keep it on an hour mark. The turns of the triangle in @sec:grp-symmetries behave like $\mathbb{Z}/3$ in the same way.

::: figure fig:grp-clock {fig=a3-grp-clock width=0.4}
The group $\mathbb{Z}/12$ as a clock. To add 8 to 7, go eight steps clockwise from 7: the arc ends at 3, so $7 + 8 = 3$ in $\mathbb{Z}/12$.
:::

Under multiplication, $\mathbb{Z}/n$ is not a group for $n \geq 2$: the class $[0]$ has no inverse, since $[0][b] = [0] \neq [1]$. Other classes may lack an inverse too. In $\mathbb{Z}/6$ the class $[2]$ has none, since $2b$ is even and is never $1$ more than a multiple of $6$. F1 found which classes have inverses: those of the numbers prime to $n$ (@prop:inverse-mod-n).

::: definition def:grp-units-mod-n (The group of units modulo n)
Let $n \geq 2$. The **group of units** modulo $n$ is the set
$$ U(n) = \{ [a] \in \mathbb{Z}/n : \gcd(a, n) = 1 \} $$
with the product $[a][b] = [ab]$. Its elements are the [units]{.idx} modulo $n$.
:::

::: lean def:grp-units-mod-n
:::

The condition $\gcd(a, n) = 1$ does not depend on the representative $a$ of the class. Indeed, if $a' = a + kn$, then a common divisor of $a'$ and $n$ divides $a$, and the converse holds as well.

::: proposition prop:grp-units-group (The units form a group)
For $n \geq 2$, $U(n)$ is an abelian group of order $\varphi(n)$, where $\varphi$ is Euler's function.
:::

::: proof
By @prop:inverse-mod-n, $U(n)$ is the set of classes $[a]$ that have an inverse modulo $n$: a class $[x]$ with $[a][x] = [1]$. Closure: if $[a]$ and $[b]$ have the inverses $[x]$ and $[y]$, then $[ab][yx] = [a(by)x] = [ax] = [1]$, so $[ab]$ has an inverse and lies in $U(n)$. Associativity and commutativity hold since they hold for the representatives. The class $[1]$ lies in $U(n)$ and is the identity. The inverse $[x]$ of $[a]$ has the inverse $[a]$, so $[x]$ lies in $U(n)$. Finally, the classes in $U(n)$ are the classes of the numbers $k$ with $1 \leq k \leq n$ and $\gcd(k, n) = 1$. Since $n \geq 2$, the number $n$ itself is not prime to $n$, so these $k$ are distinct modulo $n$, and there are $\varphi(n)$ of them (@def:euler-phi).
:::

::: lean prop:grp-units-group
:::

For example $U(10) = \{1, 3, 7, 9\}$, of order $\varphi(10) = 4$, and $3 \cdot 7 = 21 = 1$, so $3$ and $7$ are inverses. For a prime $p$, every nonzero class is a unit, and $U(p)$ has order $p - 1$. @fig:grp-units-table shows the table of $U(15)$, of order $\varphi(15) = 8$.

::: figure fig:grp-units-table {fig=a3-grp-units-table width=0.6}
The table of $U(15)$. The entry in the row $a$ and the column $b$ is $ab$ modulo 15. Each row and each column holds each unit once. The ringed $1$ in the row $a$ lies in the column of $a^{-1}$; for example $2 \cdot 8 = 16 = 1$. The colours give the order of the entry, defined in @sec:grp-order: grey for $1$, blue for $2$, orange for $4$.
:::

## Matrices

A1 multiplied matrices and inverted them. The invertible matrices of one size form the most used group outside number theory.

::: definition def:grp-general-linear (General linear group)
Let $F$ be a field and $n \geq 1$. The **general linear group** $\mathrm{GL}_n(F)$ is the set of the invertible $n \times n$ matrices with entries in $F$, with the matrix product.
:::

::: lean def:grp-general-linear
:::

The product of two invertible matrices is invertible, with $(AB)^{-1} = B^{-1}A^{-1}$ (@prop:inverse-product). The matrix product is associative (@prop:product-rules). The identity matrix $I_n$ is the identity of the group, and the inverse matrix $A^{-1}$ is the inverse. So $\mathrm{GL}_n(F)$ is a group. For $n = 1$ it is $F^\times$, the nonzero elements of $F$ under multiplication. For $n \geq 2$ it is not abelian. For example, over any field,
$$ \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix} . $$

A matrix is invertible exactly when its determinant is not zero (@thm:det-invertible). The determinant of a product is the product of the determinants (@thm:det-product). So the matrices of determinant $1$ are closed under products and inverses, and they form a group too, the [special linear group]{.idx} $\mathrm{SL}_n(F)$. The orthogonal $n \times n$ real matrices form the [orthogonal group]{.idx} $\mathrm{O}(n)$: by @prop:orth-matrix-group, products and inverses of orthogonal matrices are orthogonal. In the plane, $\mathrm{O}(2)$ consists of the rotations about the origin and the reflections in lines through the origin (@prop:orth-two-by-two). These keep distances, and @sec:grp-dihedral finds the symmetries of a regular polygon among them.

Over the field $\mathbb{F}_2$ with two elements, $\mathrm{GL}_2(\mathbb{F}_2)$ is finite. A $2 \times 2$ matrix over $\mathbb{F}_2$ is invertible when its columns are nonzero and different. There are $3$ choices for the first column and $2$ for the second, so $|\mathrm{GL}_2(\mathbb{F}_2)| = 6$. @exr:grp-gl2-f2 shows that this group has the same table as the symmetries of a triangle.

## The circle group

The complex numbers of modulus $1$ lie on the unit circle. Since $|zw| = |z||w|$, the product of two of them has modulus $1$, and so has $1/z = \bar z$. So they form an abelian group under multiplication, the [circle group]{.idx}
$$ \mathbb{T} = \{ z \in \mathbb{C} : |z| = 1 \} . $$
Write $z = \cos\theta + i \sin\theta$. Then multiplying by $z$ turns the plane by the angle $\theta$, and multiplying two such numbers adds their angles. Thus $\mathbb{T}$ is the group of the rotations of the plane about the origin.

Inside $\mathbb{T}$ sit the roots of unity of the companion volume. The $n$-th roots of unity, the solutions of $z^n = 1$, are the numbers $\zeta^k$ for $k = 0, 1, \dots, n - 1$, where $\zeta = \cos(2\pi/n) + i \sin(2\pi/n)$. The product of two $n$-th roots of unity is one, and so is the inverse, so they form a group of order $n$ (@fig:grp-roots-of-unity). Multiplication by $\zeta$ turns the plane by $360/n$ degrees and maps the regular $n$-gon with the corners $\zeta^k$ onto itself.

::: figure fig:grp-roots-of-unity {fig=a3-grp-roots-of-unity width=0.45}
The sixth roots of unity $1, \zeta, \dots, \zeta^5$ with $\zeta = \cos 60^\circ + i \sin 60^\circ$. They are the corners of a regular hexagon. Multiplication by $\zeta$ turns each one to the next (arrows), and $\zeta^6 = 1$.
:::

## The Klein four-group

A rectangle that is not a square has four symmetries: the identity $e$, the turn $h$ by $180$ degrees, the reflection $a$ in the horizontal axis and the reflection $b$ in the vertical axis. Its table is:

| | $e$ | $a$ | $b$ | $h$ |
| --- | --- | --- | --- | --- |
| $e$ | $e$ | $a$ | $b$ | $h$ |
| $a$ | $a$ | $e$ | $h$ | $b$ |
| $b$ | $b$ | $h$ | $e$ | $a$ |
| $h$ | $h$ | $b$ | $a$ | $e$ |

Each element is its own inverse, and the product of two different elements other than $e$ is the third one. Reflecting in both axes, in either order, turns the rectangle by $180$ degrees.

::: definition def:grp-klein-four (The Klein four-group)
The **Klein four-group** $V_4$ is the group $\{e, a, b, c\}$ of order 4 in which $a^2 = b^2 = c^2 = e$ and the product of any two of $a$, $b$, $c$ is the third.
:::

::: lean def:grp-klein-four
:::

The table above is the table of $V_4$, with $c = h$. Another copy is $U(8) = \{1, 3, 5, 7\}$: here $3^2 = 9 = 1$, $5^2 = 25 = 1$, $7^2 = 49 = 1$, and $3 \cdot 5 = 15 = 7$. A third copy is the set of the diagonal $2 \times 2$ matrices with entries $\pm 1$. The group of order 4 in which a single element generates all the others, like $\mathbb{Z}/4$, has a different table, and @sec:grp-isomorphic makes this difference precise.

::: check chk:grp-examples
1. List the elements of $U(12)$, and find the inverse of each.
2. Is the set of $2 \times 2$ real matrices with determinant $2$ a group under the product?
3. Which of $1$, $-1$, $i$, $-i$ are fourth roots of unity? Do they form a group under multiplication?
:::
