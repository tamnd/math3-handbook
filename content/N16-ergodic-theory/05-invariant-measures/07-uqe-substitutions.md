---
title: Substitutions
---

Start with $0$ and replace again and again each $0$ by $01$ and each $1$ by $10$ (@fig:uqe-substitution). We get $0, 01, 0110, 01101001, \dots$. Each [[word|word]] begins with the one before, so they have a limit, an infinite sequence $t_0t_1t_2\ldots$, the **Thue-Morse sequence**. The symbol $t_n$ is the parity of the number of ones in the binary digits of $n$, since $t_{2n} = t_n$ and $t_{2n+1} = 1 - t_n$. What is the frequency of the word $00$, or of $010$?

::: figure fig:uqe-substitution {fig=n16-uqe-substitution width=0.95}
Five steps of the Thue-Morse substitution as bars, with white for $0$ and color for $1$. Each cell of one row is replaced by two cells of half the width in the next row.
:::

::: definition def:uqe-substitution (Substitution)
Let $\mathcal{A}$ be a finite set of symbols, called letters. A **substitution on words** is a map $\zeta$ that sends each letter to a nonempty word over $\mathcal{A}$. It acts on words by $\zeta(w_0 \dots w_{l-1}) = \zeta(w_0) \dots \zeta(w_{l-1})$. The entry $Q_{ab}$ of its matrix $Q$ is the number of times that $a$ occurs in $\zeta(b)$. The substitution is primitive if $Q$ is a [[primitive-matrix|primitive matrix]]: some power of $Q$ has only positive entries.
:::

Let $\lvert w \rvert$ be the length of $w$, and let $\lvert w \rvert_u$ be the number of places at which $u$ occurs in $w$. The vector of the numbers $\lvert \zeta(w) \rvert_a$ is $Q$ times the vector of the numbers $\lvert w \rvert_b$. So $Q^n$ is the matrix of $\zeta^n$. If $Q^{n_0} > 0$, then $Q^n > 0$ for each $n \ge n_0$, because no column of $Q$ is $0$: each letter then occurs in each word $\zeta^n(b)$. We take at least two letters. Then $\zeta^{n_0}(b)$ has at least two letters for each $b$, so the lengths of the words $\zeta^n(b)$ grow without a bound.

::: definition def:uqe-substitution-system (System of a substitution)
Let $\zeta$ be a primitive substitution on at least two letters. Its language $L$ is the set of the words that occur in $\zeta^n(a)$ for some letter $a$ and some $n \ge 0$. The **substitution system** of $\zeta$ is the set $X_\zeta$ of the two-sided sequences $x \in \mathcal{A}^{\mathbb{Z}}$ all of whose finite words lie in $L$, with the shift $\sigma$.
:::

The set $X_\zeta$ is closed with $\sigma(X_\zeta) = X_\zeta$. By compactness it is nonempty: put longer and longer words of $L$ with their middle at the place $0$.

::: theorem thm:uqe-substitution (Primitive substitutions)
Let $\zeta$ be a primitive substitution on at least two letters.

1. The shift $\sigma$ on $X_\zeta$ is minimal: $X_\zeta$ is a minimal set of $\sigma$.
2. It is uniquely ergodic. The invariant measure $\mu$ has $\mu([u]) > 0$ for each $u \in L$.
3. The numbers $\mu([a])$ for the letters $a$ form the positive eigenvector of $Q$ with the sum $1$.
:::

::: proof
*Each word returns soon.* Let $u \in L$ occur in $\zeta^n(a)$. Put $k = n + n_0$. For $N \ge k$ and each letter $c$ the word $\zeta^{N}(c) = \zeta^n(\zeta^{N - n}(c))$ contains $\zeta^n(a)$, so $u$ occurs in it. Let $\Lambda$ be the length of the longest word $\zeta^k(c)$. We claim that $u$ occurs in each $z \in L$ with $\lvert z \rvert \ge 2\Lambda$. By the same argument $z$ occurs in $\zeta^i(b)$ for all large $i$. This is a row of blocks $\zeta^k(c)$ of length at most $\Lambda$. So $z$ contains a whole block, and thus $u$.

*Minimal.* Let $Y \subseteq X_\zeta$ be nonempty and closed with $\sigma(Y) \subseteq Y$. Let $y \in Y$ and $x \in X_\zeta$. For each $j$ the word $x_{-j} \dots x_j$ lies in $L$, so it occurs in $y_0 y_1 y_2 \dots$. Hence some $\sigma^i y$ with $i \ge 0$ agrees with $x$ from $-j$ to $j$. So $x \in Y$, and $Y = X_\zeta$.

*Letters.* Let $r$ be the [[perron-root|Perron root]] of $Q$. By @thm:man-perron-frobenius for $Q$ and for its transpose there are vectors $v > 0$ with $Qv = rv$ and $\ell > 0$ with $\ell \cdot Qy = r \ell \cdot y$ for each $y$. We scale $v$ to the sum $1$ and $\ell$ to $\ell \cdot v = 1$. The map $Q$ sends the subspace $\ell \cdot y = 0$ into itself. All its eigenvalues there have a modulus less than $r$, since $Q$ is primitive and $r$ is a simple eigenvalue. So $r^{-n}Q^n y \to 0$ there, and $r^{-n} Q^n y \to (\ell \cdot y) \, v$ for each $y$. For the vector $y$ of the letter $b$ the coordinates of $Q^n y$ are the numbers $\lvert \zeta^n(b) \rvert_a$, and $\ell \cdot y > 0$. So the share of $a$ in $\zeta^n(b)$ tends to $v_a$, for each letter $b$.

*Words.* Let $l \ge 2$, and let $\mathcal{A}_l$ be the set of the words of length $l$ in $L$. They are our new letters. For $w \in \mathcal{A}_l$ let $\zeta_l(w)$ be the row of the words of length $l$ in $\zeta(w)$ that start at the places $0, 1, \dots, \lvert \zeta(w_0) \rvert - 1$. They fit into $\zeta(w)$, since $\zeta(w_1), \dots, \zeta(w_{l-1})$ have at least $l - 1$ letters together. By induction $(\zeta_l)^n(w)$ is the row of the words of length $l$ that start in $\zeta^n(w)$ inside the first block $\zeta^n(w_0)$. By the first step there is an $N$ such that $\zeta^N(w_0)$ contains each $u \in \mathcal{A}_l$, whatever $w$ is. So $\zeta_l$ is primitive, and the step for letters applies to it. It gives numbers $p_u > 0$ such that the share of $u$ in the row $(\zeta_l)^n(w)$ tends to $p_u$, for each $w$. At most $l - 1$ words of the row are not inside $\zeta^n(w_0)$. By the first step $\zeta^i(b)$ is, for large $i$, a row of at least two blocks longer than $l$ that each contain $b$. So $b$ is the first letter of some $w \in \mathcal{A}_l$, and the share $\lvert \zeta^n(b) \rvert_u / \lvert \zeta^n(b) \rvert$ tends to $p_u$, for each $b$. For $l = 1$ this is the step for letters, with $p_a = v_a$.

*Any place.* Let $u \in \mathcal{A}_l$ and $\varepsilon > 0$. Fix $n$ so large that for each block $z' = \zeta^n(b)$ we have $\lvert \lvert z' \rvert_u - p_u \lvert z' \rvert \rvert \le \varepsilon \lvert z' \rvert$ and $l \le \varepsilon \lvert z' \rvert$. Let $\Lambda'$ be the length of the longest block. As before, a word $z \in L$ is a row of whole blocks with a part of a block at each end. The occurrences of $u$ in $z$ are those inside whole blocks, at most $l$ more for each whole block, and at most $2\Lambda'$ that start in the two parts. So
$$ \big\lvert \lvert z \rvert_u - p_u \lvert z \rvert \big\rvert \le 3 \varepsilon \lvert z \rvert \qquad \text{if } \lvert z \rvert \ge \frac{4\Lambda'}{\varepsilon} . $$ {#eq:uqe-any-place}

*Uniquely ergodic.* Let $x \in X_\zeta$. The number of the $n < N$ with $\sigma^n x \in [u]$ is $\lvert z \rvert_u$ for $z = x_0 x_1 \dots x_{N + l - 2}$. So @eq:uqe-any-place says that $A_N 1_{[u]} \to p_u$ uniformly on $X_\zeta$. For $1_{[u]} \circ \sigma^i$ with $i \in \mathbb{Z}$ the average differs by at most $\frac{2 \lvert i \rvert}{N}$. The linear combinations of these functions are dense in $C(X_\zeta)$, as in the proof of @thm:uqe-periodic-dense. So for each $f \in C(X_\zeta)$ the averages converge uniformly to a constant. By the converse in @thm:erg-unique-uniform $\sigma$ is uniquely ergodic. We integrate $A_N 1_{[u]} \to p_u$ and get $\mu([u]) = p_u$. This proves 2 and 3.
:::

For words of length $l$ we use the matrix $Q_l$ of $\zeta_l$ in the same way.

::: example ex:uqe-thue-morse (Words in the Thue-Morse sequence)
Let $\zeta(0) = 01$ and $\zeta(1) = 10$. All entries of $Q$ are $1$, so $\zeta$ is primitive and both letters have the frequency $\frac12$. For $l = 2$ the rows of $00, 01, 10, 11$ are $(01, 10)$, $(01, 11)$, $(10, 00)$ and $(10, 01)$. The Perron root is $2$. The equation $Q_2 p = 2p$ says $2p_{00} = p_{10}$, $2p_{11} = p_{01}$, $2p_{01} = p_{00} + p_{01} + p_{11}$ and $2p_{10} = p_{00} + p_{10} + p_{11}$. The solution with the sum $1$ is $p_{00} = p_{11} = \frac16$ and $p_{01} = p_{10} = \frac13$. The words $000$ and $111$ do not occur, because the two letters of a block $01$ or $10$ are different. So $001$ has the frequency $p_{00} = \frac16$, and so have $100$, $110$ and $011$. Then $010$ has $p_{01} - p_{011} = \frac16$, and so has $101$. These are all words of length $3$.
:::

::: example ex:uqe-fibonacci (Fibonacci words)
Let $\zeta(a) = ab$ and $\zeta(b) = a$. The words $\zeta^n(a)$ are $a, ab, aba, abaab, \dots$, and their lengths are [[fibonacci-sequence|Fibonacci numbers]]. The matrix $Q$ has the rows $(1, 1)$ and $(1, 0)$, and $Q^2$ is positive. The Perron root is $r = \frac{1 + \sqrt5}{2}$ with the eigenvector $(r, 1)$. So $a$ has the frequency $\frac{r}{r + 1} = \frac1r = 0.6180\ldots$ @fig:uqe-perron shows how the vectors of the letter counts turn to this direction.
:::

::: figure fig:uqe-perron {fig=n16-uqe-perron width=0.95}
The counts of $a$ and $b$ in $\zeta^n(a)$ and $\zeta^n(b)$ for the Fibonacci substitution. Left: the vectors for $n \le 6$ and the line of the Perron vector. Right: the share of $a$ for $n \le 12$ tends to $\frac1r$ from both sides, for both starting letters.
:::

::: check chk:uqe-substitutions
1. Is the substitution $0 \to 01$, $1 \to 1$ primitive? Which two-sided sequences have all their finite words among the words that occur in some $\zeta^n(a)$?
2. In the system of the Fibonacci substitution each $b$ has the neighbors $a$ and $a$. Find $\mu([ab])$, $\mu([ba])$ and $\mu([aa])$ from this.
3. In the Thue-Morse system, what is $\mu([0110])$? Use that $\mu([011]) = \frac16$.
:::
