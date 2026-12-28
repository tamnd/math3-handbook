---
title: Solutions
---

## Check yourself

::: answer chk:cpsp-opening

1. The partner of $x_0^3$ is $\frac{1}{x_0^4x_1}$, and the partner of $x_0x_1^2$ is $\frac{1}{x_0^2x_1^3}$.
2. For $m = -1$ and $m = -2$.
3. It is a section where $x_0$ and $x_2$ are invertible, so over $U_0 \cap U_2$ and over $U_0 \cap U_1 \cap U_2$. The $1$-cochains are the multiples on $U_0 \cap U_2$, with $0$ on the two other sets. The $2$-cochains are the multiples on the triple intersection. From $(dc)_{012} = c_{12} - c_{02} + c_{01} = -c_{02}$ we see that each of them is a coboundary.
:::

::: answer chk:cpsp-cohomology

1. There are $\binom{5}{3} = 10$. Four of them have one exponent $-3$ and three exponents $-1$, such as $\frac{1}{x_0^3x_1x_2x_3}$. Six have two exponents $-2$ and two exponents $-1$, such as $\frac{1}{x_0^2x_1^2x_2x_3}$.
2. In degree $1$ we have $(hc)_0 = c_{20} = -c_{02}$. In degree $2$ we have $(hc)_{01} = c_{201} = c_{012}$ and $(hc)_{02} = c_{202} = 0$. For $c = (c_{01}, c_{02})$ the cochain $hc$ is $b$ with $b_0 = -c_{02}$ and $b_1 = b_2 = 0$, so $(dhc)_{01} = (dhc)_{02} = c_{02}$. And $(dc)_{012} = c_{01} - c_{02}$, so $(hdc)_{01} = c_{01} - c_{02}$ and $(hdc)_{02} = 0$. The sum is $(c_{01}, c_{02})$.
3. By part 4 of the theorem it is $\mathbb{Z}^3 \otimes \mathbb{Z}/6 = (\mathbb{Z}/6)^3$.
4. Only for $m = -4$. For $m \geq -3$ the number is not negative, and for $m \leq -5$ it is $-\binom{-m-1}{3} \leq -4$.
:::

::: answer chk:cpsp-pairing

1. $x_0^2\alpha = \eta$, since the second monomial becomes $\frac{x_0}{x_1^2x_2^2}$. And $x_1x_2\alpha = \eta$, since the first one becomes $\frac{1}{x_0^3}$. So $F\alpha = -2\eta$.
2. $\sigma = x_0\,dx_1 \wedge dx_2 - x_1\,dx_0 \wedge dx_2 + x_2\,dx_0 \wedge dx_1$. With $dt_i = x_0^{-1}dx_i - x_0^{-2}x_i\,dx_0$ the product is $x_0^{-2}dx_1 \wedge dx_2 - x_0^{-3}x_2\,dx_1 \wedge dx_0 - x_0^{-3}x_1\,dx_0 \wedge dx_2 = x_0^{-3}\sigma$.
3. $\eta' = \frac{1}{5}\eta$ and $\sigma' = 5\sigma$, so $\tau' = \tau$.
4. It is the coefficient of $t_1^{-1}$, which is $3$.
:::

::: answer chk:cpsp-intersections

1. $h^0(\mathcal{O}_X(2)) = 15 - 2 = 13$. Here $D = 2$ and $\chi(\mathcal{O}_X) = \binom{4}{4} - 2\binom{2}{4} + \binom{0}{4} = 1$, so $h^2(\mathcal{O}_X) = 0$.
2. In the last step the scheme $X'$ that we cut has dimension $n - r + 1 \geq 2$. So $H^1(X', \mathcal{O}_{X'}(m - d_r)) = 0$, and the restriction to $X$ is onto. For $r = n$ the scheme $X'$ is a curve, and this group can be nonzero.
3. No: $x_1 \cdot x_0x_2$ is a multiple of $x_0x_1$, but $x_1$ is not. The scheme $X$ contains the plane $x_0 = 0$ and the line $x_1 = x_2 = 0$, and its dimension is $2$.
4. $\binom{d-1}{3} = 10$ for $d = 6$ only.
:::

::: answer chk:cpsp-bott

1. $q = 0$: $4$ for $m = 3$ and $\binom{5}{4}\binom{3}{2} = 15$ for $m = 4$. $q = 2$: $1$ for $m = 0$. $q = 3$: $\binom{4}{2}\binom{1}{1} = 6$ for $m = -2$ and $\binom{5}{3}\binom{2}{1} = 20$ for $m = -3$.
2. It is $x_0\,dx_1 \wedge dx_2 - x_1\,dx_0 \wedge dx_2 + x_2\,dx_0 \wedge dx_1$. Its image is $x_0(x_1\,dx_2 - x_2\,dx_1) - x_1(x_0\,dx_2 - x_2\,dx_0) + x_2(x_0\,dx_1 - x_1\,dx_0) = 0$.
3. $\mathcal{T} \cong \Omega^1(3)$, so $h^0 = \binom{4}{3}\binom{2}{1} = 8$ and $h^1 = h^2 = 0$.
4. The homology of the Koszul complex on $S$ is $k$ (or $A$) in total degree $0$, and each $x_i$ kills it. After we invert $x_i$ it is $0$. So the complexes on the sets $U_i$ are exact.
:::

::: answer chk:cpsp-bundles

1. The rows have the degrees $1$ and $2$ and both the leading vector $(0, 1)$. Row 2 minus $t$ times row 1 is $(-t^{-1}, 0)$. Now the degrees are $1$ and $-1$, with independent vectors. The type is $(1, -1)$.
2. The second differences are $0$ for $m = 0$, $2$ for $m = 1$ and $0$ for $m = 2$. For $m = -1$ the difference is $1$, since $h^0(\mathcal{E}(-3)) = 0$. So $a_i = 1$ occurs once and $a_i = -1$ twice. The type is $(1, -1, -1)$.
3. The lift needs $H^1(\mathcal{E}(-a_i - 1)) = 0$, which is in the hypothesis only for $1 < n$. And $\mathcal{O}_H(a) \cong \mathcal{O}_H(b)$ gives $a = b$ only if $H$ is not a point.
4. We need $a_2 \geq -1$. So the types are $(0, 0)$ and $(1, -1)$.
:::

::: answer chk:cpsp-projective-bundles

1. $\pi_\ast\mathcal{O}(2) = \operatorname{Sym}^2\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(1)^2 \oplus \mathcal{O}(2)^3$. Since $\det\mathcal{E} = \mathcal{O}(2)$, we have $R^2\pi_\ast\mathcal{O}(-4) = (\mathcal{E} \otimes \mathcal{O}(2))^\vee = \mathcal{O}(-2) \oplus \mathcal{O}(-3)^2$.
2. It says $\omega \cong \mathcal{O}(-n - 1)$ on $\mathbb{P}^n_A$, and it gives the trace map $H^n(\mathbb{P}^n_A, \omega) \cong A$ of Section 3.3.
3. The product is the projective bundle of $\mathcal{O}^3$ on $\mathbb{P}^1$ and that of $\mathcal{O}^2$ on $\mathbb{P}^2$. Part 5 with $\mathcal{G} = \mathcal{O}$ gives the numbers $h^i(\mathbb{P}^1, \mathcal{O})$ and $h^i(\mathbb{P}^2, \mathcal{O})$. Both ways give $h^0 = 1$ and $h^i = 0$ for $i > 0$.
:::

## Exercises

::: solution exr:cpsp-table-space
The groups $H^1$ and $H^2$ are $0$.

| $m$ | $-7$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $4$ | $10$ |
| $h^3$ | $20$ | $10$ | $4$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $\binom{m+3}{3}$ | $-20$ | $-10$ | $-4$ | $-1$ | $0$ | $0$ | $0$ | $1$ | $4$ | $10$ |

The alternating sum is $h^0 - h^3$, and it is the last row.
:::

::: solution exr:cpsp-basis-line
A basis is $\frac{1}{x_0^4x_1}, \frac{1}{x_0^3x_1^2}, \frac{1}{x_0^2x_1^3}, \frac{1}{x_0x_1^4}$. The product with $x_0x_1$ is $0$ for the first and the last one, since an exponent becomes $0$. The two others go to $\frac{1}{x_0^2x_1}$ and $\frac{1}{x_0x_1^2}$. So the matrix is
$$ \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} , $$
and the kernel is spanned by the first and the last class. By @thm:cpsp-pairing it is the transpose of $x_0x_1 : S_1 \to S_3$, which sends $x_0$ to $x_0^2x_1$ and $x_1$ to $x_0x_1^2$.
:::

::: solution exr:cpsp-cubic
Take the cohomology of $0 \to \mathcal{O}(m - 3) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$. Since $H^1(\mathcal{O}(m)) = 0$ on the plane, we get $h^0(\mathcal{O}_C(m)) = h^0(\mathcal{O}(m)) - h^0(\mathcal{O}(m - 3))$ and $h^1(\mathcal{O}_C(m)) = h^2(\mathcal{O}(m - 3)) - h^2(\mathcal{O}(m))$. For the second equation note that $H^2(\mathcal{O}_C(m)) = 0$.

- For $m < 0$ we get $h^0 = 0$ and $h^1 = \binom{2-m}{2} - \binom{-m-1}{2} = -3m$.
- For $m = 0$ we get $h^0 = 1$ and $h^1 = \binom{2}{2} = 1$.
- For $m > 0$ we get $h^0 = \binom{m+2}{2} - \binom{m-1}{2} = 3m$ and $h^1 = 0$.
:::

::: solution exr:cpsp-type-product
The product is $\mathcal{O}(1) \oplus \mathcal{O}(4) \oplus \mathcal{O}(-2) \oplus \mathcal{O}(1)$. So the type is $(4, 1, 1, -2)$. We get $h^0 = 5 + 2 + 2 = 9$ and $h^1 = h^1(\mathcal{O}(-2)) = 1$.
:::

::: solution exr:cpsp-characteristic
Let $H = V_+(x_n)$, which is $\mathbb{P}^{n-1}_k$. The sequence is $0 \to \mathcal{O}(m - 1) \to \mathcal{O}(m) \to \mathcal{O}_H(m) \to 0$. The alternating sum of the dimensions in the long exact sequence is $0$. This is the rule, also for $n = 1$, where $H$ is a point and $\chi_0(m) = 1$.

Use induction on $n$. For $n = 0$ both sides are $1$. Let $n \geq 1$. The polynomial $\binom{m+n}{n}$ satisfies $\binom{m+n}{n} - \binom{m-1+n}{n} = \binom{m+n-1}{n-1}$ for all $m \in \mathbb{Z}$, and this is $\chi_{n-1}(m)$. So $\chi_n(m)$ and $\binom{m+n}{n}$ have the same differences, and both are $1$ at $m = 0$. Going up and down from $m = 0$ we see that they are equal for all $m$.
:::

::: solution exr:cpsp-top-module

1. We have $x^c \cdot \frac{1}{x^b} = x^{c-b}$. This is a basis element if $c_j < b_j$ for all $j$, and $0$ otherwise. So the submodule is free over $A$ with the basis $\frac{1}{x^{b'}}$ for $1 \leq b_j' \leq b_j$. Its rank is $\prod_j b_j$.
2. An element is a finite combination of classes $\frac{1}{x^b}$. If $|c| > \sum_j (b_j - 1)$, then $c_j \geq b_j$ for some $j$, so $x^c$ kills $\frac{1}{x^b}$. Hence a large power of the ideal kills the element. By part 1 finitely many elements generate a submodule in which the exponents are bounded. But $E$ has basis elements with arbitrary exponents, and $A \neq 0$.
3. Multiplication by $x_j$ sends the basis elements with $b_j = 1$ to $0$ and the others to different basis elements. So $x_j\alpha = 0$ means that only basis elements with $b_j = 1$ occur in $\alpha$. If this holds for all $j$, then $\alpha$ is a multiple of $\eta = \frac{1}{x_0 \cdots x_n}$. And all $x_j$ kill $\eta$.
:::

::: solution exr:cpsp-disjoint

1. Suppose that they do not meet. At a point of $V_+(F)$ the form $G$ is a unit, up to a basis of the twisting sheaf. So $Y = V_+(FG)$ is the disjoint union of the open subschemes $V_+(F)$ and $V_+(G)$. Both have $h^0(\mathcal{O}) = 1$, so $h^0(\mathcal{O}_Y) = 2$. But @prop:cpsp-hypersurface says $h^0(\mathcal{O}_Y) = 1$.
2. A complete intersection of dimension $1$ is connected (@cor:cpsp-connected), and $C \cup C'$ is not. A polynomial is in $(x_0, x_1)$ exactly if each of its monomials contains $x_0$ or $x_1$. So $(x_0, x_1) \cap (x_2, x_3)$ is spanned by the monomials that contain one of $x_0, x_1$ and one of $x_2, x_3$. It is generated by $x_0x_2$, $x_0x_3$, $x_1x_2$, $x_1x_3$.
:::

::: solution exr:cpsp-trivial-canonical
Let $X_i = V_+(F_1, \dots, F_i)$. By @lem:cpsp-dimension its dimension is $n - i$. The form $F_i$ is not a zero divisor modulo $F_1, \dots, F_{i-1}$. So multiplication by $F_i$ is an isomorphism from $\mathcal{O}_{X_{i-1}}(-d_i)$ to the ideal sheaf of $X_i$ in $X_{i-1}$. By @thm:smo-adjunction $\omega_{X_i} \cong \omega_{X_{i-1}}(d_i)|_{X_i}$. We start with $\omega_{\mathbb{P}^n} \cong \mathcal{O}(-n - 1)$ and add the $d_i$.

Since $n = D + c$, the condition is $\sum_i (d_i - 1) = D + 1$ with all $d_i - 1 \geq 1$. So the types belong to the partitions of $D + 1$:

- $D = 1$: $(3)$ and $(2, 2)$;
- $D = 2$: $(4)$, $(2, 3)$ and $(2, 2, 2)$;
- $D = 3$: $(5)$, $(2, 4)$, $(3, 3)$, $(2, 2, 3)$ and $(2, 2, 2, 2)$.

In part 3 of @thm:cpsp-intersection take $m = 0$. The set $J = \varnothing$ gives $1$. The other sets with $d_J \leq n$ give $\binom{n - d_J}{n} = 0$. The full set gives $(-1)^c\binom{-1}{n} = (-1)^{c+n} = (-1)^D$. So $\chi(\mathcal{O}_X) = 1 + (-1)^D$ and $h^D(\mathcal{O}_X) = 1$.
:::

::: solution exr:cpsp-rational-quartic
Put $u = t/s$. On $s \neq 0$ the function $x_1/x_0$ becomes $u$. On $t \neq 0$ the function $x_2/x_3$ becomes $u^{-1}$. These two sets are the inverse images of $U_0$ and $U_3$, with the rings $k[u]$ and $k[u^{-1}]$. The inverse images of $U_1$ and $U_2$ have the ring $k[u, u^{-1}]$. There $x_0/x_1 = u^{-1}$ and $x_2/x_1 = u^2$, and $x_3/x_2 = u$ and $x_1/x_2 = u^{-2}$. So on each $U_i$ the map of rings is onto, and the map is a closed immersion.

We have $\mathcal{O}_C(1) = \mathcal{O}_{\mathbb{P}^1}(4)$. So $h^0(\mathcal{O}_C(1)) = 5$, while $\dim S_1 = 4$. The restriction $S_1 \to H^0(\mathcal{O}_C(1))$ is not onto. By part 1 of @thm:cpsp-intersection $C$ is no complete intersection.

The $10$ monomials of degree $2$ go to $s^{8-e}t^e$, where $e$ is the sum of two numbers from $0, 1, 3, 4$. All $e$ from $0$ to $8$ occur. So the map to the space of forms of degree $8$, of dimension $9$, is onto. Its kernel has dimension $1$. It is spanned by $x_0x_3 - x_1x_2$.
:::

::: solution exr:cpsp-exterior-square
The exterior square of a sum of line bundles $\mathcal{L}_i$ is the sum of the $\mathcal{L}_i \otimes \mathcal{L}_j$ for $i < j$. So the type consists of the numbers $a_i + a_j$ with $i < j$. For $r = 3$ they are $a_1 + a_2 \geq a_1 + a_3 \geq a_2 + a_3$, and their sum is $2(a_1 + a_2 + a_3)$. So they determine $a_1 + a_2 + a_3$, and by subtraction $a_3$, $a_2$ and $a_1$. For $r = 4$ both types give $(2, 2, 2, 0, 0, 0)$. So $\Lambda^2\mathcal{E}$ does not determine $\mathcal{E}$ there.
:::

::: solution exr:cpsp-lattices

1. Let $\mathcal{E}$ be locally free of rank $r$. Choose an isomorphism $\Gamma(U_0 \cap U_1, \mathcal{E}) \cong W$. Let $L_0$ and $L_1$ be the images of $\Gamma(U_0, \mathcal{E})$ and $\Gamma(U_1, \mathcal{E})$. These modules are free, and their bases are bases of $W$. Another isomorphism changes both by one element of $\operatorname{GL}_r(k[t, t^{-1}])$. Conversely, a pair gives sheaves $\widetilde{L_0}$ on $U_0$ and $\widetilde{L_1}$ on $U_1$. Both restrict to $\widetilde{W}$, and we glue them there. An isomorphism of two such sheaves is an automorphism of $W$ that sends $L_0$ to $L_0'$ and $L_1$ to $L_1'$.
2. The Čech complex of $U_0, U_1$ is $L_0 \times L_1 \to W$, $(a, b) \mapsto b - a$. Its kernel is $L_0 \cap L_1$, and its cokernel is $W/(L_0 + L_1)$.
3. An element of $L_1$ is $(at^{-1} + b, bt)$ with $a, b \in k[t^{-1}]$. It is in $k[t]^2$ if $b = b_0 + b_1t^{-1}$ and $a = -b_1$ with $b_0, b_1 \in k$. So a basis is $(1, t)$ and $(0, 1)$. It is a basis of $k[t]^2$, since the determinant is $1$. We have $(0, 1) = -(t^{-1}, 0) + t^{-1}(1, t)$, so the change from the basis of $L_1$ has the determinant $\pm 1$. Hence the pair is equivalent to $(k[t]^2, k[t^{-1}]^2)$, and the bundle is $\mathcal{O} \oplus \mathcal{O}$.
:::

::: solution exr:cpsp-null-correlation
The coefficients of $s$ in $V \otimes \mathcal{O}(1)$ are $-x_1, x_0, -x_3, x_2$. They have no common zero. The sheaf $\Omega^1(2)$ is a direct summand of $V \otimes \mathcal{O}(1)$ on each $U_i$, so the value of $s$ in the fibre of $\Omega^1(2)$ is nowhere $0$. As in the proof of @thm:cpsp-splitting the quotient $\Omega^1(2)/\mathcal{O}s$ is locally free, of rank $2$.

The determinant of $\Omega^1(2)$ is $\omega \otimes \mathcal{O}(6) \cong \mathcal{O}(2)$. So by @lem:smo-det the quotient has the determinant $\mathcal{O}(2)$, and $\det\mathcal{N} \cong \mathcal{O}(2 - 2) = \mathcal{O}$. The twisted sequence is
$$ 0 \to \mathcal{O}(m - 1) \to \Omega^1(m + 1) \to \mathcal{N}(m) \to 0 . $$
On $\mathbb{P}^3$ the groups $H^1$ and $H^2$ of $\mathcal{O}(m - 1)$ are $0$. So $H^1(\mathcal{N}(m)) \cong H^1(\Omega^1(m + 1))$. By @thm:cpsp-bott this is $k$ for $m = -1$ and $0$ otherwise. So $\mathcal{N}$ is no sum of line bundles. Moreover $h^0(\mathcal{N}(m)) = h^0(\Omega^1(m + 1)) - h^0(\mathcal{O}(m - 1))$. This is $0 - 0 = 0$ for $m = 0$ and $6 - 1 = 5$ for $m = 1$.
:::

::: solution exr:cpsp-end-tangent
We have $\mathcal{T}^\vee = \Omega^1$. The dual of the Euler sequence is $0 \to \mathcal{O} \to V^\vee \otimes \mathcal{O}(1) \to \mathcal{T} \to 0$. Its tensor product with $\Omega^1$ is
$$ 0 \to \Omega^1 \to V^\vee \otimes \Omega^1(1) \to \mathcal{T} \otimes \mathcal{T}^\vee \to 0 . $$
By @thm:cpsp-bott all groups of $\Omega^1(1)$ are $0$: the case $q = 0$ needs $m > 1$, the case $q = p$ needs $m = 0$, and the case $q = n$ needs $m < 1 - n$. So $H^i(\mathcal{T} \otimes \mathcal{T}^\vee) \cong H^{i+1}(\Omega^1)$. This is $k$ for $i = 0$ and $0$ for $i > 0$.

Hence the endomorphisms of $\mathcal{T}$ are the scalars. If $\mathcal{T}$ is a direct sum of two nonzero sheaves, the two projections are linearly independent endomorphisms. So there is no such sum.
:::

::: solution exr:cpsp-random-types
One run with $100$ random $f$ gave the type $(0, 0)$ for $85$ of them and the type $(1, -1)$ for $15$. The function `Split` of the program for all $7^5 = 16807$ polynomials gives

| type | $(0, 0)$ | $(1, -1)$ | $(2, -2)$ | $(3, -3)$ |
| --- | --- | --- | --- | --- |
| number of $f$ | $14406$ | $2352$ | $48$ | $1$ |

So the type $(0, 0)$ occurs with the probability $\frac{6}{7}$.

The determinant is $1$, so the type is $(a, -a)$ with $a \geq 0$, and $a = h^0(\mathcal{E}_f(-1))$. A section of $\mathcal{E}_f(-1)$ has coordinates $u_1, u_2 \in k[t^{-1}]$ on $U_1$ such that $t^{-1}$ times the matrix times $(u_1, u_2)$ is in $k[t]^2$. The second row says $t^2u_2 \in k[t]$, so $u_2 = b_0 + b_1t^{-1} + b_2t^{-2}$. The first row says $t^{-4}u_1 + t^{-1}fu_2 \in k[t]$. A unique $u_1$ removes all exponents up to $-4$. The coefficients of $t^{-1}, t^{-2}, t^{-3}$ must be $0$, that is, those of $t^0, t^{-1}, t^{-2}$ in $fu_2$. They are $\sum_j c_{j-i}b_j$ for $i = 0, 1, 2$. So $a = 3 - \rho$.
:::

::: solution exr:cpsp-family

1. For $c = 0$ the matrix is diagonal, and the type is $(1, -1)$. For $c \neq 0$ subtract $c^{-1}t$ times row 1 from row 2. The rows are now $(t^{-1}, c)$ and $(-c^{-1}, 0)$. Both have degree $0$, and the leading vectors are independent. So the type is $(0, 0)$.
2. The Čech complex over $A$ is the one over a field, with $A$ in the place of $k$. A section of $\mathcal{E}(-1)$ is a pair $u_1, u_2 \in A[t^{-1}]$ with $t^{-2}u_1 + st^{-1}u_2 \in A[t]$ and $u_2 \in A[t]$. So $u_2 = b \in A$, and the coefficient $sb$ of $t^{-1}$ is $0$. Hence $b = 0$ and $u_1 = 0$, and $H^0 = 0$. In $H^1$ we can change the second coordinate to $0$. The first coordinate is then taken modulo $A[t]$, $t^{-2}A[t^{-1}]$ and the elements $sbt^{-1}$ with $b \in A$. So $H^1 = A/(s)$, with the class of $(t^{-1}, 0)$ as a generator.

   On the fibre $\mathcal{E}_0(-1) = \mathcal{O} \oplus \mathcal{O}(-2)$ we have $h^0 = h^1 = 1$. So $H^1 \otimes_A A/(s) = k$ agrees with the fibre. But $H^0 \otimes_A A/(s) = 0$, while the fibre has a section. The homomorphism $A \to A/(s)$ is not flat, so @thm:cech-flat-base-change does not apply.
:::

::: solution exr:cpsp-hypersurface-pairing

1. For $n \geq 2$ we have $H^{n-1}(\mathbb{P}^n_k, \mathcal{O}(m)) = 0$. So the sequence $0 \to \mathcal{O}(m - d) \to \mathcal{O}(m) \to \mathcal{O}_Y(m) \to 0$ gives an isomorphism $\delta$ from $H^{n-1}(\mathcal{O}_Y(m))$ to the kernel of $F : H^n(\mathcal{O}(m - d)) \to H^n(\mathcal{O}(m))$. By @thm:cpsp-pairing the first space is the dual of $S_{d-m-n-1} = S_{e-m}$, and the map is the transpose of $F : S_{e-m-d} \to S_{e-m}$. Its kernel consists of the linear forms on $S_{e-m}$ that are $0$ on $F S_{e-m-d}$. These are the linear forms on $R_{e-m}$.
2. By @thm:cpsp-intersection $H^0(\mathcal{O}_Y(m)) = R_m$. By part 1 with $e - m$ a class $\alpha \in H^{n-1}(\mathcal{O}_Y(e - m))$ corresponds to the linear form $\lambda$ on $R_m$ with $G\,\delta(\alpha) = \lambda(G)\eta$. Multiplication by $G \in S_m$ is a morphism of the exact sequences, so $\delta(G\alpha) = G\,\delta(\alpha)$. For $m = 0$ part 1 gives $H^{n-1}(\mathcal{O}_Y(e)) \cong \operatorname{Hom}_k(R_0, k) = k$. So the product is $(G, \lambda) \mapsto \lambda(G)$ on $R_m \times \operatorname{Hom}_k(R_m, k)$. The space $R_m$ has finite dimension, so this is perfect.
3. For a plane curve of degree $d$ we get $h^1(\mathcal{O}_Y(d - 3 - m)) = h^0(\mathcal{O}_Y(m))$. For a cubic it is $h^1(\mathcal{O}_C(-m)) = h^0(\mathcal{O}_C(m))$. Both are $3m$ for $m > 0$, $1$ for $m = 0$ and $0$ for $m < 0$.
:::

::: solution exr:cpsp-general-line
The exercise is ours.

1. The three forms have no common zero. So as in the proof of @thm:cpsp-splitting the cokernel is locally free, of rank $2$, and its determinant is $\mathcal{O}(d)$ by @lem:smo-det. The same holds for the restriction to $L$, so $a_1 + a_2 = d$. The dual sequence on $L$ is
$$ 0 \to \mathcal{O}_L(-a_1) \oplus \mathcal{O}_L(-a_2) \to \mathcal{O}_L^3 \to \mathcal{O}_L(d) \to 0 , \qquad (A, B, C) \mapsto Ax_0^d + Bx_1^d + Cx_2^d . $$
Twist it by $a$. The relations of degree $a$ are the sections of $\mathcal{O}_L(a - a_1) \oplus \mathcal{O}_L(a - a_2)$. There are nonzero ones exactly for $a \geq a_2$. There are none for $a < 0$, so $a_2 \geq 0$.

2. Let $u_2 = 0$; the other cases are the same. On $L$ the linear form $u_0x_0 + u_1x_1$ is $0$. So one of $x_0, x_1$ is a constant $c$ times the other, say $x_1 = cx_0$. Then $-c^d x_0^d + x_1^d = 0$ is a relation of degree $0$. So $a_2 = 0$ and $a_1 = d$.
3. Since $a_1 \geq a_2$, we have $a_2 \leq d/2$. Let $(A, B, C) \neq 0$ be a relation of degree $a$, and $f = Ax_0^d$, $g = Bx_1^d$, $h = Cx_2^d$. All three have degree $a + d$. The derivatives $f_x, f_y$ and $f$ are divisible by $x_0^{d-1}$, so $W$ is. In the same way $x_1^{d-1}$ divides $W$. Since $h = -f - g$, we have $f_xh_y - f_yh_x = -W$, so $x_2^{d-1}$ divides $W$ too. No two of the linear forms $x_0, x_1, x_2$ on $L$ are proportional, since $u_0u_1u_2 \neq 0$.

   If $W \neq 0$, its degree $2(a + d) - 2$ is at least $3(d - 1)$. So $a \geq \frac{d-1}{2}$. If $W = 0$, multiply by $x$ and $y$ and use $xf_x + yf_y = (a + d)f$. This gives $fg_x = f_xg$ and $fg_y = f_yg$. In characteristic $0$ it follows that $f$ and $g$ are linearly dependent. So $x_0^d$ divides $B$ or $x_1^d$ divides $A$, or $f$ or $g$ is $0$. If $f = 0$, then $Bx_1^d = -Cx_2^d$, and $x_1^d$ divides $C \neq 0$. In all these cases $a \geq d$.

   So $a_2 \geq \frac{d-1}{2}$, and with $a_2 \leq \frac{d}{2}$ we get $a_2 = \lfloor d/2 \rfloor$. The type on a general line is $(\lceil d/2 \rceil, \lfloor d/2 \rfloor)$.
4. For $u_0x_0 + u_1x_1 + u_2x_2 = 0$ the $p$-th power gives $u_0^px_0^p + u_1^px_1^p + u_2^px_2^p = 0$. This is a relation of degree $0$ on every line. So the type is $(p, 0)$ on all lines.
:::

::: solution exr:cpsp-lean
```lean
import Mathlib.Data.Sym.Card
import Mathlib.Data.Finsupp.Multiset
import Mathlib.SetTheory.Cardinal.Finite

open Finset

/-- The exponents of the monomials of degree `m` in `x_0, ..., x_n`. -/
theorem card_monomials (n m : ℕ) :
    Nat.card {a : Fin (n + 1) → ℕ // ∑ i, a i = m} = (m + n).choose n := by
  rw [← Nat.card_congr (Sym.equivNatSumOfFintype (Fin (n + 1)) m),
    Nat.card_eq_fintype_card, Sym.card_sym_eq_choose, Fintype.card_fin,
    show n + 1 + m - 1 = m + n by omega, Nat.choose_symm_add]

/-- The exponents of the classes `1 / x^b` in the top group. -/
theorem card_top_classes (n m : ℕ) :
    Nat.card {b : Fin (n + 1) → ℕ // (∀ i, 1 ≤ b i) ∧ ∑ i, b i = m + n + 1} =
      (m + n).choose n := by
  rw [← card_monomials n m]
  refine Nat.card_congr
    { toFun := fun b => ⟨fun i => b.1 i - 1, ?_⟩
      invFun := fun a => ⟨fun i => a.1 i + 1, fun i => Nat.le_add_left 1 _, ?_⟩
      left_inv := fun b => Subtype.ext (funext fun i => Nat.sub_add_cancel (b.2.1 i))
      right_inv := fun a => Subtype.ext (funext fun i => Nat.add_sub_cancel ..) }
  · have h : ∑ i, (b.1 i - 1) + (n + 1) = ∑ i, b.1 i := by
      rw [← sum_congr rfl fun i _ => Nat.sub_add_cancel (b.2.1 i), sum_add_distrib]
      simp
    have hb := b.2.2
    show ∑ i, (b.1 i - 1) = m
    omega
  · rw [sum_add_distrib, a.2]
    simp [add_assoc]
```

On paper: a monomial of degree $m$ is a multiset of $m$ elements of $\{0, \dots, n\}$. There are $\binom{n+1+m-1}{m} = \binom{m+n}{n}$ of them. In Mathlib the multisets with $m$ elements are the type `Sym`, and `Sym.equivNatSumOfFintype` counts how often each index occurs. For the second theorem subtract $1$ from each exponent. This is the bijection $b \mapsto b - 1$ of @thm:cpsp-pairing, and the sum goes from $m + n + 1$ to $m$.
:::
