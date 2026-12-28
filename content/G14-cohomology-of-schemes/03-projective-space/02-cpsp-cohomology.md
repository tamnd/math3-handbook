---
title: "The groups of $\\mathcal{O}(m)$"
---

## Exponents and sets

Let $A$ be a ring, $n \geq 1$, $S = A[x_0, \dots, x_n]$ and $P = \mathbb{P}^n_A$. The standard cover $\mathfrak{U}$ consists of the sets $U_i = D_+(x_i)$ with $i = 0, \dots, n$. For a nonempty set $I \subseteq \{0, \dots, n\}$ let $U_I$ be the intersection of the $U_i$ with $i \in I$, and let $x_I$ be the product of the $x_i$ with $i \in I$. The set $U_I$ is affine. By @def:qcoh-graded and @lem:qcoh-graded-pieces the sections of $\mathcal{O}(m)$ over $U_I$ are the elements of degree $m$ in $S_{x_I}$, and restriction to a smaller $U_J$ is the inclusion $S_{x_I} \subseteq S_{x_J}$.

So all sections are combinations of monomials $x^a = x_0^{a_0} \cdots x_n^{a_n}$ with $a \in \mathbb{Z}^{n+1}$ and degree $|a| = a_0 + \dots + a_n = m$. Let
$$ N(a) = \{ j : a_j < 0 \} $$ {#eq:cpsp-negative}
be the set of the places with a negative exponent. The monomial $x^a$ is a section over $U_I$ if and only if $N(a) \subseteq I$. The differential of the Čech complex adds and subtracts restrictions, so it does not change the monomial. Hence
$$ \check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m)) = \bigoplus_{|a| = m} C_{N(a)}^\bullet \cdot x^a , $$ {#eq:cpsp-split}
where $C_N^p$ is the free $A$-module on the sets $I$ with $p + 1$ elements that contain $N$. The complex $C_N^\bullet$ depends on $N$ and not on $a$.

::: figure fig:cpsp-exponents {fig=g14-cpsp-exponents width=0.85}
The exponents $(a_0, a_1) \in \mathbb{Z}^2$ for $\mathbb{P}^1$, with the lines $a_0 + a_1 = m$ for $m = 2$ and $m = -4$. In the upper right region $N$ is empty, and the monomials are global sections. In the lower left region $N = \{0, 1\}$, and the monomials give $H^1$. In the other two regions $N$ has one element, and the monomials give nothing.
:::

For $n = 1$ there are three kinds of sets $N$ (@fig:cpsp-exponents). For $n = 2$ there are four kinds, and we know them from @ex:cech-three-pieces. @fig:cpsp-simplex draws the sets $I \supseteq N$ as faces of a triangle.

::: figure fig:cpsp-simplex {fig=g14-cpsp-simplex width=0.95}
The sets that contain $N$, for $n = 2$, as corners, edges and the inside of a triangle. Colored faces contain $N$. Below each triangle are the ranks of $C_N^0 \to C_N^1 \to C_N^2$. For $N = \{0\}$ and $N = \{0, 1\}$ the complex is exact. For $N = \varnothing$ there is one class in degree $0$, and for $N = \{0, 1, 2\}$ one class in degree $2$.
:::

If $N$ is neither empty nor full, there is a place $j$ outside $N$. The faces that contain $N$ come in pairs: a set $I$ without $j$, and the same set with $j$ added. This pairing is the homotopy in the proof below.

## The theorem

Later we need coefficients in a module. Let $M$ be an $A$-module and $\pi : P \to \operatorname{Spec} A$ the structure morphism. We write $\mathcal{O}(m) \otimes_A M$ for $\mathcal{O}(m) \otimes_{\mathcal{O}_P} \pi^\ast\widetilde{M}$. It is quasi-coherent, and its sections over an affine open set $U$ are $\Gamma(U, \mathcal{O}(m)) \otimes_A M$. For a homomorphism $\varphi : M \to M'$ there is the morphism $1 \otimes \varphi$. Each $u \in M$ gives a homomorphism $A \to M$, and so maps $H^i(P, \mathcal{O}(m)) \to H^i(P, \mathcal{O}(m) \otimes_A M)$. Together they are the map
$$ H^i(P, \mathcal{O}(m)) \otimes_A M \to H^i(P, \mathcal{O}(m) \otimes_A M) . $$ {#eq:cpsp-coefficients}

The next theorem gives the **cohomology of projective space** with values in the twisting sheaves.

::: theorem thm:cpsp-cohomology (Cohomology of the twisting sheaves) {lean="none: the statement uses the cohomology of the twisting sheaves on projective space, which this library has not stated yet"}
Let $A$ be a ring, $n \geq 1$, $m \in \mathbb{Z}$ and $M$ an $A$-module. Let $S = A[x_0, \dots, x_n]$ and $P = \mathbb{P}^n_A$.

1. The map $S_m \otimes_A M \to H^0(P, \mathcal{O}(m) \otimes_A M)$ is an isomorphism, where $S_m = 0$ for $m < 0$.
2. $H^i(P, \mathcal{O}(m) \otimes_A M) = 0$ for all $i \neq 0, n$.
3. $H^n(P, \mathcal{O}(m))$ is a free $A$-module. A basis is formed by the classes of the cochains $x^a$ over $U_0 \cap \dots \cap U_n$ with $|a| = m$ and $a_j \leq -1$ for all $j$. The class of a monomial with some $a_j \geq 0$ is $0$.
4. The map @eq:cpsp-coefficients is an isomorphism for all $i$.
5. Let $A \to B$ be a homomorphism of rings. The pullback of classes gives isomorphisms $H^i(\mathbb{P}^n_A, \mathcal{O}(m)) \otimes_A B \to H^i(\mathbb{P}^n_B, \mathcal{O}(m))$ for all $i$. They send $x^a \otimes b$ to $b\,x^a$.
:::

The proof has four steps:

- write the Čech complex with coefficients in $M$ as a direct sum over the exponents $a$;
- for $N \neq \{0, \dots, n\}$ choose $j \notin N$ and define a homotopy $h$ that inserts the index $j$;
- read off the cohomology of $C_N^\bullet \otimes_A M$ in the three cases $N$ empty, $N$ full, and all others;
- compare the results for $A$, $M$ and $B$ monomial by monomial.

::: proof
*Step 1.* The scheme $P$ is separated, the sets $U_i$ are affine, and the sheaf is quasi-coherent. So $\check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m) \otimes_A M)$ computes the cohomology (@thm:cech-compare). In each degree $p$ there are finitely many sets $I$. So the complex is $\check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m)) \otimes_A M$, and by @eq:cpsp-split it is the direct sum of the complexes $C_{N(a)}^\bullet(M)\,x^a$ with $C_N^\bullet(M) = C_N^\bullet \otimes_A M$. Cohomology commutes with direct sums of complexes.

*Step 2.* We write a cochain $c \in C_N^p(M)$ as an alternating function: $c_{i_0 \dots i_p} \in M$ for every sequence of indices, with $c_{i_0 \dots i_p} = 0$ if two indices are equal or if $N \not\subseteq \{i_0, \dots, i_p\}$ (@prop:cech-alternating). Let $N \neq \{0, \dots, n\}$, and choose $j \notin N$. For $p \geq 1$ put
$$ (hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}} . $$ {#eq:cpsp-homotopy}
This is alternating. It is an element of $C_N^{p-1}(M)$: if some element of $N$ is missing in $i_0, \dots, i_{p-1}$, then it is also missing in $j, i_0, \dots, i_{p-1}$, since it is not $j$. For $p \geq 1$ we compute
$$ (hdc)_{i_0 \dots i_p} = (dc)_{j i_0 \dots i_p} = c_{i_0 \dots i_p} - \sum_{k=0}^{p} (-1)^k c_{j i_0 \dots \widehat{i_k} \dots i_p} = c_{i_0 \dots i_p} - (dhc)_{i_0 \dots i_p} . $$
So $dh + hd = 1$ in all degrees $p \geq 1$, and each cocycle $c$ of degree $p \geq 1$ is the coboundary $d(hc)$. For $p = 0$ we have $(hdc)_i = (dc)_{ji} = c_i - c_j$.

*Step 3.* If $N$ is neither empty nor full, then $c_j = 0$ for each $c \in C_N^0(M)$, since $N \not\subseteq \{j\}$. So $hd = 1$ in degree $0$, and $C_N^\bullet(M)$ is exact. If $N = \varnothing$, the cohomology is $0$ in the degrees $p \geq 1$. The cocycles of degree $0$ are the families with $c_i = c_j$ for all $i$, so $H^0 = M$. If $N$ is full, only $I = \{0, \dots, n\}$ contains $N$. Then the complex is $M$ in degree $n$ and $0$ in all other degrees.

This gives part 2. It also gives part 1, since the exponents with $N(a) = \varnothing$ and $|a| = m$ are the monomials of $S_m$. For $M = A$ it gives part 3.

*Step 4.* In both $H^0$ and $H^n$ the map @eq:cpsp-coefficients is the direct sum of the identity maps $A x^a \otimes_A M \to M x^a$. In all other degrees both sides are $0$. This is part 4. In part 5 the inverse image of $U_i$ in $\mathbb{P}^n_B$ is the standard set $U_i$ there. The pullback of cochains sends $x^a$ to $x^a$, and it commutes with the comparison maps $\kappa$ (Section 2.7, @eq:cech-pullback). So $\check{C}^\bullet(\mathfrak{U}, \mathcal{O}(m)) \otimes_A B$ is the Čech complex over $B$, and part 4 for $M = B$ gives the claim.
:::

The theorem needs no hypothesis on $A$ and none on $M$. For most sheaves such a formula with $M$ holds only if $M$ is flat (@ex:cech-not-flat). Here it holds for all $M$, because the complex is a sum of pieces that are exact by a homotopy or have one term in one degree.

For $n = 0$ the sets "empty" and "full" are not in different degrees. The scheme $\mathbb{P}^0_A$ is $\operatorname{Spec} A$, it is $U_0$, and $H^0(\mathbb{P}^0_A, \mathcal{O}(m)) = A x_0^m$ is free of rank $1$ for every $m$. All other groups are $0$.

## The numbers

::: corollary cor:cpsp-numbers (Ranks and the Euler characteristic) {lean="none: the statement uses the cohomology of the twisting sheaves on projective space, which this library has not stated yet"}
Let $n \geq 1$, let $k$ be a field and $h^i = h^i(\mathbb{P}^n_k, \mathcal{O}(m))$.

1. $h^0 = \binom{m+n}{n}$ for $m \geq 0$, and $h^0 = 0$ for $m < 0$.
2. $h^n = \binom{-m-1}{n}$ for $m \leq -n - 1$, and $h^n = 0$ for $m > -n - 1$.
3. For every $m \in \mathbb{Z}$ the *Euler characteristic* $\chi(\mathcal{O}(m)) = \sum_i (-1)^i h^i$ is
$$ \chi(\mathcal{O}(m)) = \frac{(m + n)(m + n - 1) \cdots (m + 1)}{n!} . $$ {#eq:cpsp-euler}
:::

::: proof
The monomials of degree $m \geq 0$ in $n + 1$ variables correspond to the choices of $n$ places among $m + n$ places: the chosen places separate the exponents. This is part 1. In part 2 put $b_j = -1 - a_j$. Then $b_j \geq 0$ and $\sum b_j = -m - n - 1$, so the number of exponents is $\binom{-m-1}{n}$ by part 1.

In part 3 there are three cases. For $m \geq 0$ the right side is $\binom{m+n}{n} = h^0$. For $-n \leq m \leq -1$ one factor is $0$, and all groups are $0$. For $m \leq -n - 1$ all $n$ factors are negative, and the product is $(-1)^n (-m-1)(-m-2) \cdots (-m-n)$. So the right side is $(-1)^n \binom{-m-1}{n} = (-1)^n h^n$.
:::

We write $\binom{m+n}{n}$ for the polynomial @eq:cpsp-euler also when $m$ is negative. For $-n \leq m \leq -1$ the sheaf $\mathcal{O}(m)$ has no cohomology at all. These $n$ values make many proofs work, for example the splitting of bundles in Section 3.6.

::: example ex:cpsp-plane (The plane)
For $\mathbb{P}^2$ all $h^1(\mathcal{O}(m))$ are $0$. The other numbers are:

| $m$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $3$ | $6$ | $10$ | $15$ |
| $h^2$ | $10$ | $6$ | $3$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Here $n$ is even, so $\chi = h^0 + h^2$, and this is the table at the start of the chapter. For $m = -5$ the exponents $-a$ are the ways to write $5$ as a sum of three positive numbers in a fixed order. There are three orders of $3 + 1 + 1$ and three of $2 + 2 + 1$. So $H^2(\mathbb{P}^2_A, \mathcal{O}(-5))$ has the basis
$$ \frac{1}{x_0^3x_1x_2} , \quad \frac{1}{x_0x_1^3x_2} , \quad \frac{1}{x_0x_1x_2^3} , \quad \frac{1}{x_0^2x_1^2x_2} , \quad \frac{1}{x_0^2x_1x_2^2} , \quad \frac{1}{x_0x_1^2x_2^2} . $$ {#eq:cpsp-minus-five}
:::

::: example ex:cpsp-class (A class and its reduction)
Let $A = \mathbb{Z}$ and let $\alpha \in H^2(\mathbb{P}^2_{\mathbb{Z}}, \mathcal{O}(-5))$ be the class of $\frac{(x_0 + x_1)^2}{x_0^2x_1^2x_2^3}$. We expand:
$$ \frac{(x_0 + x_1)^2}{x_0^2x_1^2x_2^3} = \frac{1}{x_1^2x_2^3} + \frac{2}{x_0x_1x_2^3} + \frac{1}{x_0^2x_2^3} . $$
The first and the third monomial have an exponent $0$, so their classes are $0$. Thus $\alpha = 2 \cdot \bigl[\frac{1}{x_0x_1x_2^3}\bigr]$. It is not $0$ over $\mathbb{Z}$, and its image over $\mathbb{F}_2$ is $0$. Part 5 of the theorem says that nothing else happens: the class over $\mathbb{F}_p$ is the class over $\mathbb{Z}$ with its coordinates taken modulo $p$.
:::

::: example ex:cpsp-hyperplane (A hyperplane and its connecting map)
Let $n \geq 2$ and let $H = V_+(x_n)$, which is $\mathbb{P}^{n-1}_A$ with the coordinates $x_0, \dots, x_{n-1}$. Multiplication by $x_n$ gives the exact sequence
$$ 0 \to \mathcal{O}(m - 1) \xrightarrow{\ x_n\ } \mathcal{O}(m) \to \mathcal{O}_H(m) \to 0 , $$ {#eq:cpsp-hyperplane}
where $\mathcal{O}_H(m)$ is the sheaf $\mathcal{O}(m)$ of $H$. On $H^n$ multiplication by $x_n$ sends $x^a$ to $x^ax_n$. This is $0$ exactly for $a_n = -1$. So the kernel has the basis $\frac{x'^{b}}{x_n}$, where $x'^b$ is a monomial in $x_0, \dots, x_{n-1}$ with $|b| = m$ and all exponents at most $-1$. By the long exact sequence this kernel is the image of the injective map
$$ \delta : H^{n-1}(H, \mathcal{O}_H(m)) \to H^n(P, \mathcal{O}(m - 1)) , \qquad x'^b \mapsto \pm\frac{x'^b}{x_n} . $$
For the last formula we lift the cochain $x'^b$ on $U_0 \cap \dots \cap U_{n-1}$ to $P$. As a cochain of degree $n - 1$ it is $x'^b$ on this set and $0$ on all others. Its coboundary is $(-1)^nx'^b$ on $U_0 \cap \dots \cap U_n$, and we divide it by $x_n$. So the sign is $(-1)^n$. In numbers this is $\binom{-m}{n} - \binom{-m-1}{n} = \binom{-m-1}{n-1}$ for $m \leq -n$.
:::

The program `examples/G14/projective` computes the ranks of the maps in $C_N^\bullet$ over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_7$ for $n \leq 4$ and all sets $N$. The results are those of Step 3.

::: check chk:cpsp-cohomology

1. How many monomials are in the basis of $H^3(\mathbb{P}^3, \mathcal{O}(-6))$? Write them.
2. In Step 2 of the proof let $n = 2$, $N = \{0\}$ and $j = 2$. Write $h$ for a cochain $(c_{01}, c_{02})$ and for a cochain $c_{012}$. Check $dh + hd = 1$ in degree $1$.
3. What is $H^2(\mathbb{P}^2_{\mathbb{Z}}, \mathcal{O}(-4) \otimes_{\mathbb{Z}} \mathbb{Z}/6)$?
4. For which $m$ is $\chi(\mathbb{P}^3, \mathcal{O}(m)) = -1$?
:::
