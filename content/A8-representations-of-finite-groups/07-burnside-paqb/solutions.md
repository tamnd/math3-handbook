---
title: Solutions
---

## Check yourself

::: answer chk:bpq-opening
1. The orders $30 = 2 \cdot 3 \cdot 5$ and $42 = 2 \cdot 3 \cdot 7$. The next one is $60$.
2. On the class of $g = (1\ 2)(3\ 4)$ the characters $1, \operatorname{sgn}, \chi_2, \chi_3, \chi_3'$ take the values $1, 1, 2, -1, -1$. So $\sum_\chi \chi(1)\chi(g) = 1 + 1 + 4 - 3 - 3 = 0$. The characters with $3 \nmid \chi(1)$ are $1$, $\operatorname{sgn}$ and $\chi_2$, and all three have $|\chi(g)| = \chi(1)$.
3. By A3, @prop:act-p-group-center, $Z(G) \ne 1$. If $Z(G) \ne G$, it is a normal subgroup other than $1$ and $G$. If $Z(G) = G$, then $G$ is abelian, and a subgroup of order $p$ is normal and is not $1$ or $G$, since $a \ge 2$.
:::

::: answer chk:bpq-integers
1. Let $x = \sqrt 2 + i$. Then $(x - \sqrt 2)^2 = -1$, so $x^2 + 3 = 2\sqrt 2\,x$. Squaring gives $x^4 + 6x^2 + 9 = 8x^2$, so $x^4 - 2x^2 + 9 = 0$.
2. Yes: $\frac{3 + \sqrt 5}{2}$ is a root of $x^2 - 3x + 1$. No: $\frac{1 + \sqrt 3}{2}$ has the minimal polynomial $x^2 - x - \frac12$, which does not have integer coefficients, so it is not one by @prop:bpq-rational, part 1.
3. Then $\chi(g) = \frac32$ is a rational algebraic integer by @prop:bpq-character-values, so it is an integer by @prop:bpq-rational. But $\frac32$ is not an integer.
:::

::: answer chk:bpq-degrees
1. $\omega_{\chi_4} = 1, 0, 5, -3, -3$, since $15 \cdot 0/4 = 0$, $20 \cdot 1/4 = 5$ and $12 \cdot (-1)/4 = -3$.
2. Degree $3$ is possible: $3 \mid 12$ and $9 < 12$, and $A_4$ has it. Degree $4$ is not, since $4^2 > 12$ against @cor:chor-sum-squares.
3. Each degree divides $4$ by @cor:bpq-center-degree. Each $z \in Z(G)$ acts as a scalar of absolute value $1$ (@cor:rgal-center-scalar), so $|\chi(z)| = \chi(1)$ and $1 = \langle \chi, \chi \rangle \ge |Z(G)|\chi(1)^2/|G|$. So $\chi(1)^2 \le 4$, and the degrees are $1$ or $2$.
:::

::: answer chk:bpq-class-lemma
1. The companions are $(1 + i)/2$ and $(1 - i)/2$, and their polynomial is $x^2 - x + \frac12$. If $\alpha$ were an algebraic integer, so would be $\alpha^8 = (i/2)^4 = \frac1{16}$, by @thm:bpq-ring. This contradicts @prop:bpq-rational. So $\alpha$ is not one.
2. The degree $2$ at the class of $(1\ 2)(3\ 4)$, of size $3$, holds $2$. The two characters of degree $3$ at the class of $(1\ 2\ 3)$, of size $8$, hold $0$.
3. No. Since $\gcd(12, 5) = 1$, @thm:bpq-class-lemma gives $\chi(g) = 0$ or $|\chi(g)| = 5$.
:::

::: answer chk:bpq-milestone
1. It covers $72 = 2^3 \cdot 3^2$, $100 = 2^2 \cdot 5^2$ and $200 = 2^3 \cdot 5^2$. It does not cover $120 = 2^3 \cdot 3 \cdot 5$ or $360 = 2^3 \cdot 3^2 \cdot 5$, and $A_6$ has order $360$ and is simple.
2. The sizes $3$ and $8 = 2^3$ are prime powers. The class of size $3$ and $1$ form $V_4$. The class of size $8$ consists of the $3$-cycles, which generate $A_4$.
3. For $g \in Z(Q)$, the whole of $Q$ centralizes $g$, so $|C|$ divides $[G : Q] = p^a$. For an arbitrary element of order $q$, the size of the class may be divisible by $q$, and then it need not be a prime power.
:::

::: answer chk:bpq-frobenius
1. $D_5$ acts on the five vertices of a pentagon. A reflection fixes one vertex, and a rotation other than $1$ fixes none. So no element other than $1$ fixes two points, and $D_5$ is a Frobenius group with $H$ the stabilizer $\langle s \rangle$ of a vertex. The kernel is the rotation group $C_5$.
2. No. With $H = S_3$ the stabilizer of $4$ and $g = (3\ 4) \notin H$, the group $gHg^{-1}$ is the stabilizer of $3$, and $(1\ 2)$ lies in both.
3. On the classes of $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ and $(1\ 3\ 2)$, $\theta_\psi = 1, 1, \omega, \omega^2$. It is a linear character with the kernel $V_4$.
:::

## Exercises

::: solution exr:bpq-golden
The number $\varphi = (1 + \sqrt 5)/2$ is a root of $x^2 - x - 1$. The number $\frac12$ is rational and not an integer, so it is not one by @prop:bpq-rational. For $\beta = (1 + \sqrt 5)/4$, we get $(4\beta - 1)^2 = 5$, so $\beta$ is a root of $x^2 - \frac12x - \frac14$. This polynomial is irreducible over $\mathbb{Q}$, since $\beta$ is irrational, so it is the minimal polynomial of $\beta$. It does not have integer coefficients, so $\beta$ is not an algebraic integer by @prop:bpq-rational, part 1.
:::

::: solution exr:bpq-order-15
Each degree divides $15$ by @thm:bpq-degree-divides, and its square is at most $15$ by @cor:chor-sum-squares. So the degrees are $1$ and $3$. Let $\ell$ be the number of linear characters and $k$ the number of degree $3$. Then $15 = \ell + 9k$. By @prop:rgal-linear-abelianization, $\ell$ is the number of linear characters of the abelian group $G/G'$, which is $[G : G']$ by @thm:rgal-abelian-degree-one. So $\ell$ divides $15$. Here $k = 1$ gives $\ell = 6$, which does not divide $15$. So $k = 0$, $\ell = 15$, and $G' = 1$.
:::

::: solution exr:bpq-order-8
With $p = 2$, @cor:bpq-order-p2 gives $p^2 = 4$ linear characters and $p - 1 = 1$ character of degree $p = 2$. So the degrees are $1, 1, 1, 1, 2$, with $4 \cdot 1 + 4 = 8$. The tables of $D_4$ and $Q_8$ in Chapter 4 have these degrees.
:::

::: solution exr:bpq-determinant
Let $m$ be the column vector of the $m_i$ and $A = (a_{ij})$. Then $(\alpha I - A)m = 0$. Since $1 \in M$ is an integer combination of the $m_i$, some $m_i \ne 0$, so $m \ne 0$. A square matrix with a nonzero vector in its kernel has the determinant $0$, so $\det(\alpha I - A) = 0$. Expand $f(x) = \det(xI - A)$ by the Leibniz formula. Each term is a product of entries $x\delta_{ij} - a_{ij}$, so $f \in \mathbb{Z}[x]$. Only the product of the diagonal entries has the degree $r$, so $f$ is monic of degree $r$. So $\alpha$ is a root of the monic $f$.
:::

::: solution exr:bpq-rational-root
Let $\alpha = a/b$ with $\gcd(a, b) = 1$ and $b \ge 1$ be a root of $x^n + c_{n-1}x^{n-1} + \dots + c_0$ with $c_i \in \mathbb{Z}$. Multiply by $b^n$:
$$ a^n = -b\bigl(c_{n-1}a^{n-1} + c_{n-2}a^{n-2}b + \dots + c_0b^{n-1}\bigr) . $$
So $b \mid a^n$. If a prime $r$ divides $b$, then $r \mid a^n$ and $r \mid a$, against $\gcd(a, b) = 1$. So $b = 1$, and $\alpha = a$ is an integer.
:::

::: solution exr:bpq-order-p3
By A3, @prop:act-p-group-center, $Z(G) \ne 1$, and $Z(G) \ne G$. Suppose $|Z(G)| = p^2$. Then $G/Z(G)$ has order $p$ and is generated by some $xZ(G)$. Each element of $G$ is $x^iz$ with $z \in Z(G)$, and two such elements commute. So $G$ is abelian, which is false. So $|Z(G)| = p$ and $[G : Z(G)] = p^2$.

Each $z \in Z(G)$ acts as a scalar $c$ by @cor:rgal-center-scalar, and $|c| = 1$ since $z$ has finite order. So $|\chi(z)| = \chi(1)$, and
$$ 1 = \langle \chi, \chi \rangle \ge \frac{1}{|G|}\sum_{z \in Z(G)} |\chi(z)|^2 = \frac{|Z(G)|\,\chi(1)^2}{|G|} . $$
So $\chi(1)^2 \le [G : Z(G)] = p^2$. By @cor:bpq-center-degree, $\chi(1)$ divides $p^2$, so $\chi(1) \in \{1, p\}$.
:::

::: solution exr:bpq-mobius
Let $\gcd(a, b) = 1$, and let $\varepsilon$ and $\eta$ be primitive $a$th and $b$th roots of unity. If $(\varepsilon\eta)^k = 1$, then $\varepsilon^k = \eta^{-k}$ is both an $a$th and a $b$th root of unity, so its order divides $\gcd(a, b) = 1$. So $a \mid k$ and $b \mid k$, and $\varepsilon\eta$ is a primitive $ab$th root. The same argument shows that $\varepsilon\eta = \varepsilon'\eta'$ forces $\varepsilon = \varepsilon'$ and $\eta = \eta'$. Let $\omega$ be a primitive $ab$th root, and choose $u, v$ with $ua + vb = 1$. Then $\omega = \omega^{vb}\omega^{ua}$. Here $\omega^b$ has the order $a$ and $v$ is prime to $a$, so $\omega^{vb}$ is a primitive $a$th root. In the same way $\omega^{ua}$ is a primitive $b$th root. So $(\varepsilon, \eta) \mapsto \varepsilon\eta$ is a bijection, and $r_{ab}(1) = r_a(1)r_b(1)$.

The sum of all $m$th roots of unity is $1$ for $m = 1$ and $0$ for $m > 1$. The primitive $p^e$th roots are the $p^e$th roots that are not $p^{e-1}$th roots. So $r_p(1) = 0 - 1 = -1$, and $r_{p^e}(1) = 0 - 0 = 0$ for $e \ge 2$. Now write $n$ as a product of prime powers and use the first part.
:::

::: solution exr:bpq-pq
Each degree divides $pq$ by @thm:bpq-degree-divides, and its square is at most $pq < q^2$. So the degrees are $1$ and $p$. Let $\ell$ be the number of linear characters and $k$ the number of degree $p$. Then $pq = \ell + kp^2$, and $\ell = [G : G']$ divides $pq$, as in @exr:bpq-order-15. Since $\ell = p(q - kp)$, $p \mid \ell$, so $\ell = p$ or $\ell = pq$. If $\ell = p$, then $q - kp = 1$ and $p \mid q - 1$, which is excluded. So $\ell = pq$ and $G' = 1$. By Cauchy's theorem in A3, $G$ has elements $x$ of order $p$ and $y$ of order $q$. They commute, so $xy$ has the order $pq$, and $G$ is cyclic.
:::

::: solution exr:bpq-half-sums
If $\eta = \varepsilon$, the average is $\varepsilon$. If $\eta = -\varepsilon$, it is $0$. Both are algebraic integers.

Conversely, let $\xi = \varepsilon\eta^{-1}$ and $\beta = (1 + \xi)/2$, so that $(\varepsilon + \eta)/2 = \eta\beta$. If $\eta\beta$ is an algebraic integer, so is $\beta = \eta^{-1}(\eta\beta)$, by @thm:bpq-ring. The number $\beta$ is the average of the $n$th roots $1$ and $\xi$, with the companions $\beta_j = (1 + \xi^j)/2$. Since $\xi = 2\beta - 1$,
$$ \beta_j = \frac{1 + (2\beta - 1)^j}{2} = \frac{1 + (-1)^j}{2} + \sum_{i=1}^j \binom{j}{i}2^{i-1}(-1)^{j-i}\beta^i . $$
The first term is $0$ or $1$, so $\beta_j \in \mathbb{Z}[\beta]$. Each element of $\mathbb{Z}[\beta]$ is an algebraic integer by @thm:bpq-ring. By @lem:bpq-average, $\beta = 0$ or $|\beta| = 1$. If $\beta = 0$, then $\xi = -1$. If $|1 + \xi| = 2$, then $\xi = 1$. So $\eta = \pm\varepsilon$.
:::

::: solution exr:bpq-frobenius-count
Let $h \in H$ and $x \in N$, both other than $1$, with $hx = xh$. Then $h = xhx^{-1} \in H \cap xHx^{-1}$. Since $N \cap H = 1$, $x \notin H$, so $H \cap xHx^{-1} = 1$, which is false. By @thm:bpq-frobenius-kernel, $N$ is normal, so $H$ acts on $N \setminus \{1\}$ by conjugation. The stabilizer of each point is $1$, so each orbit has $|H|$ elements, and $|H|$ divides $|N| - 1$. For $S_3$, $A_4$ and $F_{20}$, the pairs $(|H|, |N| - 1)$ are $(2, 2)$, $(3, 3)$ and $(4, 4)$.
:::

::: solution exr:bpq-compute
The tests `TestS5` and `TestGL2F3` in `examples/A8/algint/algint_test.go` do this with `Central` and `ClassLemma`. For $S_5$, on the classes of the types $1^5$, $2\,1^3$, $3\,1^2$, $2^2\,1$, $4\,1$, $3\,2$ and $5$, of sizes $1, 10, 20, 15, 30, 20, 24$, the rows of $\omega$ for the degrees $1, 1, 4, 4, 5, 5, 6$ are
$$ \begin{gathered} 1, 10, 20, 15, 30, 20, 24; \quad 1, -10, 20, 15, -30, -20, 24; \\ 1, 5, 5, 0, 0, -5, -6; \quad 1, -5, 5, 0, 0, 5, -6; \quad 1, 2, -4, 3, -6, 4, 0; \\ 1, -2, -4, 3, 6, -4, 0; \quad 1, 0, 0, -5, 0, 0, 4 . \end{gathered} $$
All are integers. The cells are the degree $4$ at the class $2^2\,1$ of size $15$, twice, and the degree $5$ at the class $5$ of size $24$, twice, and each holds $0$. The last row gives $\omega = 24 \cdot 1/6 = 4$ on the $5$-cycles.

For $\mathrm{GL}_2(\mathbb{F}_3)$, with the classes of sizes $1, 1, 6, 8, 8, 12, 6, 6$ of the elements of orders $1, 2, 4, 3, 6, 2, 8, 8$, the faithful characters of degree $2$ give $\omega = 1, -1, 0, -4, 4, 0, \pm 3i\sqrt 2, \mp 3i\sqrt 2$, and the other values are integers. The four cells are the two characters of degree $3$ at the two classes of size $8$, and each holds $0$.
:::

::: solution exr:bpq-lean
```lean
import Mathlib.RepresentationTheory.Character

example {k G V : Type*} [Field k] [Group G] [Finite G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) (g h : G) :
    IsIntegral ℤ (ρ.character g * ρ.character h + ρ.character (g * h)) :=
  ((ρ.isIntegral_character g).mul (ρ.isIntegral_character h)).add
    (ρ.isIntegral_character (g * h))
```
The lemma `Representation.isIntegral_character` gives that each value is integral over $\mathbb{Z}$, for any field $k$ and any finite group. Then `IsIntegral.mul` and `IsIntegral.add` close the set of integral elements under products and sums.
:::

::: solution exr:bpq-kronecker
Let $s$ be the number of $j$ prime to $n$, and let $\alpha_j = c(\zeta^j)$. For $m \ge 1$, the number $\alpha^m = c(\zeta)^m$ has the companions $\alpha_j^m$ with respect to the polynomial $c(x)^m$. As in the proof of @lem:bpq-average, the polynomial $P_m(x) = \prod_j (x - \alpha_j^m)$ has rational coefficients by @lem:bpq-galois-average. They are algebraic integers by @thm:bpq-ring, so they are integers. The coefficient of $x^{s-k}$ is a sum of $\binom{s}{k}$ products of numbers of absolute value at most $1$, so its absolute value is at most $\binom{s}{k}$. So only finitely many polynomials $P_m$ occur, and their roots form a finite set $R$. Each $\alpha^m$ lies in $R$, so $\alpha^m = \alpha^{m'}$ for some $m < m'$. Since $\alpha \ne 0$, $\alpha^{m' - m} = 1$.
:::

::: solution exr:bpq-class-center
Let $\rho$ have the character $\chi$. By @thm:bpq-class-lemma, $|\chi(g)| = \chi(1)$, so $\rho(g) = cI$ by @prop:chor-basic, part 4. For each $h \in G$, $\rho(ghg^{-1}h^{-1}) = cI\rho(h)c^{-1}I\rho(h)^{-1} = I$. So $ghg^{-1}h^{-1} \in K$, and $gK$ commutes with each $hK$.

Let $G$ be simple and not abelian, with $\chi \ne 1$. Then $K$ is a normal subgroup other than $G$, so $K = 1$. If $\chi(g) \ne 0$, then $g$ lies in $Z(G)$, a normal subgroup other than $G$, so $g = 1$. In $A_5$ the five cells of @fig:bpq-a5-check hold $0$, as this predicts.
:::

::: solution exr:bpq-minimal-normal
By @thm:bpq-burnside, $G$ is solvable, and so is $N$ by A3, @thm:solv-closure. Conjugation by $x \in G$ maps $N$ onto $N$ and commutators to commutators, so it maps $N'$ onto $N'$, and $N'$ is normal in $G$. Since $N \ne 1$ is solvable, $N' \ne N$. By minimality, $N' = 1$, so $N$ is abelian.

Let $r \in \{p, q\}$ divide $|N|$. The elements of $N$ whose order is a power of $r$ form a subgroup, since $N$ is abelian. Conjugation by $G$ maps it to itself, and it is not $1$ by Cauchy's theorem. So it is $N$, and $N$ is an $r$-group. In the same way the elements $x \in N$ with $x^r = 1$ form a normal subgroup of $G$ other than $1$, so they fill $N$, and each element other than $1$ has the order $r$.
:::

::: solution exr:bpq-frobenius-abelian
Since $H$ is abelian, each $\psi \in \operatorname{Irr}(H)$ is linear (@thm:rgal-abelian-degree-one), so $\theta_\psi(1) = 1$. For $\psi, \psi'$, both $\theta_\psi\theta_{\psi'}$ and $\theta_{\psi\psi'}$ are $1$ on $N$ and take the value $\psi(h)\psi'(h)$ at each conjugate of $h \in H$, $h \ne 1$. Each element lies in $N$ or in a conjugate of $H$, so the two functions agree. The restriction of $\theta_\psi$ to $H$ is $\psi$, so $\psi \mapsto \theta_\psi$ is one to one. Since $G = NH$ and $N \cap H = 1$, the map $h \mapsto hN$ from $H$ to $G/N$ is onto with the kernel $1$, so $G/N \cong H$. For $F_{20}$ and $\psi_k(x \mapsto 2x) = i^k$, on the classes of $1$, $x + 1$, $4x$, $2x$ and $3x$,
$$ \theta_{\psi_k} = 1, 1, (-1)^k, i^k, (-i)^k \qquad (k = 0, 1, 2, 3), $$
the four linear characters of Chapter 5.
:::

::: solution exr:bpq-tate
Let $\rho_m(g_1, \dots, g_m) = \rho(g_1) \otimes \dots \otimes \rho(g_m)$. Its character is $\chi(g_1)\cdots\chi(g_m)$, which is irreducible by @prop:ctab-direct-product and induction on $m$. By @cor:rgal-center-scalar, each $z \in Z$ acts as $\lambda(z)I$, with $\lambda(zz') = \lambda(z)\lambda(z')$. For $(z_1, \dots, z_m)$ in the subgroup $D$ with $z_1 \cdots z_m = 1$,
$$ \rho_m(z_1, \dots, z_m) = \lambda(z_1)\cdots\lambda(z_m)I = \lambda(z_1 \cdots z_m)I = I . $$
The subgroup $D$ is central, so it is normal, and $\rho_m$ defines a representation of $G^m/D$ with the same image. It is irreducible, since it has the same invariant subspaces. Its degree is $d^m$, and $|G^m/D| = |G|^m/|Z|^{m-1} = [G : Z]^m|Z|$. By @thm:bpq-degree-divides, $d^m$ divides $[G : Z]^m|Z|$.

Let $t = [G : Z]$ and write $t/d = u/v$ in lowest terms. Then $[G : Z]^m|Z|/d^m = (u/v)^m|Z|$ is an integer for each $m$, so $v^m$ divides $|Z|$ for each $m$. So $v = 1$, and $d$ divides $t$.
:::

::: solution exr:bpq-matsuyama
1. A proper subgroup has an order $p^{a'}q^{b'} < |G|$, so it is solvable. If $1 \ne N \ne G$ were normal, $N$ and $G/N$ would be solvable for the same reason, and so would $G$ by A3, @thm:solv-closure. So $G$ is simple, and $G \ne 1$. An abelian group is solvable, so $G$ is not abelian. If $a = 0$, then $Z(G) \ne 1$ by A3, @prop:act-p-group-center, so $Z(G) = G$ and $G$ is abelian, which is false. So $a \ge 1$, and $b \ge 1$ in the same way.
2. By Lagrange's theorem $P \cap Q = 1$. If $xy = x'y'$ with $x, x' \in P$ and $y, y' \in Q$, then $x'^{-1}x = y'y^{-1} \in P \cap Q$, so $x = x'$ and $y = y'$. So $PQ$ has $|P||Q| = |G|$ elements.
3. Since $Q \le C_G(g)$, $|C| = [G : C_G(g)]$ divides $p^a$. If $|C| = 1$, then $Z(G) \ne 1$, so $Z(G) = G$, which is false. So $|C| = p^k$ with $k \ge 1$. Each $y \in G$ is $xq$ with $x \in P$ and $q \in Q$ by part 2, and $ygy^{-1} = xqgq^{-1}x^{-1} = xgx^{-1}$. So $C = \{xgx^{-1} : x \in P\}$.
4. The subgroup generated by $C$ is normal and is not $1$, so it is $G$. By part 3 its generators are the $xgx^{-1}$ with $x \in P$. Since $|C| > 1$, $C_G(g) \ne G$, so it is solvable by part 1, and it contains $Q$.
:::
