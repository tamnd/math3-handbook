---
title: The universal program
---

A computer runs programs that it reads from its memory, as data. Turing saw this in 1936 [@turing1937]: one machine can carry out the work of every machine, if it is given that machine's table. This section builds such a program for register machines, first from the normal form of Chapter 4 and then as an interpreter.

::: definition def:halt-universal (Universal function, universal program)
For $k \ge 1$ the **universal function** of $k$ arguments is the partial function
$$ \Phi_k(e, x_1, \dots, x_k) \simeq \varphi^{(k)}_e(x_1, \dots, x_k). $$
A program that computes $\Phi_k$ is a *universal program*. We write $\Phi$ for $\Phi_1$.
:::

::: theorem thm:halt-universal (The universal function is computable)
For each $k \ge 1$ the universal function $\Phi_k$ is computable. So there is one program $U_k$ that, given $e$ and $x \in \mathbb{N}^k$, halts exactly when $P_e$ halts on $x$, and then with the same output.
:::

::: proof
By @thm:murec-normal-form, $\Phi_k(e, x) \simeq U(\mu s \, [\, T_k(e, x, s) \,])$, with $T_k$ and $U$ primitive recursive. The right side is built by composition and one minimization from primitive recursive functions of $(e, x)$, so it is a partial recursive function of $k + 1$ arguments (@def:murec-partial-recursive). By @thm:murec-recursive-computable it is computable.
:::

That proof is short, and the program it produces searches through all numbers $s$ until it meets the code of the run. A universal program can also do what a computer does: hold the program and the registers, and carry out one instruction after another.

## An interpreter

The registers $R_0, R_1, \dots$ of $P_e$ hold finitely many numbers other than $0$, so the interpreter keeps them all in one number,
$$ G = 2^{R_0} \, 3^{R_1} \, 5^{R_2} \cdots = \prod_{r \ge 0} p_{r + 1}^{R_r}, $$ {#eq:halt-registers}
with the primes counted from $p_1 = 2$ as in Chapter 1. By unique factorization, $G$ determines the registers. The instruction $\mathrm{inc}(r)$ multiplies $G$ by $p_{r + 1}$, and $R_r > 0$ exactly when $p_{r + 1}$ divides $G$, in which case $\mathrm{dec}(r, j)$ divides $G$ by $p_{r + 1}$. Minsky used the same code to reduce any number of registers to two [@minsky1967].

::: algorithm alg:halt-universal (The universal program)
1. input: $e$ and $x_1, \dots, x_k$; $G \leftarrow p_2^{x_1} \cdots p_{k + 1}^{x_k}$; $\ell \leftarrow 1$
2. fetch: $c \leftarrow \operatorname{entry}(e, \ell)$; if $c = 0$, return the exponent of $2$ in $G$
3. if $c$ is odd: $r \leftarrow (c - 1)/2$; $G \leftarrow G \cdot p_{r + 1}$; $\ell \leftarrow \ell + 1$; go to 2
4. otherwise $(r, j) \leftarrow (\pi_1(\tfrac{c - 2}{2}), \pi_2(\tfrac{c - 2}{2}))$; if $p_{r + 1}$ divides $G$, then $G \leftarrow G / p_{r + 1}$ and $\ell \leftarrow \ell + 1$, else $\ell \leftarrow j$; go to 2
:::

Step 2 uses that $\operatorname{entry}(e, \ell) = 0$ when $\ell = 0$ or $\ell$ is larger than the length of $e$ (@thm:rgm-sequence-coding). So one test covers the three ways a run halts: at $\mathrm{halt}$, whose number is $0$, and at an instruction number below $1$ or past the end. @fig:halt-universal draws the loop. Each round of it carries out one step of $P_e$, so the interpreter makes one round for each step of the run, and one more round in which it fetches $0$.

::: figure fig:halt-universal {fig=f5-halt-universal width=1.0}
The universal program as a loop. It fetches the number $c$ of instruction $\ell$ from $e$, decodes it, and changes $G$ and $\ell$ as the instruction would change the registers and the instruction number. The fetch of $0$ ends the loop, and the output is read off the exponent of $2$ in $G$.
:::

::: proof (of @thm:halt-universal, by the interpreter)
Each line of @alg:halt-universal is a macro of Chapter 1: $\operatorname{entry}$, $\pi_1$, $\pi_2$, the $n$-th prime, products, quotients and remainders are computed by the programs of @sec:rgm-coding, and the tests are $\mathrm{dec}$ instructions. By @prop:rgm-macro the macro program expands into a plain register program. By induction on $t$, after round $t$ the pair $(\ell, G)$ is the instruction number and the code @eq:halt-registers of the configuration $c_t$ of the run of $P_e$ on $x$. So the loop ends exactly when the run halts, with $R_0 = \varphi^{(k)}_e(x)$ as the exponent of $2$.
:::

The Go function `UniversalTrace` carries out @alg:halt-universal on big integers:

```go file=examples/F5/univ/univ.go region=universal
g := big.NewInt(1)
for i, xi := range x {
    p := big.NewInt(int64(Prime(i + 2)))
    g.Mul(g, new(big.Int).Exp(p, big.NewInt(int64(xi)), nil))
}
var rows []Row
l := 1
for len(rows) < limit {
    c := Entry(e, l)
    rows = append(rows, Row{L: l, C: c, G: new(big.Int).Set(g)})
    if c.Sign() == 0 { // halt, or l is not an instruction
        return rows, true
    }
    if c.Bit(0) == 1 { // inc(r): c = 2r + 1
        r := new(big.Int).Rsh(c, 1).Int64()
        g.Mul(g, big.NewInt(int64(Prime(int(r)+1))))
        l++
        continue
    }
    // dec(r, j): c = 2 pi(r, j) + 2
    r, j := mu.Unpair(new(big.Int).Rsh(new(big.Int).Sub(c, two), 1))
    p := big.NewInt(int64(Prime(int(r.Int64()) + 1)))
    if q, m := new(big.Int).QuoRem(g, p, new(big.Int)); m.Sign() == 0 {
        g = q // R_r > 0: take one away
        l++
    } else {
        l = int(j.Int64()) // R_r = 0: jump
    }
}
return rows, false
```

@fig:halt-universal-trace runs it on Add with the input $1, 1$. The tests of the package compare it with direct runs of $P_e$ for every $e < 3000$ and $x \le 3$: the outputs agree, and the rounds are the steps plus one. The function `UniversalMacro` writes the same interpreter as a macro program of $40$ lines. Its expansion is a plain register program $U_1$ with $1234$ instructions and $137$ registers, and it agrees with the direct runs on $1068$ short runs. It is slow: on $P_{24}$, which computes the sign of $x$ in at most $2$ steps, $U_1$ takes $1988$ steps for $x = 0$ and $6460$ steps for $x = 3$. On Add it cannot finish in practice, since it would unpair a number with $99$ digits one unit at a time.

::: figure fig:halt-universal-trace {fig=f5-halt-universal-trace width=1.0}
The interpreter running Add on $1, 1$. Each row is one round: the instruction number $\ell$, the number $c$ fetched from $e$, the instruction it codes, and $G$ before the instruction, with the registers $R_0, R_1, R_2$ that $G$ codes. The run of Add takes $8$ steps; the ninth round fetches $c = 0$ and returns $2$, the exponent of $2$ in $G = 4$.
:::

## A universal Turing machine

A **universal Turing machine** is a Turing machine that computes the universal function: on the input $1^e \sqcup 1^x$ it halts exactly when $\varphi_e(x) \downarrow$, and then with output $\varphi_e(x)$. By @thm:turm-equivalence, $U_1$ gives one. Turing machines can be numbered as programs are, by coding their tables, and the compilation of @thm:turm-regm-simulates is an algorithm on these numbers. So one Turing machine also runs every Turing machine from its number. Turing built his universal machine directly, with the table of the machine to be run written on its tape [@turing1937]. Small universal machines exist, such as Minsky's with $7$ states and $4$ symbols [@minsky1967].

Mathlib states @thm:halt-universal as `Nat.Partrec.Code.eval_part : Partrec₂ Nat.Partrec.Code.eval`: the evaluation of codes, a function of the code and the input, is itself partial recursive.

::: check chk:halt-universal
1. What is $G$ for the registers $R_0 = 2$, $R_1 = 0$, $R_2 = 1$? Which registers does $G = 90$ code?
2. The interpreter fetches $c = 24$. Which instruction is it, and what does the interpreter do when $G = 10$?
3. How many rounds does the interpreter make on a program that runs for $t$ steps and halts?
:::
