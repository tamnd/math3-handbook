---
title: Generator matrices
---

A subspace is known when we know a basis. We write the basis vectors as the rows of a matrix.

::: definition def:lcod-generator (Generator matrix)
A **generator matrix** of an $[n, k]_q$ code $C$ with $k \ge 1$ is a $k \times n$ matrix $G$ over $\mathbb{F}_q$ whose rows form a basis of $C$.
:::

::: lean def:lcod-generator
:::

So $C$ is the [[row-space|row space]] of $G$ (@def:row-space), and $G$ has rank $k$. A message is a row $m \in \mathbb{F}_q^k$, and the encoder computes $mG$, the combination of the rows with the coefficients $m_1, \dots, m_k$. The map is a linear bijection from $\mathbb{F}_q^k$ to $C$, since the rows are a basis.

A binary $[400, 200]$ code has $2^{200}$ codewords, but its generator matrix has $200 \cdot 400 = 80\,000$ bits, which is 10 kilobytes. To encode a message we add at most 200 rows.

::: example ex:lcod-hamming-generator (A generator matrix of the Hamming code)
@alg:hamming puts the data bits at the places 3, 5, 6 and 7. It encodes the messages 1000, 0100, 0010 and 0001 as the rows $1110000$, $1001100$, $0101010$ and $1101001$ of a matrix $G$. The columns 3, 5, 6 and 7 hold the identity matrix, so the rows are independent and span the code of dimension 4. The message $1011$ gives $1110000 + 0101010 + 1101001 = 0110011$, as in @fig:lcod-opening and @ex:hamming-run.
:::

## Systematic form

A code has many generator matrices, one for each ordered basis. Row operations change the basis and not the code.

::: theorem thm:lcod-systematic (Systematic form) {lean="none: needs a permutation of the positions that brings an information set to the front; the proof with block matrices is long"}
Let $C$ be an $[n, k]_q$ code with $k \ge 1$. After a suitable permutation of the $n$ positions, $C$ has a generator matrix of the form $[\, I_k \mid A \,]$ with a $k \times (n - k)$ matrix $A$.
:::

::: proof
Let $G_0$ be a generator matrix of $C$. Row operations bring it to [[reduced-echelon-form|reduced echelon form]] (@thm:rref-exists), and the rows of the result still form a basis of $C$. The rank is $k$, so there are $k$ pivots, and the pivot columns are the columns of $I_k$ in order. Move the pivot columns to the front, and keep the order of the other columns. The matrix is now $[\, I_k \mid A \,]$, and it generates the permuted code.
:::

A generator matrix $[\, I_k \mid A \,]$ is in systematic form. The codeword is $mG = (m, mA)$. The message stands in the first $k$ positions, and the other $n - k$ positions hold the checks.

::: algorithm alg:lcod-systematic (Systematic form over $\mathbb{F}_q$)
Input: a $k \times n$ matrix $G$ over $\mathbb{F}_q$ of rank $k$. Output: $[\, I_k \mid A \,]$ and the permutation $\pi$ of the columns, where $\pi(j)$ is the old place of the new column $j$. At the start $\pi$ is the identity.

1. for $i = 1, \dots, k$
2. | find the first column $j \ge i$ with a nonzero entry in a row $r \ge i$
3. | swap the rows $i$ and $r$, swap the columns $i$ and $j$, and record the swap in $\pi$
4. | multiply row $i$ by the inverse of its entry in column $i$
5. | for each row $t \ne i$, subtract from row $t$ the multiple of row $i$ that clears its entry in column $i$
6. return the matrix and $\pi$
:::

Step 2 always finds a column when the rank is $k$. The function `Systematic` in `examples/D5/linear` does these steps modulo a prime $p$.

::: example ex:lcod-systematic (A code that needs a swap)
Take the columns of the matrix of @ex:lcod-hamming-generator in the order 1, 3, 5, 7, 2, 4, 6. The new matrix is the first one in @fig:lcod-systematic. The first three passes clear the columns 1, 2 and 3. Then row 4 is zero in column 4, so the algorithm swaps the columns 4 and 5. After the last pass $A$ has the rows 101, 110, 111 and 011.
:::

::: figure fig:lcod-systematic {fig=d5-lcod-systematic width=1}
@alg:lcod-systematic on a $4 \times 7$ binary matrix. The tinted columns are finished. After three passes the columns 4 and 5 (thick frame) change places.
:::

## Information sets

For a set $I$ of positions, let $G_I$ be the matrix of the columns of $G$ with index in $I$.

::: definition def:lcod-information-set (Information set)
Let $C$ be an $[n, k]_q$ code with the generator matrix $G$. A set $I$ of $k$ positions is an **information set** of $C$ when $G_I$ is invertible.
:::

::: lean def:lcod-information-set
:::

The choice of $G$ does not matter, since another generator matrix is $BG$ with $B$ invertible, and $(BG)_I = B G_I$. When $I$ is an information set, the letters of a codeword at $I$ determine it: from $c_I = m G_I$ we get $m = c_I G_I^{-1}$ and $c = mG$. So each choice of $k$ letters at $I$ belongs to exactly one codeword. When $G_I$ is singular, some $m \ne 0$ has $m G_I = 0$, and the nonzero codeword $mG$ is zero on all of $I$.

::: example ex:lcod-information-sets (Information sets of the Hamming code)
The places 3, 5, 6, 7 of the data bits form an information set. The places 1, 3, 5, 7 do not: the codeword $0101010$ is zero there. Of the 35 sets of four positions, 28 are information sets. The other seven are the sets where a codeword of weight 3 is zero.
:::

By @thm:lcod-systematic every code with $k \ge 1$ has an information set.

## Equivalent codes

::: definition def:lcod-equivalent (Equivalent codes)
Two linear codes $C$ and $C'$ of length $n$ over $\mathbb{F}_q$ are **equivalent codes** when $C'$ is the set of the words $(a_1 c_{\pi(1)}, \dots, a_n c_{\pi(n)})$ with $c \in C$. Here $\pi$ is one fixed permutation of $\{1, \dots, n\}$, and $a_1, \dots, a_n \in \mathbb{F}_q$ are fixed and nonzero.
:::

::: lean def:lcod-equivalent
:::

For $q = 2$ the scalars are all 1, so equivalence is a permutation of the positions. Equivalent codes have the same $n$, $k$ and $d$, and the same number of codewords of each weight.

::: definition def:lcod-automorphism (Automorphism group)
The **automorphism group of a code** $C$ over $\mathbb{F}_2$ of length $n$ is the group $\operatorname{Aut}(C)$ of the permutations of the $n$ positions that map $C$ onto itself.
:::

::: lean def:lcod-automorphism
:::

To test a permutation it is enough to look at the rows of $G$, because the image of $C$ is spanned by the permuted rows and has the size of $C$.

::: algorithm alg:lcod-automorphisms (Automorphisms by search)
Input: a generator matrix $G$ and a parity check matrix $H$ of a binary code of length $n$.

1. for each permutation $\pi$ of the $n$ positions
2. | for each row $g$ of $G$, let $g'$ be $g$ with its entries moved by $\pi$
3. | if $H g'^{\mathsf T} = 0$ for all rows, output $\pi$
:::

::: lean alg:lcod-automorphisms
:::

The matrix $H$ tests membership in $C$, as @sec:lcod-parity explains.

::: example ex:lcod-aut-hamming (The symmetries of the Hamming code)
For the [7,4] code the program tries $7! = 5040$ permutations and finds 168 automorphisms. The group acts on the set of codes of length 7, and the codes equivalent to the Hamming code are its orbit. The [[stabilizer]] of the code is its automorphism group. So by @thm:act-orbit-stabilizer there are $5040/168 = 30$ different codes of length 7 equivalent to it. @ex:lcod-gl3 explains the number 168.
:::

::: check chk:lcod-generator
1. Find a generator matrix of the even weight code of length 4 in systematic form.
2. Which sets of two positions are information sets of the code $\{0000, 1100, 0011, 1111\}$?
3. Are the codes $\{000, 110\}$ and $\{000, 011\}$ equivalent? Are $\{000, 110\}$ and $\{000, 111\}$?
:::
