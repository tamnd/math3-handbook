---
title: Exercises
---

::: exercise exr:which-subspaces {level=1}
Which of these sets are subspaces? For each one, prove that it passes @thm:subspace-test or name a condition that fails, with an example.

1. The vectors $(x, y, z)$ of $\mathbb{R}^3$ with $x = 2y$ and $z = 0$.
2. The vectors $(x, y)$ of $\mathbb{R}^2$ with $x^2 = y^2$.
3. The vectors $(x, y, z)$ of $\mathbb{R}^3$ with $x - y + 3z = 0$.
4. The vectors $(x, y)$ of $\mathbb{R}^2$ with $xy \ge 0$.
5. The polynomials $p$ in $\mathcal{P}_3$ with $p(2) = 0$ and $p(-2) = 0$.
:::

::: exercise exr:span-membership {level=1}
1. Is $(3, 1, 5)$ in the span of $(1, 0, 1)$ and $(1, 1, 2)$ in $\mathbb{R}^3$? Is $(1, 2, 3)$?
2. Is $2 + 3x - x^2$ in the span of $1 + x$, $x - x^2$ and $1 + x^2$ in $\mathcal{P}_2$? If it is, find the weights.
3. Show that $(1, 1)$ and $(1, -1)$ span $\mathbb{R}^2$.
:::

::: exercise exr:axioms-check {level=1}
1. On the set $\mathbb{R}^2$, keep the usual addition and define $c \odot (x, y) = (cx, cy)$ for $c \ge 0$ and $c \odot (x, y) = (0, 0)$ for $c < 0$. Which of the eight rules fail?
2. On the set $V$ of the positive real numbers, define the sum $x \oplus y = xy$ and the multiple $c \odot x = x^c$. Find the zero vector and the negative of $x$, and check the eight rules. Is $V$ a vector space?
3. On the set $\mathbb{R}$, define $x \oplus y = x + y + 1$ and $c \odot x = cx + c - 1$. Find the zero vector, and decide whether $\mathbb{R}$ with these operations is a vector space.
:::

::: exercise exr:null-column-small {level=1}
For each matrix, find the special solutions that span $N(A)$, and an equation or equations for $C(A)$.

1. $A = \begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}$.
2. $A = \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \end{bmatrix}$.
3. $A = \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}$.
:::

::: exercise exr:f2-arithmetic {level=1}
1. In $\mathbb{F}_2^4$, compute $(1, 0, 1, 1) + (1, 1, 0, 1)$, and list the four vectors of $\operatorname{span}((1, 1, 0, 0), (0, 1, 1, 0))$.
2. Write the addition and multiplication tables of $\mathbb{F}_3 = \{0, 1, 2\}$, the remainders after division by 3. Find the inverse of each nonzero element, and conclude that $\mathbb{F}_3$ is a field.
3. How many vectors does $\mathbb{F}_3^2$ have? How many lines through the origin does it have?
:::

::: exercise exr:sum-intersection-small {level=1}
In $\mathbb{R}^3$, let $U = \operatorname{span}((1, 0, 0), (0, 1, 0))$ and $W = \operatorname{span}((0, 1, 1))$.

1. Find $U + W$ and $U \cap W$. Is the sum direct?
2. Now let $W' = \operatorname{span}((1, 1, 0), (0, 1, 1))$. Find $U + W'$ and $U \cap W'$.
:::

::: exercise exr:null-column-space {level=2}
Let $A = \begin{bmatrix} 1 & 2 & 0 & 3 \\ 2 & 4 & 1 & 4 \\ 3 & 6 & 1 & 7 \end{bmatrix}$.

1. Find $\operatorname{rref}(A)$ and the special solutions. Write $N(A)$ as a span.
2. Write $C(A)$ as the span of two columns of $A$, and find an equation $\alpha b_1 + \beta b_2 + \gamma b_3 = 0$ for it.
3. Decide with @alg:column-space-test whether $(1, 3, 4)$ and $(1, 3, 5)$ lie in $C(A)$. For the one that does, give a solution of $A\mathbf{x} = \mathbf{b}$ and then all solutions.
:::

::: exercise exr:recurrence-subspace {level=2}
Let $W$ be the set of sequences $(a_0, a_1, a_2, \dots)$ with $a_{k+2} = a_{k+1} + 2a_k$ for all $k \ge 0$.

1. Show that $W$ is a subspace of the space of sequences.
2. Find the numbers $r$ for which the sequence $(1, r, r^2, r^3, \dots)$ lies in $W$.
3. Write the sequence of $W$ with $a_0 = 0$, $a_1 = 3$ as a combination of the sequences of part 2. Then give a formula for $a_k$.
:::

::: exercise exr:matrix-subspaces {level=2}
Which of these sets of $2 \times 2$ matrices are subspaces of $\mathbb{R}^{2 \times 2}$? Give a reason for each answer, and for each subspace give a list of matrices that spans it.

1. The symmetric matrices.
2. The matrices with trace $a_{11} + a_{22} = 0$.
3. The upper triangular matrices.
4. The invertible matrices.
5. The matrices $A$ with $A^2 = 0$.
6. The matrices $A$ with $AB = BA$, for the fixed matrix $B = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
:::

::: exercise exr:function-subspaces {level=2}
Which of these sets are subspaces of $\mathcal{F}(\mathbb{R})$? Give a reason for each answer.

1. The functions $f$ with $f(0) = 0$.
2. The functions $f$ with $f(0) = 1$.
3. The functions $f$ with $f(x + 1) = f(x)$ for all $x$.
4. The functions $f$ with $f(x) \ge 0$ for all $x$.
5. The functions $f$ that are 0 at all but finitely many points.
6. The functions $f$ with $\lvert f(x) \rvert \le 1$ for all $x$.
:::

::: exercise exr:even-odd {level=2}
1. Split $f(x) = x^3 + 2x^2 - x + 5$ and $g(x) = 1/(1 - x)$, for $x \neq 1$ and $x \neq -1$, into an even part and an odd part.
2. In $\mathcal{P}_n$, show that the even polynomials are spanned by the even powers of $x$ and the odd polynomials by the odd powers, and that $\mathcal{P}_n$ is their direct sum.
3. Let $P$ be the matrix that reverses the order of the entries of a vector of $\mathbb{R}^n$, so $P^2 = I$. Show that $\mathbb{R}^n$ is the direct sum of the vectors with $P\mathbf{v} = \mathbf{v}$ and the vectors with $P\mathbf{v} = -\mathbf{v}$. Split $(1, 2, 3, 4)$.
:::

::: exercise exr:negatives-from-axioms {level=2}
Prove each statement from the eight rules and the results of @sec:axioms. Name each rule that you use.

1. If $c\mathbf{v} = \mathbf{0}$, then $c = 0$ or $\mathbf{v} = \mathbf{0}$.
2. $(-c)\mathbf{v} = -(c\mathbf{v}) = c(-\mathbf{v})$.
3. If $\mathbf{u} + \mathbf{w} = \mathbf{v} + \mathbf{w}$, then $\mathbf{u} = \mathbf{v}$.
4. If $\mathbf{v} \neq \mathbf{0}$ and $c\mathbf{v} = d\mathbf{v}$, then $c = d$.
:::

::: exercise exr:union-of-two {level=3 lean=true}
Let $U$ and $W$ be subspaces of a vector space $V$.

1. Prove that $U \cup W$ is a subspace if and only if $U \subseteq W$ or $W \subseteq U$.
2. Conclude that $V$ is never the union of two subspaces that are both different from $V$.
3. Show that $U + W$ is the span of $U \cup W$, in the sense that it is the smallest subspace that contains $U \cup W$.
:::

::: exercise exr:hamming-distance {level=3}
The distance between two words of $\mathbb{F}_2^n$ is the number of places where they differ, and the weight of a word is the number of its 1s.

1. Show that the distance between $\mathbf{u}$ and $\mathbf{v}$ is the weight of $\mathbf{u} + \mathbf{v}$.
2. Show that each nonzero word of the Hamming code has weight at least 3. Use that a word of weight 1 or 2 would make one column of $H$ zero or two columns equal.
3. Conclude that two different code words differ in at least 3 places, and that a word with one error is closer to the sent code word than to any other.
4. List the 16 code words and count those of each weight.
:::

::: exercise exr:same-null-space {level=3}
Let $A$ be an $m \times n$ matrix.

1. Show that $N(EA) = N(A)$ for each invertible $m \times m$ matrix $E$. Conclude that $N(A) = N(\operatorname{rref}(A))$.
2. Show that $C(AB) \subseteq C(A)$ for each $n \times p$ matrix $B$, and that $N(B) \subseteq N(AB)$.
3. Show that $C(AB) = C(A)$ when $B$ is invertible, and give an example with $C(AB) \neq C(A)$.
4. Show that $N(A^{\mathsf T}A) = N(A)$. Use that $\mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = \lVert A\mathbf{x} \rVert^2$.
:::

::: exercise exr:subspaces-of-plane {level=3}
Let $S$ be a subspace of $\mathbb{R}^2$.

1. Suppose that $S \neq \{\mathbf{0}\}$, and take $\mathbf{v} \neq \mathbf{0}$ in $S$. Show that $S$ contains the line $\operatorname{span}(\mathbf{v})$.
2. Suppose that $S$ also contains a vector $\mathbf{w}$ that is not on that line. Show that $\mathbf{v}$ and $\mathbf{w}$ span $\mathbb{R}^2$, so that $S = \mathbb{R}^2$. You may use that a $2 \times 2$ matrix with columns that are not multiples of each other is invertible.
3. Conclude that the subspaces of $\mathbb{R}^2$ are $\{\mathbf{0}\}$, the lines through the origin and $\mathbb{R}^2$.
:::

::: exercise exr:finite-union {level=4 source=roman2008}
This exercise extends @exr:union-of-two to more subspaces.

1. Let $U_1, \dots, U_k$ be subspaces of a real vector space $V$, each different from $V$. Show that $V \neq U_1 \cup \dots \cup U_k$. One way: choose $\mathbf{u}$ outside $U_1$, and by induction a vector $\mathbf{w}$ outside $U_2 \cup \dots \cup U_k$; look at the vectors $\mathbf{w} + t\mathbf{u}$ for $k + 1$ different numbers $t$, and show that two of them lie in the same $U_i$.
2. Which property of $\mathbb{R}$ did the proof use? Show that $\mathbb{F}_2^2$ is the union of its three lines through the origin.
3. Let $F$ be a field with $q$ elements. Show that $F^2$ has exactly $q + 1$ lines through the origin, and that it is their union.

Roman treats unions of subspaces over fields of any size [@roman2008, Chapter 1].
:::

::: exercise exr:fibonacci-space {level=4 compute=true source=hefferon2020}
Let $W$ be the subspace of the sequences with $a_{k+2} = a_{k+1} + a_k$.

1. Show that a sequence of $W$ is fixed by $a_0$ and $a_1$, and that the map $\mathbf{a} \mapsto (a_0, a_1)$ is a one-to-one match of $W$ with $\mathbb{R}^2$ that keeps sums and multiples.
2. Find the two numbers $r$ for which $(1, r, r^2, \dots)$ lies in $W$, and write the Fibonacci sequence as a combination of the two sequences. This gives Binet's formula $F_k = (\varphi^k - \psi^k)/\sqrt5$ with $\varphi = (1 + \sqrt5)/2$ and $\psi = (1 - \sqrt5)/2$.
3. Write a program that computes $F_k$ by the rule in integer arithmetic and by Binet's formula in `float64`. Find the first $k$ for which the rounded value of the formula differs from $F_k$, and explain why.
4. Show that $F_{k+1}/F_k$ tends to $\varphi$, using the formula.

Hefferon solves linear recurrences with vector spaces in a topic of his book [@hefferon2020, Topic: Linear Recurrences].
:::

## Talk about it

- Discuss with a partner why the eight rules of a vector space say nothing about lengths, angles or products of two vectors. Which results of Chapter 1 survive in a space of functions, and which need more?
- Explain to a friend why a subspace must pass through the origin. Use a line in the plane that misses the origin and show which condition of the test fails first.
- Discuss why the Hamming code needs exactly 3 check bits for 4 data bits. What changes for 4 check bits, with 15 places?
- Teach someone the subspace test with three sets in the plane: a line through the origin, a circle and the two axes. Let them find the failing condition for each set.
- A small project: send a short message through a "noisy line" made by a friend, who may change one bit in each block of 7. Encode each letter as two blocks of the Hamming code, decode with the syndrome, and compare the message with the original.
