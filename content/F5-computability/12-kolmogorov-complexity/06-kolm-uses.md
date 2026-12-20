---
title: Uses
---

An incompressible string has no regular feature that a program could exploit. A proof can pick such a string and show that some object built from it would give a short description. This is the *incompressibility method* [@li2019].

## Infinitely many primes

::: proposition prop:kolm-primes (Infinitely many primes)
There are infinitely many prime numbers.
:::

::: proof
Suppose that $p_1, \dots, p_k$ are all the primes. Each $n \ge 1$ is $p_1^{e_1} \cdots p_k^{e_k}$ with $e_i \le \log_2 n$, since $p_i \ge 2$. Let $M$ be the machine that reads $\hat{e}_1 \cdots \hat{e}_k$ and prints $\mathrm{str}(p_1^{e_1} \cdots p_k^{e_k})$. The numbers $k$ and $p_1, \dots, p_k$ are part of $M$. Each $\hat{e}_i$ has length $2 \lfloor \log_2(e_i + 1) \rfloor + 1$, so by @thm:kolm-invariance
$$ C(\mathrm{str}(n)) \le k \bigl( 2 \log_2(\log_2 n + 1) + 1 \bigr) + c_M . $$
Take an incompressible string $x$ of length $m \ge 1$ (@thm:kolm-incompressible), and let $n = \mathrm{num}(x)$. Then $1 \le n < 2^{m + 1}$, so $\log_2 n < m + 1$, and $m \le C(x) \le k(2 \log_2(m + 2) + 1) + c_M$. This fails for all large $m$.
:::

## Palindromes on one tape

The machine Pal of Chapter 2 takes $\frac{(n + 1)(n + 2)}{2} + 1$ steps on a palindrome of length $n$ (@prop:turm-palindromes). A machine with two tapes needs only $O(n)$ steps. Hennie proved that one tape costs of the order of $n^2$ steps [@hennie1965], and we follow the proof by an incompressible string in [@li2019].

Number the cells by the integers, with the input in the cells $0, \dots, m - 1$. Boundary $b$ lies between the cells $b - 1$ and $b$. The *crossing sequence* of a run at boundary $b$ is the list of the states that the machine enters as its head crosses $b$, in order. Every step moves the head, so every step crosses one boundary, and the number of steps is the sum of the lengths of all crossing sequences. `Crossings` computes them.

Suppose that two runs have the same crossing sequence at $b$. On the left part of the first input followed by the right part of the second, the machine runs like the first run left of $b$ and like the second right of $b$. This is the *cut-and-paste* step.

::: theorem thm:kolm-palindromes (Palindromes need quadratic time on one tape)
Let $M$ be a one-tape Turing machine (@def:turm-machine) with the state set $Q$ that, like Pal, halts on every word over $\{ 0, 1 \}$ with $1$ under the head on a palindrome and $0$ otherwise. Let $k \ge 1$ with $2^k \ge |Q|$. There is a constant $c$ such that for every $n \ge 1$, some palindrome of length $4n$ takes $M$ at least
$$ \frac{(2n + 1) \bigl( n - 2 \log_2(n + 1) - 2 \log_2(3n + 1) - c \bigr)}{k} $$
steps.
:::

::: proof
For a string $x$ of length $n$ let $w_x = x \, 0^{2n} \, x^R$, where $x^R$ is $x$ reversed, and let $S_b(x)$ be the crossing sequence of $M$ on $w_x$ at $b$. If $n \le b \le 3n$ and $y \ne x$, then $S_b(y) \ne S_b(x)$. Otherwise cut and paste at $b$ gives a run on $x \, 0^{2n} \, y^R$ that ends as one of the two runs ends, with $1$ under the head. But this word is not a palindrome.

So $x$ is the only string of length $n$ with $S_b(x) = S$, for $S = S_b(x)$. A machine $M_1$ that knows $M$ can read $\hat{n}$, $\hat{b}$ and the $k$-bit codes of the states of $S$, run $M$ on $w_y$ for every $y$ of length $n$, and print the $y$ with $S_b(y) = S$. With $c_1$ the constant of @thm:kolm-invariance for $M_1$,
$$ C(x) \le 2 \log_2(n + 1) + 2 \log_2(3n + 1) + 2 + k |S_b(x)| + c_1 . $$
Now take $x$ incompressible, and $b$ in $n, \dots, 3n$ with $S_b(x)$ shortest. The run on $w_x$ crosses each of these $2n + 1$ boundaries at least $|S_b(x)|$ times. With $C(x) \ge n$ and $c = c_1 + 2$ this gives the bound.
:::

The bound is of the order of $n^2$, like the running time of Pal, so Pal is optimal on one tape up to a constant factor. @fig:kolm-crossing shows the crossing sequences of Pal on $w_{011}$.

::: figure fig:kolm-crossing {fig=f5-kolm-crossing width=1.0}
Left: the run of Pal on $w_{011} = 011000000110$, one row for each of its $92$ steps, with the head path. Right: the length of the crossing sequence at each boundary $0, \dots, 12$, from `Crossings`. The middle boundary $6$ is crossed $15$ times, and the shortest sequence in the zone from $3$ to $9$ has $7$ states.
:::

## Compression in practice

If a decompressor turns the bytes $z$ into $x$, then $C(x) \le 8 |z| + c$, where $c$ depends on the decompressor and on $U$. For strings of length $8192$, `compress/flate` makes $14$ bytes of the pattern, and $1034$ bytes each of the digits of $\pi$ and of the flips. For most strings this is close to $C$, by @thm:kolm-incompressible. For $\pi$ it is far off: the machine $p \mapsto \mathrm{PiBits}(\mathrm{num}(p))$ gives $C \le \log_2(n + 1) + c$ for the first $n$ bits. A compressor finds only the patterns built into it.

Chapter 13 turns the halting problem into a question about polynomial equations. Chapter 14 measures computations by their time, and crossing sequences return there. The theory of random sequences that starts from $K$ and $\Omega$ is the subject of F21.

::: check chk:kolm-uses
1. In the proof of @prop:kolm-primes, why is it enough that the exponents $e_i$ are short?
2. In the proof of @thm:kolm-palindromes, why must $b$ lie between $n$ and $3n$?
3. Can a compressor ever prove a lower bound on $C(x)$?
:::
