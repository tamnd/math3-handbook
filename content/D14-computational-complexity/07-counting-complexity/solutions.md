---
title: Solutions
---

## Check yourself

::: answer chk:shrp-opening
1. The new terms are the products with $m_{22}$: $m_{11} m_{22} m_{33} = 0$, and $m_{13} m_{22} m_{31} = 1$ for the odd permutation $3, 2, 1$. So the permanent is $3 + 1 = 4$, and the determinant is $1 - 1 = 0$.
2. Permutations of the rows, permutations of the columns, and the transposition. If we multiply a row by $c$, the permanent is multiplied by $c$.
3. One cover, which consists of all loops. With the arc from $n$ to $1$ and $n \geq 2$ there are two: the loops, and the cycle through all vertices.
:::

::: answer chk:shrp-class
1. We must leave out exactly one certificate. The machine for $B$ sees one word $y$ and does not know if it is the one to leave out, for example the least certificate. Whether a smaller certificate exists is a question of the type $\mathrm{NP}$.
2. The first has three, the second has seven: six with $x_1 \vee x_2$ true and one with $x_1 = x_2 = 0$, $z = 1$. The factor between the counts depends on the formula, so the number is lost.
3. Three vertices with all six arcs, and a fourth vertex without arcs. The three cycles with two arcs give $3 \cdot 2^2 = 12$ cycles, and the two cycles with three arcs give $2 \cdot 2^3 = 16$. The sum $28$ is more than $2^4$.
:::

::: answer chk:shrp-valiant
1. $p = 3$ and $q = 0$, so the variable graph has three vertices: the base with a loop for the empty false cycle, and two more on the true cycle. The matrix has $12 + 4 + 3 = 19$ rows. One assignment satisfies the formula, so the permanent is $4^3 = 64$.
2. In a determinant each cover has a sign that depends on its cycles. So the covers for the satisfying assignments would not all count with the same sign, and the six conditions for the matrix $X$ would change too. A determinant can be computed in polynomial time.
3. Only the second row has an entry in the first column that is not $0$. So
$$ \operatorname{perm} X = \operatorname{perm} \begin{pmatrix} 1 & -1 & -1 \\ 1 & 1 & 2 \\ 1 & 3 & 0 \end{pmatrix} = 1 \cdot 6 - 1 \cdot (0 + 2) - 1 \cdot (3 + 1) = 0 . $$
:::

::: answer chk:shrp-zero-one
1. $5 = 101$ in binary, so $k = 2$ and there are five new vertices $a_2, a_1, a_0, b_2, b_1$. From $a_2$ there are four ways, from $a_0$ one way.
2. If the modulus is not larger, different values of $s$ can give the same remainder. For $2^{6m} = 4^{3m}$ the remainder is $0$ for each formula.
3. The point $t = n + 1$ is $0$ in $\mathbb{F}_p$. There $A + tR = A$, which is not a random matrix, and $\beta$ may be wrong at $A$.
:::

::: answer chk:shrp-unique
1. The smallest set has $|S| = 1 = 2^{2-2}$, and $k = 2$ fits it. So the numbers $2, \dots, n + 1$ are enough for all sizes, and a longer list would make the probability of each number smaller.
2. The words $000$ and $111$ both survive or both do not if $a \cdot 111 = 0$. If $a \cdot 111 = 1$, exactly one survives. So the probability is $\frac12$.
3. The word $0$ survives always. Part 1 is true for two different words $y, z \neq 0$: they are linearly independent over $\mathbb{F}_2$, so $a \cdot y$ and $a \cdot z$ are two independent fair bits.
:::

::: answer chk:shrp-parity
1. Before it says "even", and we cannot distinguish $6$ from $0$. After the equation it says "odd", so there is a satisfying assignment.
2. A product of any number of factors is odd if and only if all are odd. But a certificate for the product would be a list of $2^n$ certificates, and this is too long.
3. The word $v$ is chosen before the quantifier over $y$, and the machine for $C$ uses it for all $y$. With an error of $\frac13$ for each $y$ the union bound over $2^{q(n)}$ words gives nothing, and possibly each $v$ is wrong for some $y$.
:::

::: answer chk:shrp-toda
1. $i = \lceil \log 8 \rceil = 3$ and $K = 8$. The modulus is $2^8 = 256$.
2. $G(x) \equiv -3 \equiv 13 \pmod{16}$.
3. If $t \equiv 0 \pmod m$, then $t^2 \equiv 0 \pmod{m^2}$. But for $t \equiv -1 \pmod m$ the value $t^2$ has no fixed residue modulo $m^2$: for $m = 4$ we have $3^2 = 9$ and $7^2 = 49 \equiv 1 \pmod{16}$.
:::

::: answer chk:shrp-approximate
1. For $S = \emptyset$ no word ever survives, so already $k = 1$ would have a majority for "no", and the answer would be a positive number. The bound $|T| > \frac{1}{16} \cdot 2^{k^*}$ for $k^* = 1$ uses $|S| \geq 1$.
2. $\ell = 12$, $M = 60$ and $t = 4 \cdot 73 = 292$. There are $63$ values of $k$.
3. For $\ell = 1$ up to the factor $8$, and for $\ell = 3$ up to the factor $8^{1/3} = 2$.
:::

::: answer chk:shrp-sampling
1. $|S_1| = |S_2| = 2$, so $|U| = 4 = 2^L$. We have $s = 3$, and a hit has the probability $\frac34$.
2. Then $2^L H / t$ approximates $|U|$, the sum of the sizes of the $S_i$. This can be $m$ times as large as $s$.
3. No. The error for $\neg \varphi$ is relative to the count for $\neg \varphi$, which can be near $2^n$. If $\varphi$ has few satisfying assignments, the error is larger than $\mathrm{\#SAT}(\varphi)$.
:::

::: answer chk:shrp-link-chains
1. It has $8$ matchings: $5$ without $e_4$, and $3 = 2 + 1$ matchings of the first two edges together with $e_4$. So $\rho_4 = \frac58$.
2. If we remove $e_i$ from a perfect matching, the rest is not perfect. So $N_{i-1} \geq \frac12 N_i$ can be false. The first numbers $N_i$ are $0$ if the graph has vertices, and a ratio can be so small that no sample shows it.
:::

## Exercises

::: solution exr:shrp-three-rows
Expand along the first row: the permanent is $1 \cdot (1 \cdot 1 + 1 \cdot 2) + 2 \cdot (3 \cdot 1 + 1 \cdot 0) = 3 + 6 = 9$, and the determinant is $1 \cdot (1 - 2) - 2 \cdot (3 - 0) = -7$. There are three covers. The three loops have the weight $1$. The loop at $1$ and the cycle through $2$ and $3$ have $1 \cdot 1 \cdot 2 = 2$. The loop at $3$ and the cycle through $1$ and $2$ have $1 \cdot 2 \cdot 3 = 6$. The sum is $9$. There is no arc from $1$ to $3$ or from $3$ to $1$, so no cycle goes through all three vertices.
:::

::: solution exr:shrp-board
For $b_n$ look at the additional square. If it is free, the rest is a $2 \times n$ board. If not, a horizontal domino covers it and the upper square of column $n$. What remains is a board with $n - 1$ columns and one more square, in the lower row. By symmetry this gives $b_{n-1}$.

For $a_n$ look at the last column. If both squares are free, or if a vertical domino covers them, there are $a_{n-1}$ ways each. If two horizontal dominoes cover them, there are $a_{n-2}$ ways. If exactly one of the squares is covered by a horizontal domino, the rest is a board with $n - 2$ columns and one more square. There are two such cases with $b_{n-2}$ ways.

So $a_1 = 2$ and $b_1 = 2 + 1 = 3$. Then $a_2 = 4 + 1 + 2 = 7$, $b_2 = 10$, $a_3 = 14 + 2 + 6 = 22$ and $a_4 = 44 + 7 + 20 = 71$.
:::

::: solution exr:shrp-sums
Let $f$ and $g$ belong to the sets $B_f, B_g \in \mathrm{P}$ and the polynomials $q_f$ and $q_g$. For the product, a certificate is a word $yz$ with $|y| = q_f(|x|)$, $|z| = q_g(|x|)$, $\langle x, y \rangle \in B_f$ and $\langle x, z \rangle \in B_g$. There are $f(x) g(x)$ of them.

For the sum let $q = q_f + q_g$. A certificate is $0 \, y \, 0^{q_g(|x|)}$ with $\langle x, y \rangle \in B_f$, or $1 \, z \, 0^{q_f(|x|)}$ with $\langle x, z \rangle \in B_g$. All these words have the length $1 + q(|x|)$, and the first letter keeps the two kinds apart.
:::

::: solution exr:shrp-fp
Let the machine make at most $q(|x|)$ steps for a polynomial $q$. So $f(x)$ has at most $q(|x|)$ binary digits, and $f(x) < 2^{q(|x|)}$. Let $B$ be the set of all $\langle x, y \rangle$ with $|y| = q(|x|)$ such that $y$, read as a number in binary, is less than $f(x)$. A machine computes $f(x)$ and compares, so $B \in \mathrm{P}$. Exactly $f(x)$ words $y$ are smaller than $f(x)$.
:::

::: solution exr:shrp-pp-oracle
Let $A \in \mathrm{PP}$. Then $x \in A$ if and only if $f(x) > 2^{q(|x|)-1}$ for some $f \in \mathrm{\#P}$ with the polynomial $q$. So one question for $f(x)$ replaces a question about $A$, and $\mathrm{P}^A \subseteq \mathrm{P}^f$.

Let $g \in \mathrm{\#P}$ with the polynomial $q$ and the set $B$, and write $q = q(|z|)$. Let $D$ be the set of all $\langle z, k \rangle$ with $0 \leq k \leq 2^q$ in binary and $g(z) > k$. A machine tosses $q + 1$ coins $c \, y$ with $|y| = q$. For $c = 0$ it accepts if $\langle z, y \rangle \in B$. For $c = 1$ it accepts if $y$ as a number is less than $2^q - k$. So $g(z) + 2^q - k$ of the $2^{q+1}$ words lead to "accept". This is more than half exactly if $g(z) > k$. So $D \in \mathrm{PP}$. With a binary search a machine finds $g(z) \in \{0, \dots, 2^q\}$ with at most $q + 1$ questions to $D$. So $\mathrm{P}^g \subseteq \mathrm{P}^D$.
:::

::: solution exr:shrp-mod-two
(a) The two sums differ only in the signs, and $1 \equiv -1 \pmod 2$. The remainder of $\det M$ modulo $2$ is the determinant of the matrix of the remainders over the field $\mathbb{F}_2$. Elimination computes it with $O(n^3)$ steps, and all numbers are $0$ or $1$.

(b) The permanent of the matrix of the bipartite graph is the number of perfect matchings. If the sides have different sizes, the number is $0$.
:::

::: solution exr:shrp-clause-table
We write $\Rightarrow$ for an outer arc. The only inner arcs at the vertex $3$ go to and from the centre $4$.

| $F$ | the cover |
| --- | --- |
| $\emptyset$ | $1 \to 2 \to 1$ and $3 \to 4 \to 3$ |
| $\{e_1\}$ | $1 \Rightarrow 2 \to 1$ and $3 \to 4 \to 3$ |
| $\{e_2\}$ | $1 \to 2 \Rightarrow 3 \to 4 \to 1$ |
| $\{e_3\}$ | $3 \Rightarrow 1 \to 2 \to 4 \to 3$ |
| $\{e_1, e_2\}$ | $1 \Rightarrow 2 \Rightarrow 3 \to 4 \to 1$ |
| $\{e_2, e_3\}$ | $2 \Rightarrow 3 \Rightarrow 1 \to 4 \to 2$ |
| $\{e_1, e_3\}$ | $3 \Rightarrow 1 \Rightarrow 2 \to 4 \to 3$ |

If $F$ contains neither $e_2$ nor $e_3$, then $3 \to 4$ and $4 \to 3$ are forced. The rest is a cover of $1$ and $2$, so $2 \to 1$ is forced, and from $1$ to $2$ leads $e_1$ or the inner arc. The case $\{e_2\}$ is in the text. For $\{e_3\}$ the vertex $3$ must be entered by $4 \to 3$. The vertex $2$ is then entered by $1 \to 2$, and it can only leave to $4$, since $1$ is taken. For $\{e_1, e_2\}$ the vertex $3$ leaves to $4$. The vertex $1$ is entered from $2$ or $4$, but $2$ uses $e_2$. For $\{e_2, e_3\}$ the centre is entered from $1$, because $2$ and $3$ use outer arcs, and $4 \to 2$ remains. For $\{e_1, e_3\}$ the vertex $3$ is entered by $4 \to 3$, and $2 \to 4$ remains.
:::

::: solution exr:shrp-ryser
Expand the product for a fixed set $S$: it is the sum of $\prod_i m_{i f(i)}$ over all functions $f \colon \{1, \dots, n\} \to S$. Let $P_f = \prod_i m_{i f(i)}$, and let $J$ be the image of $f$. In the whole formula $P_f$ appears for each $S \supseteq J$. So its coefficient is
$$ \sum_{J \subseteq S \subseteq \{1, \dots, n\}} (-1)^{n - |S|} = \sum_{i=0}^{n - |J|} \binom{n - |J|}{i} (-1)^i , $$
where $i = n - |S|$. This is $1$ for $|J| = n$ and $(1 - 1)^{n - |J|} = 0$ otherwise. The functions $f$ with $|J| = n$ are the permutations, so the sum is $\operatorname{perm} M$.
:::

::: solution exr:shrp-parity-oracle
Let $f \in \mathrm{\#P}$ belong to $A$. For a word $u$ and a bit $b$ let $h(u, 1) = f(u)$ and $h(u, 0) = f(u) + 1$. So $h(u, b)$ is odd if and only if $b$ is the right answer to the question "is $u \in A$?", and $h \in \mathrm{\#P}$.

Let a machine with the oracle $A$ decide $B$ and ask at most $T$ questions, with $T$ a polynomial in $|x|$. For a word $y$ and bits $b_1, \dots, b_T$ we run the machine on $\langle x, y \rangle$ and give the bit $b_i$ as the answer to the question number $i$. Let $u_1, \dots, u_{T'}$ be the questions of this run. Let $w(y, b)$ be the product $\prod_{i \leq T'} h(u_i, b_i)$ if the run accepts and $b_i = 0$ for $i > T'$, and $0$ otherwise. For fixed $y$ there is exactly one $b$ with only right answers and $b_i = 0$ after the last question. For all other $b$ the number $w(y, b)$ is even. So $\sum_{y, b} w(y, b)$ has the same parity as the number of the $y$ with $\langle x, y \rangle \in B$. The sum is in $\mathrm{\#P}$ by @lem:shrp-closure.
:::

::: solution exr:shrp-two-sat
The function is in $\mathrm{\#P}$. Let $\Gamma$ be a graph. Take a variable $x_v$ for each vertex and the clause $\neg x_u \vee \neg x_v$ for each edge $uv$. An assignment satisfies all clauses if and only if the vertices with $x_v = 1$ form an independent set. So the reduction is parsimonious, and @exr:shrp-independent-sets gives the hardness. A graph without edges gives the empty formula in the variables $x_v$, with $2^n$ satisfying assignments.
:::

::: solution exr:shrp-naive
(a) Each term has $2^{40}$ satisfying assignments, and one assignment satisfies both. So $s = 2^{41} - 1 = 2\,199\,023\,255\,551$.

(b) One draw is good with probability $s \cdot 2^{-80} < 2^{-39}$. By the union bound a million draws contain a good one with probability less than $10^6 \cdot 2^{-39} \approx 1.8 \cdot 10^{-6}$.

(c) $8 \cdot 2 \cdot 10^2 = 1600$ samples.
:::

::: solution exr:shrp-boxes
The union consists of unit cubes $[c_1, c_1 + 1] \times \dots \times [c_d, c_d + 1]$ with integers $c_j$, and its volume is their number $s$. Let $S_i$ be the set of the unit cubes in the box number $i$. The number $|S_i| = \prod_j (b_j - a_j)$ has polynomially many digits. The pair number $z$ of the set $U$ of the pairs $(i, c)$ with $c \in S_i$ is found as in the proof of @thm:shrp-karp-luby. Subtract sizes to find $i$, and then divide by $b_1 - a_1$, $b_2 - a_2$ and so on. The remainders are the numbers $c_j - a_j$. The sample is a hit if no box before $i$ contains the cube. The rest of the proof is the same, with $8 m e^2$ samples.

The union can be a tiny part of the large box. The boxes $[0, 1]^d$ and $[1, 2]^d$ have together the volume $2$, and the box $[0, 2]^d$ around them has the volume $2^d$.
:::

::: solution exr:shrp-sampling
The machine asks for $s = \mathrm{\#SAT}(\varphi) \geq 1$. Let $2^L$ be the least power of $2$ with $2^L \geq s$. The machine tosses $L$ coins and gets a number $z < 2^L$. If $z \geq s$, it tries again, $k$ times in all. Each try has $z < s$ with probability more than $\frac12$. So all $k$ tries fail with probability less than $2^{-k}$. If $z < s$, then $z$ is uniform in $\{0, \dots, s - 1\}$.

Now the machine finds the satisfying assignment number $z$ in the order of the words. For $i = 1, \dots, n$ it adds to $\varphi$ the clauses with one literal that fix $x_1, \dots, x_{i-1}$ at the chosen values and $x_i$ at $0$. It asks for the count $c$ of the new formula. If $z < c$, it chooses $x_i = 0$. Otherwise it subtracts $c$ from $z$ and chooses $x_i = 1$. Different $z$ lead to different assignments, and all $s$ of them occur.
:::

::: solution exr:shrp-independent-sets
*Part 1.* A matching of the new graph consists of a matching of $\Gamma$ with $i$ edges, and of a choice for each of the $n - i$ vertices of the first side that are still free. This choice is one of the $k$ new neighbours, or none. So the number is $\sum_{i=0}^{n} m_i (k+1)^{n-i}$.

*Part 2.* This is a polynomial in $k + 1$ of degree at most $n$ with the coefficients $m_i$. Its values for $k = 0, \dots, n$ determine it. A machine solves the linear equations for the coefficients in polynomial time, and $m_n$ is the number of perfect matchings. By @thm:shrp-zero-one the number of all matchings of a bipartite graph is #P-hard.

*Part 3.* Let $\Gamma'$ be a graph. Take a new graph whose vertices are the edges of $\Gamma'$, and join two of them if they share a vertex. Its independent sets are the matchings of $\Gamma'$. So the number of independent sets is #P-hard. It is in $\mathrm{\#P}$, since a certificate is a set of vertices.
:::

::: solution exr:shrp-mod-four
Compute with remainders modulo $4$. We may exchange rows. Suppose two rows of $M$ are equal, say the rows $1$ and $i$, with the entries $r_1, \dots, r_n$. If we sort the permutations by the two columns that these rows use, each pair of columns occurs in both orders. So
$$ \operatorname{perm} M = 2 \sum_{j < k} r_j r_k \operatorname{perm} M_{jk} \equiv 2 \sum_{j < k} r_j r_k \det M_{jk} \pmod 4 , $$
where $M_{jk}$ is $M$ without these two rows and without the columns $j$ and $k$. The last step uses @exr:shrp-mod-two. So for matrices with two equal rows we need fewer than $n^2$ determinants.

*There is an odd entry in the first column.* Move it to the row $1$ and call it $u$. For each other row $i$ choose $c$ with $m_{i1} + c u \equiv 0 \pmod 4$, and add $c$ times the row $1$ to the row $i$. The permanent is linear in the row $i$. So it grows by $c$ times the permanent of the matrix with the row $1$ in the place of the row $i$, and we know this number. After $n - 1$ steps the first column is $u, 0, \dots, 0$. The permanent is then $u$ times the permanent of a matrix with $n - 1$ rows, and we continue with this matrix.

*All entries of the first column are even.* Expand along this column. Since $m_{i1}$ is even, we may replace the permanents of the smaller matrices by determinants. So $\operatorname{perm} M \equiv \sum_i m_{i1} \det M_{i1} \pmod 4$, and we are done.

In all there are fewer than $n^2$ row operations, with fewer than $n^2$ determinants for each.
:::

::: solution exr:shrp-average
Let $A$ have $n$ rows.

*One prime.* If $R$ is uniform and independent of the coins of $M$, then as in the proof of @thm:shrp-lipton all $n + 1$ values are right with probability at least $\frac34$. A machine with fair coins gets nearly uniform elements of $\mathbb{F}_p$: it reads $L$ coins as a number and takes the remainder modulo $p$. Each remainder then has a probability that differs from $\frac1p$ by less than $2^{-L}$. So the $n^2$ entries of $R$ together change the probability of an event by less than $n^2 p \, 2^{-L}$. With $L = 5 \lceil \log (n+1) \rceil + 9$ this is less than $\frac1{12}$, since $n^2 p \leq 32 n^4$. So @eq:shrp-lipton gives $\operatorname{perm} A$ modulo $p$ with probability at least $\frac23$. Repeat this and take the most frequent answer. By @thm:hoeffding $O(\log n + 1)$ runs make the error at most $\frac{1}{3n}$.

*Enough primes.* Apply @lem:spcx-primes with $16n^2$ in the place of $m$: there are at least $16n^2 / \log (32n^2) = 16n^2 / (5 + 2 \log n)$ primes up to $32n^2$. Since $2 \log n \leq 5(n - 1)$, this is at least $\frac{16}{5} n$. At most $n$ of them are at most $n + 1$. So at least $n$ primes $p_1, \dots, p_n$ are greater than $n + 1$, and we find them by trial division. Their product is more than $n! \geq \operatorname{perm} A$.

*Together.* The machine finds $\operatorname{perm} A$ modulo each $p_i$, with a total error of at most $n \cdot \frac{1}{3n} = \frac13$. The Chinese remainder theorem (@cor:pc-crt-many) gives $\operatorname{perm} A$.
:::

::: solution exr:shrp-third-level
We say that $h$ *isolates* $y \in T$ if $h(z) \neq h(y)$ for all $z \in T$ with $z \neq y$.

*Part 1.* Let $|T| \leq 2^{k-1}$. For two different words $h(y) = h(z)$ has the probability $2^{-k}$, since $a \cdot (y + z) = 0$ has the probability $\frac12$ for each equation. So a random $h$ does not isolate $y$ with probability less than $2^{k-1} \cdot 2^{-k} = \frac12$, and $M$ independent lists all fail for $y$ with probability less than $2^{-M}$. There are at most $2^M$ words in $T$. So with positive probability each word has a list that isolates it.

Now let $I(k)$ be true. The words that one list $h$ isolates have different values $h(y)$, so there are at most $2^k$ of them. The $M$ lists together isolate at most $M \cdot 2^k$ words, and these are all words of $T$.

*Part 2.* The statement $I(k)$ says: there are $h_1, \dots, h_M$ such that for all $y, z_1, \dots, z_M$ there is an $i$ for which the following is false: $y, z_i \in T$, $z_i \neq y$ and $h_i(z_i) = h_i(y)$. A machine tries the $M$ numbers $i$. Take $S$, $m$ and $p$ as in the proof of @thm:shrp-stockmeyer and $T = S^\ell$ with $M = m \ell$. Then these are questions to one set in $\Sigma_2^p$.

The machine first asks if $S$ is empty. This question can go to the same set: a first letter says which of the two questions is asked. Then it finds the least $k^* \geq 0$ for which $I(k^*)$ is true. It is at most $M + 1$, and
$$ \tfrac14 \cdot 2^{k^*} < |T| \leq M \cdot 2^{k^*} . $$
The left bound holds for $k^* \geq 1$ since $I(k^* - 1)$ is false, and for $k^* = 0$ since $|T| \geq 1$. Take $\ell = 16 m p^2$ and $u = mp$. Then $\log M = \log (16 u^2) = 4 + 2 \log u \leq 4u$, so $\frac{1}{\ell} \log M \leq \frac{4 m p}{16 m p^2} = \frac{1}{4p}$. Also $\frac{2}{\ell} \leq \frac{1}{8p}$. So $R = 2^{k^*/\ell}$ fulfils $2^{-1/(4p)} |S| \leq R < 2^{1/(8p)} |S|$. These bounds are at least as good as those of @eq:shrp-root, and the rounding at the end of that proof gives $F$.
:::

::: solution exr:shrp-lipton-half
Draw $R$ and $Q$ uniformly. For $t \in \{1, \dots, N\}$ let $A_t = A + tR + t^2 Q$ and $v_t = \beta(A_t)$. Since $p > N$, these $t$ are different elements of $\mathbb{F}_p$ and not $0$. For $t \neq t'$ the map $(R, Q) \mapsto (A_t, A_{t'})$ is a bijection, because $t t'^2 - t' t^2 = t t' (t' - t) \neq 0$. So each $A_t$ is uniform, and the $A_t$ are pairwise independent.

Let $X$ be the number of the $t$ with $v_t = \operatorname{perm} A_t$. Its mean is at least $(\frac12 + \varepsilon) N$, and its variance is at most $\frac{N}{4}$ (@prop:indep-variance-pairwise). Since $n + \frac12 \leq \frac{\varepsilon N}{2}$, the event $X < \frac{N}{2} + n + \frac12$ needs a deviation of more than $\frac{\varepsilon N}{2}$ from the mean. By @thm:chebyshev-inequality its probability is at most
$$ \frac{N/4}{\varepsilon^2 N^2 / 4} = \frac{1}{\varepsilon^2 N} \leq \frac13 . $$

Otherwise at most $\frac{N - (2n + 1)}{2}$ of the values are wrong. The function $h(t) = \operatorname{perm} A_t$ is a polynomial of degree at most $2n$. By @thm:bwd-welch with $N$ points and $k = 2n + 1$ coefficients, linear equations over $\mathbb{F}_p$ determine $h$ from the $v_t$. The answer is $h(0) = \operatorname{perm} A$.
:::

::: solution exr:shrp-compute
(a) Each of the $n!$ products is $1$ with probability $2^{-n}$. So the mean is $n! \, 2^{-n}$. For $n = 18$ it is about $2.44 \cdot 10^{10}$.

(b) The permanent is $40\,661\,590\,272$. This is $1.66$ times the mean.

(c) It is $0$. We have $(19 - i) j \equiv - ij \pmod{19}$, so exactly one of $m_{ij}$ and $m_{19 - i, j}$ is $1$. So the sum of the rows $i$ and $19 - i$ is the row of ones, for each $i$. The sum of the rows $1$ and $18$ is equal to the sum of the rows $2$ and $17$, and the rows are linearly dependent.
:::

::: solution exr:shrp-lean-ryser
The proof follows the solution of @exr:shrp-ryser. The step `signs` is the sum over the sets $S$ that contain the image of $f$, with $T$ as the complement of $S$.

```lean
import Mathlib.LinearAlgebra.Matrix.Permanent
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.Enumerative.InclusionExclusion
import Mathlib.Data.Fintype.Perm

open Finset Equiv

theorem ryser {n : ℕ} {R : Type*} [CommRing R] (M : Matrix (Fin n) (Fin n) R) :
    M.permanent = ∑ S : Finset (Fin n), (-1) ^ #Sᶜ * ∏ i, ∑ j ∈ S, M i j := by
  classical
  have expand (S : Finset (Fin n)) : ∏ i, ∑ j ∈ S, M i j
      = ∑ f : Fin n → Fin n, if ∀ i, f i ∈ S then ∏ i, M i (f i) else 0 := by
    rw [prod_univ_sum, ← sum_filter]
    refine sum_congr ?_ fun _ _ => rfl
    ext f; simp [Fintype.mem_piFinset]
  have signs (f : Fin n → Fin n) :
      ∑ S : Finset (Fin n), (if ∀ i, f i ∈ S then (-1 : R) ^ #Sᶜ else 0)
        = if Function.Surjective f then 1 else 0 := by
    have h : ∑ S : Finset (Fin n), (if ∀ i, f i ∈ S then (-1 : R) ^ #Sᶜ else 0)
        = ∑ T ∈ (univ.image f)ᶜ.powerset, (-1 : R) ^ #T := by
      rw [← sum_filter]
      refine sum_nbij' (fun S => Sᶜ) (fun T => Tᶜ) ?_ ?_ ?_ ?_ ?_
      · intro S hS
        simp only [mem_filter, mem_univ, true_and] at hS
        simp only [mem_powerset]
        intro j hj
        simp only [mem_compl, mem_image, mem_univ, true_and, not_exists] at hj ⊢
        exact fun i hi => hj (hi ▸ hS i)
      · intro T hT
        simp only [mem_powerset] at hT
        simp only [mem_filter, mem_univ, true_and, mem_compl]
        intro i hi
        simpa using hT hi
      · simp
      · simp
      · simp
    have z := sum_powerset_neg_one_pow_card (x := (univ.image f)ᶜ)
    rw [h]
    have z' := congrArg (Int.cast : ℤ → R) z
    push_cast at z'
    rw [z']
    congr 1
    rw [eq_iff_iff, compl_eq_empty_iff]
    exact image_univ_eq_univ
  simp_rw [expand, mul_sum]
  rw [sum_comm]
  have pull (f : Fin n → Fin n) :
      ∑ S : Finset (Fin n), (-1 : R) ^ #Sᶜ * (if ∀ i, f i ∈ S then ∏ i, M i (f i) else 0)
        = if Function.Surjective f then ∏ i, M i (f i) else 0 := by
    have := congrArg (· * ∏ i, M i (f i)) (signs f)
    simp only [sum_mul, ite_mul, zero_mul, one_mul] at this
    rw [← this]
    refine sum_congr rfl fun S _ => ?_
    split_ifs <;> simp
  simp_rw [pull]
  rw [← sum_filter, ← Matrix.permanent_transpose, Matrix.permanent]
  symm
  refine sum_bij' (fun f hf => Equiv.ofBijective f
      (Finite.surjective_iff_bijective.1 (mem_filter.1 hf).2)) (fun σ _ => ⇑σ) ?_ ?_ ?_ ?_ ?_
  · simp
  · intro σ _
    simpa using σ.surjective
  · intro f _; rfl
  · intro σ _; ext; rfl
  · intro f _; simp [Matrix.transpose_apply]
```

`Matrix.permanent` is defined with the products $\prod_i m_{\sigma(i) i}$, so the proof uses that a matrix and its transpose have the same permanent.
:::
