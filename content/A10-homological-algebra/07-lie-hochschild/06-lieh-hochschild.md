---
title: Hochschild cohomology
---

## Bimodules

Let $A$ be an algebra over $k$. An *$A$-bimodule* is a vector space $M$ with a left and a right action of $A$, such that $(am)b = a(mb)$. Both actions of $k$ agree. For example $A$ is a bimodule, and so is $\operatorname{Hom}_k(M, N)$ for left modules $M$ and $N$, with $(afb)(m) = a f(bm)$. Put
$$ A^e = A \otimes_k A^{\mathrm{op}} , $$ {#eq:lieh-enveloping-algebra}
the **enveloping algebra of an associative algebra**, here of $A$. A bimodule is the same as a left $A^e$-module, with $(a \otimes b)m = amb$.

For the bimodule $M$ let $C^n(A, M) = \operatorname{Hom}_k(A^{\otimes n}, M)$ be the space of $n$-linear maps, and put
$$ \begin{aligned} (bf)(a_1, \dots, a_{n+1}) = {} & a_1 f(a_2, \dots, a_{n+1}) + \sum_{i=1}^{n} (-1)^i f(\dots, a_ia_{i+1}, \dots) \\ & + (-1)^{n+1} f(a_1, \dots, a_n)\,a_{n+1} . \end{aligned} $$ {#eq:lieh-b}

::: definition def:lieh-hochschild (Hochschild cohomology) {lean="none: Mathlib has no Hochschild cohomology"}
The **Hochschild complex** of $A$ with values in $M$ is $C^\bullet(A, M)$ with the differential $b$. Its cohomology is the **Hochschild cohomology** $HH^n(A, M)$. We write $HH^n(A)$ for $HH^n(A, A)$.
:::

The formula for $n = 0$ is $(bm)(a) = am - ma$. For $n = 1$ and $n = 2$ we have
$$ \begin{aligned} (bf)(a_1, a_2) &= a_1f(a_2) - f(a_1a_2) + f(a_1)a_2 , \\ (bf)(a_1, a_2, a_3) &= a_1f(a_2, a_3) - f(a_1a_2, a_3) + f(a_1, a_2a_3) - f(a_1, a_2)a_3 . \end{aligned} $$ {#eq:lieh-b-low}
The second line is the condition @eq:lieh-opening-cocycle of the opening.

::: theorem thm:lieh-ext (Hochschild cohomology is Ext) {lean="none: the statement uses Hochschild cohomology, which Mathlib does not have"}
We have $b^2 = 0$, and $HH^n(A, M) \cong \operatorname{Ext}^n_{A^e}(A, M)$ for all $n$.
:::

::: proof
Let $B_n = A \otimes_k A^{\otimes n} \otimes_k A$, a free $A^e$-module with the basis $1 \otimes \omega \otimes 1$, where $\omega$ runs over a basis of $A^{\otimes n}$. Define $B_n \to B_{n-1}$ by
$$ b'(a_0 \otimes \dots \otimes a_{n+1}) = \sum_{i=0}^{n} (-1)^i a_0 \otimes \dots \otimes a_ia_{i+1} \otimes \dots \otimes a_{n+1} , $$ {#eq:lieh-bar}
and put $B_{-1} = A$, with $b'\colon B_0 \to A$ the product. These maps are linear over $A^e$. Let $s(\omega) = 1 \otimes \omega$. In $b's(\omega)$ the term with $i = 0$ is $\omega$, and the others are $-sb'(\omega)$. So $b's = 1 - sb'$. Hence
$$ b'^2s = b'(1 - sb') = b' - (1 - sb')b' = sb'^2 . $$
Now $b'^2 = 0$ on $B_1$, since the product is associative. The elements $s(\omega)$ generate $B_{n+1}$ as a left $A$-module, so $b'^2 = 0$ in all degrees by induction. The equation $b's + sb' = 1$ is a contraction, so $B \to A$ is a resolution of $A$ by free $A^e$-modules.

An $A^e$-linear map $B_n \to M$ is the same as a linear map $f\colon A^{\otimes n} \to M$. Its composite with $b'$, at $1 \otimes a_1 \otimes \dots \otimes a_{n+1} \otimes 1$, is @eq:lieh-b. So $C^\bullet(A, M) = \operatorname{Hom}_{A^e}(B_\bullet, M)$ without a sign, and the signs $\varepsilon_n$ of @eq:exto-epsilon do not change the cohomology.
:::

A class in degree $0$ is an element $m$ with $am = ma$ for all $a$. So $HH^0(A)$ is the center of $A$. A cocycle of degree $1$ is a **derivation into a bimodule**, a linear map $D\colon A \to M$ with
$$ D(ab) = a D(b) + D(a) b . $$ {#eq:lieh-leibniz}
The coboundaries $a \mapsto am - ma$ are the inner derivations. So $HH^1(A, M)$ is the space of derivations modulo the inner ones, as for Lie algebras.

## Separable algebras

::: definition def:lieh-separable (Separable algebra) {lean="none: the definition is left to a later pass, with the results that use it"}
The algebra $A$ is a **separable algebra** over $k$ if $A$ is a projective $A^e$-module. We also say that $A$ is separable.
:::

::: theorem thm:lieh-separable (Separable algebras) {lean="none: the statement uses separable algebras, which Mathlib does not have"}
The following conditions are equivalent.

1. $A$ is separable.
2. There is an element $p = \sum_i u_i \otimes v_i$ of $A \otimes_k A$ with $\sum_i u_iv_i = 1$ and $ap = pa$ for all $a \in A$. Here $a(u \otimes v) = au \otimes v$ and $(u \otimes v)a = u \otimes va$.
3. $HH^n(A, M) = 0$ for all bimodules $M$ and all $n \geq 1$.
4. $HH^1(A, M) = 0$ for all bimodules $M$.
:::

::: proof
Let $\mu\colon A \otimes_k A \to A$ be the product. It is a surjective homomorphism of bimodules, and $A \otimes_k A$ is free over $A^e$.

*1 implies 3* and *3 implies 4* follow from @thm:lieh-ext.

*4 implies 2.* Let $I = \ker \mu$, a bimodule. The map $D(a) = 1 \otimes a - a \otimes 1$ is a derivation into $I$, since $aD(b) + D(a)b = a \otimes b - ab \otimes 1 + 1 \otimes ab - a \otimes b$. By 4 there is $q \in I$ with $D(a) = aq - qa$. Put $p = 1 \otimes 1 + q$. Then $\mu(p) = 1$ and $ap - pa = a \otimes 1 - 1 \otimes a + D(a) = 0$.

*2 implies 1.* The map $s\colon A \to A \otimes_k A$ with $s(a) = ap$ is a homomorphism of bimodules, and $\mu s = 1$. So $A$ is a direct summand of a free $A^e$-module.
:::

::: example ex:lieh-separable (Separable and not separable)
1. For $A = M_n(k)$ take $p = \sum_i E_{i1} \otimes E_{1i}$. Then $\sum_i E_{i1}E_{1i} = 1$, and $E_{ab}p = E_{a1} \otimes E_{1b} = pE_{ab}$. So $M_n(k)$ is separable.
2. If $A$ and $B$ are separable with the elements $p$ and $p'$, then $A \times B$ is separable with $p + p'$. So each $M_{n_1}(k) \times \dots \times M_{n_r}(k)$ is separable.
3. Let $G$ be a finite group whose order is not $0$ in $k$. Then $p = |G|^{-1}\sum_g g \otimes g^{-1}$ shows that $k[G]$ is separable.
4. Let $k$ have characteristic $p$, and let $t \in k$ have no root of degree $p$ in $k$. Then $K = k[x]/(x^p - t)$ is a field. The derivative $d/dx$ takes $x^p - t$ to $0$, so it is a derivation of $K$. It is not $0$, hence not inner. So $K$ is not separable.
:::

::: proposition prop:lieh-separable-semisimple (Separable algebras are semisimple) {lean="none: the statement uses separable algebras, which Mathlib does not have"}
A separable algebra is a semisimple ring. If $k$ is algebraically closed, then every semisimple algebra of finite dimension is separable.
:::

::: proof
Let $N$ be a submodule of a left $A$-module $L$, and let $r\colon L \to N$ be a linear map with $r(n) = n$ for $n \in N$. With $p$ as in @thm:lieh-separable put $r'(l) = \sum_i u_i r(v_il)$. The equation $ap = pa$ gives $r'(al) = a r'(l)$. For $n \in N$ we have $r'(n) = \sum_i u_iv_in = n$. So $L = N \oplus \ker r'$ as modules, and $A$ is semisimple. The second claim follows from @cor:artw-closed and @ex:lieh-separable.
:::

This is the averaging in the proof of Maschke's theorem [@maschke1899], with $p$ in place of the sum over the group. The second claim holds for all perfect fields $k$, in particular for all fields of characteristic $0$ and all finite fields [@weibel1994, Chapter 9]. Part 4 of the example shows that it fails without this condition.

::: check chk:lieh-hochschild
1. Verify $b^2 = 0$ for $m \in C^0(A, M)$.
2. Show that $\operatorname{Ext}^n_A(M, N) \cong HH^n(A, \operatorname{Hom}_k(M, N))$ for $n = 0$.
3. Compute $HH^1(k \times k)$ from @eq:lieh-leibniz.
:::
