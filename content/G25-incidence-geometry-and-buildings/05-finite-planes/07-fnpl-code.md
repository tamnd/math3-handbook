---
title: The code of a plane
---

The theorem of Bruck and Ryser uses the matrix $A$ over the rational numbers. Over a finite field the same matrix carries more information. Its rows span a vector space of words. The words of smallest weight are the lines and their multiples, and for $p = 2$ each hyperoval is orthogonal to all words of the space. This is the tool that the computer search for the plane of order $10$ used. In this section $\Pi$ is a projective plane of order $n$ with points $P_1, \dots, P_v$, $v = n^2 + n + 1$, and $p$ is a prime.

## Words, weights and the code

We work in the vector space $\mathbb{F}_p^v$. Its elements are *words*, and the coordinates are indexed by the points of $\Pi$. A *linear code* is a subspace of $\mathbb{F}_p^v$. The *weight* $\mathrm{wt}(c)$ of a word $c$ is the number of its nonzero coordinates, and the *support* of $c$ is the set of points where $c$ is not $0$. The dot product is $c \cdot c' = \sum_i c_i c'_i$, and the *dual* of a code $C$ is $C^\perp = \{c' : c \cdot c' = 0 \text{ for all } c \in C\}$. Since the dot product is nondegenerate, $\dim C + \dim C^\perp = v$.

For a set $S$ of points let $\chi_S$ be the word with the entry $1$ at the points of $S$ and $0$ elsewhere. So the word $\chi_L$ of a line $L$ is the row of $L$ in the incidence matrix $A$, read modulo $p$.

::: definition def:fnpl-code (The code of a plane) {lean="none: this library has not stated it yet"}
The **code of a projective plane** $\Pi$ over $\mathbb{F}_p$ is the subspace $C_p(\Pi) \subseteq \mathbb{F}_p^v$ spanned by the words $\chi_L$ of the lines $L$. Its dimension is the rank of $A$ over $\mathbb{F}_p$, the *$p$-rank* of $\Pi$.
:::

For $c = \sum_L a_L \chi_L$ and a line $M$ we have
$$ c \cdot \chi_M = \sum_L a_L |L \cap M| = \sum_{L \ne M} a_L + (n + 1) a_M = \sigma + n a_M , \qquad \sigma = \sum_L a_L . $$ {#eq:fnpl-code-dot}
If $p$ divides $n$, then $c \cdot \chi_M = \sigma$ for every line $M$. So $\sigma$ then depends only on $c$, and not on the choice of the $a_L$. We write $\sigma(c)$. The map $c \mapsto \sigma(c)$ is linear, and $\sigma(\chi_L) = 1$.

Only primes that divide $n$ give interesting codes. If $p$ does not divide $n (n + 1)$, then $\det A = \pm (n + 1) n^{n(n + 1)/2}$ is not divisible by $p$ by @prop:fnpl-matrix, so $A$ is invertible over $\mathbb{F}_p$ and $C_p(\Pi) = \mathbb{F}_p^v$. @exr:fnpl-rank-coprime treats also the primes that divide $n + 1$.

::: example ex:fnpl-code-two (The binary code of the Fano plane)
Let $\Pi$ be the plane of order $2$ and $p = 2$. The program finds that $C_2(\Pi)$ has dimension $4$, so it has $16$ words. Their weights are: $0$ once, $3$ seven times (the lines), $4$ seven times (the complements of the lines) and $7$ once (the word with all entries $1$). Indeed, let $L$, $M$ and $N$ be the three lines through a point $X$. Each point other than $X$ is on exactly one of them, and $X$ is on all three. So $\chi_L + \chi_M + \chi_N = \mathbf{1}$, the word with all entries $1$, and $\chi_L + \chi_M = \mathbf{1} + \chi_N$ is the word of the complement of $N$. Here $n = 2$, and $\sigma(c) = c \cdot \chi_M$ is $1$ for the words of weight $3$ and $7$ and $0$ for the words of weight $0$ and $4$.
:::

## The dimension

To state the main theorem we add one coordinate. Let $\infty$ be a new index, and give $\mathbb{F}_p^{v + 1}$ the symmetric bilinear form
$$ \langle (x, x_\infty), (y, y_\infty) \rangle = x \cdot y - x_\infty y_\infty . $$ {#eq:fnpl-form}
Its matrix is diagonal with entries $\pm 1$, so it is nondegenerate, and $\dim U + \dim U^\perp = v + 1$ for each subspace $U$. For a line $L$ let $\hat\chi_L = (\chi_L, 1)$. The *extended code* $\hat C_p(\Pi)$ is the span of the words $\hat\chi_L$.

Here is the plan of the proof.

1. Two extended line words are orthogonal for @eq:fnpl-form, and so is each with itself. So $\hat C \subseteq \hat C^\perp$, and $\dim \hat C \le (v + 1)/2$.
2. Leaving out the coordinate $\infty$ does not lower the dimension, so $\dim C = \dim \hat C$.
3. Over the integers $A$ has a Smith normal form, and the $p$-rank is the number of its diagonal entries that $p$ does not divide.
4. The power of $p$ in $\det A$ is $p^{n(n + 1)/2}$. So at most $n(n + 1)/2$ diagonal entries are divisible by $p$, and $\dim C \ge v - n(n + 1)/2 = (v + 1)/2$.

::: theorem thm:fnpl-code (The $p$-rank when $p$ divides $n$ once) {lean="none: Mathlib has no codes of planes; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Let $\Pi$ be a projective plane of order $n$, and let $p$ be a prime with $p \mid n$ and $p^2 \nmid n$. Let $C = C_p(\Pi)$ and $\hat C = \hat C_p(\Pi)$.

1. Then $\dim C = (n^2 + n + 2)/2$.
2. The extended code is self-dual for @eq:fnpl-form: $\hat C^\perp = \hat C$.
3. The dual code is $C^\perp = \{c \in C : \sigma(c) = 0\}$. In particular $C^\perp \subseteq C$.
:::

::: proof
*Step 1.* For lines $L \ne M$ we have $\langle \hat\chi_L, \hat\chi_M \rangle = |L \cap M| - 1 = 0$. Also $\langle \hat\chi_L, \hat\chi_L \rangle = (n + 1) - 1 = n = 0$ in $\mathbb{F}_p$. The form is bilinear, so $\hat C \subseteq \hat C^\perp$. Then $2 \dim \hat C \le \dim \hat C + \dim \hat C^\perp = v + 1$.

*Step 2.* The map $(x, x_\infty) \mapsto x$ maps $\hat C$ onto $C$. Let $\sum_L a_L \hat\chi_L$ be in its kernel, so $\sum_L a_L \chi_L = 0$. Then @eq:fnpl-code-dot gives $0 = \sigma + n a_M = \sigma$. The coordinate $\infty$ of $\sum_L a_L \hat\chi_L$ is $\sigma = 0$. So the kernel is $0$, and $\dim \hat C = \dim C$. With Step 1, $\dim C \le (v + 1)/2 = (n^2 + n + 2)/2$.

*Step 3.* By @thm:snf-smith there are integer matrices $U, W$ with determinant $\pm 1$ such that $U A W = \Delta$ is diagonal, $\Delta = \mathrm{diag}(d_1, \dots, d_v)$. So $U$ and $W$ are invertible modulo $p$, and $A$ and $\Delta$ have the same rank over $\mathbb{F}_p$. The rank of $\Delta$ over $\mathbb{F}_p$ is the number of $d_i$ that $p$ does not divide.

*Step 4.* We have $d_1 \cdots d_v = \pm \det A = \pm (n + 1) n^{n(n + 1)/2}$ by @prop:fnpl-matrix, and this is not $0$. The prime $p$ does not divide $n + 1$, and $p$ divides $n$ exactly once. So the power of $p$ in $d_1 \cdots d_v$ is exactly $p^{n(n + 1)/2}$. Each $d_i$ that $p$ divides gives at least one factor $p$. So at most $n(n + 1)/2$ of the $d_i$ are divisible by $p$, and
$$ \dim C \ge v - \frac{n (n + 1)}{2} = \frac{n^2 + n + 2}{2} . $$
With Step 2 this proves part 1.

*Part 2.* By part 1 and Step 2, $\dim \hat C = (v + 1)/2$, and $\dim \hat C^\perp = v + 1 - (v + 1)/2 = (v + 1)/2$. With $\hat C \subseteq \hat C^\perp$ from Step 1 the two spaces are equal.

*Part 3.* Let $C_\sigma = \{c \in C : \sigma(c) = 0\}$. Since $\sigma$ is linear and $\sigma(\chi_L) = 1$, $C_\sigma$ has dimension $\dim C - 1 = (v - 1)/2$. By @eq:fnpl-code-dot each $c \in C_\sigma$ has $c \cdot \chi_M = 0$ for all lines $M$, so $C_\sigma \subseteq C^\perp$. Also $\dim C^\perp = v - (v + 1)/2 = (v - 1)/2$. So $C_\sigma = C^\perp$.
:::

This is Theorem 13.3 in Moorhouse's notes, and the proof follows the one there [@moorhouse2007]. For $\mathbf{P}^2(\mathbb{F}_p)$ the theorem gives the $p$-rank $(p^2 + p + 2)/2$. When $p^2$ divides $n$, the theorem says nothing, and the rank can be smaller. For the planes $\mathbf{P}^2(\mathbb{F}_q)$ with $q = p^e$ the $p$-rank is $\binom{p + 1}{2}^e + 1$. This is stated here and not proved, and it is Theorem 21.1 in the same notes for the case of planes [@moorhouse2007]. @fig:fnpl-code compares the two numbers for $q \le 9$.

::: figure fig:fnpl-code {fig=g25-fnpl-code width=0.8}
The $p$-rank of $\mathbf{P}^2(\mathbb{F}_q)$ for $q = p^e \le 9$, computed by the program, as dots, and the number $(q^2 + q + 2)/2$ as rings. The height is the value. For $q = 2, 3, 5, 7$ the prime $p = q$ divides $q$ once, and the two agree, as @thm:fnpl-code says. For $q = 4, 8, 9$ the rank is $10$, $28$ and $37$, below $11$, $37$ and $46$.
:::

::: example ex:fnpl-code-three (The ternary code of the plane of order 3)
For $n = 3$ and $p = 3$ the theorem gives $\dim C = (9 + 3 + 2)/2 = 7$, and the program finds the $3$-rank $7$. The extended code has length $14$ and dimension $7$, and it is self-dual for $x \cdot y - x_\infty y_\infty$. Over $\mathbb{F}_3$ we have $-1 = 2$, so the form is $x \cdot y + 2 x_\infty y_\infty$. For $n = 2$ and $p = 2$ the theorem gives $\dim C = 4$, as in @ex:fnpl-code-two. There $-1 = 1$, the form is the ordinary dot product of $\mathbb{F}_2^8$, and the extended words have the weights $0$, $4$ and $8$. Coding theory calls this code the extended Hamming code of length $8$.
:::

## Small words

The next lemma is about sets that meet every line. Sets of this kind come back in @exr:fnpl-blocking.

::: lemma lem:fnpl-blocking (Sets that meet every line) {lean="none: this library has not stated it yet"}
Let $B$ be a set of points of a projective plane of order $n$ that meets every line. Then $|B| \ge n + 1$, and $|B| = n + 1$ if and only if $B$ is a line.
:::

::: proof
If $B$ contains all points, then $|B| = v > n + 1$. Otherwise let $P \notin B$. The $n + 1$ lines through $P$ each contain a point of $B$, and two of them share only $P$. So $|B| \ge n + 1$. A line meets every line, so a line is such a set with $n + 1$ points.

Let $|B| = n + 1$. Then each line through a point $P \notin B$ contains exactly one point of $B$. Suppose that $B$ is not a line. Take two points $X \ne Y$ in $B$. The line $XY$ is not contained in $B$, since otherwise $B$ contains a line with $n + 1$ points and is equal to it. So there is a point $P \in XY$ with $P \notin B$. The line $XY$ through $P$ contains the two points $X$ and $Y$ of $B$. This is a contradiction, so $B$ is a line.
:::

::: theorem thm:fnpl-weight (The smallest words) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a projective plane of order $n$, let $p$ be a prime that divides $n$, and let $c \ne 0$ be a word of $C_p(\Pi)$.

1. If $\sigma(c) = 0$, then $\mathrm{wt}(c) \ge n + 2$.
2. In all cases $\mathrm{wt}(c) \ge n + 1$, and $\mathrm{wt}(c) = n + 1$ if and only if $c$ is a nonzero multiple of a line word $\chi_L$.
3. Let $p = 2$. If $\sigma(c) = 0$ and $\mathrm{wt}(c) = n + 2$, then the support of $c$ is a hyperoval.
:::

::: proof
Let $S$ be the support of $c$. By @eq:fnpl-code-dot, $c \cdot \chi_M = \sigma(c)$ for every line $M$.

*Part 1.* Let $\sigma(c) = 0$ and $x \in S$. For each of the $n + 1$ lines $M$ through $x$ we have $0 = c \cdot \chi_M = c_x + \sum_{y \in M, y \ne x} c_y$ with $c_x \ne 0$. So $M$ contains a point of $S$ other than $x$. These lines share only $x$, so $|S| \ge 1 + (n + 1) = n + 2$.

*Part 2.* If $\sigma(c) = 0$, part 1 gives $\mathrm{wt}(c) \ge n + 2$. Let $\sigma(c) \ne 0$. Then $c \cdot \chi_M \ne 0$ for every line $M$, so every line meets $S$. By @lem:fnpl-blocking, $|S| \ge n + 1$, with equality only if $S$ is a line $L$. In that case let $x \in L$ and let $M \ne L$ be a line through $x$. Then $M \cap S = \{x\}$, so $c_x = c \cdot \chi_M = \sigma(c)$. So $c = \sigma(c) \chi_L$. Conversely a nonzero multiple of $\chi_L$ has weight $n + 1$.

*Part 3.* Let $p = 2$, $\sigma(c) = 0$ and $|S| = n + 2$. Let $x \in S$. By the proof of part 1, each of the $n + 1$ lines through $x$ contains another point of $S$. There are only $n + 1$ other points, so each line through $x$ contains exactly one of them. So no line contains three points of $S$, and $S$ is an arc with $n + 2$ points, a hyperoval.
:::

For $p = 2$ the condition $\sigma(c) = 0$ is the condition that $c$ has even weight. Indeed the word $\mathbf{1}$ with all entries $1$ satisfies $\chi_L \cdot \mathbf{1} = n + 1 = 1$ in $\mathbb{F}_2$, so $c \cdot \mathbf{1} = \sigma(c)$, and $c \cdot \mathbf{1}$ is the weight of $c$ modulo $2$.

::: example ex:fnpl-code-four (The binary code of the plane of order 4)
For $\mathbf{P}^2(\mathbb{F}_4)$ and $p = 2$ the prime divides $n = 4$ twice, and @thm:fnpl-code does not apply. The program finds $\dim C = 10$, so $C$ has $1024$ words, with the weights
$$ 0^{1}, \ 5^{21}, \ 8^{210}, \ 9^{280}, \ 12^{280}, \ 13^{210}, \ 16^{21}, \ 21^{1} , $$
where $w^{m}$ means $m$ words of weight $w$. The $21$ words of weight $5$ are the lines, as @thm:fnpl-weight says. There is no word of weight $6$. So the $168$ hyperovals of @ex:fnpl-conic-four are not words of $C$. A hyperoval meets each line in $0$ or $2$ points, so its word is in $C^\perp$, which here has dimension $21 - 10 = 11$. The program finds exactly $168$ words of weight $6$ in $C^\perp$, so these are the hyperovals.
:::

::: check chk:fnpl-code
1. What is $\dim C_5(\mathbf{P}^2(\mathbb{F}_5))$, and what is the length of the extended code?
2. Let $p \mid n$, and let $c = \chi_L - \chi_M$ for two lines $L \ne M$. What are $\sigma(c)$ and $\mathrm{wt}(c)$? Does this agree with @thm:fnpl-weight?
3. In the binary code of a plane of order $n \equiv 2 \pmod 4$, why does each word $\chi_L$ have odd weight?
:::
