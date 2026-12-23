---
title: Macros and flowcharts
---

Mult already needs nine instructions, and a program that tests for primes would need many more. Programmers do not write such programs instruction by instruction. They write lines that stand for blocks of instructions, and a program, the expander, turns the lines into instructions. This section defines four such lines, goto, clear, copy and call, and proves that the expander keeps the meaning of the program. From then on we may use the lines freely.

## Four macros

A *macro program* is a numbered list of lines, where a line is an instruction or one of the following macros. The registers named are $r$, $s$ and $a_1, \dots, a_j$, and $k$ is a number.

1. $\mathrm{goto}\ k$: go to line $k$.
2. $\mathrm{clear}(r)$: set $R_r$ to $0$, and go on to the next line.
3. $\mathrm{copy}(r, s)$: set $R_s$ to the number in $R_r$, keep $R_r$, and go on to the next line.
4. $R_s \leftarrow Q(R_{a_1}, \dots, R_{a_j})$, where $Q$ is a program: run $Q$ on the input $R_{a_1}, \dots, R_{a_j}$ in registers of its own. If the run halts, set $R_s$ to its value $\varphi^{(j)}_Q(R_{a_1}, \dots, R_{a_j})$ and go on to the next line. If it does not halt, run for ever.

As for instructions, a jump of a line to a number that is not the number of a line halts the macro program, and so does the line $\mathrm{halt}$. The program that a line calls sees only its own registers, so it cannot change the registers of the macro program except $R_s$. We call it a subroutine.

The expansion of each macro uses registers that the macro program does not name. Let $m$ be the largest register that the macro program names, outside the programs that it calls, or the number of its inputs if that is larger. An input register holds its input even when no line names it, so it cannot serve as a fresh register. The expansion takes $z = m + 1$, which no instruction increases, so that $\mathrm{dec}(z, k)$ is "go to $k$", and $t = m + 2$ as a scratch register for copying. Each call line takes its own block of fresh registers $u_0, u_1, \dots, u_q$ after these, one for each register of the subroutine and of its input.

- $\mathrm{goto}\ k$ becomes $\mathrm{dec}(z, k)$.
- $\mathrm{clear}(r)$ becomes two instructions: $\mathrm{dec}(r, \cdot)$ jumps out of the block when $R_r = 0$, and $\mathrm{dec}(z, \cdot)$ goes back to it.
- $\mathrm{copy}(r, s)$ becomes nine instructions, drawn in @fig:rgm-macro: clear $R_s$; move $R_r$ into both $R_s$ and $R_t$; move $R_t$ back into $R_r$. The number $R_r$ survives, through $R_t$, and $R_t$ ends at $0$.
- $R_s \leftarrow Q(R_{a_1}, \dots, R_{a_j})$ becomes four parts. First clear $u_0, \dots, u_q$, and copy $R_{a_i}$ into $u_i$ for $i = 1, \dots, j$. Then come the instructions of $Q$, with each register $r$ renamed $u_r$ and each jump shifted to the place of the block. A $\mathrm{halt}$ or a jump outside $Q$ goes to the end of $Q$, and there $u_0$ is copied into $R_s$.

::: figure fig:rgm-macro {fig=f5-rgm-macro width=1.0}
The macro $\mathrm{copy}(1, 2)$ and the nine instructions it stands for, in a program that names $R_0$, $R_1$ and $R_2$. The expansion takes the fresh registers $z = R_3$, which is never increased, and $t = R_4$. Instructions 1 and 2 empty $R_2$, instructions 3 to 6 move $R_1$ into $R_2$ and $R_4$, and instructions 7 to 9 move $R_4$ back into $R_1$; "go to" is $\mathrm{dec}(3, \cdot)$.
:::

The block of a macro costs more than one step. If $R_r$ holds $x$ and $R_s$ holds $y$, then $\mathrm{clear}(s)$ takes $2y + 1$ steps, and $\mathrm{copy}(r, s)$ takes $(2y + 1) + (4x + 1) + (3x + 1) = 2y + 7x + 3$ steps; on $x = 3$ and $y = 2$ that is $28$ steps. A call costs the clearing and copying, the steps of the run of $Q$, and the copying of the value.

## The expander

Expansion is itself an algorithm, one whose output is a program. It replaces each line by its block, then computes where each block starts, and then sends each jump to a line to the start of that line's block.

::: algorithm alg:rgm-expand (Expand a macro program)
1. input: a macro program $L_1, \dots, L_n$; let $m$ be the largest register that it names, or the number of its inputs if that is larger
2. $z \leftarrow m + 1$, $t \leftarrow m + 2$, and let the fresh registers of the calls start at $m + 3$
3. for $j = 1, \dots, n$: let $B_j$ be the block of $L_j$, with its jumps to lines of the macro program marked as such and its jumps inside the block marked by their place in the block
4. $a_1 \leftarrow 1$, and $a_{j + 1} \leftarrow a_j + |B_j|$ for $j = 1, \dots, n$, so that $B_j$ starts at instruction $a_j$
5. in each block, replace a jump to line $k$ by a jump to $a_k$ when $1 \le k \le n$ and by a jump to $a_{n + 1}$ otherwise
6. in each block $B_j$, replace a jump to place $i$ of $B_j$ by a jump to $a_j + i$
7. return the program $B_1 B_2 \dots B_n$
:::

The function `ExpandK` of the package carries this out when the count of inputs is given, with `clearBlock`, `copyBlock` and `callBlock` for the blocks of step 3. `Expand` is the case of no inputs beyond the registers named.

::: proposition prop:rgm-macro (Macros) {lean="none: this library has no programs with macros yet"}
1. For every macro program $M$, the program $\operatorname{Expand}(M)$ of @alg:rgm-expand has the same runs on the registers of $M$. On every input, it halts exactly when $M$ halts, and then the registers that $M$ names hold the same numbers for both.
2. So every partial function computed by a macro program is computable. In particular, if $f \colon \mathbb{N}^j \rightharpoonup \mathbb{N}$ and $g_1, \dots, g_j \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ are computable, then so is the composite $x \mapsto f(g_1(x), \dots, g_j(x))$, which is defined at $x$ when all the $g_i(x)$ are defined and $f$ is defined at the tuple of their values.
:::

::: proof
1. Call a configuration of $\operatorname{Expand}(M)$ *clean* when its next instruction is the start $a_j$ of a block, or is $a_{n + 1}$, and $R_z = R_t = 0$. The register $z$ is never increased, so it holds $0$ throughout. Each block that uses $t$ leaves it at $0$. We check line by line that a block started in a clean configuration does what its line does to the registers $R_0, \dots, R_m$. It then ends in a clean configuration at the start of the block of the line that $M$ goes to next. For an instruction and for goto this is the definition. For clear and copy it is the count of the loops above. For a call, the block first clears $u_0, \dots, u_q$. So the renamed copy of $Q$ starts with its input in $u_1, \dots, u_j$ and $0$ in its other registers, as a run of $Q$ does. Its steps are then the steps of the run of $Q$, renamed, so the block goes on for ever when that run does. When the run halts, the block copies the value into $R_s$. By induction on the number of lines carried out, the run of $\operatorname{Expand}(M)$ passes through clean configurations that match the run of $M$ line by line. When $M$ goes to a line outside $1, \dots, n$ or meets $\mathrm{halt}$, $\operatorname{Expand}(M)$ jumps to $a_{n + 1}$ or meets $\mathrm{halt}$ too, and halts.
2. The first part follows from part 1, since the value is in $R_0$ in both runs. For the composite, let $G_1, \dots, G_j$ and $F$ be programs that compute $g_1, \dots, g_j$ and $f$. The macro program
$$ R_{k + 1} \leftarrow G_1(R_1, \dots, R_k),\ \dots,\ R_{k + j} \leftarrow G_j(R_1, \dots, R_k),\ R_0 \leftarrow F(R_{k + 1}, \dots, R_{k + j}),\ \mathrm{halt} $$
runs for ever when some $g_i(x)$ is undefined, and otherwise halts with $f(g_1(x), \dots, g_j(x))$ in $R_0$ when that is defined, and runs for ever when it is not.
:::

The test `TestExpand` of the package runs many macro programs both ways, by `RunMacro`, which carries out each line by its meaning, and by `Run` on the expansion, and compares the registers at the end.

## Flowcharts

A flowchart draws a program as boxes joined by arrows. It has a test box for each $\mathrm{dec}$, with two exits, and a box for each run of $\mathrm{inc}$ and for each macro. An arrow stands for each "go on" and each jump. @fig:rgm-flowchart is the flowchart of Mult. A loop of the program is a cycle of arrows, and the proof of @prop:rgm-mult counts the steps of each cycle once and multiplies by the number of rounds. Flowcharts were the first way of writing programs for the computers of the 1940s, and they are still the quickest way to read the loops of a short program.

For example, the square $x \mapsto x^2$ is computable, by the macro program $R_0 \leftarrow \mathrm{Mult}(R_1, R_1)$, $\mathrm{halt}$. Its flowchart is two boxes, and its expansion is a program of a few dozen instructions that nobody needs to write out.

::: check chk:rgm-macros
1. Expand the macro program $\mathrm{clear}(1), \mathrm{inc}(1), \mathrm{halt}$ into plain instructions. Which registers does it use?
2. Why does the expansion of $\mathrm{copy}(r, s)$ need the scratch register $t$? What goes wrong with "move $R_r$ into $R_s$"?
3. Why does the call block clear $u_0, \dots, u_q$ each time it starts, and not only once at the start of the run?
:::
