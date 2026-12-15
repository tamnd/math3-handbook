---
title: Tensor rank and fast matrix multiplication
---

The school method multiplies two $n \times n$ matrices with $n^3$ multiplications and $n^3 - n^2$ additions. Until 1969 no method with fewer operations was known. In that year Strassen found a way to multiply two $2 \times 2$ matrices with seven multiplications in place of eight, and used it to multiply $n \times n$ matrices with about $n^{2.81}$ operations [@strassen1969]. This section shows that his discovery is a statement about the rank of a tensor with three factors, and that every bound on such a rank gives a bound on the cost of matrix multiplication.

## Bilinear maps as tensors

Let $U$, $V$ and $W$ be finite-dimensional. A bilinear map $\beta : U \times V \to W$ is, by @thm:tp-universal, a linear map $L : U \otimes V \to W$ with $\beta(a, b) = L(a \otimes b)$. By @thm:tp-hom and the rules of @thm:tp-isomorphisms, the linear maps $U \otimes V \to W$ are the elements of
$$ (U \otimes V)^{*} \otimes W \cong U^{*} \otimes V^{*} \otimes W, $$ {#eq:tp-bilinear-tensor}
and a pure tensor $u \otimes v \otimes w$ with $u \in U^{*}$, $v \in V^{*}$, $w \in W$ is the bilinear map $(a, b) \mapsto u(a)\,v(b)\,w$. So writing the tensor of $\beta$ as a sum of $r$ pure tensors is the same as writing
$$ \beta(a, b) = \sum_{k=1}^{r} u_k(a)\, v_k(b)\, w_k \qquad \text{for all } a \in U,\ b \in V. $$ {#eq:tp-bilinear-algorithm}
Read as a program, @eq:tp-bilinear-algorithm computes $r$ linear forms of $a$ and $r$ linear forms of $b$, multiplies them in pairs, and returns combinations of the $r$ products. The linear forms and the combinations need only additions and multiplications by fixed constants. The $r$ products are the only places where two quantities that both depend on the input meet. So the rank of the tensor of $\beta$ is the least number of such products that a program of this form needs.

The map that matters most is the product of matrices. For $m \times n$ matrices $A$ and $n \times p$ matrices $B$, let $E_{ij}$ be the matrix units and $E^{*}_{ij}$ the dual basis, so that $E^{*}_{ij}(A) = a_{ij}$. Since $(AB)_{il} = \sum_j a_{ij} b_{jl}$, the tensor of $(A, B) \mapsto AB$ is
$$ \langle m, n, p \rangle = \sum_{i=1}^{m} \sum_{j=1}^{n} \sum_{l=1}^{p} E^{*}_{ij} \otimes E^{*}_{jl} \otimes E_{il}, $$ {#eq:tp-matmul-tensor}
a sum of $mnp$ pure tensors. This is the school method, and it shows that the rank of $\langle m, n, p \rangle$ is at most $mnp$. For $2 \times 2$ matrices that is 8.

## Strassen's seven products

::: proposition prop:tp-strassen (Strassen's identity)
Let $A$ and $B$ be $2 \times 2$ matrices with entries $A_{ij}$, $B_{ij}$ in a ring, which need not be commutative. Form the seven products
$$ \begin{aligned} M_1 &= (A_{11} + A_{22})(B_{11} + B_{22}), & M_2 &= (A_{21} + A_{22}) B_{11}, & M_3 &= A_{11}(B_{12} - B_{22}), \\ M_4 &= A_{22}(B_{21} - B_{11}), & M_5 &= (A_{11} + A_{12}) B_{22}, & M_6 &= (A_{21} - A_{11})(B_{11} + B_{12}), \\ M_7 &= (A_{12} - A_{22})(B_{21} + B_{22}). \end{aligned} $$ {#eq:tp-strassen-products}
Then the entries of $C = AB$ are
$$ C_{11} = M_1 + M_4 - M_5 + M_7, \quad C_{12} = M_3 + M_5, \quad C_{21} = M_2 + M_4, \quad C_{22} = M_1 - M_2 + M_3 + M_6. $$ {#eq:tp-strassen-sums}
So the rank of $\langle 2, 2, 2 \rangle$ is at most 7.
:::

::: proof
Expand each product, keeping the entry of $A$ on the left in each term. For $C_{11}$,
$$ \begin{aligned} M_1 + M_4 - M_5 + M_7 &= (A_{11}B_{11} + A_{11}B_{22} + A_{22}B_{11} + A_{22}B_{22}) + (A_{22}B_{21} - A_{22}B_{11}) \\ &\quad - (A_{11}B_{22} + A_{12}B_{22}) + (A_{12}B_{21} + A_{12}B_{22} - A_{22}B_{21} - A_{22}B_{22}) = A_{11}B_{11} + A_{12}B_{21}. \end{aligned} $$
For the other three entries,
$$ \begin{aligned} M_3 + M_5 &= A_{11}B_{12} - A_{11}B_{22} + A_{11}B_{22} + A_{12}B_{22} = A_{11}B_{12} + A_{12}B_{22}, \\ M_2 + M_4 &= A_{21}B_{11} + A_{22}B_{11} + A_{22}B_{21} - A_{22}B_{11} = A_{21}B_{11} + A_{22}B_{21}, \\ M_1 - M_2 + M_3 + M_6 &= A_{11}B_{11} + A_{11}B_{22} + A_{22}B_{11} + A_{22}B_{22} - A_{21}B_{11} - A_{22}B_{11} \\ &\quad + A_{11}B_{12} - A_{11}B_{22} + A_{21}B_{11} + A_{21}B_{12} - A_{11}B_{11} - A_{11}B_{12} = A_{21}B_{12} + A_{22}B_{22}. \end{aligned} $$
No step changes the order of two factors, so the proof holds in every ring. Each $M_k$ is $u_k(A)\,v_k(B)$ for linear forms $u_k$ and $v_k$, and @eq:tp-strassen-sums writes $AB = \sum_{k=1}^{7} u_k(A)\, v_k(B)\, W_k$ for fixed matrices $W_k$ with entries $0$ and $\pm 1$. This is @eq:tp-bilinear-algorithm with $r = 7$.
:::

@fig:tp-strassen-products draws the seven pure tensors $u_k \otimes v_k \otimes W_k$. The figure script checks that their sum is @eq:tp-matmul-tensor for $m = n = p = 2$, which is a second proof of @prop:tp-strassen.

::: figure fig:tp-strassen-products {fig=a2-tp-strassen-products width=1}
Strassen's seven products. Row $k$ shows three $2 \times 2$ grids for the blocks of $A$, of $B$ and of $C$. In the first two grids a cell marked $+$ or $-$ enters the factor of $M_k$ with that sign. In the third grid a marked cell is an entry of $C$ that receives $+M_k$ or $-M_k$. Each row is one pure tensor $u_k \otimes v_k \otimes W_k$, and the seven rows add up to the tensor $\langle 2, 2, 2 \rangle$ of the product.
:::

The ring in @prop:tp-strassen can be a ring of matrices. So if $n$ is even you can cut $A$ and $B$ into four blocks of size $n/2$, compute the seven products of blocks by the same method, and assemble $C$ with @eq:tp-strassen-sums. The block product rule of A1 (@prop:block-product) says that the result is $AB$.

::: algorithm alg:tp-strassen (Strassen's product)
1. let $A$ and $B$ be $n \times n$, and let $c$ be a cutoff size
2. if $n \le c$, return $AB$ by the school method
3. if $n$ is odd, add a zero row and a zero column to $A$ and to $B$, apply this algorithm, and delete the last row and column of the result
4. cut $A$ and $B$ into four blocks of size $n/2$
5. compute $M_1, \dots, M_7$ of @eq:tp-strassen-products, each by this algorithm
6. form the four blocks of $C$ by @eq:tp-strassen-sums, and return $C$
:::

In Go, the steps 5 and 6 are these lines:

```go file=examples/A2/strassen/strassen.go region=seven
m1 := Strassen(add(a11, a22), add(b11, b22), cutoff)
m2 := Strassen(add(a21, a22), b11, cutoff)
m3 := Strassen(a11, sub(b12, b22), cutoff)
m4 := Strassen(a22, sub(b21, b11), cutoff)
m5 := Strassen(add(a11, a12), b22, cutoff)
m6 := Strassen(sub(a21, a11), add(b11, b12), cutoff)
m7 := Strassen(sub(a12, a22), add(b21, b22), cutoff)
c11 := add(sub(add(m1, m4), m5), m7)
c12 := add(m3, m5)
c21 := add(m2, m4)
c22 := add(add(sub(m1, m2), m3), m6)
```

Count the operations for $n = 2^k$ and the cutoff $c = 1$. Let $T(n)$ be the number of additions, subtractions and multiplications of numbers. Step 5 makes 10 sums of blocks and step 6 makes 8, each of $(n/2)^2$ entries, so
$$ T(1) = 1, \qquad T(n) = 7\,T(n/2) + 18 \left(\frac{n}{2}\right)^{2}. $$
The solution is $T(n) = 7 n^{\log_2 7} - 6 n^2$, which you can check by putting it into both sides (for $n = 2$ both sides give 25). Since $\log_2 7 \approx 2.807$, this is $O(n^{2.81})$, against $2n^3 - n^2$ for the school method. The extra additions cost something: the counts are equal between $n = 512$ and $n = 1024$, and Strassen's count is the smaller one only above that. A better plan is to stop at a cutoff. One step of Strassen's method with the school method below it takes $7\bigl(2(n/2)^3 - (n/2)^2\bigr) + 18(n/2)^2 = \tfrac74 n^3 + \tfrac{11}{4} n^2$ operations, fewer than $2n^3 - n^2$ as soon as $n > 15$.

The count of operations is not the time. @fig:tp-strassen-speed shows the times of the two Go functions on one core, with the cutoff 64. Strassen's product is slower up to $n = 1024$ and faster from $n = 1536$, and at $n = 2048$ it is 1.51 times faster. The count predicts more: with five levels of recursion from 2048 down to 64, the multiplications drop by the factor $(7/8)^5 \approx 0.51$, a speed-up near 2. The difference has two causes. The school loop reads the rows of $B$ in order, and the processor can keep them in its cache, while each `add` and `sub` in the listing allocates a new matrix and reads two others from memory. Libraries that use Strassen's method do the sums in place and use it for one or two levels only, above a cutoff of several hundred.

::: figure fig:tp-strassen-speed {fig=a2-tp-strassen-speed width=1}
Times of the school product `Plain` and of `Strassen` with the cutoff 64, from the tests of `examples/A2/strassen`, on one core of an AMD EPYC server with Go 1.26. (a) The two times in seconds against $n$, both on a log scale. (b) The time of `Plain` divided by the time of `Strassen`: Strassen's product is faster above the line at 1, which it crosses between $n = 1024$ and $n = 1536$.
:::

## The exponent of matrix multiplication

::: definition def:tp-omega (Exponent of matrix multiplication)
The **exponent of matrix multiplication** over a field $F$ is the number $\omega$, the infimum of all $\tau$ such that two $n \times n$ matrices over $F$ can be multiplied with $O(n^{\tau})$ additions, subtractions and multiplications in $F$.
:::

The product has $n^2$ entries and each needs at least one operation, so $2 \le \omega \le 3$. Strassen's algorithm gives $\omega \le \log_2 7$. The same proof works for every bilinear algorithm.

::: theorem thm:tp-rank-omega (Rank bounds the exponent)
If the tensor $\langle m, m, m \rangle$ has rank at most $r$, then $\omega \le \log_m r$.
:::

::: proof
Write $AB = \sum_{k=1}^{r} u_k(A)\, v_k(B)\, W_k$ for $m \times m$ matrices, as in @eq:tp-bilinear-algorithm. First, $r \ge m^2$: put $B = I$ to get $A = \sum_k u_k(A)\, v_k(I)\, W_k$ for every $A$, so the $r$ matrices $W_k$ span the space of $m \times m$ matrices, which has dimension $m^2$.

As for Strassen's identity, the formula holds for matrices whose entries are blocks. Each product $u_k(A)\,v_k(B)$ keeps the factor from $A$ on the left, and the formula is an identity between the coefficients of the terms $a_{ij} b_{jl}$, in which no two entries change places. Let $s$ be the number of additions and multiplications by constants that the formula uses on top of the $r$ products, when the entries are numbers. For $n = m^k$, cut the matrices into $m^2$ blocks of size $m^{k-1}$ and apply the formula. With blocks, each of the $s$ operations is an operation on $m^{2(k-1)}$ numbers, and each of the $r$ products is a product of size $m^{k-1}$. So the cost $C(k)$ of this recursion satisfies $C(0) = 1$ and
$$ C(k) \le r\, C(k-1) + s\, m^{2(k-1)}. $$
Divide by $r^k$ and use $m^{2(k-1)} \le r^{k-1}$, which holds because $m^2 \le r$: then $C(k)/r^k \le C(k-1)/r^{k-1} + s/r$, so $C(k)/r^k \le 1 + sk$. With $\tau = \log_m r$ we have $r^k = (m^k)^{\tau} = n^{\tau}$ and $k = \log_m n$, so
$$ C(k) \le (1 + s \log_m n)\, n^{\tau}. $$
For other $n$, add zero rows and columns up to the next power $m^k < mn$, which multiplies the bound by at most the constant $m^{\tau}$. So the cost is $O(n^{\tau} \log n)$, which is $O(n^{\tau + \varepsilon})$ for every $\varepsilon > 0$, and $\omega \le \tau$.
:::

This turns a question about all sizes $n$ into a question about the rank of fixed tensors. For $\langle 2, 2, 2 \rangle$ the answer is known: Winograd proved that seven multiplications are necessary, so its rank is exactly 7 [@winograd1971]. For $3 \times 3$ matrices the rank is still not known, and a rank of 21 or less for $\langle 3, 3, 3 \rangle$ would beat $\log_2 7$, since $\log_3 21 < 2.78$. In 2022 a search program trained by reinforcement learning found an algorithm for $4 \times 4$ matrices with 47 multiplications in the arithmetic modulo 2, where two levels of Strassen's method use $7^2 = 49$ [@fawzi2022].

The bounds on $\omega$ after 1979 do not come from the rank of a small tensor. They use tensors that are limits of tensors of small rank, like the tensor $t$ of @eq:tp-w-tensor, which has rank 3 but is a limit of tensors of rank 2. They also use large tensors that contain many copies of a matrix product in a disguised form. @fig:tp-omega-bounds shows the record by year. The bound of Coppersmith and Winograd from 1990, $\omega < 2.3755$, stood for twenty years, and the improvements since 2010 are in the third and fourth decimal places. The bound $\omega < 2.371552$ is from 2024 [@vassilevskawilliams2024], and later work has lowered it a little more, in the fourth decimal place. Whether $\omega = 2$ is open.

::: figure fig:tp-omega-bounds {fig=a2-tp-omega-bounds width=0.85}
Upper bounds for $\omega$ by the year of publication, from Strassen's $\log_2 7 \approx 2.807$ in 1969 to $2.371552$ in 2024. Each dot is a published bound, and the step line is the best bound known in each year. The bottom edge at 2 is the lower bound, and the dashed line at 3 is the school method. The list of papers is in the data file next to the figure script.
:::

These algorithms are not used to multiply matrices. The constants hidden in $O(n^{\omega})$ are so large that the methods would pay only for matrices far larger than any computer can hold. Strassen's method is the exception, and it has a cost in accuracy. The school method in floating point gives each entry of $AB$ with an error bounded by a small multiple of $\sum_j |a_{ij}|\,|b_{jl}|$. Strassen's method satisfies only a bound in terms of the norms $\|A\|\,\|B\|$, so an entry of $AB$ that is small compared to the whole product can lose all its digits [@higham2002, Chapter 23]. Chapter 14 returns to the errors of floating point.

::: check chk:tp-rank
1. Compute $AB$ for $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$ with the seven products of @prop:tp-strassen.
2. Which upper bound for $\omega$ would an algorithm give that multiplies $3 \times 3$ matrices with 23 multiplications? Is it better than $\log_2 7$?
3. Why does the proof of @thm:tp-rank-omega need the entries of the matrices to be allowed not to commute?
:::
