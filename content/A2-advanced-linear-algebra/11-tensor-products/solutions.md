---
title: Solutions
---

## Check yourself

::: answer chk:tp-problem
1. The first map is bilinear: for fixed $w$ it is the linear function $w_2 v_1 - w_1 v_2$ of $v$, and for fixed $v$ the linear function $v_1 w_2 - v_2 w_1$ of $w$. The second is not: for $v = (1, 1)$ it gives $1$ for every $w$, and a linear function of $w$ is 0 at $w = 0$.
2. $\beta(e_i, f_j) = m_{ij}$: the values are $1, 0, 2$ for $i = 1$ and $j = 1, 2, 3$, and $0, 1, -1$ for $i = 2$.
3. A bilinear map is fixed by the $2 \cdot 3 = 6$ values $\beta(e_i, f_j)$ in $F^4$, which can be any vectors (@prop:tp-bilinear-basis). So the dimension is $6 \cdot 4 = 24$.
:::

::: answer chk:tp-construction
1. $2\, e_1 \otimes e_1 - 2\, e_1 \otimes e_2 + e_2 \otimes e_1 - e_2 \otimes e_2$.
2. Yes: $3\, e_1 \otimes e_2 + 6\, e_2 \otimes e_2 = (3e_1 + 6e_2) \otimes e_2$.
3. Only the second. The map $(v, w) \mapsto w \otimes v$ is bilinear, so the universal property gives the swap. The rule $v \otimes w \mapsto v + w$ defines nothing: $0 \otimes w = 0$, but the rule would send it to $w$.
:::

::: answer chk:tp-bases
1. $2 \cdot 3 \cdot 4 = 24$, and $4 \cdot 3 = 12$.
2. The coefficient matrix has all entries 1, so the rank is 1, and the tensor is $(e_1 + e_2) \otimes (f_1 + f_2)$.
3. $\begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}$.
:::

::: answer chk:tp-kronecker
1. Both products are $\begin{bmatrix} 2 & -2 \\ 3 & -3 \end{bmatrix}$. For a row $a^{\mathsf T}$ and a column $u$ both orders give the matrix $u a^{\mathsf T}$.
2. Here $n = 3$ and $m = 2$, so $\det(A \otimes B) = 2^2 \cdot 5^3 = 500$, and $\operatorname{tr}(I_3 \otimes B) = 3 \cdot 4 = 12$.
3. $\operatorname{vec} X = (1, 3, 2, 4)$. With $B = I_p$ the identity says $\operatorname{vec}(AX) = (I_p \otimes A) \operatorname{vec} X$: the matrix is block diagonal with $p$ blocks $A$, one for each column of $X$.
:::

::: answer chk:tp-hom
1. The map sends $e_1$ to $e_2$ and $e_2$ to $e_2$, so its matrix is $\begin{bmatrix} 0 & 0 \\ 1 & 1 \end{bmatrix}$.
2. $(\varepsilon_1 + 2\varepsilon_2)(3e_1 - e_2) = 3 - 2 = 1$.
3. $\Phi^{-1}(I_n) = \sum_{i=1}^{n} \varepsilon_i \otimes e_i$, of rank $n$, the rank of $I_n$.
:::

::: answer chk:tp-extension
1. $(2 + i)(1 - i) = 3 - i$, so the tensor is $(3 - i) \otimes e_1 = 1 \otimes 3e_1 + i \otimes (-e_1)$, that is, $x = (3, 0)$ and $y = (-1, 0)$.
2. $x = (0, 1)$ and $y = (\sqrt2, 0)$, with $a = 0$ and $b = \sqrt2$. Then $Tx = (-2, 0) = ax - by$ and $Ty = (0, \sqrt2) = bx + ay$.
3. $\mathbb{C}^2$ has real dimension 4, so the dimension is $4 \cdot 3 = 12$.
:::

::: answer chk:tp-rank
1. $M_1 = 5 \cdot 13 = 65$, $M_2 = 7 \cdot 5 = 35$, $M_3 = 1 \cdot (-2) = -2$, $M_4 = 4 \cdot 2 = 8$, $M_5 = 3 \cdot 8 = 24$, $M_6 = 2 \cdot 11 = 22$, $M_7 = (-2) \cdot 15 = -30$. Then $C_{11} = 65 + 8 - 24 - 30 = 19$, $C_{12} = -2 + 24 = 22$, $C_{21} = 35 + 8 = 43$ and $C_{22} = 65 - 35 - 2 + 22 = 50$, which is $AB$.
2. $\omega \le \log_3 23 \approx 2.854$. This is worse than $\log_2 7 \approx 2.807$; a rank of 21 or less would be needed.
3. In the recursion the entries are blocks, which are matrices, and matrices do not commute. A formula that used $a b = b a$ for its entries would give a wrong product of blocks.
:::

## Exercises

::: solution exr:tp-coordinates
1. By @eq:tp-pure-coordinates, $(e_1 + 2e_2) \otimes (f_1 - f_3) = e_1 \otimes f_1 - e_1 \otimes f_3 + 2\, e_2 \otimes f_1 - 2\, e_2 \otimes f_3$, with the table $\begin{bmatrix} 1 & 0 & -1 \\ 2 & 0 & -2 \end{bmatrix}$.
2. The table is $\begin{bmatrix} 2 & 1 & 0 \\ 4 & 2 & 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \begin{bmatrix} 2 & 1 & 0 \end{bmatrix}$, so $t = (e_1 + 2e_2) \otimes (2f_1 + f_2)$.
3. No. The table $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \end{bmatrix}$ has rank 2, and by @prop:tp-rank-matrix the tensor has rank 2.
:::

::: solution exr:tp-bilinear-check
1. Bilinear: $x^{\mathsf T} M y$ is linear in $x$ for fixed $y$ and in $y$ for fixed $x$, by the rules of the matrix product.
2. Bilinear: $(A + A')B - B(A + A') = (AB - BA) + (A'B - BA')$, $(cA)B - B(cA) = c(AB - BA)$, and the same in $B$.
3. Not bilinear: for $y = 1$, $f(2 \cdot 1, 1) = 3$ but $2 f(1, 1) = 4$.
4. Bilinear: $p \mapsto p(1)$ and $q \mapsto q'(0)$ are linear, and a product of a linear function of $p$ and a linear function of $q$ is bilinear.
5. Not bilinear: for $x = y = e_1$, $f(-x, y) = 1$ but $-f(x, y) = -1$.
:::

::: solution exr:tp-complexify
1. $R u = (\cos\theta + i\sin\theta, \sin\theta - i\cos\theta) = (e^{i\theta}, -i e^{i\theta}) = e^{i\theta} u$, so the eigenvalue is $e^{i\theta} = \cos\theta + i\sin\theta$.
2. $x = (1, 0)$ and $y = (0, -1)$, with $a = \cos\theta$ and $b = \sin\theta$. Then $Rx = (\cos\theta, \sin\theta) = ax - by$ and $Ry = (\sin\theta, -\cos\theta) = bx + ay$.
3. The plane is all of $\mathbb{R}^2$, and the matrix in the basis $x, y$ is $\begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}$. The basis $x, y$ has the opposite orientation to $e_1, e_2$, which is why the sign of $\theta$ changes.
:::

::: solution exr:tp-strassen-expand
For $C_{11}$,
$$ \begin{aligned} M_1 + M_4 - M_5 + M_7 &= (A_{11}B_{11} + A_{11}B_{22} + A_{22}B_{11} + A_{22}B_{22}) + (A_{22}B_{21} - A_{22}B_{11}) \\ &\quad - (A_{11}B_{22} + A_{12}B_{22}) + (A_{12}B_{21} + A_{12}B_{22} - A_{22}B_{21} - A_{22}B_{22}) = A_{11}B_{11} + A_{12}B_{21}. \end{aligned} $$
For $C_{12}$, $C_{21}$ and $C_{22}$,
$$ \begin{aligned} M_3 + M_5 &= A_{11}B_{12} - A_{11}B_{22} + A_{11}B_{22} + A_{12}B_{22} = A_{11}B_{12} + A_{12}B_{22}, \\ M_2 + M_4 &= A_{21}B_{11} + A_{22}B_{11} + A_{22}B_{21} - A_{22}B_{11} = A_{21}B_{11} + A_{22}B_{21}, \\ M_1 - M_2 + M_3 + M_6 &= A_{11}B_{11} + A_{11}B_{22} + A_{22}B_{11} + A_{22}B_{22} - A_{21}B_{11} - A_{22}B_{11} \\ &\quad + A_{11}B_{12} - A_{11}B_{22} + A_{21}B_{11} + A_{21}B_{12} - A_{11}B_{11} - A_{11}B_{12} = A_{21}B_{12} + A_{22}B_{22}. \end{aligned} $$
:::

::: solution exr:tp-rank-2x2
1. By @prop:tp-rank-matrix the rank of $t$ is the rank of the $2 \times 2$ matrix $[t_{ij}]$. A $2 \times 2$ matrix has rank 1 exactly when it is not zero and its determinant $t_{11} t_{22} - t_{12} t_{21}$ is zero.
2. The first has the matrix $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ with determinant 1, so its rank is 2, and $e_1 \otimes e_2 + e_2 \otimes (-e_1)$ is a sum of two pure tensors. The second has the matrix $\begin{bmatrix} 2 & 6 \\ 1 & 3 \end{bmatrix}$ with determinant 0, so its rank is 1: it is $(2e_1 + e_2) \otimes (e_1 + 3e_2)$.
3. A nonzero pure tensor is $u \otimes w$ with $u, w \ne 0$, and over $\mathbb{F}_2$ the only nonzero scalar is 1, so $u$ and $w$ are fixed by $u \otimes w$. The rows of the table are 0 or $w$, and $u$ marks the rows equal to $w$. There are $3 \cdot 3 = 9$ such tensors, and with 0 there are 10 pure tensors.
:::

::: solution exr:tp-kronecker-eigen
1. $A$ has the eigenvalues 2 and 3, and $B$ has $i$ and $-i$. So $A \otimes B$ has the eigenvalues $2i, -2i, 3i, -3i$, and $A \otimes I_2 + I_2 \otimes B$ has $2 + i, 2 - i, 3 + i, 3 - i$. The matrix $A \otimes B$ is invertible, since 0 is not an eigenvalue; its determinant is $(2i)(-2i)(3i)(-3i) = 36 = (\det A)^2 (\det B)^2$.
2. By @prop:tp-kronecker-eigen the eigenvalues are $4 - 2\cos\frac{j\pi}{n+1} - 2\cos\frac{k\pi}{n+1}$ for $j, k = 1, \dots, n$. For $n = 3$ the eigenvalues of $L$ are $2 - \sqrt2$, $2$ and $2 + \sqrt2$, and the smallest sum is $4 - 2\sqrt2 \approx 1.17$.
:::

::: solution exr:tp-sylvester-solve
1. For a diagonal $B$, $B^{\mathsf T} \otimes I_2 + I_2 \otimes A$ is block diagonal with the blocks $A + I$ and $A + 2I$:
$$ \begin{bmatrix} 2 & 1 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 3 & 1 \\ 0 & 0 & 0 & 4 \end{bmatrix} \operatorname{vec} X = \begin{bmatrix} 3 \\ 3 \\ 4 \\ 4 \end{bmatrix}. $$
Back substitution gives $\operatorname{vec} X = (1, 1, 1, 1)$, so $X$ is the matrix with all entries 1. Check: $AX + XB = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} + \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix} = C$.
2. Now the blocks are $A - I = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$ and $A + 5I = \begin{bmatrix} 6 & 1 \\ 0 & 7 \end{bmatrix}$. The first column of $X$ solves $(A - I)x = (3, 3)$, so $x = (s, 3)$ for every $s$. The second solves $(A + 5I)x = (4, 4)$, so $x = (4/7, 4/7)$. So $X = \begin{bmatrix} s & 4/7 \\ 3 & 4/7 \end{bmatrix}$ for every $s$. For $C' = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ the first column needs $(A - I)x = (1, 0)$, but the image of $A - I$ is the line through $(1, 1)$, so there is no solution. Both facts agree with @cor:tp-sylvester: $A$ has the eigenvalue 1 and $-B'$ has the eigenvalue 1, so the matrix of the system is singular.
:::

::: solution exr:tp-distributive
1. The map $(v_1 + v_2, w) \mapsto (v_1 \otimes w, v_2 \otimes w)$ is bilinear, since each component is. So @thm:tp-universal gives exactly one linear $\psi$ with the stated values. For the inverse, the bilinear maps $(v_1, w) \mapsto (v_1 + 0) \otimes w$ on $V_1 \times W$ and $(v_2, w) \mapsto (0 + v_2) \otimes w$ on $V_2 \times W$ give linear maps $\chi_1$ and $\chi_2$, and we set $\chi(t_1, t_2) = \chi_1(t_1) + \chi_2(t_2)$. Then $\chi\psi((v_1 + v_2) \otimes w) = (v_1 + 0) \otimes w + (0 + v_2) \otimes w = (v_1 + v_2) \otimes w$, so $\chi\psi$ is the identity on pure tensors, which span. Also $\psi\chi(v_1 \otimes w, 0) = (v_1 \otimes w, 0)$ and $\psi\chi(0, v_2 \otimes w) = (0, v_2 \otimes w)$, and these elements span the direct sum. So $\psi$ and $\chi$ are inverse to each other.
2. By induction on $k$: $F^k = F \oplus F^{k-1}$, so $F^k \otimes W \cong (F \otimes W) \oplus (F^{k-1} \otimes W)$, and $F \otimes W \cong W$ by the third isomorphism of @thm:tp-isomorphisms.
:::

::: solution exr:tp-unique
1. The map $\psi \circ \varphi : T \to T$ is linear and sends $v \otimes w$ to $v \otimes w$. The identity of $T$ does the same. Apply the universal property of $T$ to the bilinear map $\otimes$ itself: there is only one linear map $\lambda : T \to T$ with $\lambda(v \otimes w) = v \otimes w$, so $\psi \circ \varphi$ is the identity.
2. In the same way $\varphi \circ \psi$ is the identity of $T'$, and $\varphi$ is an isomorphism. It is the only linear map with $\varphi(v \otimes w) = v \otimes' w$ by the universal property of $T$.
:::

::: solution exr:tp-rank-matrix
1. If $t = \sum_{k=1}^{r} v_k \otimes w_k$, then $C = \sum_k a_k b_k^{\mathsf T}$, where $a_k$ and $b_k$ are the coordinate vectors of $v_k$ and $w_k$. Each column of $C$ is then a combination of $a_1, \dots, a_r$, so the column space of $C$ has dimension at most $r$ and $\operatorname{rank} C \le r$. Hence $\operatorname{rank} C$ is at most the tensor rank.
2. Let $\operatorname{rank} C = r$ and let $a_1, \dots, a_r$ be a basis of the column space of $C$. Column $j$ of $C$ is $\sum_k b_{jk} a_k$ for some numbers $b_{jk}$, which means $C = \sum_{k=1}^{r} a_k b_k^{\mathsf T}$ with $b_k = (b_{1k}, \dots, b_{nk})$. Let $v_k \in V$ and $w_k \in W$ have the coordinates $a_k$ and $b_k$. Then $t$ and $\sum_k v_k \otimes w_k$ have the same coefficient matrix, so they are equal, and the tensor rank is at most $r$.
:::

::: solution exr:tp-associative
1. Fix $w \in W$. The map $(u, v) \mapsto u \otimes (v \otimes w)$ is bilinear, so it gives a linear map $L_w : U \otimes V \to U \otimes (V \otimes W)$ with $L_w(u \otimes v) = u \otimes (v \otimes w)$.
2. The map $(x, w) \mapsto L_w(x)$ on $(U \otimes V) \times W$ is linear in $x$, and it is linear in $w$ because $L_{w + w'}$ and $L_w + L_{w'}$ agree on pure tensors $u \otimes v$, which span. So it is bilinear and gives a linear map $\alpha$ on $(U \otimes V) \otimes W$ with $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$. Uniqueness holds because the tensors $(u \otimes v) \otimes w$ span.
3. With bases $e_i$, $f_j$, $g_k$, the map $\alpha$ sends the basis $(e_i \otimes f_j) \otimes g_k$ of the left side to the basis $e_i \otimes (f_j \otimes g_k)$ of the right side, so it is an isomorphism.
:::

::: solution exr:tp-complexify-basis
1. By @thm:tp-basis, with the real basis $1, i$ of $\mathbb{C}$, the $2n$ tensors $1 \otimes e_k$ and $i \otimes e_k$ form a real basis of $V_{\mathbb{C}}$. So every element is $\sum_k a_k (1 \otimes e_k) + \sum_k b_k (i \otimes e_k) = 1 \otimes x + i \otimes y$ with $x = \sum a_k e_k$ and $y = \sum b_k e_k$, and the real numbers $a_k$, $b_k$ are unique, so $x$ and $y$ are unique.
2. Since $i \otimes e_k = i \cdot (1 \otimes e_k)$, the complex span of the $1 \otimes e_k$ contains a real basis and is all of $V_{\mathbb{C}}$. If $\sum_k (a_k + i b_k) \cdot (1 \otimes e_k) = 0$ with real $a_k$, $b_k$, then $1 \otimes \sum a_k e_k + i \otimes \sum b_k e_k = 0$, and part 1 gives $\sum a_k e_k = \sum b_k e_k = 0$, so all $a_k$ and $b_k$ vanish.
3. We have $T_{\mathbb{C}}(1 \otimes x + i \otimes y) = 1 \otimes Tx + i \otimes Ty$. In particular $T_{\mathbb{C}}(1 \otimes e_j) = 1 \otimes Te_j = \sum_i a_{ij}\,(1 \otimes e_i)$, where $[a_{ij}]$ is the matrix of $T$.
:::

::: solution exr:tp-kronecker-eigen-proof
By @thm:inv-triangularization there are invertible $P$ and $Q$ with $A = P R P^{-1}$ and $B = Q R' Q^{-1}$, where $R$ and $R'$ are upper triangular with the diagonals $\lambda_1, \dots, \lambda_n$ and $\mu_1, \dots, \mu_m$. By rules 1 and 3 of @prop:tp-kronecker-rules,
$$ A \otimes B = (P \otimes Q)(R \otimes R')(P \otimes Q)^{-1}. $$
The matrix $R \otimes R'$ has the blocks $r_{ij} R'$, which are zero below the diagonal of blocks, and its diagonal blocks $\lambda_i R'$ are upper triangular. So $R \otimes R'$ is upper triangular, with the diagonal entries $\lambda_i \mu_k$. Similar matrices have the same characteristic polynomial, and the eigenvalues of a triangular matrix are its diagonal entries. For the sum, the same similarity sends $A \otimes I_m + I_n \otimes B$ to $R \otimes I_m + I_n \otimes R'$, which is upper triangular with the diagonal entries $\lambda_i + \mu_k$.
:::

::: solution exr:tp-trace-cyclic
1. For $x \in V$, $ST(x) = S(\alpha(x) w) = \alpha(x)\gamma(w) v$, so $ST = \Phi(\gamma(w)\, \alpha \otimes v)$ and $\operatorname{tr}(ST) = \gamma(w)\alpha(v)$ by @prop:tp-trace-contraction. For $y \in W$, $TS(y) = T(\gamma(y) v) = \gamma(y)\alpha(v) w$, so $TS = \Phi(\alpha(v)\, \gamma \otimes w)$ and $\operatorname{tr}(TS) = \alpha(v)\gamma(w)$. The two numbers are equal.
2. The map $(S, T) \mapsto \operatorname{tr}(ST) - \operatorname{tr}(TS)$ is bilinear. By @thm:tp-hom and @prop:tp-sum-of-pure every $S$ and every $T$ is a sum of maps of the form in part 1, and by part 1 the map is zero on such pairs. So it is zero.
3. Part 2 with $S = AB$ and $T = C$ gives $\operatorname{tr}(ABC) = \operatorname{tr}(CAB)$. For $A = E_{11}$, $B = E_{12}$ and $C = E_{21}$, $ABC = E_{12}E_{21} = E_{11}$ has trace 1, but $BAC = 0$ since $E_{12}E_{11} = 0$.
:::

::: solution exr:tp-sym-alt
1. Since $\sigma^2$ is the identity, $\sigma(t + \sigma t) = t + \sigma t$ and $\sigma(t - \sigma t) = -(t - \sigma t)$. So $t = \frac12(t + \sigma t) + \frac12(t - \sigma t)$ is a sum of an element of $\mathrm{Sym}$ and an element of $\mathrm{Alt}$. If $t$ lies in both, then $t = \sigma t = -t$, so $2t = 0$ and $t = 0$. Both sets are subspaces, as kernels of $\sigma - \mathrm{id}$ and $\sigma + \mathrm{id}$.
2. For $t = \sum t_{ij}\, e_i \otimes e_j$, $\sigma t = \sum t_{ij}\, e_j \otimes e_i$, so $\sigma t = t$ exactly when $t_{ij} = t_{ji}$ for all $i, j$. Such a $t$ is $\sum_{i < j} t_{ij}(e_i \otimes e_j + e_j \otimes e_i) + \sum_i \frac{t_{ii}}{2}(2\, e_i \otimes e_i)$, and the listed tensors are independent because they use disjoint sets of basis tensors. So $\dim \mathrm{Sym} = n(n+1)/2$. In the same way $\sigma t = -t$ means $t_{ij} = -t_{ji}$, so $t_{ii} = 0$ and $t = \sum_{i < j} t_{ij}(e_i \otimes e_j - e_j \otimes e_i)$, and $\dim \mathrm{Alt} = n(n-1)/2$. The sum is $n^2$, as part 1 needs.
3. The symmetric matrices and the antisymmetric matrices ($C^{\mathsf T} = -C$).
4. Over $\mathbb{F}_2$, $-1 = 1$, so $\sigma(e_1 \otimes e_1) = e_1 \otimes e_1 = -e_1 \otimes e_1$. The proof of part 1 divides by 2, and over $\mathbb{F}_2$ that is not possible.
:::

::: solution exr:tp-strassen-count
1. $T(1) = 7 - 6 = 1$. Since $(n/2)^{\log_2 7} = n^{\log_2 7}/7$, the right side is $7\bigl(n^{\log_2 7} - 6n^2/4\bigr) + 18n^2/4 = 7n^{\log_2 7} - 6n^2$.
2. Put $T(n) = a n^{\log_2 7} + b n^2$ into the recurrence: the terms in $n^{\log_2 7}$ agree for every $a$, and the terms in $n^2$ give $b = \frac74 b + \frac{15}{4}$, so $b = -5$. Then $T(1) = 1$ gives $a = 6$, and $T(n) = 6n^{\log_2 7} - 5n^2$. For $n = 2$ this is $42 - 20 = 22 = 7 + 15$.
3. The counts, in units of $10^9$, are $1.971$, $1.446$, $1.193$, $1.101$, $1.108$, $1.181$, $1.302$, $1.460$, $1.654$, $1.882$ and $2.146$ for $c = 1, 2, \dots, 1024$. The best cutoff by count is 8, with about half the operations of the school method ($c = 1024$). In @fig:tp-strassen-speed the cutoff 64 still loses below $n = 1536$, so the best cutoff in practice is far larger than 8: the count ignores the cost of moving data and allocating memory.
:::

::: solution exr:tp-strassen-speed
The numbers depend on the computer. On the server of @fig:tp-strassen-speed, with the cutoff 64, the crossover lies between 1024 and 1536. A smaller cutoff makes Strassen's product slower, because more of the work goes into sums of small blocks; a larger cutoff moves the crossover down a little, as long as the blocks at the cutoff still fit in the cache. Sums into preallocated matrices remove most of the allocation, and the speed-up at $n = 2048$ comes closer to the factor $(8/7)^5 \approx 1.95$ that the count of multiplications gives. A careful report states the processor, the version of Go, the number of runs and how the times were taken (the test takes the best of three).
:::

::: solution exr:tp-lean-finrank
1. With `open scoped TensorProduct`:
```lean
example : Module.finrank ℚ ((Fin 2 → ℚ) ⊗[ℚ] (Fin 3 → ℚ)) = 6 := by
  rw [Module.finrank_tensorProduct, Module.finrank_fin_fun, Module.finrank_fin_fun]
```
After the first rewrite the goal is `finrank ℚ (Fin 2 → ℚ) * finrank ℚ (Fin 3 → ℚ) = 6`, and the two other rewrites turn it into `2 * 3 = 6`, which `rw` closes by computation.
2. It checks the dimension formula @eq:tp-dimension in one case. It does not name the basis $e_i \otimes f_j$; that is `Module.Basis.tensorProduct` in Mathlib.
:::

::: hint exr:tp-lean-trace
The determinant is defined only over a commutative ring, since a product of entries along a permutation depends on the order of the factors otherwise; the trace is a sum and needs no commutativity. For part 2, unfold `Matrix.trace` and `Matrix.diag`, rewrite the entries with `Matrix.kronecker_apply`, split the sum over pairs with `Fintype.sum_prod_type`, and turn the product of two sums into a double sum with `Finset.sum_mul_sum`. One `simp only` with these lemmas closes the goal.
:::

::: hint exr:tp-kron-rank
With $A = P_1 D_1 Q_1$ and $B = P_2 D_2 Q_2$, rule 1 of @prop:tp-kronecker-rules gives $A \otimes B = (P_1 \otimes P_2)(D_1 \otimes D_2)(Q_1 \otimes Q_2)$, and the outer factors are invertible by rule 3. The matrix $D_1 \otimes D_2$ has exactly $rs$ entries equal to 1, in different rows and different columns. For part 2, a square $A \otimes B$ of size $mp \times nq$ with full rank needs $\operatorname{rank} A \cdot \operatorname{rank} B = mp = nq$, and $\operatorname{rank} A \le \min(m, n)$, $\operatorname{rank} B \le \min(p, q)$.
:::

::: solution exr:tp-rank-omega-proof
*Part 1.* Write $AB = \sum_{k=1}^{r} u_k(A)\, v_k(B)\, W_k$ for $m \times m$ matrices, as in @eq:tp-bilinear-algorithm. First, $r \ge m^2$: put $B = I$ to get $A = \sum_k u_k(A)\, v_k(I)\, W_k$ for every $A$, so the $r$ matrices $W_k$ span the space of $m \times m$ matrices, which has dimension $m^2$.

*Part 2.* As for Strassen's identity, the formula holds for matrices whose entries are blocks. Each product $u_k(A)\,v_k(B)$ keeps the factor from $A$ on the left, and the formula is an identity between the coefficients of the terms $a_{ij} b_{jl}$, in which no two entries change places.

*Part 3.* Let $s$ be the number of additions and multiplications by constants that the formula uses on top of the $r$ products, when the entries are numbers. For $n = m^k$, cut the matrices into $m^2$ blocks of size $m^{k-1}$ and apply the formula. With blocks, each of the $s$ operations is an operation on $m^{2(k-1)}$ numbers, and each of the $r$ products is a product of size $m^{k-1}$. So the cost $C(k)$ of this recursion satisfies $C(0) = 1$ and
$$ C(k) \le r\, C(k-1) + s\, m^{2(k-1)}. $$
Divide by $r^k$ and use $m^{2(k-1)} \le r^{k-1}$, which holds because $m^2 \le r$: then $C(k)/r^k \le C(k-1)/r^{k-1} + s/r$, so $C(k)/r^k \le 1 + sk$. With $\tau = \log_m r$ we have $r^k = (m^k)^{\tau} = n^{\tau}$ and $k = \log_m n$, so
$$ C(k) \le (1 + s \log_m n)\, n^{\tau}. $$

*Part 4.* For other $n$, add zero rows and columns up to the next power $m^k < mn$, which multiplies the bound by at most the constant $m^{\tau}$. So the cost is $O(n^{\tau} \log n)$, which is $O(n^{\tau + \varepsilon})$ for every $\varepsilon > 0$, and $\omega \le \tau$.
:::

::: hint exr:tp-rank-r-vs-c
Part 2 gives $\det(sS_1 + uS_2) = -s^2 - u^2$, which is not zero for real $(s, u) \ne (0, 0)$. In part 3, $S_1$ and $S_2$ are combinations of $M_1$ and $M_2$ with the coordinates of $a_1$ and $a_2$ as coefficients. Choose $(s, u)$ with $s a_{11} + u a_{12} = 0$, one equation in two unknowns. In part 4, expand $z^{\otimes 3}$: the real part collects the terms with an even number of factors $i e_2$.
:::

::: hint exr:tp-w-rank
Here $S_1 = e_1 \otimes e_2 + e_2 \otimes e_1$ and $S_2 = e_1 \otimes e_1$, and $\det(sS_1 + uS_2) = -s^2$. So the only matrices of rank at most 1 in the span of $S_1$ and $S_2$ are the multiples of $S_2$. A decomposition $t = a_1 \otimes M_1 + a_2 \otimes M_2$ would put $S_1$ and $S_2$ in the span of $M_1$ and $M_2$, so this span would be the plane of $S_1$ and $S_2$ and contain two independent matrices of rank at most 1.
:::

::: hint exr:tp-c-tensor-c
The map $(z, w) \mapsto (zw, z\bar w)$ is real bilinear. On the basis, $\psi(1 \otimes 1) = (1, 1)$, $\psi(1 \otimes i) = (i, -i)$, $\psi(i \otimes 1) = (i, i)$ and $\psi(i \otimes i) = (-1, 1)$; these four vectors are independent over $\mathbb{R}$ in $\mathbb{C}^2$, which has real dimension 4. For part 3, try $\frac12(1 \otimes 1 \mp i \otimes i)$. For part 4, $J_{\mathbb{C}} = \mathrm{id} \otimes J$ sends $z \otimes w$ to $z \otimes iw$, and the eigenvalues are $i$ and $-i$.
:::

::: hint exr:tp-winograd
Source: S. Winograd, On multiplication of 2 × 2 matrices [@winograd1971]. J. Landsberg gives a modern account of this and of the lower bounds for larger matrices [@landsberg2012, Chapter 11].
:::

::: hint exr:tp-alphatensor
Source: A. Fawzi and others, Discovering faster matrix multiplication algorithms with reinforcement learning [@fawzi2022]. The decompositions are in the repository that the paper names. Index the rows of $U$, $V$, $W$ by pairs in the same order as the paper, and remember that the paper may list the factor $W$ for the transpose of $C$.
:::
