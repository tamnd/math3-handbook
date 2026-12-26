---
title: Turing machines and register machines
---

Chapter 1 and this chapter give two definitions of a computable function, and they look different. A register machine has a few cells that hold numbers of any size, and a Turing machine has unboundedly many cells that hold symbols from a fixed finite set. This section shows that each machine simulates the other, so the two definitions give the same partial functions. It ends with a stronger result of Minsky: two registers suffice.

## Registers on a tape

A Turing machine keeps the registers $R_0, \dots, R_m$ of a program in unary, one block after another, with a separator $\#$ after each block and a marker $\$$ at the left end, as in @fig:turm-regm-on-tape:
$$ \$\ 1^{r_0}\ \#\ 1^{r_1}\ \#\ \cdots\ \#\ 1^{r_m}\ \# . $$ {#eq:turm-registers}
The tape is $\$111\#11\#\#1\#$ for the registers $3, 2, 0, 1$. A register that holds $0$ is an empty block, two separators side by side.

::: figure fig:turm-regm-on-tape {fig=f5-turm-regm-on-tape width=1.0}
The registers $R_0 = 3$, $R_1 = 2$, $R_2 = 0$ and $R_3 = 1$ on a tape, in unary between separators. Below, the tape after $\mathrm{inc}(2)$: a $1$ is put in at the start of the block of $R_2$, shaded, and every cell to its right moves one place to the right.
:::

::: algorithm alg:turm-from-regm (Compile a register program into a Turing machine)
1. input: a program $P = I_1, \dots, I_n$ for functions of $k$ arguments, naming the registers $R_0, \dots, R_m$
2. set-up: on $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$, write $\#$ on each blank between the blocks and after the last. Add $\#$ for the registers $R_{k + 1}, \dots, R_m$. Walk back and write $\#\$$ on the left, the empty block of $R_0$; enter the state of $I_1$ on the cell right of $\$$
3. $\mathrm{inc}(r)$: pass $r$ separators; write $1$ on the first cell of the block of $R_r$ and shift the rest of the tape one cell to the right, carrying one symbol in the state. Walk back to $\$$ and enter the state of the next instruction
4. $\mathrm{dec}(r, j)$: pass $r$ separators. On a $\#$ the block is empty, so walk back and enter the state of $I_j$. On a $1$, mark it $X$ and walk back to $\$$. Shift the tape from $\$$ to the mark one cell to the right, which deletes the $1$, and enter the state of the next instruction
5. $\mathrm{halt}$, or a number outside $1, \dots, n$: erase every block except that of $R_0$, erase $\$$ and the separators, and halt on the first $1$ of $R_0$
:::

::: theorem thm:turm-simulates-regm (A Turing machine simulates a register machine) {lean="none: the proof builds a simulation of one machine by another, and it is long"}
For every program $P$ and every $k$, the machine $M_P$ of @alg:turm-from-regm computes the partial function $\varphi^{(k)}_P$ of $k$ arguments that $P$ computes. So every computable partial function is Turing computable.
:::

::: proof
Call a configuration of $M_P$ *in step* with the configuration $(\ell; r_0, \dots, r_m)$ of $P$ if the tape holds @eq:turm-registers and nothing else. Its state must be the state that starts $I_\ell$, with the head on the cell right of $\$$. After the set-up, $M_P$ is in step with the start $(1; 0, x_1, \dots, x_k, 0, \dots, 0)$ of the run of $P$.

Suppose $M_P$ is in step with $c$, and $c$ is not halting. If $I_\ell = \mathrm{inc}(r)$, the states that count the separators stop on the first cell of the block of $R_r$. The shift writes $1$ there and moves every later symbol one cell to the right, so the block of $R_r$ gains a $1$ and the other blocks keep their lengths. The walk back stops on $\$$ and the machine enters the state of $I_{\ell + 1}$: it is in step with the next configuration $c'$. If $I_\ell = \mathrm{dec}(r, j)$ and $r_r = 0$, the machine finds $\#$ where the block of $R_r$ starts, and enters the state of $I_j$ with the tape unchanged. If $r_r > 0$, it marks a $1$ of the block, and the shift moves $\$$ and every cell up to the mark one cell to the right. The marked cell receives the symbol on its left, and the block loses one $1$. Each case takes finitely many steps, so by induction $M_P$ passes through configurations in step with $c_0, c_1, c_2, \dots$.

If the run of $P$ halts with $r_0$ in $R_0$, then $M_P$ reaches the clean-up and halts with $1^{r_0}$ under the head and every other cell blank. If the run of $P$ is infinite, so is the run of $M_P$. This is @def:turm-computable.
:::

The Go function `FromRegm` carries out @alg:turm-from-regm. On Add it builds a machine with $56$ states and $140$ rows, which halts on $111 \sqcup 11$ after $328$ steps with $11111$. The test `TestFromRegm` compiles twelve programs of Chapter 1, among them Mult, Div, Rem and the two parts of the unpairing. It checks every input up to a bound. Two of the twelve, Loop and HaltsIfEven, have runs that do not always halt. Each instruction costs steps of the order of the length of the tape, so the simulation is slow, but its speed does not matter here.

## A tape in two numbers

Conversely, a register machine can hold the tape of a Turing machine. Number the tape alphabet as $\Gamma = \{ \gamma_0, \gamma_1, \dots, \gamma_{d - 1} \}$ with $\gamma_0 = \sqcup$ and $d \ge 2$, and read each symbol as the digit of its index. Cut the tape at the head. The cells from the head to the right, read outwards, are the digits in base $d$ of a number $R$, the lowest digit under the head. The cells left of the head, read outwards, are the digits of a number $L$. Since all but finitely many cells are blank, $L$ and $R$ are natural numbers.

The head reads the digit $a = R \bmod d$. Writing the digit $b$ changes $R$ to $R - a + b$. A move right takes the digit under the head to the left half, and a move left brings the first digit of the left half under the head:
$$ \begin{aligned} &\text{right:}\quad L' = dL + b,\quad R' = \Bigl\lfloor \frac{R - a + b}{d} \Bigr\rfloor ; \\ &\text{left:}\quad L' = \Bigl\lfloor \frac{L}{d} \Bigr\rfloor,\quad R' = d\,(R - a + b) + (L \bmod d) . \end{aligned} $$ {#eq:turm-move-numbers}
@fig:turm-tape-as-numbers carries out a move right in base $3$.

::: figure fig:turm-tape-as-numbers {fig=f5-turm-tape-as-numbers width=1.0}
The tape as two numbers in base $3$, with the blank as the digit $0$. Above, the cells $1, 2$ left of the head give $L = 2 + 1 \cdot 3 = 5$, and the cells $1, 0, 2$ from the head on give $R = 1 + 0 \cdot 3 + 2 \cdot 9 = 19$, and the head reads $19 \bmod 3 = 1$. The machine writes $2$ and moves right. Below, $L' = 3 \cdot 5 + 2 = 17$ and $R' = (19 - 1 + 2) \operatorname{div} 3 = 6$.
:::

::: theorem thm:turm-regm-simulates (A register machine simulates a Turing machine) {lean="none: the proof builds a simulation of one machine by another, and it is long"}
For every Turing machine $M$ that computes a partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$, there is a register program that computes $f$. So every Turing computable partial function is computable.
:::

::: proof
We write a macro program, which @prop:rgm-macro turns into a program. It keeps $L$ and $R$ in two registers, and the state of $M$ in the number of the line it is at. Multiplication and division by the constant $d$ are computable by @prop:rgm-mult and @prop:rgm-div, and so is the remainder $x - d \lfloor x / d \rfloor$, so the formulas @eq:turm-move-numbers are lines of a macro program.

1. *Input.* From $x_1, \dots, x_k$ the program computes $R$, the number whose digits are those of $1^{x_1} \sqcup \cdots \sqcup 1^{x_k}$, with $1$ the digit of the symbol $1$. Going from $x_k$ down to $x_1$, it multiplies $R$ by $d$ and adds $1$, $x_i$ times, and it multiplies by $d$ once between two blocks, for the blank. It sets $L = 0$.
2. *A step.* For each state $q$ there is a block of lines. It computes $a = R \bmod d$ and goes, by a test of $a$ against $0, 1, \dots, d - 1$, to a block for the pair $(q, a)$. If $\delta(q, a) = (b, D, p)$, that block computes @eq:turm-move-numbers for $b$ and $D$ and goes to the block of $p$. If $\delta(q, a)$ is undefined, it goes to the output.
3. *Output.* When $M$ halts with $1^y$ from the head on and every other cell blank, the digits of $R$ are $y$ ones and then zeros. The program counts the digits $1$ at the bottom of $R$, dividing by $d$ each time, and halts with $y$ in $R_0$.

Consider the moment when the program enters the block of a state for the $(t+1)$-st time overall. By induction on $t$, $L$ and $R$ are then the two halves of the tape of $M$ after $t$ steps, and that state is the state of $M$. So the program halts exactly when $M$ halts, with $f(x_1, \dots, x_k)$ in $R_0$.
:::

::: theorem thm:turm-equivalence (Turing machines and register machines agree) {lean="none: the proof needs the two simulations, which this library has not stated yet"}
A partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is Turing computable if and only if it is computable in the sense of @def:rgm-computable.
:::

::: proof
@thm:turm-simulates-regm gives one direction and @thm:turm-regm-simulates the other.
:::

The same holds for functions on words. A word over $\Sigma$ is a number by the bijective base of @prop:rgm-strings, and both machines convert between the two forms. From now on "computable" means either, and the volume uses whichever machine makes an argument shorter.

## Two registers suffice

The program of @thm:turm-regm-simulates uses a fixed number of registers, whatever the input. Minsky showed that two are enough, if the input and the output are coded [@minsky1961].

::: proposition prop:turm-two-counters (Two registers suffice) {lean="none: the proof codes the registers in one number and simulates the machine, and it is long"}
For every computable partial function $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$ there is a program with the following property. It names only $R_0$, $R_1$ and a register $z$ for goto that it never increases, and its run on the input $2^x$ halts exactly when $f(x) \downarrow$, then with $2^{f(x)}$ in $R_0$.
:::

We sketch the proof. Let $P$ compute $f$ with the registers $R_0, \dots, R_m$, and let $p_0 = 2$, $p_1 = 3$, $p_2 = 5$, ... be the primes. The two-register program keeps the number $N = p_0^{r_0} p_1^{r_1} \cdots p_m^{r_m}$ in one register, and uses the other as scratch. $\mathrm{inc}(i)$ multiplies $N$ by $p_i$: it moves $N$ to the scratch register, adding $p_i$ there for each unit it removes. $\mathrm{dec}(i, j)$ tests whether $p_i$ divides $N$: it moves $N$ to the scratch register while dividing by $p_i$, and keeps the remainder in the line it is at, which needs only $p_i$ lines. If the remainder is $0$, the quotient is $N / p_i$; otherwise it multiplies back, adds the remainder, and jumps. At the start the program turns $2^x$ into $3^x$, the code of $r_1 = x$, and at the end it turns the code of the last registers into $2^{r_0}$. @exr:turm-minsky asks for the details. The coding matters: a program with two registers that starts from $x$ itself is much weaker. The volume does not use the two-register form again, but it shows how little a machine needs.

::: check chk:turm-equivalence
1. Write the tape @eq:turm-registers for the registers $R_0 = 0$, $R_1 = 2$, $R_2 = 1$. What is it after $\mathrm{dec}(1, j)$?
2. In base $3$, with $L = 5$ and $R = 19$ as in @fig:turm-tape-as-numbers, the machine writes $0$ and moves left. Compute $L'$ and $R'$ by @eq:turm-move-numbers, and check them on the tape.
3. Which code $N$ does the two-register program keep for the registers $r_0 = 1$, $r_1 = 0$, $r_2 = 2$? What is $N$ after $\mathrm{inc}(1)$?
:::
