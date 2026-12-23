---
title: Simplex codes
---

The Hamming code has many words and a small distance. Its dual has few words and a large distance.

::: definition def:hgol-simplex (Simplex code)
Let $r \ge 2$. The **simplex code** of dimension $r$ over $\mathbb{F}_q$ is the dual code of $\operatorname{Ham}(r, q)$.
:::

::: lean def:hgol-simplex
:::

By @thm:lcod-dual-dimension the check matrix $H$ of the Hamming code is a generator matrix of the simplex code. So its codewords are the words $aH = (a \cdot h_1, \dots, a \cdot h_n)$ with $a \in \mathbb{F}_q^r$. There is one letter for each class of proportional vectors.

::: theorem thm:hgol-simplex-weights (All weights are equal) {lean="none: needs a count of the projective points outside a hyperplane for the row space; the proof is long"}
For $r \ge 2$ the simplex code of dimension $r$ over $\mathbb{F}_q$ is an $[n, r, q^{r-1}]_q$ code with $n = (q^r - 1)/(q - 1)$. Every nonzero codeword has weight $q^{r-1}$, and every two different codewords have distance $q^{r-1}$.
:::

::: proof
Let $a \ne 0$. The weight of $aH$ is the number of columns $h_j$ with $a \cdot h_j \ne 0$. The vectors $v \in \mathbb{F}_q^r$ with $a \cdot v = 0$ form a subspace of dimension $r - 1$. So there are $q^r - q^{r-1} = q^{r-1}(q - 1)$ vectors $v$ with $a \cdot v \ne 0$. None of them is zero, and with $v$ each nonzero multiple of $v$ has the property too. So they form $q^{r-1}$ whole classes of $q - 1$ vectors. Each class has one column of $H$, so the weight is $q^{r-1}$.

The rank of $H$ is $r$, so the dimension is $r$. The distance of two codewords is the weight of their difference, which is a nonzero codeword.
:::

A code in which every two different words have the same distance is called equidistant.

::: example ex:hgol-simplex-seven (The [7,3,4] simplex code)
For $q = 2$ and $r = 3$ the rows of @eq:hamming-matrix generate the eight words of @fig:hgol-simplex. Seven of them have weight 4, as @ex:lcod-dual-pairs found. The three 0s of each nonzero word are at the positions of one triple of @fig:hgol-lines, since the vectors $v \ne 0$ with $a \cdot v = 0$ are three vectors with the sum 0.
:::

::: figure fig:hgol-simplex {fig=d5-hgol-simplex width=0.9}
The eight words of the $[7, 3, 4]$ simplex code. A dark cell is a 1. At the right, the table of their distances: 0 on the diagonal, and 4 for every pair of different words.
:::

The name comes from geometry. For $q = 2$ read each codeword as a point of $\mathbb{R}^n$ with the coordinates 0 and 1. Two words that differ in $2^{r-1}$ positions are points at the Euclidean distance $\sqrt{2^{r-1}}$. So the $2^r = n + 1$ codewords are points of $\mathbb{R}^n$ with all distances equal. They are the corners of a regular simplex. For $n = 3$ the words $000$, $110$, $101$, $011$ are four corners of a cube, and they form a regular tetrahedron.

## Few words, far apart

The relative distance of the simplex code is $q^{r-1}(q - 1)/(q^r - 1)$, a little more than $1 - 1/q$. For binary codes this is a little more than $1/2$. By @exr:lcod-half-weights a binary $[n, k, d]$ code has $d \le n 2^{k-1}/(2^k - 1)$. The binary simplex codes have equality.

The price is the rate $r/n$, which tends to 0. For $r = 7$ the simplex code is a $[127, 7, 64]$ code. It corrects 31 errors and sends 7 bits in 127. Its dual is the $[127, 120, 3]$ Hamming code. Chapter 10 shows how the weights of a code fix the weights of its dual, and so finds the weights of the Hamming codes.

::: check chk:hgol-simplex
1. Give the parameters of the simplex code of dimension 3 over $\mathbb{F}_3$. How many errors does it correct?
2. Find the weight of the word $aH$ for $a = 11$ and the columns $10$, $01$, $11$, $21$ over $\mathbb{F}_3$, and compare with the theorem.
3. Delete one position of the $[7, 3, 4]$ simplex code. Which parameters does the new code have, and is it equidistant?
:::
