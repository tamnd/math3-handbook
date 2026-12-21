---
title: Counting steps
---

The time of a run is its number of steps (@def:turm-configuration), measured as a function of the length of the input.

::: definition def:pnp-time (Time)
1. Let $M$ be a Turing machine, with one tape or several (@def:turm-machine, @def:turm-multitape), that halts on every word over its input alphabet $\Sigma$. The time $t_M(w)$ of $M$ on $w$ is the number of steps of its run on $w$. The **time complexity** of $M$ is the function
$$ t_M(n) = \max \{ t_M(w) : w \in \Sigma^*, \ |w| = n \} . $$
2. A register program with arithmetic has the instructions of @def:rgm-program and four more: $\mathrm{add}(i, j, k)$ sets $R_i$ to $R_j + R_k$, $\mathrm{sub}(i, j, k)$ to $R_j \mathbin{\dot -} R_k$, $\mathrm{half}(i, j)$ to $\lfloor R_j / 2 \rfloor$ and $\mathrm{mul}(i, j, k)$ to $R_j R_k$. The *unit cost* of a run is the number of instructions it carries out, other than $\mathrm{halt}$. Its *logarithmic cost* charges each such instruction $1$ plus the binary length $\ell(R)$ of each register argument, counted with repetition and before the instruction, where $\ell(0) = 0$ and $\ell(x) = \lfloor \log_2 x \rfloor + 1$ for $x \ge 1$.
:::

The time complexity is a worst case. Succ of @prop:turm-binary-successor adds $1$ to a number in binary. It takes $2n + 2$ steps on each word of length $n$ other than $1^n$, and $2n + 3$ on $1^n$, also for $n = 0$, so $t_{\mathrm{Succ}}(n) = 2n + 3$. The machine Pal of @prop:turm-palindromes takes $(n + 1)(n + 2)/2 + 1$ steps on each palindrome of length $n$ and fewer on other words, so this is $t_{\mathrm{Pal}}(n)$. `TestWorst` checks both for $n \le 10$.

A number $x$ has length $x$ in unary and $\ell(x)$ in binary. The multiplication program of @sec:rgm-computable takes about $7xy$ steps, quadratic in unary but exponential in binary, since $x \ge 2^{\ell(x) - 1}$. From now on numbers are in binary.

::: algorithm alg:pnp-steps (Counting steps)
Input: a Turing machine $M$ and a length $n$.

1. For each word $w$ of length $n$ over $\{ 0, 1 \}$: run $M$ on $w$ and count its steps.
2. Return the largest count, which is $t_M(n)$.
:::

@fig:pnp-steps plots three machines for the palindromes on $0^n$, $n \le 64$. Pal has one tape, Pal2 of @sec:turm-variants has two and takes $3n + 4$ steps, and the third simulates Pal2 on one tape (@thm:turm-multitape). At $n = 64$ the counts are $2146$, $196$ and $26\,467$.

::: figure fig:pnp-steps {fig=f5-pnp-steps width=1.0}
The steps of three machines for the palindromes on $0^n$, $n = 1, 2, 4, \dots, 64$, on logarithmic axes, with the dashed lines $n$ and $n^2$. Pal2 with two tapes follows a line of slope $1$. Pal and the one-tape simulation of Pal2 follow lines of slope $2$.
:::

::: check chk:pnp-time
1. What is $t_{\mathrm{Pal}}(4)$, and which words of length $4$ attain it?
2. A machine takes $x + 1$ steps on the binary numeral of $x$. What is its time complexity as a function of the length $n$ of the input?
3. What is the logarithmic cost of $\mathrm{mul}(1, 1, 1)$ when $R_1 = 12$?
:::
