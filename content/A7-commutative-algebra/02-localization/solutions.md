---
title: Solutions
---

## Check yourself

::: answer chk:lclz-opening
1. An element $a$ is in the kernel when $3a = 0$ or $9a = 0$, that is, when $4 \mid a$. So the kernel is $(4) = \{0, 4, 8\}$, and $S^{-1}(\mathbb{Z}/12) \cong \mathbb{Z}/4$.
2. Yes. The ring $\mathbb{Z}$ is a domain and $0 \notin S$, so $sa = 0$ with $s \in S$ forces $a = 0$.
3. We need $u(1 \cdot 1 - 2 \cdot 2) = -3u = 0$ for some $u \in S$. The choice $u = 2$ works, since $6 = 0$.
:::

::: answer chk:lclz-examples
1. $\mathbb{Z}_6 = \{a/6^n : a \in \mathbb{Z}, n \ge 0\} \subseteq \mathbb{Q}$, the fractions whose denominators have no primes but $2$ and $3$.
2. Here $S = \{1, 4\}$, since $4^2 = 4$. The kernel is the set of the $a$ with $4a = 0$, which is $(3)$. The map $\mathbb{Z}/12 \to \mathbb{Z}/3$ sends $4$ to the unit $1$, so @thm:lclz-universal gives an onto map $(\mathbb{Z}/12)_4 \to \mathbb{Z}/3$. A fraction $a/4^n$ goes to $0$ only when $a \in (3)$, and then $a/4^n = 0$, so $(\mathbb{Z}/12)_4 \cong \mathbb{Z}/3$.
3. A polynomial $f$ is a unit of $k[x, y]_{(x, y)}$ exactly when $f \notin (x, y)$, that is, when $f(0, 0) \neq 0$.
:::

::: answer chk:lclz-ideals
1. The ring $\mathbb{Z}_{(3)}$ has the primes $(0)$ and $3\mathbb{Z}_{(3)}$. The ring $\mathbb{Z}_6$ has $(0)$ and the $p\mathbb{Z}_6$ for the primes $p \ge 5$, since these primes of $\mathbb{Z}$ miss the powers of $6$.
2. The primes inside $(x)$ survive. A nonzero prime $\mathfrak{p} \subseteq (x)$ contains some $x^n g$ with $x \nmid g$. Then $g \notin \mathfrak{p}$, so $x \in \mathfrak{p}$ and $\mathfrak{p} = (x)$. So the primes are $(0)$ and $(x)$, and the dimension is $1$.
3. Since $3$ is a unit of $\mathbb{Z}[\tfrac13]$, the extension is the whole ring, by @lem:lclz-ideals.
:::

::: answer chk:lclz-modules
1. $(\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$, by @prop:lclz-z12. And $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{Z}/12$ is the localization at $\mathbb{Z} \setminus \{0\}$, which is $0$, since $12$ kills every element.
2. Here $x^2 - x = x(x - 1)$, and $x - 1$ is a unit of $k[x]_{(x)}$. So the ideal becomes $(x)$, and the quotient is $k[x]_{(x)}/(x) \cong k$.
3. $N \cap P = (12)$, and $(12)\mathbb{Z}_{(2)} = 4\mathbb{Z}_{(2)}$. On the other side, $N_{(2)} = 4\mathbb{Z}_{(2)}$ and $P_{(2)} = 2\mathbb{Z}_{(2)}$, which meet in $4\mathbb{Z}_{(2)}$.
:::

::: answer chk:lclz-local
1. The map $f_{(p)}$ is multiplication by $10$ on $\mathbb{Z}_{(p)}$. It is onto exactly when $10$ is a unit there, that is, when $p \nmid 10$. So it fails at $2$ and $5$.
2. No, since $2^2 = 0$. The one prime is $(2)$, and $(\mathbb{Z}/4)_{(2)} = \mathbb{Z}/4$, since the odd classes are already units.
3. The primes are $(2)$ and $(3)$, with local rings $\mathbb{F}_2$ and $\mathbb{F}_3$ by @exr:lclz-z12. Both are fields, so $\mathbb{Z}/6$ is reduced by @prop:lclz-reduced-local.
:::

::: answer chk:lclz-support
1. $\operatorname{Supp}\mathbb{Z}/60 = V(60) = \{(2), (3), (5)\}$. The support of $\mathbb{Z} \oplus \mathbb{Z}/2$ is $\operatorname{Spec}\mathbb{Z} \cup \{(2)\} = \operatorname{Spec}\mathbb{Z}$.
2. $\operatorname{Ann} = (4) \cap (6) = (12)$, and the support is $V(12) = \{(2), (3)\}$.
3. The union $V(x) \cup V(y - 1)$ of the $y$-axis and the line $y = 1$.
:::

::: answer chk:lclz-fibres
1. The map $k[x, y] \to k[x]$, $y \mapsto x^2$, gives $A/\mathfrak{p} \cong k[x]$. So $k(\mathfrak{p}) \cong k(x)$.
2. The fibre ring is $\mathbb{F}_3[x]/(x^2 + 5) = \mathbb{F}_3[x]/((x - 1)(x + 1)) \cong \mathbb{F}_3 \times \mathbb{F}_3$. The fibre has two points, $(3, \sqrt{-5} - 1)$ and $(3, \sqrt{-5} + 1)$.
3. Over $(x - 1)$ the fibre ring is $k[y]/(y^2 - 1) \cong k \times k$, two points $y = \pm 1$, since $1 \neq -1$. Over $(x)$ it is $k[y]/(y^2)$, one point with the nilpotent $y$.
:::

::: answer chk:lclz-nakayama
1. $M_{(2)} = \mathbb{Z}/4 \oplus \mathbb{Z}/2$ needs $2$, since $M_{(2)}/2M_{(2)} \cong \mathbb{F}_2^2$. $M_{(3)} = \mathbb{Z}/3$ needs $1$, and $M_{(5)} = 0$ needs none.
2. The diagonal matrix with entries $4$ and $6$ presents $M$. So $\operatorname{Fitt}_0 = (24)$ and $\operatorname{Fitt}_1 = (4, 6) = (2)$. At $2$ both lie in $(2)$ and $\operatorname{Fitt}_2 = \mathbb{Z}$ does not, so $2$ generators. At $3$ only $\operatorname{Fitt}_0$ does, so $1$. At $5$ neither does, so $0$.
3. By @prop:lclz-generators the number is $\dim_k \mathfrak{m}/\mathfrak{m}^2 = 2$, with basis the classes of $x$ and $y$.
:::

## Exercises

::: solution exr:lclz-z6
Here $2 \cdot 4 = 2$ and $4^2 = 4$ in $\mathbb{Z}/6$, so $S$ is closed under products. Modulo $3$, $2 \equiv -1$ and $4 \equiv 1$ are units, so @thm:lclz-universal gives $\psi(a/s) = a s^{-1} \bmod 3$. It is onto, since $\psi(a/1) = a \bmod 3$. If $a s^{-1} \equiv 0 \pmod 3$, then $3 \mid a$, so $2a = 0$ in $\mathbb{Z}/6$, and $a/s = 0$ since $2 \in S$. So $\psi$ is an isomorphism. It sends $1/2$ to $2^{-1} = 2$ and $5/4$ to $5 \cdot 1 = 2$.
:::

::: solution exr:lclz-odd
The odd integers are the complement of the prime $(2)$, so $S^{-1}\mathbb{Z} = \mathbb{Z}_{(2)}$ by @def:lclz-at-prime. The primes of $\mathbb{Z}$ that miss $S$ are the primes inside $(2)$, namely $(0)$ and $(2)$. So the primes of $\mathbb{Z}_{(2)}$ are $(0)$ and $2\mathbb{Z}_{(2)}$.
:::

::: solution exr:lclz-nilpotent
$A_f = 0$ exactly when $1/1 = 0/1$. By @eq:lclz-equivalence this means $u \cdot 1 = 0$ for some $u = f^n$, that is, $f^n = 0$ for some $n$.
:::

::: solution exr:lclz-residue
By @sec:lclz-fibres, $k(\mathfrak{p})$ is the field of fractions of $\mathbb{Z}[x]/\mathfrak{p}$. The quotients are $\mathbb{Z}[x]$, $\mathbb{F}_3[x]$, $\mathbb{Z}$ and $\mathbb{F}_3$. So the residue fields are $\mathbb{Q}(x)$, $\mathbb{F}_3(x)$, $\mathbb{Q}$ and $\mathbb{F}_3$.
:::

::: solution exr:lclz-away-quotient
Let $B = A[x]/(fx - 1)$ and $\varphi : A \to B$. The class of $f$ is a unit of $B$ with inverse $x$, so @thm:lclz-universal gives $\psi : A_f \to B$ with $\psi(a/f^n) = a x^n$. The map $A[x] \to A_f$ that is $\iota$ on $A$ and sends $x$ to $1/f$ kills $fx - 1$, so it gives $\chi : B \to A_f$. Then $\chi\psi\iota = \chi\varphi = \iota$, so $\chi\psi$ is the identity by the uniqueness in @thm:lclz-universal. And $\psi\chi$ fixes the classes of $A$ and the class $x$, which generate $B$, so $\psi\chi$ is the identity too.
:::

::: solution exr:lclz-z12
Write $n = p^e m$ with $p \nmid m$, and let $S$ be the classes prime to $p$. Each $s \in S$ is a unit modulo $p^e$, so @thm:lclz-universal gives $\psi(a/s) = a s^{-1} \bmod p^e$, which is onto. If $p^e \mid a$, then $ma = 0$ in $\mathbb{Z}/n$, and $m \in S$, so $a/s = 0$. So $\psi$ is injective. For $\mathbb{Z}/12$ the primes are $(2)$ and $(3)$, with the local rings $\mathbb{Z}/4$ and $\mathbb{Z}/3$.
:::

::: solution exr:lclz-radical
If $a^n \in I$, then $(a/s)^n = a^n/s^n \in S^{-1}I$. Conversely, let $(a/s)^n = b/t$ with $b \in I$. Then $u(ta^n - s^n b) = 0$ for some $u \in S$, so $uta^n = us^n b \in I$. Hence $(uta)^n = (ut)^{n - 1} \cdot uta^n \in I$, so $uta \in \operatorname{rad}(I)$. And $a/s = uta/(uts)$ lies in $S^{-1}\operatorname{rad}(I)$.
:::

::: solution exr:lclz-support-qz
At $(0)$ the localization is $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z} = 0$, since $b$ kills $a/b + \mathbb{Z}$. At a prime $p$, if $s \notin (p)$ killed $1/p + \mathbb{Z}$, then $s/p \in \mathbb{Z}$ and $p \mid s$, which is false. So $1/p + \mathbb{Z}$ is nonzero in $(\mathbb{Q}/\mathbb{Z})_{(p)}$, and the support is the set of the nonzero primes. The closed sets of $\operatorname{Spec}\mathbb{Z}$ are $V(0)$, the whole space, and the finite sets $V(n)$ for $n \neq 0$. So an infinite proper subset is not closed. Since $n$ does not kill $1/(2n) + \mathbb{Z}$, $\operatorname{Ann}(\mathbb{Q}/\mathbb{Z}) = 0$, and $V(0) \neq \operatorname{Supp}$.
:::

::: solution exr:lclz-ann-local
If $a \in \operatorname{Ann}(M)$, then $(a/s)(m/t) = am/(st) = 0$. Conversely, let $m_1, \dots, m_n$ generate $M$, and let $a/s$ kill $S^{-1}M$. Then $am_i/s = 0$, so $u_i a m_i = 0$ for some $u_i \in S$. With $u = u_1 \cdots u_n$, $ua \in \operatorname{Ann}(M)$, and $a/s = ua/(us) \in S^{-1}\operatorname{Ann}(M)$. For $M = \mathbb{Q}/\mathbb{Z}$ and $S = \mathbb{Z} \setminus \{0\}$, @exr:lclz-support-qz gives $S^{-1}M = 0$. So $\operatorname{Ann}(S^{-1}M) = \mathbb{Q}$, while $S^{-1}\operatorname{Ann}(M) = S^{-1}0 = 0$.
:::

::: solution exr:lclz-domain-not-local
By @eq:prsp-spec-product the primes are $\mathfrak{p}_1 = k \times 0$ and $\mathfrak{p}_2 = 0 \times k$. The complement of $\mathfrak{p}_1$ is the set of the $(a, b)$ with $b \neq 0$. It contains $(0, 1)$, which kills $(a, 0)$. The projection $(a, b) \mapsto b$ sends this set to units of $k$, so @thm:lclz-universal gives $\psi((a, b)/(c, d)) = b/d$, which is onto. If $b = 0$, then $(0, 1)$ kills $(a, b)$, so $\psi$ is injective, and the localization is $k$. The prime $\mathfrak{p}_2$ is alike. But $(1, 0)(0, 1) = 0$, so $k \times k$ is not a domain.
:::

::: solution exr:lclz-prime-correspondence
Let $\mathfrak{p}$ be a prime with $\mathfrak{p} \cap S = \emptyset$. If $a/s = b/t$ with $b \in \mathfrak{p}$, then $u(at - bs) = 0$ for some $u \in S$. So $uta = usb \in \mathfrak{p}$ and $ut \notin \mathfrak{p}$, hence $a \in \mathfrak{p}$. So $\iota^{-1}(S^{-1}\mathfrak{p}) = \mathfrak{p}$, and $1 \notin S^{-1}\mathfrak{p}$. If $(a/s)(b/t) \in S^{-1}\mathfrak{p}$, then $ab \in \mathfrak{p}$ by the same step, so $a$ or $b$ is in $\mathfrak{p}$. So $S^{-1}\mathfrak{p}$ is prime.

Conversely, for a prime $\mathfrak{q}$ of $S^{-1}A$, the ideal $\iota^{-1}(\mathfrak{q})$ is prime as the preimage of a prime. It misses $S$, since each $\iota(s)$ is a unit and $\mathfrak{q}$ is proper. And $S^{-1}\iota^{-1}(\mathfrak{q}) = \mathfrak{q}$ by @lem:lclz-ideals. So the two maps are inverse bijections. Both keep inclusions, since an extension and a preimage do.
:::

::: solution exr:lclz-fitting-generators
Let $m_1, \dots, m_n$ generate $M$, and let $K \subseteq A^n$ be the module of their relations. Localization is exact (A6, @prop:injf-localization-exact), so the relations of the images of the $m_i$ in $M_{\mathfrak{p}}$ form $K_{\mathfrak{p}}$. Each column in $K_{\mathfrak{p}}$ is the image of a column in $K$ times a unit $1/s$. So the minors of the matrices with columns in $K_{\mathfrak{p}}$ and the images of the minors of the matrices with columns in $K$ generate the same ideal. By A6, @def:talg-fitting-ideal, $\operatorname{Fitt}_j(M_{\mathfrak{p}}) = \operatorname{Fitt}_j(M)A_{\mathfrak{p}}$ for $j < n$, and both are the whole ring for $j \ge n$. By @lem:lclz-ideals, $\operatorname{Fitt}_j(M)A_{\mathfrak{p}} = A_{\mathfrak{p}}$ exactly when $\operatorname{Fitt}_j(M) \not\subseteq \mathfrak{p}$.

So it is enough to show, for a local ring $R$ with maximal ideal $\mathfrak{m}$ and $d = \dim M/\mathfrak{m}M$, that $\operatorname{Fitt}_j(M) = R$ exactly when $j \ge d$. By A6, @prop:jrad-minimal-generators, $M$ has a generating set $m_1, \dots, m_d$ whose images form a basis of $M/\mathfrak{m}M$. A relation $\sum r_i m_i = 0$ reduces to a relation among this basis, so every $r_i \in \mathfrak{m}$. Then every minor of a relation matrix lies in $\mathfrak{m}$, and $\operatorname{Fitt}_j(M) \subseteq \mathfrak{m}$ for $j < d$. For $j \ge d$, $\operatorname{Fitt}_j(M) = R$ by @def:talg-fitting-ideal. These ideals do not depend on the generators (A6, @thm:talg-fitting-invariant). Finally, $M$ is generated by $j$ elements exactly when $j \ge d$, again by A6, @prop:jrad-minimal-generators.
:::

::: solution exr:lclz-product-fields
1. Each coordinate is $0$ or $1$, and $0^2 = 0$, $1^2 = 1$, so $a^2 = a$. Let $I_n$ be the ideal of the sequences that vanish after place $n$. Then $I_1 \subsetneq I_2 \subsetneq \cdots$, so $A$ is not Noetherian.
2. Let $\mathfrak{p}$ be prime. For each $a$, $a(1 - a) = 0 \in \mathfrak{p}$, so $a \in \mathfrak{p}$ or $1 - a \in \mathfrak{p}$. So every class of $A/\mathfrak{p}$ is $0$ or $1$, and $A/\mathfrak{p} \cong \mathbb{F}_2$ is a field. Hence $\mathfrak{p}$ is maximal. For $a \in \mathfrak{p}$, the element $1 - a$ is not in $\mathfrak{p}$ and kills $a$, so $a/1 = 0$ in $A_{\mathfrak{p}}$. The map $A \to A/\mathfrak{p}$ sends $A \setminus \mathfrak{p}$ to $1$, so @thm:lclz-universal gives an onto map $A_{\mathfrak{p}} \to \mathbb{F}_2$. Its kernel is the set of the $a/s$ with $a \in \mathfrak{p}$, which is $0$. So $A_{\mathfrak{p}} \cong \mathbb{F}_2$.
:::

::: solution exr:lclz-sqrt-5
By @thm:lclz-fibre the fibre ring over $p$ is $\mathbb{F}_p[x]/(x^2 + 5)$.

1. At $2$, $x^2 + 5 \equiv (x + 1)^2$. The fibre is one point, the preimage $(2, 1 + \sqrt{-5})$ of $(x + 1)$, and $x + 1$ is nilpotent.
2. At $3$, $x^2 + 5 \equiv (x - 1)(x + 1)$, so the fibre ring is $\mathbb{F}_3 \times \mathbb{F}_3$, with two points $(3, \sqrt{-5} \mp 1)$.
3. At $5$, $x^2 + 5 \equiv x^2$. The fibre is the one point $(5, \sqrt{-5}) = (\sqrt{-5})$, since $5 = -(\sqrt{-5})^2$, and $x$ is nilpotent.

So the fibres over $2$ and $5$ contain nonzero nilpotents. The tests of @alg:lclz-fibre-quadratic confirm the three cases.
:::

::: solution exr:lclz-krull
1. Every chain of primes ends at some prime $\mathfrak{p}$, so it has length at most $\operatorname{ht}\mathfrak{p}$. The prime $\mathfrak{p}$ lies in a maximal ideal $\mathfrak{m}$, and a chain that ends at $\mathfrak{p}$ grows by $\mathfrak{m}$ when $\mathfrak{p} \neq \mathfrak{m}$. So $\operatorname{ht}\mathfrak{p} \le \operatorname{ht}\mathfrak{m}$, and $\dim A = \sup_{\mathfrak{m}} \operatorname{ht}\mathfrak{m} = \sup_{\mathfrak{m}} \dim A_{\mathfrak{m}}$ by @prop:lclz-height.
2. The elements of $A_{\mathfrak{m}}$ are the $g/h$ with $h(a) \neq 0$. Each is a function on the open set $D(h)$, which contains $a$. So $A_{\mathfrak{m}}$ keeps only what happens near the point $a$, the Stelle. By part 1, the dimension of $A$ is read off from these rings, one point at a time. This is the point of view of the paper of Krull.
:::

::: solution exr:lclz-chevalley
1. The ideal $\mathfrak{m}$ is the set of the $g \in A$ with $g(P) = 0$. So $h \notin \mathfrak{m}$ exactly when $h(P) \neq 0$. Since $A$ is a domain, $A_{\mathfrak{m}}$ is the subring of the $g/h \in K$ with $h \notin \mathfrak{m}$, which is the ring of the functions defined at $P$.
2. Each $A_{\mathfrak{m}}$ contains $A$. Let $f$ lie in every $A_{\mathfrak{m}}$, and let $J$ be the ideal of the $a \in A$ with $af \in A$. For each $\mathfrak{m}$, write $f = g/h$ with $h \notin \mathfrak{m}$. Then $hf = g \in A$, so $h \in J$ and $J \not\subseteq \mathfrak{m}$. So $J$ lies in no maximal ideal, $J = A$, and $f = 1 \cdot f \in A$. By the Nullstellensatz (Chapter 6) the maximal ideals of $A$ are those of the points, so $A$ is the ring of the functions defined at every point.
:::

::: solution exr:lclz-compute-360
Since $360 = 2^3 \cdot 3^2 \cdot 5$, the program `Locals(360)` of @alg:lclz-zn-local returns $\mathbb{Z}/8$, $\mathbb{Z}/9$ and $\mathbb{Z}/5$. The program `AtPrime` of @alg:lclz-fraction builds the rings of fractions at $2$, $3$ and $5$, and they have $8$, $9$ and $5$ elements. The function `Image` sends $a$ to $(a \bmod 8, a \bmod 9, a \bmod 5)$, and the test `TestLocals` checks that it is injective on $\mathbb{Z}/360$. Both sides have $360$ elements, so the map is a bijection, as the Chinese remainder theorem says. The image of $100$ is $(4, 1, 0)$.
:::

::: solution exr:lclz-lean
```lean
import Mathlib

example (R : Type*) [CommRing R] (P : Ideal R) [P.IsPrime] :
    IsLocalRing (Localization.AtPrime P) := by
  infer_instance
```

The instance that `infer_instance` finds is `Localization.AtPrime.isLocalRing`, which is @prop:lclz-local in Mathlib.
:::
