---
title: Coding
---

A register holds one natural number. Algorithms work on pairs, lists, strings and formulas. This section codes all of these by single numbers, in such a way that a program can build the code and read its parts. After it, a function on lists or strings is computable when the matching function on codes is, and the volume works with numbers only.

## Pairs

F1 counted $\mathbb{N}^2$ with the pairing
$$ \pi(m, n) = T(m + n) + n, \qquad T(d) = \frac{d(d + 1)}{2}, $$ {#eq:rgm-pairing}
and proved that $\pi \colon \mathbb{N}^2 \to \mathbb{N}$ is a bijection (@prop:card-pairing). The pairs with $m + n = d$ form the $d$-th diagonal of the grid. They get the $d + 1$ numbers from $T(d)$ to $T(d) + d = T(d + 1) - 1$, in the order $(d, 0), (d - 1, 1), \dots, (0, d)$. So the pairs in the order of their numbers form the walk of @fig:rgm-pairing: from $(m, n)$, the next pair is
$$ \operatorname{next}(m, n) = \begin{cases} (m - 1, n + 1) & \text{if } m > 0, \\ (n + 1, 0) & \text{if } m = 0, \end{cases} $$
and $\pi(\operatorname{next}(m, n)) = \pi(m, n) + 1$. For example $\pi(2, 1) = T(3) + 1 = 7$ and $\pi(3, 5) = T(8) + 5 = 41$.

The inverse has two components, the functions $\pi_1$ and $\pi_2$ with $z = \pi(\pi_1(z), \pi_2(z))$ for every $z$. To compute them, find the diagonal $d$ of $z$, the largest $d$ with $T(d) \le z$. Then $n = z - T(d)$ and $m = d - n$.

::: algorithm alg:rgm-pair (Pairing and unpairing)
1. pair: input $m, n$; return $T(m + n) + n$
2. unpair: input $z$; $d \leftarrow 0$; while $T(d + 1) \le z$, $d \leftarrow d + 1$
3. $n \leftarrow z - T(d)$, $m \leftarrow d - n$; return $(m, n)$
:::

```go file=examples/F5/regm/code.go region=unpair
d := 0
for T(d+1) <= z {
    d++
}
n = z - T(d)
return d - n, n
```

::: figure fig:rgm-pairing {fig=f5-rgm-pairing width=1.0}
Left: the point $(m, n)$ carries its number $\pi(m, n) = T(m + n) + n$. The walk goes up each diagonal $m + n = d$ from $(d, 0)$ to $(0, d)$ and then jumps to $(d + 1, 0)$; the $z$-th point of the walk is the pair with the number $z$. Right: the program UnpairFst holds the point in $R_0$ and $R_2$ and takes $z$ steps of the walk, one for each unit of $R_1$.
:::

::: theorem thm:rgm-pairing-computable (The pairing is computable) {lean="none: the proof needs programs for multiplication and division, which this library has not stated yet"}
The pairing $\pi \colon \mathbb{N}^2 \to \mathbb{N}$ and its components $\pi_1, \pi_2 \colon \mathbb{N} \to \mathbb{N}$ are computable functions.
:::

::: proof
For $\pi$, the macro program
$$ \begin{array}{ll} 1 & \mathrm{copy}(2, 0) \\ 2 & R_3 \leftarrow \mathrm{Add}(R_1, R_2) \\ 3 & R_0 \leftarrow \mathrm{Add}(R_0, R_3) \\ 4 & \mathrm{dec}(3, 6) \\ 5 & \mathrm{goto}\ 3 \\ 6 & \mathrm{halt} \end{array} $$
puts $n$ in $R_0$ and $d = m + n$ in $R_3$. Lines 3 to 5 then add $d$, $d - 1$, ..., $1$ to $R_0$ and stop when $R_3$ is $0$. So $R_0$ ends at $n + T(d) = \pi(m, n)$. By @prop:rgm-macro, $\pi$ is computable.

For $\pi_1$, the program UnpairFst of @fig:rgm-pairing starts at the pair $(R_0, R_2) = (0, 0)$, the pair with the number $0$, and takes one step of the walk for each unit of $R_1$:
$$ \begin{array}{llcll} 1 & \mathrm{dec}(1, 9) & \quad & 6 & \mathrm{dec}(2, 1) \\ 2 & \mathrm{dec}(0, 5) & & 7 & \mathrm{inc}(0) \\ 3 & \mathrm{inc}(2) & & 8 & \mathrm{dec}(3, 6) \\ 4 & \mathrm{dec}(3, 1) & & 9 & \mathrm{halt} \\ 5 & \mathrm{inc}(2) & & & \end{array} $$
If $R_0 > 0$, instructions 2 to 4 go from $(m, n)$ to $(m - 1, n + 1)$. If $R_0 = 0$, instruction 2 jumps to 5, and instructions 5 to 8 add $1$ to $R_2$ and then move $R_2$ into $R_0$, which goes from $(0, n)$ to $(n + 1, 0)$. After $z$ steps of the walk the pair is the pair with the number $z$, by $\pi(\operatorname{next}(m, n)) = \pi(m, n) + 1$ and induction, and $R_1 = 0$. So the run halts with $\pi_1(z)$ in $R_0$ and $\pi_2(z)$ in $R_2$. The program UnpairSnd ends with $\mathrm{clear}(0)$ and a move of $R_2$ into $R_0$, so it computes $\pi_2$.
:::

The expansion of the macro program for $\pi$ has $96$ instructions, and on the input $3, 4$ it halts after $4389$ steps with $\pi(3, 4) = 32$. UnpairFst on $7$ halts after $47$ steps with $2$, and UnpairSnd after $56$ steps with $1$, since $7 = \pi(2, 1)$.

Mathlib has a different pairing, `Nat.pair`, with `Nat.pair 3 5 = 28` where $\pi(3, 5) = 41$. Every bijection $\mathbb{N}^2 \to \mathbb{N}$ that a program computes, with an inverse that a program computes, serves as well. The Lean exercise of this chapter uses Mathlib's.

## Finite sequences

F2 coded the sequence $(a_1, \dots, a_k)$ by the number $p_1^{a_1 + 1} \cdots p_k^{a_k + 1}$, with $p_i$ the $i$-th prime (@def:inc-godel-number). That code is injective, but most numbers are the code of no sequence: only $27$ of the numbers from $0$ to $200$ are. This chapter codes sequences by pairing, and every number becomes the code of exactly one sequence.

::: theorem thm:rgm-sequence-coding (Sequence coding) {lean="none: the proof needs the computable pairing, which this library has not stated yet"}
Define the code of a finite sequence of natural numbers by
$$ \operatorname{code}() = 0, \qquad \operatorname{code}(a_1, a_2, \dots, a_k) = 1 + \pi(a_1, \operatorname{code}(a_2, \dots, a_k)) \quad (k \ge 1). $$

1. The map $\operatorname{code}$ is a bijection from the set of finite sequences of natural numbers onto $\mathbb{N}$.
2. For each $k$, the function $(a_1, \dots, a_k) \mapsto \operatorname{code}(a_1, \dots, a_k)$ is computable.
3. The length $\operatorname{lh}(z)$ of the sequence with the code $z$ is a computable function of $z$, and so is its $i$-th entry $\operatorname{entry}(z, i)$, taken to be $0$ when $i = 0$ or $i > \operatorname{lh}(z)$.
:::

::: proof
1. We show by strong induction on $z$ that $z$ is the code of exactly one sequence. The empty sequence is the only one with the code $0$, since every other code is at least $1$. Let $z \ge 1$, and let $(h, w) = (\pi_1(z - 1), \pi_2(z - 1))$, the only pair with $\pi(h, w) = z - 1$. A sequence $(a_1, \dots, a_k)$ has the code $z$ exactly when $k \ge 1$, $a_1 = h$ and $\operatorname{code}(a_2, \dots, a_k) = w$. Since $w \le \pi(h, w) = z - 1 < z$, the induction gives exactly one sequence with the code $w$, and so exactly one with the code $z$.
2. For fixed $k$, the code is $k$ nested pairings, each followed by $\mathrm{inc}$. A macro program computes it with calls to the program for $\pi$ of @thm:rgm-pairing-computable, and @prop:rgm-macro applies.
3. The length counts how often one can pass from $z$ to $\pi_2(z - 1)$ before reaching $0$. The macro program
$$ 1\ \mathrm{dec}(1, 5),\quad 2\ \mathrm{inc}(0),\quad 3\ R_1 \leftarrow \mathrm{UnpairSnd}(R_1),\quad 4\ \mathrm{goto}\ 1,\quad 5\ \mathrm{halt} $$
does this with $R_0$ as the counter, and it halts since $\pi_2(z - 1) < z$. For the entry, a macro program with $z$ in $R_1$ and $i$ in $R_2$ subtracts $1$ from $R_1$. While $i > 1$, it replaces $R_1$ by $\pi_2(R_1)$ and subtracts $1$ from it and from $R_2$. Then it puts $\pi_1(R_1)$ in $R_0$. When $R_1$ reaches $0$ before $i$ does, or $i = 0$, it halts with $0$. The program EntryMacro of the package is this program.
:::

@fig:rgm-prime-powers compares the two codes of the sequence $(1, 0, 2)$. Iterated pairing works from the end: $1 + \pi(2, 0) = 4$, then $1 + \pi(0, 4) = 15$, then $1 + \pi(1, 15) = 152$.

::: figure fig:rgm-prime-powers {fig=f5-rgm-prime-powers width=1.0}
Two codes of the sequence $(1, 0, 2)$. Top: the code of F2 by powers of primes, $2^{1 + 1} \cdot 3^{0 + 1} \cdot 5^{2 + 1} = 1500$. Bottom: the code of this chapter, by iterated pairing from the end, $4$, then $15$, then $152$. Every number is the code of exactly one sequence by pairing, while only $27$ of the numbers from $0$ to $200$ are codes by powers of primes.
:::

## Strings

A string over the alphabet $\{ 1, 2, \dots, b \}$ is a finite sequence of letters, so it has a code by @thm:rgm-sequence-coding. A shorter code writes the string as a numeral in base $b$, with the digits $1, \dots, b$ in place of $0, \dots, b - 1$. This is *bijective base $b$*:
$$ \operatorname{str}_b(c_1 c_2 \cdots c_k) = c_1 b^{k - 1} + c_2 b^{k - 2} + \dots + c_k, $$
and the empty string has the code $0$. For example $\operatorname{str}_2(121) = 4 + 4 + 1 = 9$ and $\operatorname{str}_3(31) = 9 + 1 = 10$. With the digit $0$ allowed, as in ordinary base $b$, the strings $1$ and $01$ would get the same code. Without it the code is a bijection.

::: proposition prop:rgm-strings (Strings as numbers)
Let $b \ge 1$.

1. The map $\operatorname{str}_b$ is a bijection from the strings over $\{ 1, \dots, b \}$ onto $\mathbb{N}$.
2. The last letter of the string with the code $z > 0$ is $c = ((z - 1) \bmod b) + 1$, and the rest of the string has the code $(z - c)/b$. Adding the letter $c$ at the end maps the code $z$ to $bz + c$.
3. These functions of $z$, the length of the string, and the code of the concatenation of two strings are computable functions of the codes.
:::

::: proof
1 and 2. For $z > 0$, the last letter $c$ of a string with the code $z$ satisfies $c \equiv z \pmod b$ and $1 \le c \le b$, and only $c = ((z - 1) \bmod b) + 1$ does. The rest has the code $(z - c)/b < z$. Strong induction on $z$, as in @thm:rgm-sequence-coding, gives exactly one string with each code. Adding $c$ at the end multiplies the value of the earlier digits by $b$ and adds $c$.

3. The functions of part 2 use $\bmod$, division, subtraction, multiplication and addition, which are computable by @prop:rgm-div and the programs before it, and @prop:rgm-macro composes them. The length counts how often one can remove the last letter before reaching $0$. The concatenation of $u$ and $v$ has the code $\operatorname{str}_b(u) \cdot b^{|v|} + \operatorname{str}_b(v)$, a product, a power and a sum.
:::

::: lean prop:rgm-strings
:::

So a function from strings to strings is computable, by definition, when the matching function on the codes is. The choice of code does not matter, by part 3: a change between two such codes is itself computable. For $b = 1$ the code of a string is its length, and the string $1^x$ is the unary numeral of $x$, the input of the Turing machines of Chapter 2.

::: check chk:rgm-coding
1. Compute $\pi(4, 0)$, $\pi(0, 4)$ and the pair with the number $20$.
2. Which sequence has the code $3$, and which has the code $5$?
3. Write $\operatorname{str}_2$ of the strings $1$, $2$, $11$, $12$, $21$, $22$, $111$. Which string over $\{ 1, 2 \}$ has the code $13$?
:::
