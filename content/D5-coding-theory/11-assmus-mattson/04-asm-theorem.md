---
title: The Assmus-Mattson theorem
---

Let $C$ be an $[n, k, d]_q$ code with $k \ge 1$, and let $T$ be a set of $t$ positions. When is the number of codewords of weight $w$ that are nonzero on all of $T$ the same for all $T$?

## Two codes for each set

We extend two operations of Section 3.3 to the set $T$. Let $C^T$ be the punctured code: all codewords of $C$ with the letters at $T$ deleted. Let $D_T$ be the shortened dual: all words of $C^{\perp}$ that are 0 on $T$, with these zeros deleted. Both have length $n - t$ (@fig:asm-shorten).

::: figure fig:asm-shorten {fig=d5-asm-shorten width=1}
The $[7, 4, 3]$ code and its dual code for $T = \{1, 2\}$. Left: the 16 codewords. Without the gray columns they form $C^T$. Right: the 8 words of the dual code. The two that are 0 on $T$ form $D_T$ after the deletion, and the other rows are gray.
:::

For $x \in \mathbb{F}_q^{n-t}$ let $x_0$ be the word of length $n$ with the letters of $x$ outside $T$ and with 0 on $T$. The dot product of $x$ with the punctured word of $c$ is $x_0 \cdot c$. This is 0 for all $c \in C$ exactly when $x_0 \in C^{\perp}$, that is, when $x \in D_T$. So
$$ (C^T)^{\perp} = D_T . $$ {#eq:asm-puncture-dual}

## The theorem

::: theorem thm:asm-assmus-mattson (Assmus-Mattson theorem) {lean="none: needs the identities of MacWilliams for shortened codes and the solution of a Vandermonde system; the proof is long"}
Let $C$ be an $[n, k, d]_q$ code with $k \ge 1$, and let $1 \le t < d$. Let $s$ be the number of different nonzero weights of $C^{\perp}$ that are at most $n - t$. Suppose that $s \le d - t$.

1. For each $w \ge 1$, the number of codewords of $C$ of weight $w$ that are nonzero on all of $T$ is the same for all sets $T$ of $t$ positions.
2. For $1 \le w \le n - t$, the same holds for the words of $C^{\perp}$ of weight $w$.

Let $q = 2$. Then the supports of the words of weight $w$ form a $t$-design for each nonzero weight $w$ of $C$, and for each weight $w$ of $C^{\perp}$ with $t \le w \le n - t$.
:::

The **Assmus-Mattson theorem** [@assmusmattson1969] needs only $d$ and the list of the weights of $C^{\perp}$. The proof finds the weights of $D_T$ first, and then those of $C^T$.

::: proof
*Step 1: the size and the distance.* Let $T$ be a set of $t$ positions. A codeword that is 0 outside $T$ has weight at most $t < d$, so it is 0. So puncturing on $T$ is one to one on $C$, and $C^T$ has $q^k$ words. Each nonzero word of $C^T$ has weight at least $d - t$, since at most $t$ nonzero letters are deleted. By @eq:asm-puncture-dual and @thm:lcod-dual-dimension, $|D_T| = q^{n-t-k}$.

*Step 2: the weights of $D_T$.* Let $w_1, \dots, w_s$ be the nonzero weights of $C^{\perp}$ that are at most $n - t$, and let $x_i$ be the number of words of $D_T$ of weight $w_i$. The other nonzero weights do not occur in $D_T$, which has length $n - t$. Apply @prop:macw-pless to the code $D_T$ for $r = 0, \dots, s - 1$. Its dual $C^T$ has no words of weights $1, \dots, d - t - 1$, and $r \le s - 1 \le d - t - 1$. So only the term $j = 0$ remains on the right side. The zero word contributes 1 to the left side for $r = 0$ and nothing for $r \ge 1$. We get
$$ \sum_{i=1}^{s} \binom{w_i}{r} x_i = q^{n-t-k-r} \binom{n - t}{r} (q - 1)^r - \binom{0}{r} \qquad (0 \le r \le s - 1) . $$ {#eq:asm-system}
These are $s$ linear equations for $s$ unknowns. The polynomial $\binom{X}{r}$ has degree $r$ and leading coefficient $1/r!$. So row operations change the matrix $\bigl( \binom{w_i}{r} \bigr)$ into $\bigl( w_i^r / r! \bigr)$. By @prop:rsb-vandermonde its determinant is $\prod_{i<j} (w_j - w_i) / \prod_r r!$, and this is not 0. So the equations have one solution. The set $T$ does not occur in them, so $x_1, \dots, x_s$ are the same for all $T$.

*Step 3: the words of $C^{\perp}$.* Take $w = w_i$. For each word of $C^{\perp}$ of weight $w$ write down the set of its zero positions. This is a list of $(n - w)$-subsets with $n - w \ge t$, where a set can occur more than once. By Step 2 each $t$-subset $T$ lies in exactly $x_i$ members of the list. So @prop:asm-avoid applies to the list, with $\lambda = x_i$. It says that the number of members that contain no point of $T$ is the same for all $T$. These members belong to the words that are nonzero on all of $T$. This proves part 2. If $w$ is not a weight of $C^{\perp}$, the number is 0.

*Step 4: the words of $C$.* By Step 2 the weight distribution of $D_T$ is the same for all $T$. By @thm:macw-identity it determines the weight distribution of $C^T$. So the number $B_m$ of words of $C^T$ of weight $m$ does not depend on $T$.

We prove part 1 by induction on $w$. For $1 \le w < d$ there are no words. Let $w \ge d$, and suppose that part 1 holds for all smaller weights. A codeword $c$ becomes a word of weight $w - t$ in $C^T$ exactly when, for some $j$ with $0 \le j \le t$, it has weight $w - t + j$ and exactly $j$ nonzero letters in $T$. Let $N_j(T)$ be the number of these codewords. Then
$$ B_{w-t} = N_t(T) + \sum_{j=0}^{t-1} N_j(T) , $$ {#eq:asm-induction}
and $N_t(T)$ is the number in part 1. For $j < t$ the weight $w' = w - t + j$ is smaller than $w$, and $w' \ge 1$. If there are words of weight $w'$, then $w' \ge d > t$, and by the induction hypothesis their supports form a list of $w'$-subsets in which each $t$-subset occurs equally often. Let $I \subseteq T$ have $j$ elements. By @prop:asm-avoid the number of supports that contain $I$ and miss $T \setminus I$ depends only on $j$ and $w'$. The sum over all $\binom{t}{j}$ sets $I$ is $N_j(T)$. So $N_j(T)$ does not depend on $T$, and by @eq:asm-induction $N_t(T)$ does not either.

*The case $q = 2$.* Now different words have different supports. A word of weight $w \ge t$ is nonzero on some $t$-subset, so the common number in part 1 or part 2 is at least 1. For the weights $w \ge 1$ of $C$ we have $w \ge d > t$. So the supports form a $t$-design.
:::

::: example ex:asm-hamming-am (The Hamming codes of length 7 and 8)
The dual of the $[7, 4, 3]$ code has the only nonzero weight 4. For $t = 2$ we get $s = 1 = d - t$, so the words of weight 3, 4 and 7 give 2-designs, as in Section 11.3. In @fig:asm-shorten the system @eq:asm-system is the one equation $x_1 = 2^{7-2-4} - 1 = 1$.

The extended $[8, 4, 4]$ code is self-dual with the weights 4 and 8. For $t = 3$ only the weight 4 is at most $8 - 3$, so again $s = 1 = d - t$. The 14 words of weight 4 give a 3-design with $\lambda = 14 \binom{4}{3} / \binom{8}{3} = 1$. This is a Steiner system $S(3, 4, 8)$.
:::

::: algorithm alg:asm-theorem (The largest t of the theorem)
1. input: the weight distribution of an $[n, k, d]_q$ code $C$ with $k \ge 1$
2. compute the weight distribution $(A'_i)$ of $C^{\perp}$ with @alg:macw-transform
3. for $t = d - 1, d - 2, \dots, 1$: let $s$ be the number of $w$ with $1 \le w \le n - t$ and $A'_w > 0$; if $s \le d - t$, output $t$ and stop
4. output: 0
:::

## Codes over larger fields

For $q > 2$ the theorem counts words, but a design counts supports. They agree up to a factor if words with the same support are multiples of each other.

::: proposition prop:asm-qary (Designs from codes over larger fields) {lean="none: rests on thm:asm-assmus-mattson"}
Let $C$, $d$, $t$ and $s \le d - t$ be as in @thm:asm-assmus-mattson. Let $v_0$ be the largest integer $w \le n$ with
$$ w - \Bigl\lfloor \frac{w + q - 2}{q - 1} \Bigr\rfloor < d . $$ {#eq:asm-v0}
Then the supports of the words of $C$ of weight $w$ form a $t$-design for each weight $w$ of $C$ with $d \le w \le v_0$. The same holds for $C^{\perp}$ and each of its weights $w$ with $t \le w \le n - t$ that satisfies @eq:asm-v0 with the minimum distance of $C^{\perp}$ in place of $d$.
:::

::: proof
The number $m(w) = \lfloor (w + q - 2)/(q - 1) \rfloor$ is $w/(q - 1)$ rounded up. When $w$ grows by 1, $m(w)$ grows by at most 1. So $w - m(w)$ never decreases, and every $w \le v_0$ satisfies @eq:asm-v0.

Let $c$ and $c'$ be codewords with the same support of size $w$, $d \le w \le v_0$. The $w$ quotients $c_i/c'_i$ on the support take at most $q - 1$ values. So some value $a$ occurs at least $m(w)$ times. The codeword $c - ac'$ is 0 at these positions and outside the support. So its weight is at most $w - m(w) < d$, and $c = ac'$. So each support of size $w$ belongs to exactly $q - 1$ words. Divide the number in part 1 of the theorem by $q - 1$. The result is the same number $\lambda$ for all $T$, and $\lambda \ge 1$ as before. The proof for $C^{\perp}$ is the same.
:::

For $q = 2$ the left side of @eq:asm-v0 is 0, so $v_0 = n$.

::: check chk:asm-theorem
1. The extended quadratic residue code of length 48 is self-dual with $d = 12$. Its nonzero weights are $12, 16, 20, 24, 28, 32, 36$ and 48. What is the largest $t$ of @alg:asm-theorem?
2. Where does the proof use $s \le d - t$?
3. For the $[12, 6, 6]_3$ code compute $v_0$.
:::
