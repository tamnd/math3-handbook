---
title: Solutions
---

## Check yourself

::: answer chk:nsol-opening
1. With $a = E_{11} + E_{23}$ and $b = E_{12} + E_{33}$, $ab = E_{12} + E_{23}$ and $ba = E_{13}$. So $[a, b] = E_{12} - E_{13} + E_{23}$, with diagonal $0$.
2. $[N_1, N_2] \subseteq N_3 = kE_{14}$, and $[E_{12}, E_{24}] = E_{14}$. So $[N_1, N_2] = kE_{14}$, with basis $E_{14}$.
3. Yes. For $b \in \mathfrak{b}_3$, $bE_{13} = b_{11}E_{13}$ and $E_{13}b = b_{33}E_{13}$, so $[b, E_{13}] = (b_{11} - b_{33})E_{13}$.
:::

::: answer chk:nsol-solvable
1. The line $kx$ is not an ideal, since $[y, x] = -y \notin kx$. The line $ky$ is an ideal, since $[x, y] = y$ and $[y, y] = 0$.
2. Part 1, since an ideal is a subalgebra.
3. Both algebras are solvable, so $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$ and $\operatorname{Rad} \mathfrak{n}_3 = \mathfrak{n}_3$.
:::

::: answer chk:nsol-nilpotent
1. $L^1 = ky$ and $L^2 = [L, ky] = ky$, since $[x, y] = y$. The series stays at $ky$, so $L$ is not nilpotent.
2. No, when the characteristic is not $2$. Then $[E_{11} - E_{22}, E_{12}] = 2E_{12}$, so $(\operatorname{ad}(E_{11} - E_{22}))^j E_{12} = 2^j E_{12} \ne 0$ for all $j$. In characteristic $2$, $E_{11} - E_{22} = E_{11} + E_{22}$ is the identity, so $\operatorname{ad}(E_{11} - E_{22}) = 0$ and the element is ad-nilpotent.
3. The identity $I$, or any nonzero scalar matrix: $\operatorname{ad} I = 0$, but $I^j = I \ne 0$.
:::

::: answer chk:nsol-engel
1. No. $[E_{12}, E_{23}] = E_{13}$ is not in the span.
2. By @cor:nsol-strict-triangular, $L \subseteq \mathfrak{n}_2$ in a suitable basis, and $\dim \mathfrak{n}_2 = 1$.
3. Yes. $\mathfrak{n}_3^2 = [\mathfrak{n}_3, [\mathfrak{n}_3, \mathfrak{n}_3]] = 0$, so $(\operatorname{ad} x)^2 y = [x, [x, y]] = 0$ for all $x$ and $y$.
:::

::: answer chk:nsol-lie
1. The nonzero multiples of $e_1$. If $v = (v_1, v_2)$ is an eigenvector of $E_{12}$, then $E_{12}v = v_2 e_1$ is a multiple of $v$, which forces $v_2 = 0$. Every element of $\mathfrak{b}_2$ maps $e_1$ to a multiple of $e_1$.
2. $U$ is invariant under $a$ and under $x$, so $[a, x]|_U$ is the commutator of $a|_U$ and $x|_U$. The trace of a commutator is $0$.
3. No. $[\mathfrak{gl}_2, \mathfrak{gl}_2] = \mathfrak{sl}_2$, which is not solvable and so not nilpotent. The corollary needs $L$ solvable, and $\mathfrak{gl}_2$ is not.
:::

::: answer chk:nsol-limits
1. $x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $y = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$. Then $yx = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ and $xy = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, so $[y, x] = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, which is $x$ modulo $2$.
2. No. A common eigenvector would be an eigenvector of $J$, and $J$ has none in $\mathbb{R}^2$.
3. $(e + f)^2 = I$, so $e + f$ is not nilpotent. It has the eigenvalues $1$ and $-1$, so it is conjugate to $h$, and $\operatorname{ad}(e + f)$ has the eigenvalues $2, 0, -2$. So it is not ad-nilpotent.
:::

::: answer chk:nsol-low-dimension
1. In item 4, with $\mu = 1$. There $\operatorname{ad} x$ is the identity on $D$.
2. $Z(L_\mu) = 0$. If $u = ax + by + cz$ is central, then $[x, u] = by + \mu cz = 0$ gives $b = c = 0$, and $[u, y] = ay = 0$ gives $a = 0$.
3. The abelian algebra and the Heisenberg algebra. The others have a lower central series that stops at $[L, L] \ne 0$.
:::

::: answer chk:nsol-semisimple
1. No. $L_\mu$ is solvable, since $[L_\mu, L_\mu]$ is abelian. So $\operatorname{Rad} L_\mu = L_\mu$.
2. $\operatorname{Rad} L = \mathbb{C}z$. The line $\mathbb{C}z$ is an abelian ideal, and the image of $\operatorname{Rad} L$ in $L/\mathbb{C}z \cong \mathfrak{sl}_2$ is a solvable ideal, so it is $0$.
3. $Z(L)$ is an abelian ideal of $L$, so it is $0$ by @prop:nsol-no-abelian.
:::

::: solution exr:nsol-derived-b3
The algebra $\mathfrak{b}_3$ has the basis $E_{11}, E_{22}, E_{33}, E_{12}, E_{13}, E_{23}$. Every bracket has diagonal $0$, so $\mathfrak{b}_3^{(1)} \subseteq \mathfrak{n}_3$. Also $[E_{11}, E_{12}] = E_{12}$, $[E_{11}, E_{13}] = E_{13}$ and $[E_{22}, E_{23}] = E_{23}$, so $\mathfrak{b}_3^{(1)} = \mathfrak{n}_3$, with basis $E_{12}, E_{13}, E_{23}$. In $\mathfrak{n}_3$ the only nonzero bracket of basis vectors is $[E_{12}, E_{23}] = E_{13}$, so $\mathfrak{b}_3^{(2)} = kE_{13}$. Then $\mathfrak{b}_3^{(3)} = [kE_{13}, kE_{13}] = 0$. The dimensions are $6, 3, 1, 0$. The terms $kE_{13}$ and $0$ are abelian. The terms $\mathfrak{b}_3$ and $\mathfrak{n}_3$ are not.
:::

::: solution exr:nsol-lower-central-n4
By the rule of levels, $\mathfrak{n}_4^i \subseteq N_{i+1}$. The term $\mathfrak{n}_4^0 = N_1$ has the basis $E_{12}, E_{13}, E_{14}, E_{23}, E_{24}, E_{34}$. Since $E_{13} = [E_{12}, E_{23}]$, $E_{24} = [E_{23}, E_{34}]$ and $E_{14} = [E_{12}, E_{24}]$, we get $\mathfrak{n}_4^1 = N_2$, with basis $E_{13}, E_{14}, E_{24}$. Next $E_{14} = [E_{12}, E_{24}]$ lies in $[N_1, N_2]$, so $\mathfrak{n}_4^2 = N_3 = kE_{14}$. Finally $\mathfrak{n}_4^3 \subseteq N_4 = 0$. The dimensions are $6, 3, 1, 0$.

The derived series starts in the same way, with $\mathfrak{n}_4^{(1)} = N_2$. But $\mathfrak{n}_4^{(2)} = [N_2, N_2] \subseteq N_4 = 0$. So the derived series has the dimensions $6, 3, 0$ and is shorter.
:::

::: solution exr:nsol-b2
1. $[\mathfrak{b}_2, \mathfrak{b}_2] = kE_{12}$, since every bracket has diagonal $0$ and $[E_{11}, E_{12}] = E_{12}$. Then $L^{(2)} = 0$, so the derived series has the dimensions $3, 1, 0$, and $L$ is solvable. For the lower central series, $L^1 = kE_{12}$ and $L^2 = [L, kE_{12}]$ contains $[E_{11}, E_{12}] = E_{12}$. So $L^i = kE_{12}$ for all $i \ge 1$, the dimensions are $3, 1, 1, \dots$, and $L$ is not nilpotent.
2. $\operatorname{ad} E_{11}$ maps $E_{11} \mapsto 0$, $E_{12} \mapsto E_{12}$ and $E_{22} \mapsto 0$. Its matrix is $\operatorname{diag}(0, 1, 0)$, with the eigenvalue $1$. So $E_{11}$ is not ad-nilpotent. This agrees with @thm:nsol-engel: since $L$ is not nilpotent, some element is not ad-nilpotent, and $E_{11}$ is one.
:::

::: solution exr:nsol-ad-h
From $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$, the matrices in the basis $e, h, f$ are

$$
\operatorname{ad} e = \begin{pmatrix} 0 & -2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}, \quad \operatorname{ad} h = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{pmatrix}, \quad \operatorname{ad} f = \begin{pmatrix} 0 & 0 & 0 \\ -1 & 0 & 0 \\ 0 & 2 & 0 \end{pmatrix}.
$$

The maps $\operatorname{ad} e$ and $\operatorname{ad} f$ are strictly triangular, so they are nilpotent, with $(\operatorname{ad} e)^3 = (\operatorname{ad} f)^3 = 0$. For example $f \mapsto h \mapsto -2e \mapsto 0$. The map $\operatorname{ad} h$ has the eigenvalue $2 \ne 0$, so $h$ is not ad-nilpotent. By @thm:nsol-engel, $\mathfrak{sl}_2$ is not nilpotent.
:::

::: solution exr:nsol-solvable-closed
1. $K^0 = K \subseteq L = L^0$, and if $K^i \subseteq L^i$, then $K^{i+1} = [K, K^i] \subseteq [L, L^i] = L^{i+1}$. For a homomorphism $\pi$, $\pi([A, B]) = [\pi A, \pi B]$ for subspaces $A$ and $B$, so by induction $\pi(L^{i+1}) = [\pi L, \pi(L^i)] = [\pi L, (\pi L)^i] = (\pi L)^{i+1}$. If $L^n = 0$, then $K^n = 0$ and $(\pi L)^n = 0$. A quotient $L/I$ is the image of the map $L \to L/I$.
2. $J = kE_{12}$ is abelian, so nilpotent. In $\mathfrak{b}_2/J$ every bracket lies in $J$, so the quotient is abelian of dimension $2$ and nilpotent. But $\mathfrak{b}_2$ is not nilpotent, by @exr:nsol-b2.
3. $Z(\mathfrak{b}_2) = kI$, by @exr:nsol-center. Every subspace of $Z(L)$ is an ideal, so the ideals are $0$ and $kI$. The quotient $L/0 = \mathfrak{b}_2$ is not nilpotent. In $L/kI$ the classes $\bar{E}_{11}$ and $\bar{E}_{12}$ form a basis, and $[\bar{E}_{11}, \bar{E}_{12}] = \bar{E}_{12} \ne 0$. So $L/kI$ is the algebra with $[x, y] = y$, which is not nilpotent. This agrees with @prop:nsol-center, part 2: if $L/kI$ were nilpotent, then $L/Z(L)$ would be nilpotent, and so would $L$.
:::

::: solution exr:nsol-center
1. Let $z \in Z(\mathfrak{n}_n)$. The matrix $zE_{i,i+1}$ has column $i$ of $z$ in column $i + 1$ and $0$ elsewhere. The matrix $E_{i,i+1}z$ has row $i + 1$ of $z$ in row $i$ and $0$ elsewhere. Compare the entries $(r, i+1)$ with $r \ne i$: $z_{ri} = 0$. The entry $(i, i+1)$ gives $z_{ii} = z_{i+1,i+1}$, and both are $0$. So columns $1$ to $n - 1$ of $z$ are $0$. In the same way, comparing row $i$ gives that rows $2$ to $n$ are $0$. So $z \in kE_{1n}$. Conversely $E_{ij}E_{1n} = 0$ and $E_{1n}E_{ij} = 0$ for $i < j$, since $j \ne 1$ and $i \ne n$.
2. Let $z \in Z(\mathfrak{b}_n)$. For $j \ne i$, the entry $(i, j)$ of $[E_{ii}, z]$ is $z_{ij}$, so $z$ is diagonal. Then $[z, E_{i,i+1}] = (z_{ii} - z_{i+1,i+1})E_{i,i+1} = 0$, so all diagonal entries are equal and $z \in kI$. The scalar matrices are central.
3. $\mathfrak{b}_2$ has $Z(\mathfrak{b}_2) = kI \ne 0$ and is not nilpotent.
4. By the rule of levels and @ex:nsol-nilpotent-examples, $\mathfrak{n}_n^i \subseteq N_{i+1}$. For the converse use induction on $i$, from $\mathfrak{n}_n^0 = N_1$. If $\mathfrak{n}_n^i = N_{i+1}$, a unit $E_{ab}$ of level at least $i + 2$ is $[E_{a,a+1}, E_{a+1,b}]$ with $E_{a+1,b} \in N_{i+1}$. So $N_{i+2} \subseteq \mathfrak{n}_n^{i+1}$, and $\mathfrak{n}_n^i = N_{i+1}$ for all $i$. The last nonzero term is $N_{n-1} = kE_{1n} = Z(\mathfrak{n}_n)$. In $L = \mathfrak{n}_3 \oplus kc$ with $c$ central, $L^1 = kE_{13}$ and $L^2 = 0$. The last nonzero term is $kE_{13}$, but $Z(L)$ is the span of $E_{13}$ and $c$.
:::

::: solution exr:nsol-ad-of-nilpotent
1. The proof of @lem:nsol-ad-of-nilpotent gives

$$
(\operatorname{ad} x)^j y = \sum_{i=0}^{j} (-1)^{j-i} \binom{j}{i} x^i y x^{j-i}.
$$

Here $x^2 = E_{13}$ and $x^3 = 0$. For $j = 4$ the only term with $i \le 2$ and $4 - i \le 2$ is $i = 2$. It gives $\binom{4}{2} x^2 E_{31} x^2 = 6E_{13}E_{31}E_{13} = 6E_{13}$. So $(\operatorname{ad} x)^4 \ne 0$, while $(\operatorname{ad} x)^5 = 0$ by the lemma with $n = 3$.

2. Now $x^{n-1} = E_{1n}$ and $x^n = 0$. For $j = 2n - 2$, the only term with $i \le n - 1$ and $j - i \le n - 1$ is $i = n - 1$, with the sign $(-1)^{n-1}$. It gives $(-1)^{n-1}\binom{2n-2}{n-1} E_{1n}E_{n1}E_{1n} = (-1)^{n-1}\binom{2n-2}{n-1} E_{1n}$. For $n = 2, 3, 4, 5$ the coefficients are $-2, 6, -20, 70$. So $(\operatorname{ad} x)^{2n-2} \ne 0$ over $\mathbb{Q}$.
:::

::: solution exr:nsol-sl2-nilpotent-basis
1. There are $n(n-1)$ matrices $E_{ij}$ with $i \ne j$ and $n - 1$ matrices $u_i = h_i + E_{i,i+1} - E_{i+1,i}$, so $n^2 - 1 = \dim \mathfrak{sl}_n$ in all. They are independent. In a relation, the diagonal part is a combination of the independent $h_i$, so the coefficients of the $u_i$ are $0$. Then those of the $E_{ij}$ are $0$. Each $E_{ij}$ with $i \ne j$ has square $0$. The matrix $u_i$ is the block $\begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$ in rows and columns $i$ and $i + 1$, and this block has square $0$.
2. The span of $E_{12}$, $E_{21}$ and $h_1$ is a copy of $\mathfrak{sl}_2$, which is not solvable. By @prop:nsol-solvable-closed, $\mathfrak{sl}_n$ is not solvable, so it is not nilpotent by @prop:nsol-nilpotent-solvable. The element $h_1$ has $[h_1, E_{12}] = 2E_{12}$, so it is not ad-nilpotent.
3. A nilpotent matrix has characteristic polynomial $t^n$, so its trace is $0$. So all nilpotent matrices lie in $\mathfrak{sl}_n \ne \mathfrak{gl}_n$, and they do not span $\mathfrak{gl}_n$.
:::

::: solution exr:nsol-irreducible-one
1. A module of dimension $1$ is a homomorphism $\rho \colon L \to \mathfrak{gl}_1 = \mathbb{C}$, and $\mathfrak{gl}_1$ is abelian. So $\rho(E_{12}) = \rho([E_{11}, E_{12}]) = [\rho(E_{11}), \rho(E_{12})] = 0$. Conversely, given $(a, b)$, let $\rho(E_{11}) = a$, $\rho(E_{22}) = b$ and $\rho(E_{12}) = 0$. The brackets $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{12}] = -E_{12}$ and $[E_{11}, E_{22}] = 0$ all map to $0 = 0$, so $\rho$ is a homomorphism.
2. $\mathfrak{b}_2$ is solvable, so by @cor:nsol-irreducible-one each irreducible module of finite dimension has dimension $1$, and part 1 describes it.
3. The line $\mathbb{C}e_1$ is a submodule, so $\mathbb{C}^2$ is not irreducible. A submodule of dimension $1$ is a line of common eigenvectors, and by @chk:nsol-lie the only one is $\mathbb{C}e_1$. So $\mathbb{C}^2$ is not a sum of two such lines.
:::

::: solution exr:nsol-dim-three-series
In the order of @prop:nsol-dim-three, with $\mu \ne 0$:

| Algebra | Derived series | Lower central series | $\dim Z(L)$ |
| --- | --- | --- | --- |
| abelian | 3, 0 | 3, 0 | 3 |
| Heisenberg | 3, 1, 0 | 3, 1, 0 | 1 |
| $[x, y] = y$ plus a line | 3, 1, 0 | 3, 1, 1 | 1 |
| $L_\mu$ | 3, 2, 0 | 3, 2, 2 | 0 |
| Jordan block | 3, 2, 0 | 3, 2, 2 | 0 |
| $\mathfrak{sl}_2$ | 3, 3 | 3, 3 | 0 |

For $L_\mu$ and the Jordan algebra, $L^2 = [L, D] = \operatorname{ad} x(D) = D$, since $\operatorname{ad} x|_D$ is invertible. All but $\mathfrak{sl}_2$ are solvable. Only the abelian algebra and the Heisenberg algebra are nilpotent. The test `TestDimThree` checks these numbers, with $\mu = 3$.
:::

::: solution exr:nsol-compute-series
The functions give the following lists.

| $n$ | derived series of $\mathfrak{b}_n$ | lower central series of $\mathfrak{n}_n$ | derived series of $\mathfrak{n}_n$ |
| --- | --- | --- | --- |
| 3 | 6, 3, 1, 0 | 3, 1, 0 | 3, 1, 0 |
| 4 | 10, 6, 3, 0 | 6, 3, 1, 0 | 6, 3, 0 |
| 5 | 15, 10, 6, 1, 0 | 10, 6, 3, 1, 0 | 10, 6, 1, 0 |
| 6 | 21, 15, 10, 3, 0 | 15, 10, 6, 3, 1, 0 | 15, 10, 3, 0 |

The lower central series of $\mathfrak{b}_n$ stops at $\mathfrak{n}_n$, with the dimensions $6, 3, 3$, then $10, 6, 6$, then $15, 10, 10$, then $21, 15, 15$. The derived length of $\mathfrak{n}_n$ is smaller than its lower central length for $n = 4, 5, 6$. For $n = 3$ both are $2$.
:::

::: solution exr:nsol-lean
```lean
import Mathlib

example (K L : Type*) [Field K] [LieRing L] [LieAlgebra K L] [FiniteDimensional K L]
    (h : ∀ x : L, IsNilpotent (LieAlgebra.ad K L x)) : LieRing.IsNilpotent L := by
  exact (LieAlgebra.isNilpotent_iff_forall (R := K)).mpr h
```

The name `LieAlgebra.isNilpotent_iff_forall` is @thm:nsol-engel in Mathlib. The argument `(R := K)` names the field, which Lean cannot find from the goal.
:::

::: solution exr:nsol-engel-common
1. For $a \in K$, $\operatorname{ad} a$ maps $L$ into $L$ and $K$ into $K$, so it acts on $L/K \ne 0$. By @lem:nsol-ad-of-nilpotent, $\operatorname{ad} a$ is nilpotent on $\mathfrak{gl}(V)$, so it is nilpotent on $L/K$. The image of $K$ in $\mathfrak{gl}(L/K)$ is a Lie algebra of nilpotent maps of dimension at most $\dim K < \dim L$. By induction it kills some nonzero class $y + K$. So $y \notin K$ and $[a, y] \in K$ for all $a \in K$.
2. If $L \ne 0$, take $K_1 = kx$ for some $x \ne 0$. If $K_i \ne L$, part 1 gives $y \notin K_i$ with $[y, K_i] \subseteq K_i$. Then $K_{i+1} = K_i + ky$ is closed under brackets, and $K_i$ is an ideal of it. The dimension goes up by $1$ at each step, so the chain reaches $L$.
3. If $L = 0$, every nonzero vector works. Otherwise $W_0 = V \ne 0$. Let $W_i \ne 0$ and $K_{i+1} = K_i + ky$. For $w \in W_i$ and $a \in K_i$, $a(yw) = y(aw) - [y, a]w = 0$, since $[y, a] \in K_i$. So $y$ maps $W_i$ into $W_i$. It is nilpotent there, so it kills some $w \ne 0$ in $W_i$. This $w$ is killed by $K_i$ and by $y$, so $w \in W_{i+1}$. At the end $W_m \ne 0$, and every nonzero vector of $W_m$ is killed by $L$.
:::

::: solution exr:nsol-invariance
1. The proof of @lem:nsol-invariance uses the characteristic only in its last line. There $m = \dim U \le n < p$ and $m \ge 1$, so $m \ne 0$ in $k$, and $m\lambda([a, x]) = 0$ still gives $\lambda([a, x]) = 0$.
2. The proof of @thm:nsol-lie uses three facts. A solvable $L \ne 0$ has an ideal $K$ of codimension $1$, which holds over every field. The lemma holds by part 1, since every subalgebra acts on the same $V$. And every map of a space $W \ne 0$ has an eigenvector, since $k$ is algebraically closed. So the same induction works.
3. Over the algebraic closure of $\mathbb{F}_p$, @prop:nsol-char-p gives a solvable subalgebra of $\mathfrak{gl}(V)$ with $\dim V = p$ and no common eigenvector.
:::

::: solution exr:nsol-char-p
1. Here $x e_i = e_{i+1}$ with indices modulo $5$, so $x^5 = 1$. An eigenvalue $c$ of $x$ has $c^5 = 1$, and $c^5 - 1 = (c - 1)^5$ in $\mathbb{F}_5$, so $c = 1$. The vector $v = \sum v_i e_i$ has $xv = \sum v_{i-1} e_i$. So $xv = v$ means $v_0 = v_1 = \dots = v_4$, and the eigenvectors of $x$ are the nonzero multiples of $u = e_0 + e_1 + e_2 + e_3 + e_4$. The eigenvalues $0, 1, 2, 3, 4$ of $y$ are distinct, so the eigenvectors of $y$ are the nonzero multiples of the five vectors $e_i$. The vector $u$ has five nonzero coordinates, so it is not a multiple of any $e_i$, and no eigenvector is common. The Go function `CommonEigenvectorsMod` finds the same lines.
2. Let $W \ne 0$ be a submodule. It is invariant under $y$, and $y$ is diagonal with distinct eigenvalues, so $W$ is spanned by the $e_i$ that it contains. So some $e_i \in W$. Then $x$ gives $e_{i+1}, e_{i+2}, \dots$, all indices taken modulo $p$, so $W = k^p$. The module is irreducible of dimension $p > 1$, although $L$ is solvable.
3. Since $\operatorname{ad} y$ is a derivation, $[y, x^j] = [y, x]x^{j-1} + x[y, x^{j-1}] = x^j + (j - 1)x^j = jx^j$ by induction. A commutator has trace $0$, so $j\operatorname{tr}(x^j) = 0$ and $\operatorname{tr}(x^j) = 0$ for $j \ge 1$. So the power sums of the eigenvalues of $x$ are $0$. By Newton's identities all coefficients of the characteristic polynomial except the leading one are $0$, so it is $t^n$ and $x$ is nilpotent. In characteristic $p$ the argument fails twice: $j\operatorname{tr}(x^j) = 0$ says nothing for $j = p$, and Newton's identities divide by the integers up to $n$. Indeed the shift of $k^p$ has $\operatorname{tr}(x^j) = 0$ for every $j \ge 1$, since $x^j$ moves every $e_i$ when $p$ does not divide $j$, and $x^j = 1$ with trace $p = 0$ otherwise. But it is not nilpotent.
:::

::: solution exr:nsol-no-abelian
1. A nilpotent ideal is solvable, so it lies in $\operatorname{Rad} L$. So if $L$ is semisimple, its only nilpotent ideal is $0$. Conversely, an abelian ideal is nilpotent. If there is no nonzero nilpotent ideal, there is no nonzero abelian ideal, and $L$ is semisimple by @prop:nsol-no-abelian.
2. $[b, E_{12}] \in kE_{12}$ and $[b, I] = 0$ for $b \in \mathfrak{b}_2$, so $N$ is an ideal, and it is abelian, so nilpotent. Let $J$ be a nilpotent ideal. If $E_{12} \notin J$, then $[\mathfrak{b}_2, J] \subseteq J \cap kE_{12} = 0$, so $J \subseteq Z(\mathfrak{b}_2) = kI \subseteq N$. If $E_{12} \in J$ and $J \ne kE_{12}$, then $J \ne \mathfrak{b}_2$, since $\mathfrak{b}_2$ is not nilpotent. So $J$ is spanned by $E_{12}$ and some $v = aE_{11} + bE_{22}$. Then $[v, E_{12}] = (a - b)E_{12}$. If $a \ne b$, $J$ is the algebra with $[x, y] = y$, which is not nilpotent. So $a = b$ and $J = N$. Here $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$ is larger than $N$.
:::

::: solution exr:nsol-weakly-closed
For a subset $S \subseteq W$, $S^*$ is an associative algebra without identity. For $a \in W$, $\{a\}^*$ is the span of the powers of $a$, which is nilpotent. Among the subsets $S$ of $W$ with $S^*$ nilpotent, choose one with $A = S^*$ of largest dimension. Let $A^N = 0$. If $W \subseteq A$, then $W^* = A$ and we are done. So suppose that some $b_0 \in W$ is not in $A$, and let $S_0 = W \cap A$. Then $S_0^* = A$.

Step 1. We find $b \in W$ with $b \notin A$ and $ba + \gamma ab \in A$ for every $a \in S_0$, with $\gamma = \gamma(b, a)$. If $b_0$ fails, choose $a_1 \in S_0$ with $b_1 = b_0 a_1 + \gamma_1 a_1 b_0 \notin A$. Then $b_1 \in W$, since $W$ is weakly closed. Repeat with $b_1$. By induction, $b_j$ lies in the sum of the spaces $A^i b_0 A^{j - i}$, where $A^0 b_0 A^j$ means $b_0 A^j$. For $j \ge 2N - 1$, each term has $i \ge N$ or $j - i \ge N$, so $b_j = 0 \in A$. So the process stops at some $b = b_j \notin A$ with the property.

Step 2. Then $bA \subseteq Ab + A$. Indeed $A$ is spanned by products $a_1 \cdots a_r$ with $a_i \in S_0$, and $ba_1 = -\gamma a_1 b + c$ with $c \in A$. By induction on $r$, $ba_1 \cdots a_r = -\gamma a_1 (b a_2 \cdots a_r) + c a_2 \cdots a_r \in Ab + A$. It follows that $bA^i \subseteq A^i b + A^i$ for all $i \ge 1$.

Step 3. Let $V_i = A^i V$, with $V_0 = V$. Then $V = V_0 \supseteq V_1 \supseteq \dots \supseteq V_N = 0$, $A$ maps $V_i$ into $V_{i+1}$, and $bV_i \subseteq A^i bV + A^i V \subseteq V_i$ by step 2. Between $V_{i+1}$ and $V_i$, put the spaces $V_{i+1} + b^j V_i$ for $j = 0, 1, 2, \dots$. Since $b$ is nilpotent, they go down from $V_i$ to $V_{i+1}$. We get a chain of subspaces from $V$ to $0$, and each element of $S_0 \cup \{b\}$ maps each space of the chain into the next one. If the chain has $M$ steps, every product of $M$ such elements is $0$. So $(S_0 \cup \{b\})^*$ is nilpotent. It contains $A$ and $b \notin A$, so it is larger than $A$. This contradicts the choice of $A$. So $W \subseteq A$ and $W^*$ is nilpotent.

For @thm:nsol-engel-common, let $W = L \subseteq \mathfrak{gl}(V)$, a set of nilpotent maps with $ab - ba \in L$, so $\gamma = -1$ works. Let $A = W^*$ and let $i$ be largest with $A^i V \ne 0$. Then $A$ kills $A^i V$. For @thm:nsol-engel, take $W = \operatorname{ad} L$. Then $(W^*)^N = 0$ gives $\operatorname{ad} x_1 \cdots \operatorname{ad} x_N = 0$ for all $x_i \in L$, so $L^N = 0$.
:::

::: solution exr:nsol-vector-fields
1. Let $D_p$ be the map $u \mapsto pu'$ of $\mathbb{C}[x]$. Then $D_p D_q u - D_q D_p u = p(qu')' - q(pu')' = (pq' - p'q)u'$, so $[D_p, D_q] = D_{pq' - p'q}$. The map $p\,\partial \mapsto D_p$ is linear and one to one, since $D_p(x) = p$. So the bracket matches the commutator of maps, and the Jacobi identity holds. The fields $x^j\,\partial$ are independent, so the dimension is infinite.
2. $[e, h] = [\partial, -2x\,\partial] = -2\,\partial = -2e$, $[e, f] = [\partial, -x^2\,\partial] = -2x\,\partial = h$, and $[h, f] = [-2x\,\partial, -x^2\,\partial] = 2(2x^2 - x^2)\,\partial = 2x^2\,\partial = -2f$. These are the brackets of $\mathfrak{sl}_2$, and $e, h, f$ are independent.
3. Let $L$ be a subalgebra of dimension $n$, and let $D$ be the set of the degrees of the polynomials $p$ with $p\,\partial \in L$ and $p \ne 0$. Row reduction by leading terms gives a basis with distinct degrees, so $D$ has $n$ elements. If $p = x^a + \dots$ and $q = x^b + \dots$, then $pq' - p'q = (b - a)x^{a+b-1} + \dots$. So if $a, b \in D$ and $a \ne b$, then $a + b - 1 \in D$. Let $m$ be the largest element of $D$. If some $a \in D$ has $2 \le a < m$, then $a + m - 1 > m$ lies in $D$, which is impossible. So $D \subseteq \{0, 1, m\}$, and $n \le 3$.
:::
