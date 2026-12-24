---
title: Six exponentials
---

For which real numbers $t$ are $2^t$, $3^t$ and $5^t$ all integers? The positive integers and $0$ have this property. Are there others? One of the three conditions is not enough: for $t = \log_23$ the number $2^t = 3$ is an integer. The theorem of Gelfond and Schneider does not decide the question, because it speaks only of algebraic $t$.

::: theorem thm:dgsc-six (Six exponentials theorem, stated) {lean="none: not in Mathlib"}
Let $x_1, x_2$ be complex numbers that are linearly independent over $\mathbb{Q}$, and let $y_1, y_2, y_3$ be complex numbers that are linearly independent over $\mathbb{Q}$. Then at least one of the six numbers $e^{x_iy_j}$ is transcendental.
:::

The **six exponentials theorem** was known to Siegel. Lang [@lang1966] and Ramachandra [@ramachandra1968] published proofs. We do not use it in any later proof. The method is that of @sec:dgsc-proof: an auxiliary function with many zeros, and the first point where it is not zero. The last long exercise of this chapter leads through a proof.

::: proposition prop:dgsc-three-primes (Three powers) {lean="none: it rests on a stated theorem"}
By the six exponentials theorem: if $t$ is a real number and $2^t$, $3^t$, $5^t$ are integers, then $t$ is an integer.
:::

::: proof
Suppose that $t$ is irrational. Then $x_1 = 1$ and $x_2 = t$ are linearly independent over $\mathbb{Q}$. The numbers $y_j = \log2, \log3, \log5$ are linearly independent over $\mathbb{Q}$, because $2^a3^b5^c = 1$ with integers $a, b, c$ gives $a = b = c = 0$. The six numbers $e^{x_iy_j}$ are $2, 3, 5, 2^t, 3^t, 5^t$. They are integers, against @thm:dgsc-six.

So $t = p/q$ in lowest terms with $q \geq 1$. The integer $N = 2^t$ satisfies $N^q = 2^p$. So $N = 2^j$ with $jq = p$, and $q$ divides $p$. Hence $q = 1$.
:::

@fig:dgsc-exponentials shows the numbers as a table with two rows and three columns.

::: figure fig:dgsc-exponentials {fig=t8-dgsc-exponentials width=0.75}
The six numbers $e^{x_iy_j}$ for $x = (1, t)$ and $y = (\log2, \log3, \log5)$. By the theorem they cannot all be algebraic if $t$ is irrational. The dashed frame contains the four numbers of the conjecture below.
:::

## Four exponentials

Are two powers enough? The proof needs the shape $2 \times 3$: the number of zeros must win against the growth of the function, and for the shape $2 \times 2$ the two are equal.

::: remark rem:dgsc-four (The conjecture on four exponentials)
The conjecture says: if $x_1, x_2$ are linearly independent over $\mathbb{Q}$ and $y_1, y_2$ are linearly independent over $\mathbb{Q}$, then at least one of the four numbers $e^{x_iy_j}$ is transcendental. It would follow that $t$ is an integer if $2^t$ and $3^t$ are integers. Alaoglu and Erdős met this question for two primes in 1944 [@alaoglu1944].
:::

The status on 2026-12-24 is this. In the refereed literature that we know the conjecture is open. It would follow from Schanuel's conjecture (@rem:dlwt-schanuel). A preprint dated December 9, 2026 claims proofs of Schanuel's conjecture and of the four exponentials conjecture [@openai2026j]. It comes with a proof in Lean, and independent checks of the Lean proof passed [@sutherland2026schanuel]. We found no refereed account on that day. So we treat the statement as a conjecture, and no proof in this book depends on it.

::: check chk:dgsc-six
1. Show with the theorem that $2^\pi$, $3^\pi$ and $5^\pi$ are not all algebraic.
2. Let $t = \log_23$, so that $2^t = 3$. What does the theorem say about $3^t$ and $5^t$?
3. Why must the $y_j$ be linearly independent? Test $x = (1, \log_23)$ and $y = (\log2, 2\log2, 3\log2)$.
:::
