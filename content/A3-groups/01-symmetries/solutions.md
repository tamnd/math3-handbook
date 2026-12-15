---
title: Solutions
---

## Check yourself

::: answer chk:grp-symmetries
1. Four: the identity, the half turn about the centre, and the reflections in the two axes through the midpoints of opposite sides. A quarter turn and the reflections in the diagonals do not map the rectangle onto itself.
2. $sr$ sends the corner at the place 1 to the place 4 and the corner at the place 2 to the place 3. It is the reflection in the horizontal axis, which is $r^3 s$ in the figure.
3. Yes. The half turn about the centre of the letter maps the Z onto itself. The Z has no axis of reflection.
:::

::: answer chk:grp-axioms
1. Yes. The table has the rows $1 \cdot 1 = 1$, $1 \cdot (-1) = -1$ and $(-1) \cdot 1 = -1$, $(-1)(-1) = 1$. The identity is $1$, and each element is its own inverse.
2. Inverses: $0$ has no inverse, since $0 \cdot x = 0 \neq 1$ for every $x$. Closure, associativity and the identity $1$ hold.
3. Multiply by $a^{-1}$ on the left and by $b^{-1}$ on the right: $x = a^{-1} c b^{-1}$. Since the group need not be abelian, the order of the factors matters.
:::

::: answer chk:grp-examples
1. $U(12) = \{1, 5, 7, 11\}$. Since $5^2 = 25$, $7^2 = 49$ and $11^2 = 121$ are all $1$ modulo 12, each element is its own inverse.
2. No. The product of two matrices with determinant $2$ has determinant $4$ (@thm:det-product), so the set is not closed. It does not contain the identity either.
3. All four, since $1^4 = (-1)^4 = i^4 = (-i)^4 = 1$. They form a group: the product of two fourth roots of unity is one, $1$ is in the set, and the inverses are $1, -1, -i, i$.
:::

::: answer chk:grp-dihedral
1. By @eq:grp-dihedral-products, $r^3 s \cdot r^2 = r^{3-2} s = rs$.
2. The inverse of $r^2$ is $r^4$, since $r^2 r^4 = r^6 = e$. The element $r^2 s$ is a reflection, so it is its own inverse: $(r^2 s)(r^2 s) = r^0 = e$.
3. $e$ and $r^2$. A turn $r^a$ commutes with $s$ only when $r^a s = s r^a = r^{-a} s$, that is, when $2a \equiv 0 \pmod 4$. A reflection $r^a s$ does not commute with $r$, since $r \cdot r^a s = r^{a+1} s$ and $r^a s \cdot r = r^{a-1} s$.
:::

::: answer chk:grp-permutations
1. Right to left: $1 \mapsto 1 \mapsto 2$, $2 \mapsto 2 \mapsto 3$, $3 \mapsto 4 \mapsto 4$, $4 \mapsto 3 \mapsto 1$. So $(1\ 2\ 3)(3\ 4) = (1\ 2\ 3\ 4)$.
2. Reverse each cycle: $(1\ 5\ 3)(2\ 4)$.
3. The program does $(1\ 2)$ first and $(2\ 3)$ second, which is our $(2\ 3)(1\ 2)$. It sends $1 \mapsto 2 \mapsto 3$, $3 \mapsto 3 \mapsto 2$ and $2 \mapsto 1 \mapsto 1$, so it is $(1\ 3\ 2)$.
:::

::: answer chk:grp-order
1. $3$ has order $10/\gcd(10, 3) = 10$, and $4$ has order $10/\gcd(10, 4) = 5$.
2. $\operatorname{lcm}(4, 2) = 4$.
3. $g^4$ has order $10/\gcd(10, 4) = 5$, and $g^5$ has order $10/\gcd(10, 5) = 2$.
:::

::: answer chk:grp-isomorphic
1. $0 \mapsto e$ and $1 \mapsto s$. The rule $1 + 1 = 0$ goes to $s s = e$.
2. Yes. The powers of $3$ modulo 7 are $3, 2, 6, 4, 5, 1$, so $3$ has order 6. The map $k \mapsto 3^k \bmod 7$ is an isomorphism from $\mathbb{Z}/6$ to $U(7)$.
3. No to both. $\mathbb{Z}/8$ and $U(15)$ are abelian, and $D_4$ is not (@prop:grp-isomorphism-invariants).
:::

## Exercises

::: solution exr:grp-fill-tables
1. The row of $a$ is the list $a, a + 1, a + 2$ modulo 3. The inverses are $0 \mapsto 0$, $1 \mapsto 2$, $2 \mapsto 1$.
2. The products are $3 \cdot 3 = 9$, $3 \cdot 7 = 1$, $3 \cdot 9 = 7$, $7 \cdot 7 = 9$, $7 \cdot 9 = 3$, $9 \cdot 9 = 1$ modulo 10, and $1$ times anything is that thing. The inverses are $1 \mapsto 1$, $3 \mapsto 7$, $7 \mapsto 3$, $9 \mapsto 9$.
3. The products are $i^2 = (-i)^2 = -1$, $i(-i) = 1$, $(-1)^2 = 1$, $(-1)i = -i$ and $(-1)(-i) = i$. The inverses are $1 \mapsto 1$, $-1 \mapsto -1$, $i \mapsto -i$, $-i \mapsto i$.
:::

::: solution exr:grp-test-axioms
1. Not a group: subtraction is not associative, since $(1 - 2) - 3 = -4$ and $1 - (2 - 3) = 2$.
2. A group, with identity $1$ and the inverse $1/x$.
3. Not a group: $1 + 1 = 2$ is not odd, so the set is not closed.
4. Not a group: $0$ and $2$ have no inverse, since $0 \cdot x$ and $2 \cdot x$ are even modulo 4.
5. A group. Note that $a * b = (1 + a)(1 + b) - 1$. If $a \neq -1$ and $b \neq -1$, then $(1 + a)(1 + b) \neq 0$, so the set is closed. The map $a \mapsto 1 + a$ turns $*$ into the product of nonzero reals, so $*$ is associative, $0$ is the identity, and the inverse of $a$ is $1/(1 + a) - 1 = -a/(1 + a)$.
:::

::: solution exr:grp-orders-small
1. By @prop:grp-order-of-power, $k$ has order $8/\gcd(8, k)$: $0$ has order 1, $4$ has order 2, $2$ and $6$ have order 4, and $1, 3, 5, 7$ have order 8.
2. $1$ has order 1 and $9$ has order 2. The powers of $3$ are $3, 9, 7, 1$, and the powers of $7$ are $7, 9, 3, 1$, so both have order 4. The powers of $3$ give all of $U(10)$.
:::

::: solution exr:grp-permutation-products
$\sigma\tau = (1\ 2\ 4\ 3)$: $1 \mapsto 1 \mapsto 2$, $2 \mapsto 4 \mapsto 4$, $4 \mapsto 2 \mapsto 3$, $3 \mapsto 3 \mapsto 1$. In the same way $\tau\sigma = (1\ 4\ 2\ 3)$, so $\sigma\tau \neq \tau\sigma$. Next $\sigma^{-1} = (1\ 3\ 2)$ and $(\sigma\tau)^{-1} = (1\ 3\ 4\ 2)$. Finally $\tau^{-1}\sigma^{-1} = (2\ 4)(1\ 3\ 2)$ sends $1 \mapsto 3 \mapsto 3$, $3 \mapsto 2 \mapsto 4$, $4 \mapsto 4 \mapsto 2$ and $2 \mapsto 1 \mapsto 1$, which is $(1\ 3\ 4\ 2)$.
:::

::: solution exr:grp-roots-of-unity
1. $\zeta^0 = 1$, $\zeta = \tfrac12 + \tfrac{\sqrt3}{2} i$, $\zeta^2 = -\tfrac12 + \tfrac{\sqrt3}{2} i$, $\zeta^3 = -1$, $\zeta^4 = -\tfrac12 - \tfrac{\sqrt3}{2} i$, $\zeta^5 = \tfrac12 - \tfrac{\sqrt3}{2} i$.
2. $\zeta$ has order 6, so $\zeta^k$ has order $6/\gcd(6, k)$: $\zeta$ and $\zeta^5$ have order 6, $\zeta^2$ and $\zeta^4$ have order 3, $\zeta^3$ has order 2, and $1$ has order 1.
3. The products are $\zeta^2 \zeta^2 = \zeta^4$, $\zeta^2 \zeta^4 = \zeta^6 = 1$ and $\zeta^4 \zeta^4 = \zeta^8 = \zeta^2$, so the set is closed. It contains $1$, and $\zeta^2$ and $\zeta^4$ are inverse to each other. Associativity holds in $\mathbb{C}$.
:::

::: solution exr:grp-table-d4
The entry in the row of $x$ and the column of $y$ is $xy$.

| | $e$ | $r$ | $r^2$ | $r^3$ | $s$ | $rs$ | $r^2 s$ | $r^3 s$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $e$ | $e$ | $r$ | $r^2$ | $r^3$ | $s$ | $rs$ | $r^2 s$ | $r^3 s$ |
| $r$ | $r$ | $r^2$ | $r^3$ | $e$ | $rs$ | $r^2 s$ | $r^3 s$ | $s$ |
| $r^2$ | $r^2$ | $r^3$ | $e$ | $r$ | $r^2 s$ | $r^3 s$ | $s$ | $rs$ |
| $r^3$ | $r^3$ | $e$ | $r$ | $r^2$ | $r^3 s$ | $s$ | $rs$ | $r^2 s$ |
| $s$ | $s$ | $r^3 s$ | $r^2 s$ | $rs$ | $e$ | $r^3$ | $r^2$ | $r$ |
| $rs$ | $rs$ | $s$ | $r^3 s$ | $r^2 s$ | $r$ | $e$ | $r^3$ | $r^2$ |
| $r^2 s$ | $r^2 s$ | $rs$ | $s$ | $r^3 s$ | $r^2$ | $r$ | $e$ | $r^3$ |
| $r^3 s$ | $r^3 s$ | $r^2 s$ | $rs$ | $s$ | $r^3$ | $r^2$ | $r$ | $e$ |

The identity has order 1, $r$ and $r^3$ have order 4, and $r^2$ and the four reflections have order 2.
:::

::: solution exr:grp-order-of-power
1. By @prop:grp-order-of-power: $g^4$ has order $18/2 = 9$, $g^6$ has order $18/6 = 3$, $g^9$ has order $18/9 = 2$, and $g^{10}$ has order $18/2 = 9$.
2. $(g^{-1})^n = (g^n)^{-1}$ by @prop:grp-exponent-laws, and this is $e$ exactly when $g^n = e$. So the same exponents $n$ work for $g$ and $g^{-1}$, and the smallest is the same.
3. $(hgh^{-1})^n = h g^n h^{-1}$, since the inner factors $h^{-1} h$ cancel. And $h g^n h^{-1} = e$ exactly when $g^n = h^{-1} e h = e$.
:::

::: solution exr:grp-exponent-two
Each element is its own inverse, so $ab = (ab)^{-1} = b^{-1} a^{-1} = ba$ by @prop:grp-inverse-of-product. The Klein four-group $V_4$ is an example.
:::

::: solution exr:grp-square-of-product
If $G$ is abelian, then $(ab)^2 = abab = aabb = a^2 b^2$. Conversely, if $abab = aabb$, cancel $a$ on the left and $b$ on the right (@prop:grp-cancellation). This gives $ba = ab$.
:::

::: solution exr:grp-units-isomorphic
1. $3$ has order 4 in $U(10)$ (@exr:grp-orders-small). So $k \mapsto 3^k \bmod 10$ is a bijection from $\mathbb{Z}/4$ to $U(10)$, and $3^{a+b} = 3^a 3^b$.
2. In both groups each element other than $1$ has order 2, and the product of two different elements other than $1$ is the third. So any bijection that maps $1$ to $1$ is an isomorphism, for example $1 \mapsto 1$, $3 \mapsto 5$, $5 \mapsto 7$, $7 \mapsto 11$. Check one product: $3 \cdot 5 = 15 = 7$ modulo 8, and $5 \cdot 7 = 35 = 11$ modulo 12.
3. $\mathbb{Z}/8$ has an element of order 8. In $U(16)$ the elements $7, 9, 15$ have order 2, and $3, 5, 11, 13$ have order 4: for example $3^2 = 9$ and $3^4 = 81 = 1$. So $U(16)$ has no element of order 8 (@prop:grp-isomorphism-invariants).
:::

::: solution exr:grp-dihedral-reflections
1. By @eq:grp-dihedral-products, $(r^k s)(r^k s) = r^{k-k} = e$, and $r^k s \neq e$.
2. This is the last rule of @eq:grp-dihedral-products. It follows from $s r^b s = r^{-b}$, which is $srs = r^{-1}$ applied $b$ times.
3. $(rs)s = r$, so $r$ is a product of the two reflections. Then each $r^k$ and each $r^k s$ is one too.
:::

::: solution exr:grp-closure-compute
1. The program finds 24 elements, so all of $S_4$. There are 1 of order 1, 9 of order 2, 8 of order 3 and 6 of order 4.
2. It finds 8 elements: 1 of order 1, 5 of order 2 and 2 of order 4. The permutation $(1\ 3)$ is the reflection of the square in the diagonal through the places 2 and 4, so the group is $D_4$.
3. It finds 12 elements: 1 of order 1, 3 of order 2 and 8 of order 3. Chapter 2 meets this group again as the rotations of a tetrahedron.

A short program in Go:

```text
r := perm.MustParse("(1 2 3 4)", 4)
t := perm.MustParse("(1 2)", 4)
g := cayley.Closure(perm.Identity(4), []perm.Perm{r, t}, perm.Mul, perm.Perm.Key)
fmt.Println(g.Order(), g.OrderProfile())
```
:::

::: solution exr:grp-cancellation-group
1. Fix $a$ in $G$. The map $x \mapsto xa$ is one to one by the right cancellation law, so it is onto, since $G$ is finite. In the same way $x \mapsto ax$ is onto. Pick $e$ with $ae = a$. For any $b$, write $b = ya$; then $be = yae = ya = b$, so $e$ is a right identity. Then $ee = e$, and $b(eb) = (be)b = bb$, so $eb = b$ by left cancellation. For inverses, pick $c$ with $bc = e$. Then $(cb)c = c(bc) = c = ec$, and right cancellation gives $cb = e$.
2. The positive integers under addition are associative and have both cancellation laws, but there is no identity. The integers $n \geq 0$ have the identity $0$, but $1$ has no inverse.
:::

::: solution exr:grp-cube-rotations
1. A rotation can put a given face on any of the six faces, and then turn it about the axis of that face in four ways. These $6 \cdot 4 = 24$ positions are all different, and each comes from one rotation.
2. Faces: 3 axes, each with turns by $90$ and $270$ degrees (6 rotations of order 4) and by $180$ degrees (3 of order 2). Corners: 4 axes, each with turns by $120$ and $240$ degrees (8 of order 3). Edges: 6 axes, each with a turn by $180$ degrees (6 of order 2). With the identity, $1 + 6 + 3 + 8 + 6 = 24$.
3. The cube has 1, 9, 8 and 6 elements of orders 1, 2, 3 and 4, the same numbers as $S_4$. The invariants of @prop:grp-isomorphism-invariants agree. This does not prove that the groups are isomorphic. In fact they are: each rotation permutes the four long diagonals of the cube, and this map is an isomorphism, which we do not prove here.
:::

::: solution exr:grp-bracketings
1. In a bracketing of $a_1 a_2 \cdots a_n$ the last product splits the factors into $a_1 \cdots a_k$ and $a_{k+1} \cdots a_n$ for one $k$ with $1 \leq k \leq n - 1$. The two parts can be bracketed in $b_k$ and $b_{n-k}$ ways, independently.
2. $b_3 = 2$ and $b_4 = 5$, so $b_5 = 5 + 2 + 2 + 5 = 14$ and $b_6 = 14 + 5 + 4 + 5 + 14 = 42$. These are the Catalan numbers.
:::

::: solution exr:grp-gl2-f2
1. The first column can be any of the three nonzero vectors. The second column must not be a multiple of the first, so it is one of the $4 - 2 = 2$ vectors outside $\{0, \text{first column}\}$. That makes $3 \cdot 2 = 6$ invertible matrices. They are
$$ \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}, \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}, \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}, \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} . $$
2. An invertible $A$ maps nonzero vectors to nonzero vectors, one to one, so it permutes the three nonzero vectors. Call this permutation $\varphi(A)$. Since $(AB)v = A(Bv)$, $\varphi(AB) = \varphi(A)\varphi(B)$. If $\varphi(A)$ is the identity, then $A$ fixes $(1, 0)$ and $(0, 1)$, so $A = I$. Hence $\varphi$ is one to one. Both groups have six elements, so $\varphi$ is a bijection and an isomorphism.
:::

::: solution exr:grp-cayley-1854
1. Suppose $g$ has order 3, and let $h$ be the fourth element. Then $gh$ is not $e$, $g$, $g^2$ or $h$: these would give $h = g^2$, $h = e$, $h = g$ or $g = e$. That is impossible. So each element other than $e$ has order 2 or 4. If one has order 4, its powers fill $G$ and $G \cong \mathbb{Z}/4$. Otherwise $g^2 = e$ for all $g$. Then for two elements $a \neq b$ other than $e$, $ab$ is not $e$, $a$ or $b$, so it is the third one. This is the table of $V_4$.
2. If $g$ has order 5 and $h$ is the sixth element, then $gh$ is $h$ or a power of $g$, and both are impossible. If $g$ has order 4, with the other two elements $h$ and $k$, then $gh = k$ and $g^2 h$ is not a power of $g$, not $h$ and not $k = gh$. So the orders are 1, 2, 3 or 6. If all elements other than $e$ had order 2, then $G$ would be abelian by @exr:grp-exponent-two. For $a \neq b$ other than $e$, the set $\{e, a, b, ab\}$ would be closed, and for $c$ outside it, $\{c, ca, cb, cab\}$ would give four more elements. That makes 8, too many.
3. If $G$ has an element of order 6, then $G \cong \mathbb{Z}/6$. Otherwise take $a$ of order 3 and $b \notin \{e, a, a^2\}$. By cancellation, $b$, $ab$ and $a^2 b$ are distinct and not powers of $a$, so they are the other three elements. Now $b^2$ is not $b$, $ab$ or $a^2 b$, or $b$ would be a power of $a$. If $b^2 = a$ or $b^2 = a^2$, then $b$ has order 6. So $b^2 = e$. In the same way $ba$ is $ab$ or $a^2 b$. If $ba = ab$, then $ab$ has order 6. If $ba = a^2 b$, the table is that of $S_3$ with $a = (1\ 2\ 3)$ and $b = (1\ 2)$, since $(1\ 2)(1\ 2\ 3) = (1\ 3\ 2)(1\ 2)$. Cayley lists the two tables of order 6 in [@cayley1854].
:::
