---
title: Exercises
---

::: exercise exr:fab-order-36 {level=1}
List the abelian groups of order 36 up to isomorphism. Give each one by its elementary divisors and by its invariant factors.
:::

::: exercise exr:fab-which-iso {level=1}
Which of the following groups of order 72 are isomorphic?
$$ \mathbb{Z}/6 \times \mathbb{Z}/12, \qquad \mathbb{Z}/2 \times \mathbb{Z}/36, \qquad \mathbb{Z}/4 \times \mathbb{Z}/18, \qquad \mathbb{Z}/3 \times \mathbb{Z}/24 . $$
:::

::: exercise exr:fab-convert {level=1}
1. Find the elementary divisors of the group with the invariant factors $2, 6, 60$.
2. Find the invariant factors of the group with the elementary divisors $2, 4, 3, 9, 5$.
:::

::: exercise exr:fab-smith-two {level=1}
Find the Smith form of $A = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$ by row and column operations, and check it with the minors. Which group is $\mathbb{Z}^2 / R(A)$?
:::

::: exercise exr:fab-torsion-examples {level=1}
Find the torsion subgroup of each group.

1. $\mathbb{Z} \times \mathbb{Z}/4 \times \mathbb{Z}/6$.
2. $\mathbb{R}^\times$, the nonzero real numbers under multiplication.
3. $\mathbb{C}^\times$, and its elements of order dividing 4.
:::

::: exercise exr:fab-primitive-root {level=1}
Show that $2$ is a primitive root modulo 11 and modulo 13, and that it is not one modulo 7. Find a primitive root modulo 17.
:::

::: exercise exr:fab-count {level=1}
How many abelian groups are there of order 1000? Of order 360? Of order $p^2 q^3$, for distinct primes $p$ and $q$?
:::

::: exercise exr:fab-smith-three {level=2}
Find the Smith form of
$$ A = \begin{pmatrix} 6 & 4 & 2 \\ 4 & 8 & 6 \\ 2 & 6 & 10 \end{pmatrix} , $$
and the group $\mathbb{Z}^3 / R(A)$. Check that its order is $\det A$.
:::

::: exercise exr:fab-z3-quotient {level=2}
Let $L \leq \mathbb{Z}^3$ be spanned by $(2, 2, 2)$, $(0, 4, 4)$ and $(0, 0, 6)$. Find the invariant factors and the elementary divisors of $\mathbb{Z}^3 / L$, and find a vector of $\mathbb{Z}^3$ whose coset has the largest possible order.
:::

::: exercise exr:fab-units-small {level=2}
Write $U(15)$, $U(16)$, $U(20)$ and $U(24)$ as products of cyclic groups. Which of them are isomorphic?
:::

::: exercise exr:fab-index-triangular {level=2}
Let $a, c \geq 1$ and $b$ be integers, and let $L \leq \mathbb{Z}^2$ be spanned by $(a, 0)$ and $(b, c)$. Show directly, without the Smith form, that every $(x, y) \in \mathbb{Z}^2$ is congruent modulo $L$ to exactly one point $(x', y')$ with $0 \leq x' < a$ and $0 \leq y' < c$. Deduce that $[\mathbb{Z}^2 : L] = ac = \det$, as @prop:fab-index-det says.
:::

::: exercise exr:fab-q-not-fg {level=2}
Show that the additive group $\mathbb{Q}$ is not finitely generated. Hint: a finite set of fractions has a common denominator.
:::

::: exercise exr:fab-q-not-free {level=2}
1. Show that any two nonzero elements of $\mathbb{Q}$ satisfy a relation $ma + nb = 0$ with integers $m, n$ that are not both $0$.
2. Deduce that $\mathbb{Q}$ is torsion-free but not free. Why does this not contradict @cor:fab-torsion-free?
:::

::: exercise exr:fab-exponent-small {level=2}
Find the exponent of $\mathbb{Z}/4 \times \mathbb{Z}/6$, of $U(21)$ and of $S_4$. In which of the three groups is there an element whose order is the exponent?
:::

::: exercise exr:fab-smith-compute {level=2 compute=true}
Use the package `smith` on the matrix
$$ A = \begin{pmatrix} 4 & 6 & 8 & 2 \\ 2 & 6 & 4 & 8 \\ 6 & 12 & 12 & 10 \end{pmatrix} . $$

1. Find $P$, $D$ and $Q$ with $PAQ = D$, and check by hand that $\det P$ and $\det Q$ are $\pm 1$.
2. Read off the group $\mathbb{Z}^4 / R(A)$ with `Structure`.
3. Explain the zero on the diagonal of $D$ by a relation among the rows of $A$.
:::

::: exercise exr:fab-rank-matrices {level=3}
Give a second proof of @thm:fab-rank-invariant. Let $\varphi \colon \mathbb{Z}^m \to \mathbb{Z}^n$ be an isomorphism.

1. Show that there are integer matrices $B$, of size $m \times n$, and $C$, of size $n \times m$, with $\varphi(x) = xB$ and $\varphi^{-1}(y) = yC$.
2. Show that $BC = I_m$ and $CB = I_n$.
3. View $B$ and $C$ as matrices over $\mathbb{Q}$, and use the rank of a matrix from A1 to conclude that $m = n$.
:::

::: exercise exr:fab-full-rank {level=3}
Let $H$ be a subgroup of $\mathbb{Z}^n$.

1. Show that there is a basis $f_1, \dots, f_n$ of $\mathbb{Z}^n$ and integers $d_1 \mid \dots \mid d_k$, with $k \leq n$ and $d_i \geq 1$, such that $d_1 f_1, \dots, d_k f_k$ is a basis of $H$.
2. Deduce that $\mathbb{Z}^n / H$ is finite exactly when $H$ has rank $n$.
:::

::: exercise exr:fab-subgroups-all-orders {level=3}
Let $G$ be a finite abelian group, and let $m$ divide $|G|$. Show that $G$ has a subgroup of order $m$. Use the elementary divisors. Show by an example that this fails for groups that are not abelian.
:::

::: exercise exr:fab-exponent-element {level=3}
Prove without the structure theorem that a finite abelian group $G$ has an element whose order is the exponent of $G$.

1. Let $g$ and $h$ have orders $m$ and $n$ with $\gcd(m, n) = 1$. Show that $g + h$ has order $mn$.
2. Let $e = p_1^{a_1} \cdots p_k^{a_k}$ be the exponent. Show that for each $i$ some element has an order divisible by $p_i^{a_i}$, and find an element of order exactly $p_i^{a_i}$.
3. Add these elements.
:::

::: exercise exr:fab-units-two {level=3}
Let $k \geq 3$.

1. Prove that $5^{2^j} \equiv 1 + 2^{j+2} \pmod{2^{j+3}}$ for every $j \geq 0$.
2. Deduce that $5$ has order $2^{k-2}$ modulo $2^k$.
3. Show that $U(2^k)$ has exactly three elements of order 2, and find them.
:::

::: exercise exr:fab-uniqueness-direct {level=3}
Let $G$ be a finite abelian group and $p$ a prime. Show that the number of elementary divisors of $G$ that are powers of $p$ is $\log_p |G[p]|$. Use this to show that $\mathbb{Z}/2 \times \mathbb{Z}/8 \not\cong \mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/4$. Show that $\mathbb{Z}/2 \times \mathbb{Z}/8$ and $\mathbb{Z}/4 \times \mathbb{Z}/4$ have the same number of elements killed by $2$, and find a count that tells them apart.
:::

::: exercise exr:fab-smith-1861 {level=4 source=smith1861}
Smith studied systems of linear equations $Ax = b$ in integers. Let $A$ be an $n \times n$ matrix of integers with $\det A \neq 0$, and let $b \in \mathbb{Z}^n$, as a column.

1. Use the Smith form $PAQ = D$ to show that $Ax = b$ has a solution $x \in \mathbb{Z}^n$ exactly when $d_i$ divides the $i$-th entry of $Pb$ for each $i$.
2. Show that the number of $b$ with $0 \leq b_i < |\det A|$ for all $i$ for which the system has an integer solution is $|\det A|^{n-1}$.
3. Solve $2x + 4y = 6$, $6x + 8y = 10$ in integers, and show that $2x + 4y = 1$, $6x + 8y = 0$ has no integer solution.
:::

::: exercise exr:fab-basis-theorem {level=4 source=frobeniusstickelberger1879}
Prove the existence part of @cor:fab-elementary for a finite abelian $p$-group $G$ without matrices, by induction on $|G|$.

1. Let $g \in G$ have the largest order $p^a$. Show that it is enough to find a subgroup $K$ with $\langle g \rangle \cap K = \{0\}$ and $\langle g \rangle + K = G$.
2. Suppose that $G \neq \langle g \rangle$. Show that there is $h \notin \langle g \rangle$ with $ph \in \langle g \rangle$. Write $ph = cg$, and use the maximality of $p^a$ to show that $p \mid c$.
3. Replace $h$ by $h' = h - (c/p) g$, so that $h'$ has order $p$ and $h' \notin \langle g \rangle$. Apply induction to $G / \langle h' \rangle$, in which $g + \langle h' \rangle$ still has order $p^a$, and lift the complement back to $G$.
:::
