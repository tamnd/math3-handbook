---
title: Solutions
---

## Check yourself

::: answer chk:nart-opening
1. $(360) \subsetneq (180) \subsetneq (90) \subsetneq (45) \subsetneq (15) \subsetneq (5) \subsetneq (1)$. Each strict step divides the generator by an integer greater than $1$, so it removes at least one of the six prime factors of $360 = 2^3 \cdot 3^2 \cdot 5$.
2. $\mathbb{Q}$ is a field, with the two ideals $0$ and $\mathbb{Q}$, so it is Artinian. $\mathbb{Z}_{(p)}$ is not, because of the chain $(p) \supsetneq (p^2) \supsetneq \cdots$.
3. Setting $x_1, \dots, x_n$ to $0$ kills $(x_1, \dots, x_n)$ and fixes $x_{n + 1}$, so $x_{n + 1} \notin (x_1, \dots, x_n)$. And $x_1^n \notin (x_1^{n + 1})$, since every nonzero element of $(x_1^{n + 1})$ has degree at least $n + 1$.
:::

::: answer chk:nart-noetherian
1. It is the image of $\mathbb{Z}[x, y]$ under $x \mapsto \sqrt{2}$, $y \mapsto \tfrac13$, so it is a finitely generated $\mathbb{Z}$-algebra, Noetherian by part 3 of @prop:nart-stability.
2. $72 = 2^3 \cdot 3^2$ and $\operatorname{rad}(72) = (6)$. Then $(6)^N \subseteq (72)$ exactly when $2^3 \mid 6^N$ and $3^2 \mid 6^N$, so the least $N$ is $3$.
3. The ideal $(x_1^2, x_2^2, \dots)$ is spanned over $k$ by the monomials that some $x_i^2$ divides. The monomial $x_1 x_2 \cdots x_n$ is not one of them.
:::

::: answer chk:nart-cohen
1. If $x \in P$, then $xa \in P$, since $P$ is an ideal.
2. Suppose $f_1, \dots, f_m$ generate $J_1$, and let $N$ bound the indices of the variables in them. The map that sends $x_1, \dots, x_N$ to $0$ and fixes the other variables kills every $f_j$, which has no constant term. It fixes $x_{2N}$, so $x_{2N} \notin (f_1, \dots, f_m)$.
3. The ideal $(2, x)$ is prime, since $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$. A generator $f$ would divide $2$ and $x$, so $f = \pm 1$, while $(2, x)$ is proper.
:::

::: answer chk:nart-artinian
1. The maximal ideals are $(2)$, $(3)$, $(5)$, and the nilradical is their intersection $(30)$. Then $(30)^N = 0$ exactly when $360 \mid 30^N$, so the least $N$ is $3$.
2. The ideal $(0)$ of $\mathbb{Z}$ is prime and not maximal.
3. $x^4 - 1 = (x + 1)^4$ over $\mathbb{F}_2$, so the spectrum is the one point $(x + 1)$.
:::

::: answer chk:nart-akizuki
1. $\mathbb{Z}/360 \supseteq (2) \supseteq (4) \supseteq (8) \supseteq (24) \supseteq (72) \supseteq 0$, with the ideals $(2), (2), (2), (3), (3), (5)$ in turn. The factors are $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/3$, $\mathbb{Z}/5$.
2. Yes: $\mathbb{Z}_{(p)}/(p^n) \cong \mathbb{Z}/p^n$, of length $n$.
3. The ring is not Noetherian, so @prop:nart-radical-power does not apply, and indeed its nilradical is not nilpotent.
:::

::: answer chk:nart-structure
1. $\mathbb{Z}/72 \cong \mathbb{Z}/8 \times \mathbb{Z}/9$. The idempotents are $0$, $1$, $9$ (which is $1$ modulo $8$ and $0$ modulo $9$) and $64$ (which is $0$ modulo $8$ and $1$ modulo $9$).
2. Over $\mathbb{R}$, $x^2 + 1$ is irreducible, so $\mathbb{R}[x]/(x^2 + 1)^2$ is local. Over $\mathbb{C}$, it is $\mathbb{C}[x]/(x - i)^2 \times \mathbb{C}[x]/(x + i)^2$, which is not local.
3. Here $m = (x^4 - 1)/(x - 1) = x^3 + x^2 + x + 1$ and $m(1) = 4$, with $4^{-1} = 4$ in $\mathbb{F}_5$. So $e = 4x^3 + 4x^2 + 4x + 4$.
:::

::: answer chk:nart-local
1. $\mathfrak{m}/\mathfrak{m}^2$ has the basis $x, y$, $\mathfrak{m}^2/\mathfrak{m}^3$ has the basis $xy$, and $\mathfrak{m}^3 = 0$. So $\ell(A) = 1 + 2 + 1 = 4$.
2. Six: $A$, and the subspaces $0$, $(x)$, $(y)$, $(x + y)$, $\mathfrak{m}$ of $\mathfrak{m}$ (@exr:nart-square-zero).
3. In @eq:nart-finite-algebra the term of that ideal is at least $3$, so it is the only term and its length is $1$. Then $\mathfrak{m} = 0$, and the ring is the field $\mathbb{Q}(\sqrt[3]{2})$.
:::

## Exercises

::: solution exr:nart-zn-length
A finite ring is Artinian (A4, @prop:noeth-artinian-examples). Write $n = p_1 p_2 \cdots p_s$ with primes $p_j$, repeated as needed. In the chain $\mathbb{Z}/n \supseteq (p_1) \supseteq (p_1 p_2) \supseteq \dots \supseteq (p_1 \cdots p_s) = 0$ the $j$-th factor has $p_j$ elements. A module of prime order is simple, so this is a composition series and $\ell(\mathbb{Z}/n) = s$. For $360 = 2^3 \cdot 3^2 \cdot 5$ the length is $6$.
:::

::: solution exr:nart-cubic
$x^3 - x = x(x - 1)(x + 1)$, and the Chinese remainder theorem gives $f \mapsto (f(0), f(1), f(-1))$. The idempotents of the factors are $e_0 = 1 - x^2$, $e_1 = \tfrac12 x(x + 1)$ and $e_{-1} = \tfrac12 x(x - 1)$. Each takes the value $1$ at its own root and $0$ at the other two, and $e_0 + e_1 + e_{-1} = 1$.
:::

::: solution exr:nart-chain
The ideals of $k[x]/(x^n)$ match the ideals $(g)$ of $k[x]$ that contain $x^n$, so $g \mid x^n$ and we can take $g = x^i$ with $0 \le i \le n$. These form the chain $0 = (x^n) \subseteq \dots \subseteq (x) \subseteq (1)$. Each factor $(x^i)/(x^{i + 1})$ is a copy of $k$, which is simple, so the length is $n$.
:::

::: solution exr:nart-radical-power
The ideal $\operatorname{rad}(I)$ is finitely generated, say by $a_1, \dots, a_m$, and $a_i^{n_i} \in I$ for suitable $n_i$. Then $\operatorname{rad}(I)^N$ is generated by the products $a_1^{j_1} \cdots a_m^{j_m}$ with $j_1 + \dots + j_m = N$. For $N = n_1 + \dots + n_m - m + 1$ some $j_i \ge n_i$, so each product lies in $I$. For $I = 0$, $\operatorname{rad}(0) = \operatorname{nil}(A)$, so $\operatorname{nil}(A)^N = 0$.
:::

::: solution exr:nart-primes-maximal
Let $B = A/\mathfrak{p}$ and $x \neq 0$ in $B$. The chain $(x) \supseteq (x^2) \supseteq \cdots$ stops, so $(x^n) = (x^{n + 1})$ for some $n$, and $x^n = x^{n + 1} y$ for some $y$. Then $x^n (1 - xy) = 0$. Since $B$ is a domain and $x^n \neq 0$, $xy = 1$. So $B$ is a field and $\mathfrak{p}$ is maximal.
:::

::: solution exr:nart-finite-algebra
The map @eq:nart-structure is $k$-linear, so $\dim_k A = \sum_i \dim_k A_{\mathfrak{m}_i}$. Let $(B, \mathfrak{n})$ be one of the local rings, with residue field $K = B/\mathfrak{n}$, which is $A/\mathfrak{m}_i$ by Chapter 2. A simple $B$-module $S$ is $Bs$ for any $s \neq 0$, so $S \cong B/\operatorname{Ann}(s)$, and $\operatorname{Ann}(s)$ is a maximal ideal, hence $\mathfrak{n}$. So $S \cong K$. A composition series of $B$ has $\ell(B)$ factors, each of dimension $[K : k]$ over $k$, and dimensions add along the series. So $\dim_k B = \ell(B) [K : k]$. Each term of the sum is at least $1$, so $r \le \dim_k A$.
:::

::: solution exr:nart-idempotents
By @thm:nart-structure, $A$ is a product of $r$ local rings. A local ring has only the idempotents $0$ and $1$, as @sec:nart-structure shows. An element of the product is idempotent exactly when each component is, so there are $2^r$ of them. For $\mathbb{Z}/n$ the maximal ideals are the $(p)$ for the distinct primes $p \mid n$, so $r$ is the number of those primes. A set $S$ of these primes gives the idempotent that is $1$ in the factors $\mathbb{Z}/p^e$ with $p \in S$ and $0$ in the others. Every idempotent arises from exactly one $S$.
:::

::: solution exr:nart-embedded
$A$ is a quotient of $k[x, y]$, so it is Noetherian. A prime of $k[x, y]$ that contains $x^2$ contains $x$, so the primes of $A$ match those of $k[x, y]/(x) \cong k[y]$, and $\dim A = \dim k[y] = 1$. The chain $(y) \supseteq (y^2) \supseteq \cdots$ is strict: $y^n \notin (x^2, xy, y^{n + 1})$, as none of these three monomials divides $y^n$. By @thm:nart-akizuki, $A$ is not Artinian in any case.
:::

::: solution exr:nart-square-zero
Every element of $A$ is $c + u$ with $c \in k$ and $u \in \mathfrak{m}$, and $\mathfrak{m}^2 = 0$. An ideal other than $A$ contains no unit, so it lies in $\mathfrak{m}$, and it is a $k$-subspace. Conversely, if $V \subseteq \mathfrak{m}$ is a subspace and $v \in V$, then $(c + u)v = cv \in V$. For $k = \mathbb{F}_2$ the space $\mathfrak{m}$ has five subspaces: $0$, $(x)$, $(y)$, $(x + y)$ and $\mathfrak{m}$ itself. With $A$ itself this gives six ideals. A composition series is $0 \subseteq (x) \subseteq \mathfrak{m} \subseteq A$, of length $3$.
:::

::: solution exr:nart-product-primes
Let $P(I)$ say: $I = A$, or $I$ contains a product of primes that contain $I$. Then $P(A)$ holds. Let $I \neq A$, and suppose $P$ holds for every ideal larger than $I$. If $I$ is prime, take the product $I$ itself. Otherwise there are $a, b \notin I$ with $ab \in I$. If $I + (a) = A$, then $1 = u + ra$ with $u \in I$, and $b = ub + rab \in I$, which is false. So $I + (a)$ is proper, and so is $I + (b)$. Both are larger than $I$, so each contains a product of primes that contain it. The product of the two products lies in $(I + (a))(I + (b)) \subseteq I$, and every prime in it contains $I$. By @prop:nart-noetherian-induction, $P$ holds for every ideal.

If $\mathfrak{q}$ is a prime minimal over $I$ and $\mathfrak{p}_1 \cdots \mathfrak{p}_n \subseteq I \subseteq \mathfrak{q}$, then $\mathfrak{p}_i \subseteq \mathfrak{q}$ for some $i$. Since $I \subseteq \mathfrak{p}_i$, minimality gives $\mathfrak{q} = \mathfrak{p}_i$. So the minimal primes over $I$ are among $\mathfrak{p}_1, \dots, \mathfrak{p}_n$.
:::

::: solution exr:nart-cohen
If $A$ is Noetherian, every ideal is finitely generated (A4, @thm:noeth-equivalent). For the union of a chain, see the proof in the text. For @eq:nart-cohen, the right side lies in $P$, as $p_i \in P$ and $a (P : a) \subseteq P$. Conversely, let $x \in P \subseteq P + (a)$, so $x = \sum r_i p_i + sa$. Then $sa = x - \sum r_i p_i \in P$, so $s \in (P : a)$, and $x$ lies in the right side.

Each generator of $P + (a)$ has the form $p + ra$ with $p \in P$, so the elements $p$ that occur, together with $a$, generate $P + (a)$. This gives $p_1, \dots, p_n$. The ideal $(P : a)$ contains $b \notin P$, so it is larger than $P$ and has generators $c_1, \dots, c_m$. Then $P = (p_1, \dots, p_n, a c_1, \dots, a c_m)$ is finitely generated.
:::

::: solution exr:nart-structure-unique
Let $B = B_1 \times \dots \times B_s$ with local rings $(B_j, \mathfrak{n}_j)$. As in part 4 of @prop:nart-stability, every ideal of $B$ is a product $I_1 \times \dots \times I_s$. It is prime exactly when one factor $I_j$ is prime and the others are the whole rings, since $B/(I_1 \times \dots \times I_s) \cong \prod_j B_j/I_j$ must be a domain. So the maximal ideals are the $M_j$ with $\mathfrak{n}_j$ in place $j$, and $s = r$. Let $e_j$ be the idempotent with $1$ in place $j$. It lies outside $M_j$, so it becomes a unit in $B_{M_j}$. Since $e_j(1 - e_j) = 0$, the element $1 - e_j$ becomes $0$, and $B_{M_j} \cong (B/(1 - e_j))_{M_j} \cong (B_j)_{\mathfrak{n}_j} = B_j$. The last step holds since every element of $B_j$ outside $\mathfrak{n}_j$ is a unit.
:::

::: solution exr:nart-powers
The primes of $A/\mathfrak{m}^n$ come from the primes of $A$ that contain $\mathfrak{m}^n$, hence $\mathfrak{m}$. So $\mathfrak{m}/\mathfrak{m}^n$ is the only prime, and it is maximal. The ring is Noetherian by @prop:nart-stability, so it is an Artinian local ring by @thm:nart-akizuki. By @prop:nart-local-length its length is $\sum_{i < n} \dim_k \mathfrak{m}^i/\mathfrak{m}^{i + 1}$, with $k = A/\mathfrak{m}$. For the polynomial ring, $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ has the monomials of degree $i$ as a basis, and there are $\binom{i + d - 1}{d - 1}$ of them. The sum over $i < n$ is $\binom{n + d - 1}{d}$, by the rule $\binom{j}{d - 1} + \binom{j}{d} = \binom{j + 1}{d}$ and induction on $n$.
:::

::: solution exr:nart-finite-residue
By @thm:nart-structure, $A$ is a finite product of Artinian local rings $(B, \mathfrak{n})$, and each has finite length. As in @exr:nart-finite-algebra, every factor of a composition series of $B$ is isomorphic to $B/\mathfrak{n}$, a residue field of $A$ and so finite. A module with a finite filtration whose factors are finite is finite, so $|B| = |B/\mathfrak{n}|^{\ell(B)}$. Then $A$ is finite.
:::

::: solution exr:nart-akizuki
1. For $a \neq 0$ in $K$, the ideal $(a)$ is nonzero and lies in $K$, so $(a) = K$. The map $A \to K$, $x \mapsto xa$, is onto with kernel $\operatorname{Ann}(a)$, so $K \cong A/\operatorname{Ann}(a)$. The ideals of $A/\operatorname{Ann}(a)$ match the submodules of $K$, which are $0$ and $K$. So $\operatorname{Ann}(a)$ is a maximal ideal.
2. The chain $J \supseteq J^2 \supseteq \cdots$ stops, so $I = J^N$ satisfies $I^2 = I$. Suppose $I \neq 0$. The set of the ideals $K$ with $IK \neq 0$ contains $A$, so it has a minimal element $K$. Pick $a \in K$ with $Ia \neq 0$. Then $(a) \subseteq K$ and $I(a) \neq 0$, so $K = (a)$. Next, $I(Ia) = I^2 a = Ia \neq 0$, and $Ia \subseteq (a)$, so $Ia = (a)$ by minimality. Thus $a = ya$ for some $y \in I \subseteq J$. Since $1 - y$ is a unit (A6, @thm:jrad-characterizations), $a = 0$, which contradicts $Ia \neq 0$. So $J^N = 0$, and the first half of the proof of @thm:nart-akizuki goes through.
3. It uses the $1$ twice: $a \in (a)$ needs $a = 1 \cdot a$, and $1 - y$ must be a unit. Without a $1$ the ideal generated by $a$ is $\mathbb{Z}a + Aa$, and the argument breaks down.
:::

::: solution exr:nart-hopkins
1. Let $L_1$ be the first column, the matrices with only the entry $(1, 1)$, and $L_2$ the matrices with only the entry $(1, 2)$. Left multiplication by an upper triangular matrix keeps $L_1$, $L_2$ and $L_1 + L_2$. So $0 \subseteq L_1 \subseteq L_1 + L_2 \subseteq T$ is a chain of left ideals whose factors have dimension $1$ over $k$, hence are simple. The length is $3$.
2. The set $N$ of strictly upper triangular matrices is a two-sided ideal with $N^2 = 0$, so it lies in the Jacobson radical. The quotient $T/N \cong k \times k$ has zero radical, so $N$ is the radical.
3. The factors $J^i/J^{i + 1}$ of the chain $R \supseteq J \supseteq \dots \supseteq J^n = 0$ are modules over the semisimple ring $R/J$, so they are sums of simple modules. They are Artinian, as subquotients of $R$, so each is a finite sum. Length adds along the chain, as in @lem:nart-chain-length.
:::

::: solution exr:nart-compute
`SplitZn(360)` returns the factors $8$, $9$, $5$ with the idempotents $225$, $280$, $216$, and `Idempotents(360)` returns the eight sums of @ex:nart-z360. For $\mathbb{Q}[x]/(x^4 - 1)$, evaluate at the roots: $e_1$ is $1$ at $x = 1$ and $0$ at $-1$ and $\pm i$. In the same way $e_{-1}$ is $1$ only at $-1$, and $e_i$ is $1$ only at $\pm i$. The sum of the three is $1$, as $e_1 + e_{-1} = \tfrac12 (x^2 + 1)$. Also $e_1 + e_i = 1 - e_{-1}$ and $e_{-1} + e_i = 1 - e_1$. With $0$ these are the eight idempotents.

Modulo $5$, $\tfrac14 = 4$ and $\tfrac12 = 3$. So $e_1 \equiv 4x^3 + 4x^2 + 4x + 4$, which is the output for the factor $x + 4 = x - 1$, and $e_{-1} \equiv x^3 + 4x^2 + x + 4$. Over $\mathbb{F}_5$, $x^2 + 1 = (x - 2)(x - 3)$, so $e_i \equiv 2x^2 + 3$ splits into the two idempotents $3x^3 + x^2 + 2x + 4$ and $2x^3 + x^2 + 3x + 4$ of the factors $x - 2$ and $x - 3$. Modulo $2$ the fractions make no sense. The program finds the single factor $(x + 1)^4$ with idempotent $1$, and the ring is local.
:::

::: solution exr:nart-lean
```lean
import Mathlib

example (R : Type*) [CommRing R] :
    IsArtinianRing R ↔ IsNoetherianRing R ∧ Ring.KrullDimLE 0 R := by
  exact isArtinianRing_iff_isNoetherianRing_krullDimLE_zero
```

Here `Ring.KrullDimLE 0 R` says that every prime of `R` is maximal, the second condition of @thm:nart-akizuki.
:::
