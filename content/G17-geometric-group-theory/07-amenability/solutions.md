---
title: Solutions
---

## Check yourself

::: answer chk:amen-opening
1. Three. By @prop:amen-tree-boundary $16 = 2 \cdot 5 + 2c$, so $c = 3$.
2. Two edges leave it for $\pm 1$. For $\pm 1$ and $\pm 2$ six edges leave it. On the right they are $n - 1 \to n$, $n - 1 \to n + 1$ and $n - 2 \to n$, and on the left there are three more.
3. Suppose that each point receives at least two coins. The square $F$ with $n^2$ points then receives $2n^2$ coins, and they come from points of the square with $(n + 2k)^2$ points around it. For large $n$ we have $(n + 2k)^2 < 2n^2$, a contradiction.
:::

::: answer chk:amen-isoperimetric
1. They are equal, since $s = 1$ gives no edge that leaves a set. Only the number $|S|$ changes, so $h(G, S)/|S|$ becomes smaller.
2. $F = \{ 0, 1, \dots, 2n - 1 \} \times \mathbb{Z}/2$ has $4n$ elements, and four edges leave it, two at each end.
3. The set $f^{-1}(F)$ can be empty or small, since $f$ need not reach the points of $F$. The set $E$ has at least $|F| / b_H(C)$ elements.
:::

::: answer chk:amen-measures
1. $\frac13$, since three translates of the set of the multiples of $3$ divide $\mathbb{Z}$. The positive and the negative numbers together are all numbers without $0$, and $\{ 0 \}$ has the measure $0$. So the answer is $1$.
2. Exactly one. All elements have the same measure, so $\mu(A) = |A| / |G|$.
3. The proof needs $|\partial F| \leq \frac1n|F|$. The balls of $F_2$ have $|\partial B(n)| > 2|B(n)|$, so the limit of the averages need not be invariant. By @ex:amen-first no other sets help.
:::

::: answer chk:amen-tarski
1. Suppose that each value is taken at least twice. The $n$ values $0, \dots, n - 1$ are then taken at $2n$ or more points, and all these points lie between $-k$ and $n - 1 + k$. So $2n \leq n + 2k$, which is false for $n > 2k$.
2. The set $N(1)$ is not finite. The conclusion fails: the pairs $N(x)$ with $x \geq 2$ use all points of $Y$, so nothing remains for $1$. The condition $|N(K)| \geq 2|K|$ holds for each finite $K$.
3. There is one set $A_w$ and one set $B_w$ for each $w \in B(k)$. So there are at most $2b(k)$ pieces.
:::

::: answer chk:amen-closure
1. It is amenable. It is the union of the finite groups of the permutations of $\{ 1, \dots, n \}$, so part 4 of @thm:amen-closure applies. It is not finitely generated, since finitely many elements lie in one of these finite groups.
2. Yes. If $G$ were amenable, then all its subgroups would be amenable by part 1.
3. $\frac14$. Let $A = 4\mathbb{Z}$. For $g = 0$ the set $A \cap N$ is half of $N$, so $f_A = \frac12$. For $g = 1$ the set $(A - 1) \cap N$ is empty, so $f_A = 0$. The mean over the two cosets is $\frac14$.
:::

::: answer chk:amen-kesten
1. Here $h = 0$, since $F = G$ has no boundary. So $\kappa = 0$, and $\|A\| = 1$ in both cases. All numbers in @eq:amen-cheeger are $0$. For $S = \{ s \}$ the operator $A$ exchanges the two values of $f$, so its spectrum is $\{ 1, -1 \}$, and $-1$ belongs to it. For $S = \{ 1, s \}$ it is $\{ 1, 0 \}$.
2. A finite set with $c$ parts has $2m|F| - 2(|F| - c)$ edges that leave it, so $h = 2m - 2$ and $\kappa = 1 - \frac1m$. The bound is $\sqrt{1 - \kappa^2} = \frac{\sqrt{2m - 1}}{m}$.
3. The function $1_G$ is not in $\ell^2(G)$. Its values satisfy $A1_G = 1_G$ in each group, amenable or not.
:::

::: answer chk:amen-walks
1. The words $ss'$ with the value $1$ are those with $s' = s^{-1}$. There are $|S|$ of them, so $p_2(1) = 1/|S|$.
2. After each step the position is uniformly distributed on $G$, since $x \mapsto xs$ with a uniform $s$ gives each element once. So $p_n(1) = 1/|G|$ for $n \geq 1$. The roots $|G|^{-1/2n}$ go to $1$, and $\|A\| = 1$ for a finite group.
3. They are lower bounds: $\|A\| \geq 0.6197$. Finitely many roots cannot prove that $\|A\| < 1$, since the later roots can be larger.
:::

::: answer chk:amen-beyond
1. No. A subgroup of an amenable group is amenable.
2. Case 1. The group is solvable, with the unipotent matrices as a normal subgroup and an abelian quotient.
3. For the $4 \cdot 3^{n-1}$ words $w$ of length $n$ the points $w0$ are all different. If each generator moves each point by at most $k$, then these points lie between $-kn$ and $kn$. So $4 \cdot 3^{n-1} \leq 2kn + 1$ for all $n$, which is false.
:::

::: answer chk:amen-computing
1. From $\|A\| \leq \sqrt{1 - \kappa^2}$ we get $\kappa \leq \sqrt{1 - 0.9604^2} = 0.2786\dots$, so $h = 4\kappa \leq 1.115$. The box gives $h \leq 4810/10000 = 0.481$, which is better.
2. $w_1$ is $1$ at $1$ and at $-1$, so $c_2 = 2$. $w_2$ has the values $1, 2, 1$ at $-2, 0, 2$, so $c_4 = 1 + 4 + 1 = 6$.
3. Yes. The number says that $\|A\| \geq 0.97$, and the norm could be $0.98$.
:::

## Exercises

::: solution exr:amen-cube
Each of the six sides of the cube is crossed by $n^2$ edges, one for each point of the side. So $|\partial F| = 6n^2$ and $|\partial F| / |F| = \frac6n$.
:::

::: solution exr:amen-product
The group has the subgroup $F_2 \times \{ 0 \}$, which is free of rank $2$. By @cor:amen-free-subgroup it is not amenable. In part 3 of @thm:amen-closure the quotient must be amenable too, and here the quotient is $F_2$.
:::

::: solution exr:amen-tree-balls
There are $4 \cdot 3^{k-1}$ words of length $k \geq 1$. So
$$ |B(r)| = 1 + 4 \cdot \frac{3^r - 1}{2} = 2 \cdot 3^r - 1 . $$
The ball is connected, so by @prop:amen-tree-boundary $|\partial B(r)| = 2|B(r)| + 2 = 4 \cdot 3^r$. The ratio is
$$ \frac{4 \cdot 3^r}{2 \cdot 3^r - 1} = 2 + \frac{2}{2 \cdot 3^r - 1} , $$
and it goes to $2$. The edges that leave the ball go from the $4 \cdot 3^{r-1}$ words of length $r$ to longer words, three from each. This gives $4 \cdot 3^r$ again for $r \geq 1$.
:::

::: solution exr:amen-squares
Let $k \neq 0$. If $x^2 = y^2 + k$ with $x, y \geq 0$, then $(x - y)(x + y) = k$. There are finitely many ways to write $k$ as a product, so $Q \cap (Q + k)$ is finite. By @ex:amen-integers finite sets have the measure $0$.

Take the $n$ translates $Q, Q + 1, \dots, Q + n - 1$. Any two of them meet in a finite set. Remove from each one the finitely many points that lie in another one. The remaining sets are disjoint and still have the measure $\mu(Q)$. So $n\mu(Q) \leq 1$ for each $n$, and $\mu(Q) = 0$.
:::

::: solution exr:amen-two-normal
The product $MN$ is a subgroup since $N$ is normal, and $N$ is normal in it. The map $M \to MN/N$, $m \mapsto mN$, is surjective with the kernel $M \cap N$. So $MN/N \cong M/(M \cap N)$ is a quotient of the amenable group $M$, and it is amenable by part 2 of @thm:amen-closure. Since $N$ is amenable, $MN$ is amenable by part 3. We used only that $N$ is normal.
:::

::: solution exr:amen-return-integers
A word of length $2n$ in $1$ and $-1$ has the value $0$ exactly if $n$ letters are $1$. So $p_{2n}(1) = \binom{2n}{n} 4^{-n}$. By @thm:stirling $n!$ divided by $\sqrt{2\pi n} \, (n/e)^n$ goes to $1$. So the number
$$ \binom{2n}{n} 4^{-n} = \frac{(2n)!}{(n!)^2 \, 4^n} \quad \text{divided by} \quad \frac{\sqrt{4\pi n} \, (2n/e)^{2n}}{2\pi n \, (n/e)^{2n} \, 4^n} = \frac{1}{\sqrt{\pi n}} $$
goes to $1$ too. This is the claim.

By @thm:amen-return $\|A\| = \lim p_{2n}(1)^{1/2n}$. The root of $1/\sqrt{\pi n}$ of order $2n$ goes to $1$, so $\|A\| = 1$. This agrees with @thm:amen-kesten, since $\mathbb{Z}$ is amenable.
:::

::: solution exr:amen-sl2
*First proof.* The matrices in @ex:hypg-sanov lie in $SL(2, \mathbb{Z})$ and generate a free group of rank $2$. Use @cor:amen-free-subgroup.

*Second proof.* Let $G = SL(2, \mathbb{Z})$, and suppose that $\mu$ is an invariant measure on $G$. Let $v = (1, 0)$, and let $X = Gv$ be its orbit. For $E \subseteq X$ put
$$ \nu(E) = \mu(\{ g \in G : gv \in E \}) . $$
This is a finitely additive measure on $X$ with $\nu(X) = 1$. For $u \in G$ the set $\{ g : gv \in uE \}$ is $u\{ g : gv \in E \}$, so $\nu(uE) = \nu(E)$.

Let $U$ be the set of the points $(x, y) \in X$ with $|x| > |y|$, and $V$ the set of those with $|x| < |y|$. Let $a^n(x, y) = (x + 2ny, y)$ and $b^n(x, y) = (x, y + 2nx)$. For $(x, y) \in V$ and $n \neq 0$ we have $|x + 2ny| \geq 2|y| - |x| > |y|$, so $a^nV \subseteq U$. In particular, $a^nV$ and $V$ are disjoint. So the sets $a^nV$ with $n \in \mathbb{Z}$ are pairwise disjoint: a common point of $a^mV$ and $a^nV$ gives a common point of $V$ and $a^{n-m}V$. All these sets have the measure $\nu(V)$. Hence $n\nu(V) \leq 1$ for each $n$, and $\nu(V) = 0$. In the same way the sets $b^nU$ show that $\nu(U) = 0$.

The remaining points of $X$ have $|x| = |y|$. A vector in $X$ is the first column of a matrix with determinant $1$, so $x$ and $y$ have no common divisor. So there are at most four such points, $(\pm 1, \pm 1)$. The orbit $X$ is infinite, since it contains all $(1, 2n)$. $G$ moves each point of $X$ to each other one, so all points have the same measure, and it is $0$. Together $\nu(X) = 0$, a contradiction.
:::

::: solution exr:amen-finite-normal
If $G$ is amenable, then $G/N$ is, by part 2 of @thm:amen-closure. A finite group $N$ is amenable, with the measure $|A| / |N|$. So if $G/N$ is amenable, then $G$ is, by part 3.
:::

::: solution exr:amen-solvable-sets
Let $g(u) = 2^ku + d$. Then $ga(u) = 2^ku + d + 2^k$ and $gt(u) = 2^{k+1}u + d$. So right multiplication by $a^{\pm 1}$ changes $d$ by $\pm 2^k$, and right multiplication by $t^{\pm 1}$ changes $k$ by $\pm 1$. Let $F_n$ be the set of the pairs
$$ (k, d) , \qquad 0 \leq k < n , \qquad d \in \mathbb{Z} , \ 0 \leq d < 2^n . $$
It has $n2^n$ elements. The generator $t$ leaves $F_n$ only from $k = n - 1$, and $t^{-1}$ only from $k = 0$. These are $2 \cdot 2^n$ edges. For a fixed $k$ the generator $a$ leaves $F_n$ exactly from the $2^k$ numbers $d$ with $2^n - 2^k \leq d < 2^n$, and $a^{-1}$ from the $2^k$ numbers with $0 \leq d < 2^k$. These are $2 \sum_{k=0}^{n-1} 2^k = 2(2^n - 1)$ edges. So
$$ \frac{|\partial F_n|}{|F_n|} = \frac{4 \cdot 2^n - 2}{n2^n} = \frac{4 - 2^{1-n}}{n} \leq \frac4n . $$
:::

::: solution exr:amen-compact
*The measure.* Let $\mu$ be an invariant finitely additive measure on $G$, and choose $x_0 \in X$. For a continuous $f \colon X \to \mathbb{R}$ the function $g \mapsto f(gx_0)$ is bounded, since $X$ is compact. Put
$$ \Lambda(f) = \int_G f(gx_0) \, d\mu(g) , $$
the integral of @lem:amen-integral. Then $\Lambda$ is linear, $\Lambda(1) = 1$, and $\Lambda(f) \geq 0$ if $f \geq 0$, since $\Lambda(-f) \leq \sup(-f) \leq 0$. By @thm:rmk-riesz there is exactly one Radon measure $\nu$ on $X$ with $\Lambda(f) = \int f \, d\nu$ for all continuous $f$, and $\nu(X) = \Lambda(1) = 1$.

For $u \in G$ let $f_u(x) = f(ux)$. The function $g \mapsto f_u(gx_0) = f(ugx_0)$ has the same integral as $g \mapsto f(gx_0)$ by @lem:amen-integral. So $\Lambda(f_u) = \Lambda(f)$. Let $\nu_u(E) = \nu(u^{-1}E)$. This is a Radon measure too, since $u$ is a homeomorphism, and $\int f \, d\nu_u = \int f_u \, d\nu = \Lambda(f)$. By the uniqueness $\nu_u = \nu$ for all $u$. So $\nu(u^{-1}E) = \nu(E)$ for all $u \in G$ and all Borel sets $E$.

*The free group.* Let $X$ be the set of the infinite reduced words $x = s_1s_2s_3 \cdots$ in $a^{\pm 1}, b^{\pm 1}$. It is a closed subset of the compact space of all sequences of letters, and this space has a metric. A reduced word acts by multiplication from the left and cancellation. A generator changes finitely many first letters, so it acts continuously, and its inverse does too. Let $C(s)$ be the set of the words that begin with $s$. These sets are open and closed, and the four of them divide $X$.

Suppose that $\nu$ is a probability measure on $X$ that $F_2$ keeps. The set $aC(a^{-1})$ contains exactly the words that do not begin with $a$. So $\nu(C(a^{-1})) = 1 - \nu(C(a))$. In the same way $\nu(C(b^{-1})) = 1 - \nu(C(b))$. The sum of all four numbers is then $2$, but it must be $1$. This is a contradiction.
:::

::: solution exr:amen-four-pieces
*At least four.* Let $G = g_1A_1 \cup \dots \cup g_mA_m = h_1B_1 \cup \dots \cup h_nB_n$ with disjoint pieces. If $m = 1$, then $A_1 = g_1^{-1}G = G$, so all $B_j$ are empty and cannot cover $G$. So $m \geq 2$, and in the same way $n \geq 2$.

*Exactly four.* Now $m = n = 2$. Multiply the first equation from the left by $g_1^{-1}$ and the second one by $h_1^{-1}$. With $a = g_1^{-1}g_2$ and $b = h_1^{-1}h_2$ we get
$$ G = A_1 \cup aA_2 = B_1 \cup bB_2 . $$
Let $x \notin A_1$. Then $x \in aA_2$, so $a^{-1}x \in A_2$. Let $x \notin A_2$. Then $ax \notin aA_2$, so $ax \in A_1$. Thus
$$ a(G \setminus A_2) \subseteq A_1 , \qquad a^{-1}(G \setminus A_1) \subseteq A_2 . $$
Let $A = A_1 \cup A_2$ and $B = B_1 \cup B_2$. These sets are disjoint and not empty. We have $B \subseteq G \setminus A_2$, so $a(B) \subseteq A_1$. The set $A_1$ also lies in $G \setminus A_2$, so $a(A_1) \subseteq A_1$. By induction $a^n(B) \subseteq A_1$ for all $n \geq 1$. In the same way $a^{-n}(B) \subseteq A_2$ for $n \geq 1$. So $a^n(B) \subseteq A$ for all $n \neq 0$. With $b$, $B_1$ and $B_2$ we get $b^n(A) \subseteq B$ for all $n \neq 0$. By @lem:hypg-ping-pong, for the action of $G$ on itself from the left, $a$ and $b$ are a basis of a free group of rank $2$.
:::

::: solution exr:amen-chou
A *section* of a group $G$ is a quotient $K/L$ of a subgroup $K$ of $G$. A section of a section of $G$ is isomorphic to a section of $G$. Let $\mathcal{C}$ be the class of all groups $G$ with this property: each section of $G$ that is finitely generated and in which each element has finite order is finite. We show that $\mathcal{C}$ is closed in the sense of @def:amen-elementary and contains the finite and the abelian groups. Then all elementary amenable groups are in $\mathcal{C}$. The group $G$ of the exercise is a section of itself, so it is finite.

*Finite and abelian groups.* A section of a finite group is finite. A section of an abelian group is abelian. If it has finitely many generators of finite order, then it is finite.

*Subgroups and quotients.* Their sections are sections of the group.

*Unions.* Let $G$ be the union of groups in $\mathcal{C}$ such that any two of them lie in a third one. Let $K/L$ be a finitely generated section in which each element has finite order. Choose finitely many elements of $K$ whose classes generate $K/L$, and let $K_0$ be the subgroup that they generate. Then $K_0$ lies in one group of the union, and $K_0/(K_0 \cap L) \cong K_0L/L = K/L$. So $K/L$ is a section of a group in $\mathcal{C}$, and it is finite.

*Extensions.* Let $N$ be a normal subgroup of $G$ with $N$ and $G/N$ in $\mathcal{C}$. Let $Q = K/L$ be a finitely generated section of $G$ in which each element has finite order. Let $M$ be the image of $K \cap N$ in $Q$. It is a normal subgroup of $Q$.

- The quotient $Q/M$ is $K/((K \cap N)L)$. It is a quotient of $K/(K \cap N) \cong KN/N$, which is a subgroup of $G/N$. So $Q/M$ is a section of $G/N$. It is finitely generated, and each element has finite order. So it is finite.
- Hence $M$ has finite index in the finitely generated group $Q$. By @prop:qiso-first a subgroup of finite index is finitely generated, so $M$ is.
- $M \cong (K \cap N)/(L \cap N)$ is a section of $N$, and each element has finite order. So it is finite.

Therefore $Q$ is finite, and $G$ is in $\mathcal{C}$.

*Grigorchuk's group.* By @thm:grow-grigorchuk $\mathfrak{G}$ is infinite, and each element has finite order. It is generated by $a, b, c, d$. So it is not elementary amenable. By @thm:grow-intermediate its growth is subexponential, so it is amenable by @prop:amen-growth.
:::

::: solution exr:amen-ball-norms
The function `BallNorm` of the package `examples/G17/amenable` makes the list of the elements of $B(R)$ and iterates $f \mapsto \frac12(f + Af)$ on the ball, from a constant function. The matrix of this map is symmetric with eigenvalues in $[0, 1]$. All its entries are at least $0$, and the ball is connected. So its largest eigenvalue is simple and has a positive eigenvector, and the quotient $\langle Af, f \rangle / \langle f, f \rangle$ goes to $\lambda_R$. The quotient is a lower bound for $\lambda_R$ at each step.

For $F_2$ all rotations of the tree that fix $1$ keep $A$ and the ball. The positive eigenvector is unique up to a factor, so it depends only on $|x|$. Let $f(x) = \phi_j$ for $|x| = j$. Then
$$ (Af)_0 = \phi_1 , \qquad (Af)_j = \tfrac14 \phi_{j-1} + \tfrac34 \phi_{j+1} \quad (1 \leq j < R) , \qquad (Af)_R = \tfrac14 \phi_{R-1} . $$
This is a matrix with $R + 1$ rows. The results are

| $R$ | Heisenberg | $F_2$ |
| --- | --- | --- |
| 1 | 0.5000 | 0.5000 |
| 2 | 0.6614 | 0.6614 |
| 3 | 0.7334 | 0.7334 |
| 4 | 0.8197 | 0.7722 |
| 5 | 0.8623 | 0.7958 |
| 6 | 0.9001 | 0.8114 |
| 7 | 0.9219 | 0.8222 |
| 8 | 0.9405 | 0.8300 |
| 9 | 0.9511 | 0.8359 |
| 10 | 0.9604 | 0.8404 |

For $R \leq 3$ both columns are equal, since the shortest relation of the Heisenberg group has the length $8$. The numbers $R^2(\|A\| - \lambda_R)$ for $R = 5$ and $R = 10$ are $3.44$ and $3.96$ for the Heisenberg group, and $1.76$ and $2.56$ for $F_2$. So the distance to $\|A\|$ decreases about like $1/R^2$ in both groups, by these numbers for the Heisenberg group and by the next lines for $F_2$. Only the limit is different. For $F_2$ put $\phi_j = 3^{-j/2}\psi_j$. The equation for $1 \leq j < R$ becomes $\frac{\sqrt3}{4}(\psi_{j-1} + \psi_{j+1}) = \lambda\psi_j$. The last row is the same equation for $j = R$ with $\psi_{R+1} = 0$. The solutions with $\lambda = \frac{\sqrt3}{2}\cos\theta$ are then $\psi_j = \sin(\theta(R + 1 - j))$ up to a factor. The largest $\lambda$ has $\theta$ of the size $\pi/R$, and $\frac{\sqrt3}{2}(1 - \cos\theta)$ is of the size $1/R^2$.
:::

::: solution exr:amen-lean-gap
The inequality is equivalent to $\sqrt3 \leq \frac74$, and this holds since $(\frac74)^2 = \frac{49}{16} > 3$.

```lean
theorem free_group_gap : (1 : ℝ) / 8 ≤ 1 - √3 / 2 := by
  have h : √3 ≤ 7 / 4 := Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩
  linarith
```
:::
