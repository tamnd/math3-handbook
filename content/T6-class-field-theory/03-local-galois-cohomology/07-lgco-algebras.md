---
title: Computing invariants of algebras
---

Section 1 asked three questions. Section 5 answered the first: $\operatorname{Br}(K) \cong \mathbb{Q}/\mathbb{Z}$, so there is one class for each fraction $r/m$ in lowest terms. In this section we answer the other two. We compute the invariant of a cyclic algebra over $K_m$ and of a quaternion algebra, and we show that each class of order $m$ contains exactly one division algebra, of degree $m$.

In this section $K$ is a local field with the valuation $v$, the uniformizer $\pi$ and the residue field of $q$ elements, and $\operatorname{Frob}$ is the Frobenius of $K_m/K$.

## Cyclic algebras over the unramified extensions

::: proposition prop:lgco-cyclic-invariant (The invariant of a cyclic algebra) {lean="none: Mathlib has no cyclic algebras and no local invariant"}
Let $m \geq 1$ and $a \in K^\times$. Then
$$ \operatorname{inv}_K\big((K_m/K, \operatorname{Frob}, a)\big) = \frac{v(a)}{m} + \mathbb{Z} . $$ {#eq:lgco-cyclic-invariant}
:::

::: proof
Let $s = \operatorname{Frob}$. The cyclic algebra $(K_m/K, s, a)$ is the crossed product for the cocycle $c_a$ of @eq:grco-carry, written with multiplication (proof of @cor:grco-cyclic-algebra). So for $0 \leq i, j < m$,
$$ c_a(s^i, s^j) = \begin{cases} a & \text{if } i + j \geq m , \\ 1 & \text{otherwise.} \end{cases} $$
The valuation $v_{K_m}$ extends $v$, since $K_m/K$ is unramified. So $v_{K_m} \circ c_a = v(a)\, c_1$, where $c_1$ is the cocycle in $\mathbb{Z}$ with the value $1$ when $i + j \geq m$ and $0$ otherwise.

Now we compute $\delta\chi$ for the character $\chi$ with $\chi(s) = \frac1m$. By the definition of the connecting map, $\delta\chi$ is the class of $d\tilde\chi$ for any lift $\tilde\chi \colon G \to \mathbb{Q}$ of $\chi$. Take $\tilde\chi(s^i) = i/m$ for $0 \leq i < m$. With the differential of @eq:grco-low,
$$ d\tilde\chi(s^i, s^j) = \tilde\chi(s^j) - \tilde\chi(s^{i+j}) + \tilde\chi(s^i) = \frac{i + j - r}{m} , $$
where $r$ is the remainder of $i + j$ modulo $m$. This is $1$ when $i + j \geq m$ and $0$ otherwise, so $d\tilde\chi = c_1$. Hence $v_*[c_a] = v(a)\,\delta\chi = \delta(v(a)\chi)$, and by @eq:lgco-inv-unramified the invariant is $v(a)\chi(s) = v(a)/m$.
:::

For $m = 3$ and $a = p$ this is @ex:lgco-unramified-cocycle. Milne does the same computation with the same cocycle [@milne2020, Chapter IV, Example 4.2].

The formula agrees with what we knew before. By @cor:grco-cyclic-algebra, $(K_m/K, \operatorname{Frob}, a)$ is split exactly when $a$ is a norm from $K_m$. By @prop:lunr-norm-units, this holds exactly when $m$ divides $v(a)$, and that is exactly when $v(a)/m \in \mathbb{Z}$. The formula also says that the class depends only on $v(a)$ modulo $m$, and not on the unit part of $a$. Two central simple algebras of the same degree in the same class are isomorphic, by the uniqueness in Wedderburn's theorem. So the algebra itself depends only on $v(a)$ modulo $m$. This answers question 2 of @chk:lgco-opening: $(K_3/\mathbb{Q}_p, \operatorname{Frob}, 5p)$ has the invariant $\frac13$ for $p \neq 5$, so it lies in the class of $A_1$. Both algebras have degree $3$ and are division algebras, so they are isomorphic.

By @thm:lgco-brauer, each class of $\operatorname{Br}(K)$ lies in some $\operatorname{Br}(K_m/K)$. So every class is the class of a cyclic algebra $(K_m/K, \operatorname{Frob}, \pi^r)$ with $0 \leq r < m$, and its invariant is $r/m$.

## Quaternion algebras

T5 wrote $\mathsf A_{a, b}$ for the quaternion algebra with the basis $1, i, j, ij$, where $i^2 = a$, $j^2 = b$ and $ji = -ij$. A6 writes it $(a, b)_K$. T5 also decided with the Hilbert symbol $(a, b)$ when $\mathsf A_{a, b}$ is split (@thm:lqfm-quaternion). Now we see the Hilbert symbol as an invariant.

::: proposition prop:lgco-quaternion-invariant (The invariant of a quaternion algebra) {lean="none: Mathlib has quaternion algebras, but no Hilbert symbol of a local field and no local invariant"}
Let $K$ be a local field of characteristic not $2$, and let $a, b \in K^\times$. Then $\operatorname{inv}_K(\mathsf A_{a, b})$ is $0$ when $(a, b) = 1$, and $\frac12$ when $(a, b) = -1$. In one formula, with the invariant written as a number in $[0, 1)$,
$$ (a, b) = (-1)^{2 \operatorname{inv}_K(\mathsf A_{a, b})} . $$ {#eq:lgco-quaternion-invariant}
:::

::: proof
First we show that $2 \operatorname{inv}_K(\mathsf A_{a, b}) = 0$. If $a$ is a square, then $(a, b) = 1$, and $\mathsf A_{a, b} \cong M_2(K)$ by part 1 of @thm:lqfm-quaternion, so the invariant is $0$. If $a$ is not a square, then $K(i)$ is a subfield of $\mathsf A_{a, b}$ of degree $2$, and it is separable over $K$, since the characteristic is not $2$. By @prop:csa-subfield-splits it splits $\mathsf A_{a, b}$, and by part 2 of @prop:lgco-res, $2 \operatorname{inv}_K(\mathsf A_{a, b}) = 0$.

So the invariant is $0$ or $\frac12$. It is $0$ exactly when $[\mathsf A_{a, b}] = 1$. By Wedderburn's theorem (@thm:artw-wedderburn) $\mathsf A_{a, b} \cong M_r(D)$ with $r^2 \dim D = 4$, and the class is $1$ exactly when $D = K$, that is, when $\mathsf A_{a, b} \cong M_2(K)$. By part 1 of @thm:lqfm-quaternion this holds exactly when $(a, b) = 1$.
:::

@ex:lgco-real-quaternions gives the same rule at the real place. In the two examples below we find the invariant in a second way: we write the algebra as a cyclic algebra over $K_2$ and use @eq:lgco-cyclic-invariant.

::: example ex:lgco-quaternion-two-five (The algebra $\mathsf A_{2, 5}$ over $\mathbb{Q}_5$)
The squares modulo $5$ are $1$ and $4$. So $2$ is a unit that is not a square in $\mathbb{Q}_5$, and $\mathbb{Q}_5(\sqrt 2) = K_2$ by @prop:lunr-quadratic. In $\mathsf A_{2, 5}$ the subfield $\mathbb{Q}_5(i)$ is $K_2$. For $x = \alpha + \beta i$ with $\alpha, \beta \in \mathbb{Q}_5$ we get $jx = (\alpha - \beta i)j$, and $x \mapsto \alpha - \beta i$ is the nontrivial automorphism of $K_2$, which is $\operatorname{Frob}$. Also $j^2 = 5$. So
$$ \mathsf A_{2, 5} = K_2 \oplus K_2 j \cong (K_2/\mathbb{Q}_5, \operatorname{Frob}, 5) , $$
and its invariant is $v_5(5)/2 = \frac12$. The Hilbert symbol agrees: by @eq:lqfm-odd with $\alpha = 0$ and $\beta = 1$, $(2, 5)_5$ is the Legendre symbol of $2$ modulo $5$, which is $-1$.
:::

::: example ex:lgco-quaternion-two (Hamilton's quaternions over $\mathbb{Q}_2$)
Let $\mathsf A = \mathsf A_{-1, -1}$ over $\mathbb{Q}_2$, and let $k = ij$. Then $k^2 = ijij = -i^2j^2 = -1$, and any two of $i$, $j$, $k$ anticommute. Neither $i$ nor $j$ generates an unramified field, since $\mathbb{Q}_2(\sqrt{-1})$ is ramified: the norm of $1 + \sqrt{-1}$ is $2$, of odd valuation, so $f = 1$ by part 3 of @thm:lext-ef. So we look for other elements. Put
$$ w = i + j + k , \qquad y = i - j . $$
The cross terms cancel in $w^2$, since any two of $i$, $j$, $k$ anticommute. So $w^2 = i^2 + j^2 + k^2 = -3$, and in the same way $y^2 = i^2 + j^2 = -2$. We have $ik = -j$, $ki = j$, $jk = i$ and $kj = -i$. So
$$ wy = (i + j + k)(i - j) = -1 - k - k + 1 + j + i = i + j - 2k , $$
$$ yw = (i - j)(i + j + k) = -1 + k - j + k + 1 - i = -i - j + 2k , $$
and $yw = -wy$.

The element $\theta = (1 + w)/2$ satisfies $\theta^2 - \theta + 1 = 0$, since $w^2 = -3$. The polynomial $x^2 - x + 1$ has integer coefficients, and modulo $2$ it is $x^2 + x + 1$, which is irreducible over $\mathbb{F}_2$. So the field $E = \mathbb{Q}_2(w)$ has the degree $2$ and the residue degree $2$. By @thm:lext-ef its ramification index is $1$, so it is unramified, and $E = K_2$ by @cor:lunr-each-degree. Conjugation by $y$ sends $w$ to $-w$, so it acts on $E$ as the nontrivial automorphism, which is $\operatorname{Frob}$. The sum $E + Ey$ is direct: an element $\beta y \neq 0$ with $\beta \in E$ does not commute with $w$, but every element of $E$ does. So it has the dimension $4$, and
$$ \mathsf A_{-1, -1} = E \oplus Ey \cong (K_2/\mathbb{Q}_2, \operatorname{Frob}, -2) . $$
Its invariant is $v_2(-2)/2 = \frac12$. This agrees with $(-1, -1)_2 = -1$, which T5 used to show that $\mathsf A_{-1, -1}$ is a division algebra over $\mathbb{Q}_2$.
:::

The package `examples/T6/localnorm` computes the invariant of $\mathsf A_{a, b}$ over $\mathbb{Q}_p$ in the same way. If $a$ is a square the invariant is $0$. If not, $\mathsf A_{a, b}$ is the cyclic algebra of $\mathbb{Q}_p(\sqrt a)$ and $b$, and by @cor:grco-cyclic-algebra its class is $0$ exactly when $b$ is a norm. The function decides this with the norm group of Section 4.

```go file=examples/T6/localnorm/localnorm.go region=quaternion
// QuaternionInvariant returns the invariant of the quaternion algebra (a, b) over Q_p, with i^2 = a, j^2 = b and
// ji = -ij. If a is a square, the algebra is split and the invariant is 0. Otherwise (a, b) is the cyclic algebra
// (Q_p(sqrt a)/Q_p, sigma, b), and its invariant is 0 when b is a norm from Q_p(sqrt a) and 1/2 when it is not.
func QuaternionInvariant(a, b, p int64) Frac {
    f := squareClassPoly(a, p)
    if f == nil {
        return Frac{0, 1}
    }
    e, err := New(p, f...)
    if err != nil {
        panic(err)
    }
    if e.IsNorm(b) {
        return Frac{0, 1}
    }
    return Frac{1, 2}
}
```

For $p = 2, 3, 5, 7$ the test takes a list of numbers that meets every square class of $\mathbb{Q}_p^\times$. For $p = 2$ it has the $8$ classes $1, 3, 5, 7, 2, 6, 10, 14$ and also $-1$ and $-2$, so $10$ numbers. For odd $p$ it has the $4$ classes $1, u, p, up$, with $u$ a unit that is not a square, and also $-1$ and $-p$, so $6$ numbers. For each pair it compares the result with the Hilbert symbol of the package `examples/T5/hilbert`. So it checks @eq:lgco-quaternion-invariant on $100 + 3 \cdot 36 = 208$ pairs, and it checks the two examples above.

## Period and index

::: definition def:lgco-period-index (Period and index) {lean="none: Mathlib has no Brauer group with a group law"}
Let $A$ be a central simple algebra over a field $K$, and let $A \cong M_r(D)$ with $D$ a central division algebra (@thm:artw-wedderburn). The **period and index** of $A$ are the order $\operatorname{per}(A)$ of $[A]$ in $\operatorname{Br}(K)$ and the degree $\operatorname{ind}(A)$ of $D$, so that $\dim_K D = \operatorname{ind}(A)^2$.
:::

Both depend only on the class of $A$, since $D$ is unique up to isomorphism. The degree of $A$ is $r \operatorname{ind}(A)$, and it is in general larger than the index.

::: lemma lem:lgco-period-divides (The period divides the index) {lean="none: Mathlib has no Brauer group with a group law"}
Let $A$ be a central simple algebra over any field $K$. Then $\operatorname{per}(A)$ divides $\operatorname{ind}(A)$.
:::

::: proof
Let $A \cong M_r(D)$ and $m = \operatorname{ind}(A)$. By part 1 of @prop:lgco-separable-splitting, $D$ contains a subfield $E$, separable over $K$, with $[E : K] = m$. By @prop:csa-subfield-splits, $E$ splits $D$. Choose $E$ inside $K^{\mathrm{sep}}$. By part 2 of @prop:lgco-brauer-limit, $[D] \in \operatorname{Br}(L/K)$ for a finite Galois extension $L \subseteq K^{\mathrm{sep}}$. Let $M$ be a finite Galois extension of $K$ in $K^{\mathrm{sep}}$ that contains $L$ and $E$. Then $[D] \in \operatorname{Br}(M/K)$ by part 1. Let $x \in H^2(\operatorname{Gal}(M/K), M^\times)$ be the class of $D$. By part 3 of @prop:lgco-brauer-limit, the restriction of $x$ to $\operatorname{Gal}(M/E)$ is the class of $D \otimes_K E$, which is $0$. By @prop:tcoh-cor-res, $mx = \operatorname{cor}\operatorname{res} x = 0$. So the order of $[A] = [D]$ divides $m$.
:::

For a local field the two numbers are equal. This is the second question of Section 1.

::: theorem thm:lgco-period-index (Division algebras over a local field) {lean="none: Mathlib has no Brauer group with a group law and no local invariant"}
Let $K$ be a local field, and let $D$ be a central division algebra over $K$ of degree $m$.

1. The invariant $\operatorname{inv}_K(D)$ has the order $m$ in $\mathbb{Q}/\mathbb{Z}$. So $\operatorname{per}(D) = \operatorname{ind}(D)$.
2. The field $K_m$ embeds in $D$ over $K$. If $\operatorname{inv}_K(D) = r/m$ with $\gcd(r, m) = 1$, then $D \cong (K_m/K, \operatorname{Frob}, \pi^r)$.
3. For each fraction $r/m$ in lowest terms there is exactly one central division algebra with the invariant $r/m$, up to isomorphism. So there are exactly $\varphi_{\mathrm{E}}(m)$ central division algebras of degree $m$ over $K$, where $\varphi_{\mathrm{E}}$ is Euler's function.
4. Every central simple algebra $A$ over $K$ has $\operatorname{per}(A) = \operatorname{ind}(A)$.
:::

::: proof
1. Let $d$ be the order of $x = \operatorname{inv}_K(D)$. By @lem:lgco-period-divides, $d$ divides $m$. Conversely, $x \in \frac1d\mathbb{Z}/\mathbb{Z}$. The invariant maps $\operatorname{Br}(K_d/K)$ onto $\frac1d\mathbb{Z}/\mathbb{Z}$ (@eq:lgco-inv-ur), and it is injective on $\operatorname{Br}(K)$ (@thm:lgco-brauer). So $[D] \in \operatorname{Br}(K_d/K)$. By @lem:grco-splitting with $L = K_d$, the class $[D]$ contains an algebra $A$ of degree $d$ with $K_d \subseteq A$. By Wedderburn's theorem $A \cong M_k(D')$ with $D'$ a division algebra in the class of $D$, so $D' \cong D$, and $d = km$. So $m$ divides $d$, and $d = m$.

2. In the proof of part 1, $k = d/m = 1$. So $A \cong D$, and $K_m = K_d \subseteq A$. By @eq:lgco-cyclic-invariant the algebra $(K_m/K, \operatorname{Frob}, \pi^r)$ has the invariant $r/m$, so it is in the class of $D$. It has the degree $m$, so it is $M_1(D) = D$ by the uniqueness in Wedderburn's theorem.

3. Let $r/m$ be in lowest terms. The algebra $B = (K_m/K, \operatorname{Frob}, \pi^r)$ has degree $m$ and the invariant $r/m$ of order $m$. Let $B \cong M_k(D_B)$ with $D_B$ a division algebra. The class of $D_B$ is the class of $B$, so it has the order $m$. By part 1, applied to $D_B$, the algebra $D_B$ has the degree $m$. So $k = 1$, and $B$ is a division algebra. Two division algebras with the same invariant are in the same class, so they are isomorphic. There are $\varphi_{\mathrm{E}}(m)$ fractions $r/m$ in lowest terms with $0 \leq r < m$.

4. Let $A \cong M_k(D_A)$ with $D_A$ a division algebra. Then $\operatorname{per}(A) = \operatorname{per}(D_A) = \operatorname{ind}(D_A) = \operatorname{ind}(A)$ by part 1, applied to $D_A$.
:::

Milne states parts 2 and 3 in the same form [@milne2020, Chapter IV, Remark 4.4]. We wrote $\varphi_{\mathrm{E}}$ for Euler's function, since $\varphi$ is the function of Herbrand in T6.

::: example ex:lgco-degree-three (All the algebras of small degree over a local field)
For $m = 3$ there are $\varphi_{\mathrm{E}}(3) = 2$ division algebras of degree $3$: the algebras $A_1$ and $A_2$ of Section 1, with the invariants $\frac13$ and $\frac23$. So the two algebras that we found by hand are all of them.

For $m = 4$ there are two division algebras, with the invariants $\frac14$ and $\frac34$, and they are opposite to each other. A central simple algebra of degree $4$ with the invariant $\frac12$ is not a division algebra. It is $M_2(D)$ with $D$ the quaternion division algebra, and its period and index are $2$. For $m = 2$ there is $\varphi_{\mathrm{E}}(2) = 1$ division algebra, as T5 found in @thm:lqfm-quaternion.
:::

::: pitfall pit:lgco-index-degree (The index is not the degree)
The theorem says that the period equals the index, not the degree. The algebra $(K_4/K, \operatorname{Frob}, \pi^2)$ has degree $4$ and the invariant $\frac24 = \frac12$. So its period is $2$, and its index is $2$. It is $M_2(D)$, not a division algebra, although it is a cyclic algebra of degree $4$ with $\pi^2$ not a norm from $K_4$. A cyclic algebra $(K_m/K, \operatorname{Frob}, \pi^r)$ is a division algebra exactly when $\gcd(r, m) = 1$.
:::

::: check chk:lgco-algebras
1. Use @eq:lgco-cyclic-invariant to find the invariant of $\mathsf A_{-1, 3}$ over $\mathbb{Q}_3$. Check it with the Hilbert symbol.
2. What is the invariant of $(K_6/\mathbb{Q}_p, \operatorname{Frob}, p^4u)$ for a unit $u$? What are its period and index?
3. How many central simple algebras of degree $6$ over $\mathbb{Q}_p$ are there, up to isomorphism?
:::
