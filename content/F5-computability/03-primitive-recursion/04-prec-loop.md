---
title: "LOOP programs"
---

The loop of @alg:prec-eval makes its passes in a count fixed before it starts. A programming language with only such loops makes the point plain. Its programs cannot run for ever, and they compute exactly the primitive recursive functions.

::: definition def:prec-loop-program (LOOP program)
A **LOOP program** is a finite list of instructions on the registers $R_0, R_1, R_2, \dots$, each of one of four kinds:

1. $R_i \leftarrow 0$;
2. $R_i \leftarrow R_i + 1$;
3. $R_i \leftarrow R_j$;
4. $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$, where $Q$ is a LOOP program, the *body* of the loop.

The program runs its instructions in order. A loop reads the number $n$ in $R_i$ when it starts and runs its body $n$ times. A change to $R_i$ inside the body does not change $n$. The program *computes* $f \colon \mathbb{N}^k \to \mathbb{N}$ when, started with $x_1, \dots, x_k$ in $R_1, \dots, R_k$ and $0$ in every other register, it ends with $f(x)$ in $R_0$, for every $x \in \mathbb{N}^k$.
:::

::: lean def:prec-loop-program
:::

The *depth* of a program is the largest number of loops nested inside each other, $0$ for a program without loops. Every LOOP program halts, by induction on the program: an instruction without a loop is one step, and a loop runs a program that halts a fixed number of times. So a LOOP program computes a total function of any number $k \ge 1$ of arguments.

::: algorithm alg:prec-loop (Run a LOOP program)
Input: a LOOP program $p$ and the registers $r$. Output: the registers at the end, and the number of instructions carried out.

1. $s \leftarrow 0$
2. for each instruction $I$ of $p$ in order: $s \leftarrow s + 1$, and
   - if $I$ is $R_i \leftarrow 0$, $R_i \leftarrow R_i + 1$ or $R_i \leftarrow R_j$, change $r$ as it says;
   - if $I$ is $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$, let $n \leftarrow r_i$, and $n$ times run $Q$ on $r$ by this algorithm and add its count to $s$
3. return $r$ and $s$
:::

The function `RunLoop` of the package carries this out. A loop counts as one instruction when it starts:

```go file=examples/F5/prec/loop.go region=loop
// RunLoop runs a LOOP program on the registers r and returns the number of
// instructions it executes, counting a loop once on entry. The number of
// passes of a loop is read once, when the loop starts, so changes to its
// register inside the body do not change it.
func RunLoop(p []LInstr, r []int) int {
    steps := 0
    for _, in := range p {
        steps++
        switch in.Op {
        case LZero:
            r[in.R] = 0
        case LInc:
            r[in.R]++
        case LCopy:
            r[in.R] = r[in.S]
        case LLoop:
            for n := r[in.R]; n > 0; n-- {
                steps += RunLoop(in.Body, r)
            }
        }
    }
    return steps
}
```

The program AddL is $R_0 \leftarrow R_1$ followed by $\mathrm{LOOP}\ R_2\ \mathrm{DO}\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$, of depth $1$. MultL clears $R_0$ and nests a loop on $R_1$ inside a loop on $R_2$, of depth $2$. @fig:prec-loop sets the program FactL for the factorial beside the recursion of @prop:prec-arithmetic. Its outer loop is the recursion on $y$, and the two inner loops are the multiplication. On the input $4$ it carries out $63$ instructions: $4$ outside the outer loop, and $4 + y\bigl(1 + (y - 1)!\bigr)$ in pass $y$, which is $6$, $8$, $13$ and $32$ for $y = 1, 2, 3, 4$.

::: figure fig:prec-loop {fig=f5-prec-loop width=1.0}
Left, the LOOP program FactL, of depth $3$. Before pass $y$ of the outer loop, $R_0 = (y - 1)!$. The pass adds $1$ to $R_2$, so $R_2 = y$, saves $R_0$ in $R_3$, clears $R_0$, and adds $R_3$ to $R_0$ $R_2$ times, so $R_0 = y \cdot (y - 1)! = y!$. Right, the recursion that the program follows, and the registers $R_2$ and $R_0$ after each pass on the input $4$. The run carries out $63$ instructions.
:::

## LOOP computes the primitive recursive functions

::: theorem thm:prec-loop (LOOP programs and primitive recursion) {lean="none: this library has no LOOP programs yet"}
A function $f \colon \mathbb{N}^k \to \mathbb{N}$ is primitive recursive if and only if some LOOP program computes it.
:::

::: proof
*Primitive recursive functions have LOOP programs.* By induction on terms we build, for each term $t$ of arity $k$, a program $P_t$ that computes $t$ and that, in addition, leaves $R_1, \dots, R_k$ as they were. Let $P_t$ name the registers $R_0, \dots, R_{m_t}$.

- $\operatorname{zero}$ is $R_0 \leftarrow 0$; $\operatorname{succ}$ is $R_0 \leftarrow R_1$, $R_0 \leftarrow R_0 + 1$; $\operatorname{proj}^k_i$ is $R_0 \leftarrow R_i$.
- To run a program $P$ as a subroutine on given registers, rename its registers to fresh ones and clear them all. Copy the arguments into the renamed $R_1, \dots, R_k$, run the program, and copy its renamed $R_0$ to where the value is wanted. Clearing makes the subroutine start as a run from @def:prec-loop-program does, whatever earlier passes left in its registers.
- For $g \circ (f_1, \dots, f_l)$: run $P_{f_1}, \dots, P_{f_l}$ as subroutines on $R_1, \dots, R_k$ and store their values in fresh registers $S_1, \dots, S_l$; then run $P_g$ as a subroutine on $S_1, \dots, S_l$, with the value going to $R_0$.
- For $\operatorname{Rec}(f, g)$ of arity $k + 1$: run $P_f$ as a subroutine on $R_1, \dots, R_k$ with the value going to a fresh register $H$; set a fresh register $Y \leftarrow 0$; then
$$ \mathrm{LOOP}\ R_{k + 1}\ \mathrm{DO}\ \ H \leftarrow P_g(R_1, \dots, R_k, Y, H);\ \ Y \leftarrow Y + 1\ \ \mathrm{END}, $$
where the first instruction of the body runs $P_g$ as a subroutine; finally $R_0 \leftarrow H$. The loop makes $y = x_{k + 1}$ passes, and after pass $i$, by induction, $H = h(x, i)$ and $Y = i$. The form $\operatorname{Rec}(a, g)$ starts with $H \leftarrow 0$ and $a$ instructions $H \leftarrow H + 1$.

In each case the program writes only to $R_0$ and to fresh registers, so it does not change $R_1, \dots, R_k$.

*LOOP programs compute primitive recursive functions.* Let $P$ compute $f$, and let it name only registers among $R_0, \dots, R_m$, with $m \ge k$. Write a vector of register values $r = (r_0, \dots, r_m)$, and let $P(r)$ be the vector at the end of the run of $P$ from $r$. We show by induction on $P$ that each component $r \mapsto P(r)_j$, a function of $m + 1$ arguments, is primitive recursive.

- The three simple instructions change one component, to $0$, to $r_i + 1$ or to $r_j$, and keep the others: each component is a projection, a constant or a successor of a projection.
- The empty program keeps every component, so each component is a projection.
- A list $I_1 \cdots I_n$ with $n \ge 2$ runs $I_1$ and then the rest, so each component of the result is a composition of the components of the parts.
- For $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$, let $Q$ have the primitive recursive components $q_0, \dots, q_m$. Code a vector as one number with @prop:prec-coding, $c(r) = \operatorname{code}(r_0, \dots, r_m)$. The iteration $G(r, 0) = c(r)$ and
$$ G(r, t + 1) = \operatorname{code}\bigl(q_0(e_1, \dots, e_{m + 1}), \dots, q_m(e_1, \dots, e_{m + 1})\bigr), \quad e_j = \operatorname{entry}(G(r, t), j), $$
is a primitive recursion, and by induction on $t$, $G(r, t)$ is the code of $Q$ run $t$ times from $r$. The loop runs $Q$ exactly $r_i$ times, so its result has the components $\operatorname{entry}(G(r, r_i), j + 1)$, which are primitive recursive.

So $f(x) = P(0, x_1, \dots, x_k, 0, \dots, 0)_0$, a composition of a component of $P$ with projections and the constant $0$.
:::

The two directions are translations, and they keep the structure: a recursion becomes a loop, and a loop becomes a recursion. A LOOP program is easier to write than a term, and a term is easier to reason about by induction.

## Depth

A loop of depth $1$ adds, as in AddL. Depth $2$ multiplies, as in MultL, and it already gives $2^x$: the program Pow2L sets $R_0 \leftarrow 1$ and then, $x$ times, copies $R_0$ to $R_2$ and adds $R_2$ to $R_0$ by an inner loop. Depth $3$ gives towers of powers. Meyer and Ritchie sorted the LOOP programs by depth and showed that the depth of a program bounds how fast the functions that it computes can grow, and how long its runs take [@meyer1967]. More depth gives strictly more functions. @sec:prec-ackermann meets the same growth from the other side, with a function that outgrows every fixed depth.

::: check chk:prec-loop
1. What does the program $R_0 \leftarrow R_1$, $\mathrm{LOOP}\ R_1\ \mathrm{DO}\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$ compute? What if the body also contained $R_1 \leftarrow R_1 + 1$?
2. Write a LOOP program of depth $1$ for $\operatorname{pred}(x)$. (Hint: keep the last two values of a counter.)
3. Count the instructions of FactL on the inputs $0$, $1$ and $2$.
:::
