---
title: Counting steps
---

A run of a Turing machine is a list of configurations, one per step (@def:turm-configuration). Its length is the time of the run. Longer inputs take longer, so we measure time as a function of the length of the input.

::: definition def:pnp-time (Time)
1. Let $M$ be a Turing machine, with one tape or several (@def:turm-machine, @def:turm-multitape), that halts on every word over its input alphabet $\Sigma$. The time $t_M(w)$ of $M$ on $w$ is the number of steps of its run on $w$. The **time complexity** of $M$ is the function
$$ t_M(n) = \max \{ t_M(w) : w \in \Sigma^*, \ |w| = n \} . $$
2. A register program with arithmetic has the instructions of @def:rgm-program and four more: $\mathrm{add}(i, j, k)$ sets $R_i$ to $R_j + R_k$, $\mathrm{sub}(i, j, k)$ to $R_j \mathbin{\dot -} R_k$, which is $0$ when $R_k \ge R_j$, $\mathrm{half}(i, j)$ to $\lfloor R_j / 2 \rfloor$ and $\mathrm{mul}(i, j, k)$ to $R_j R_k$. The *unit cost* of a run is the number of instructions it carries out, other than $\mathrm{halt}$. Its *logarithmic cost* charges each such instruction $1$ plus the binary length $\ell(R)$ of each register it names, counted before the instruction, where $\ell(0) = 0$ and $\ell(x) = \lfloor \log_2 x \rfloor + 1$ for $x \ge 1$.
:::

The time complexity is a worst case. A machine may be fast on most words and slow on a few, and $t_M(n)$ reports the slow ones. The machine Succ of @prop:turm-binary-successor adds $1$ to a number in binary. It takes $2n + 2$ steps on a word of length $n$, and $2n + 3$ when the word is $1^n$, so $t_{\mathrm{Succ}}(n) = 2n + 3$. The machine Pal of @prop:turm-palindromes takes $(n + 1)(n + 2)/2 + 1$ steps on each palindrome of length $n$ and fewer on other words, so this is $t_{\mathrm{Pal}}(n)$. The test `TestWorst` checks both formulas on all words of length up to $10$.

A number $x$ has length $x$ in unary and $\ell(x)$ in binary, so a bound in $x$ means two different things. The program for multiplication of Chapter 1 takes $94$ steps on $3, 4$ and about $7 x y$ in general. That is quadratic in unary, but in binary it is exponential, since $x$ is about $2^{\ell(x)}$. From now on numbers are written in binary, and every bound names the length it uses.

::: algorithm alg:pnp-steps (Counting steps)
Input: a Turing machine $M$ and a length $n$.

1. For each word $w$ of length $n$ over $\{ 0, 1 \}$: run $M$ on $w$ and count its steps.
2. Return the largest count, which is $t_M(n)$.
:::

The function `Worst` carries out the algorithm on the machines of the Go package `examples/F5/tm`:

```go file=examples/F5/time/steps.go region=worst
```

@fig:pnp-steps plots the steps of three machines that decide the palindromes, on the words $0^n$ for $n \le 64$. Pal has one tape. Pal2, built in @sec:turm-variants, has two: it copies the input to the second tape and compares it backwards with the first, in $3n + 4$ steps. The third machine is the one-tape simulation of Pal2 by @thm:turm-multitape. At $n = 64$ the counts are $2146$, $196$ and $26\,467$.

::: figure fig:pnp-steps {fig=f5-pnp-steps width=1.0}
The steps of three machines for the palindromes on $0^n$, $1 \le n \le 64$, on logarithmic axes. Pal2 with two tapes follows a line of slope $1$, so its time is linear. Pal with one tape, and the one-tape simulation of Pal2, follow lines of slope $2$, so their times are quadratic.
:::

On logarithmic axes a time $c n^k$ is a line of slope $k$. The slope reads off the exponent, and the constant $c$ only shifts the line. This is why the rest of the chapter ignores constants and keeps exponents.

::: check chk:pnp-time
1. What is $t_{\mathrm{Pal}}(4)$, and which words of length $4$ attain it?
2. A machine takes $x + 1$ steps on the input $x$ in unary. What is its time as a function of the length of $x$ in binary?
3. What is the logarithmic cost of $\mathrm{mul}(1, 1, 1)$ when $R_1 = 12$?
:::
