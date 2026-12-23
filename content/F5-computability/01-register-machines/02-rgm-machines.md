---
title: Register machines
---

The register machine has the simplest memory one can imagine: a row of boxes, each holding a natural number. It has three kinds of instructions, and a program is a numbered list of them. This section defines the machine, its programs and its runs, and it runs two programs, one that adds and one that never halts.

## Registers and instructions

::: definition def:rgm-machine (Register machine)
A **register machine** has infinitely many registers $R_0, R_1, R_2, \dots$. Each register holds a natural number, and at each moment all but finitely many registers hold $0$. The machine runs a program, and it keeps the number of the next instruction of the program, which we call $\ell$.
:::

::: lean def:rgm-machine
:::

We write $R_r$ both for the register and for the number in it. The registers have no bound: a register can hold $10^{100}$ as well as $3$, and a program can use as many registers as it names. This is the absence of a bound fixed in advance that @sec:rgm-algorithms asks of an algorithm. A program names only finitely many registers, so each run uses finitely many.

::: definition def:rgm-program (Program)
An instruction is one of the following, where $r$ and $k$ are natural numbers:

1. $\mathrm{inc}(r)$: add $1$ to $R_r$, and go on to the next instruction;
2. $\mathrm{dec}(r, k)$: if $R_r > 0$, subtract $1$ from $R_r$ and go on to the next instruction; if $R_r = 0$, go to instruction $k$;
3. $\mathrm{halt}$: stop.

A **program** is a finite list $I_1, I_2, \dots, I_n$ of instructions, with $n \ge 0$. The number $j$ of $I_j$ is its place in the list, and the next instruction after $I_j$ is $I_{j + 1}$.
:::

::: lean def:rgm-program
:::

@fig:rgm-instructions draws the three instructions as boxes. An increment has one exit and a decrement has two: the test "is $R_r$ zero?" chooses between them. A program in this sense is also called a register program, when the context has other kinds of program.

::: figure fig:rgm-instructions {fig=f5-rgm-instructions width=1.0}
The three instructions, at place $j$ of a program. (a) $\mathrm{inc}(r)$ adds $1$ to $R_r$ and goes on to $j + 1$. (b) $\mathrm{dec}(r, k)$ subtracts $1$ from $R_r$ and goes on to $j + 1$ when $R_r > 0$, and jumps to $k$ when $R_r = 0$. (c) $\mathrm{halt}$ has no exit.
:::

There is no instruction "go to $k$". A register $z$ that no instruction of the program increases holds $0$ for the whole run, if it holds $0$ at the start, and then $\mathrm{dec}(z, k)$ always jumps to $k$. The programs of this chapter use such a register for their jumps, and we say "go to $k$" for $\mathrm{dec}(z, k)$.

## Configurations, steps and runs

::: definition def:rgm-configuration (Configuration, step, run)
Let $P = I_1, \dots, I_n$ be a program.

1. A **configuration of a machine** is a tuple $(\ell; r_0, r_1, \dots, r_m)$: the number $\ell$ of the next instruction and the numbers in the registers $R_0, \dots, R_m$. Here $m$ is at least the number of inputs and at least every register that $P$ names, and every register beyond $R_m$ holds $0$.
2. The configuration is *halting* if $\ell$ is not one of $1, \dots, n$, or if $I_\ell$ is $\mathrm{halt}$.
3. If the configuration $c$ is not halting, one *step* carries out $I_\ell$ as in @def:rgm-program and gives the next configuration $c'$. A halting configuration has no next configuration.
4. The *run* of $P$ on the input $x_1, \dots, x_k$ starts from the configuration $c_0 = (1; 0, x_1, \dots, x_k, 0, \dots, 0)$, with the input in $R_1, \dots, R_k$ and $0$ in every other register, and takes steps $c_0, c_1, c_2, \dots$ as long as it can. The run *halts* after $t$ steps if $c_t$ is halting. Otherwise the run is infinite.
5. The **trace of a computation** is the list $c_0, c_1, \dots$ of the configurations of a run, finite when the run halts and infinite when it does not.
:::

::: lean def:rgm-configuration
:::

A run is fixed by the program and the input: each configuration that is not halting has exactly one next configuration. This is the requirement of @sec:rgm-algorithms that each step be fixed by the instructions and the current data. A jump to a number that is not the number of an instruction is allowed, and it halts the run, like $\mathrm{halt}$. In particular the empty program, with $n = 0$, halts at once on every input.

The run is an algorithm on configurations, and the Go package `examples/F5/regm` carries it out.

::: algorithm alg:rgm-run (Run a program)
1. input: a program $P = I_1, \dots, I_n$, an input $x_1, \dots, x_k$ and a bound $N$ on the number of steps
2. $c \leftarrow (1; 0, x_1, \dots, x_k, 0, \dots, 0)$, $t \leftarrow 0$
3. while $c$ is not halting: if $t = N$, stop and report that the run has not halted after $N$ steps; otherwise $c \leftarrow c'$ and $t \leftarrow t + 1$
4. return $t$ and $R_0$ of $c$
:::

The bound $N$ is there because a run need not halt; with $N$ we can watch the start of any run. The function `Step` of the package carries out one instruction in place. A register beyond the end of the slice of registers holds $0$, and the slice grows when the program first names it.

```go file=examples/F5/regm/regm.go region=step
in := p[c.L-1]
for in.R >= len(c.R) {
    c.R = append(c.R, 0)
}
switch in.Op {
case Inc:
    c.R[in.R]++
    c.L++
case Dec:
    if c.R[in.R] > 0 {
        c.R[in.R]--
        c.L++
    } else {
        c.L = in.K
    }
}
```

## A program that adds

The program Add of @fig:rgm-opening has seven instructions:

$$ \begin{array}{ll} 1 & \mathrm{dec}(1, 4) \\ 2 & \mathrm{inc}(0) \\ 3 & \mathrm{dec}(3, 1) \\ 4 & \mathrm{dec}(2, 7) \\ 5 & \mathrm{inc}(0) \\ 6 & \mathrm{dec}(3, 4) \\ 7 & \mathrm{halt} \end{array} $$ {#eq:rgm-add}

No instruction increases $R_3$, so instructions 3 and 6 are "go to 1" and "go to 4". Instructions 1 to 3 move the units of $R_1$ into $R_0$ one at a time, and instructions 4 to 6 do the same for $R_2$.

::: proposition prop:rgm-add (Addition)
On every input $x, y$, the program Add of @eq:rgm-add halts after $3x + 3y + 2$ steps, with $x + y$ in $R_0$.
:::

::: proof
We count the steps of the first loop by induction. If the configuration is $(1; a, b, y, 0)$ with $b > 0$, three steps lead to $(1; a + 1, b - 1, y, 0)$: instruction 1 subtracts, instruction 2 adds and instruction 3 jumps back. From $(1; 0, x, y, 0)$, after $3x$ steps the configuration is $(1; x, 0, y, 0)$, and one more step jumps to $(4; x, 0, y, 0)$. In the same way, $3y$ steps lead from there to $(4; x + y, 0, 0, 0)$, and one more step jumps to $(7; x + y, 0, 0, 0)$, which is halting. The run takes $3x + 1 + 3y + 1$ steps.
:::

::: lean prop:rgm-add
:::

On the input $3, 2$ the run takes $3 \cdot 3 + 3 \cdot 2 + 2 = 17$ steps, as @fig:rgm-opening shows. The test `ExampleWriteTrace` of the package prints the same trace, row by row, and checks it.

## A program that never halts

The program with the single instruction $\mathrm{dec}(0, 1)$ never halts. At the start $R_0 = 0$, so the instruction jumps to itself, and the configuration $(1; 0, x)$ comes back after one step. We call this program Loop.

A run that comes back to a configuration never halts, by the following argument. If $c_s = c_{s + q}$ with $q \ge 1$, then the next configurations agree too, since a configuration fixes the next one. So $c_{s + i} = c_{s + q + i}$ for every $i \ge 0$, and the run repeats the configurations $c_s, \dots, c_{s + q - 1}$ for ever. None of them is halting, since each has a next configuration. @fig:rgm-never-halts shows such a run with $q = 8$.

::: figure fig:rgm-never-halts {fig=f5-rgm-never-halts width=1.0}
The program PingPong, and its run on the input $1$. Instructions 1 to 3 move $R_1$ into $R_2$, and instructions 4 to 6 move it back, with "go to" by $\mathrm{dec}(3, \cdot)$. The eight configurations $c_0, \dots, c_7$ are all different, and $c_8 = c_0$, so the run goes round the ring for ever.
:::

The function `Cycle` of the package finds the first repeated configuration of a run, if there is one within a bound on the steps. On PingPong with the input $1$ it returns $s = 0$ and $q = 8$. The converse of the argument fails: a run can go on for ever without a repeat, when a register grows without bound. @sec:rgm-computable has an example.

::: check chk:rgm-machines
1. Run Add on the input $1, 1$, and write the trace as in @fig:rgm-opening. How many steps does it take?
2. What does the program $\mathrm{inc}(1), \mathrm{dec}(1, 1), \mathrm{halt}$ do on the input $0$? And the program $\mathrm{inc}(0), \mathrm{dec}(0, 5)$?
3. Write the first configurations of the run of Loop on the input $5$. Which configuration comes back first, and after how many steps?
:::
