---
title: Partial functions and computable functions
---

A program turns an input into an output when its run halts, and into nothing when it runs for ever. So the natural object that a program computes is a function that may be undefined at some inputs. This section names such functions, defines when a program computes one, and writes programs for the arithmetic of school.

## Partial functions

::: definition def:rgm-partial-function (Partial function)
Let $A$ and $B$ be sets. A **partial function** $f$ from $A$ to $B$, written $f \colon A \rightharpoonup B$, is a function from a subset $\operatorname{dom} f$ of $A$ to $B$. The set $\operatorname{dom} f$ is the *domain* of $f$. For $a \in A$ we write $f(a) \downarrow$, and say that $f(a)$ is *defined*, when $a \in \operatorname{dom} f$, and $f(a) \uparrow$, and say that $f(a)$ is *undefined*, otherwise. The partial function is *total* when $\operatorname{dom} f = A$.
:::

::: lean def:rgm-partial-function
:::

A total function is a function in the sense of F1, and every function is a partial function. The empty function, with the empty domain, is a partial function too. For two expressions built from partial functions, we write $e_1 \simeq e_2$ when either both are undefined, or both are defined and equal. So $f \simeq g$ means that $f$ and $g$ have the same domain and agree on it. A composite such as $f(g(a))$ is defined when $g(a)$ is defined and $f$ is defined at $g(a)$. It is undefined otherwise.

## Computable functions

Each program, with $k$ chosen as the number of inputs, gives a partial function.

::: definition def:rgm-computable (Computable function)
Let $P$ be a program and $k \ge 0$. The partial function $\varphi^{(k)}_P \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ *computed by* $P$ is defined at $(x_1, \dots, x_k)$ when the run of $P$ on the input $x_1, \dots, x_k$ halts. Its value there is the number in $R_0$ at the end of the run.

A partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is a **computable function** when $f = \varphi^{(k)}_P$ for some program $P$. We say then that $P$ *computes* $f$.
:::

::: lean def:rgm-computable
:::

So $P$ computes $f$ when two things hold for every input $x$: the run on $x$ halts exactly when $f(x)$ is defined, and when it halts, $R_0$ holds $f(x)$. A total function is computable when some program halts on every input with the right value. Computable functions are also called partial computable functions, and some books call them partial recursive functions, for a reason that Chapter 4 explains. We write $\varphi_P$ for $\varphi^{(k)}_P$ when $k$ is clear.

Every program computes exactly one partial function of $k$ arguments for each $k$, and many programs compute the same function. Add of @eq:rgm-add computes $(x, y) \mapsto x + y$ by @prop:rgm-add. The program Loop computes the empty function, for every $k$. The empty program and the program $\mathrm{halt}$ compute the constant function $0$. The program $\mathrm{inc}(0), \mathrm{halt}$ computes the constant function $1$.

## Multiplication

A product $xy$ is $y$ added $x$ times. The program Mult adds $y$ to $R_0$ once for each unit of $x$. To add $y$ and keep it, it moves $R_2$ into both $R_0$ and $R_3$, and then moves $R_3$ back into $R_2$. Register $4$ is never increased, so $\mathrm{dec}(4, k)$ is "go to $k$".

$$ \begin{array}{llcll} 1 & \mathrm{dec}(1, 9) & \quad & 6 & \mathrm{dec}(3, 1) \\ 2 & \mathrm{dec}(2, 6) & & 7 & \mathrm{inc}(2) \\ 3 & \mathrm{inc}(0) & & 8 & \mathrm{dec}(4, 6) \\ 4 & \mathrm{inc}(3) & & 9 & \mathrm{halt} \\ 5 & \mathrm{dec}(4, 2) & & & \end{array} $$ {#eq:rgm-mult}

A list of instructions with jumps is hard to read, and a flowchart draws the same program as boxes and arrows. @fig:rgm-flowchart is the flowchart of Mult.

::: figure fig:rgm-flowchart {fig=f5-rgm-flowchart width=0.95}
The flowchart of Mult. A test box asks whether a register holds $0$; its arrow "no" subtracts $1$ from the register. The inner loop on the left moves $R_2$ into $R_0$ and $R_3$, the inner loop on the right moves $R_3$ back into $R_2$, and the outer loop runs once for each unit of $R_1$. The small numbers are the instructions that each box stands for.
:::

::: proposition prop:rgm-mult (Multiplication) {lean="none: the proof follows a run of the program step by step, and it is long"}
On every input $x, y$, the program Mult of @eq:rgm-mult halts after $x(7y + 3) + 1$ steps, with $xy$ in $R_0$.
:::

::: proof
We show that from $(1; a, b, y, 0, 0)$ with $b > 0$, the run reaches $(1; a + y, b - 1, y, 0, 0)$ after $7y + 3$ steps. Instruction 1 subtracts $1$ from $R_1$, in $1$ step. The loop of instructions 2 to 5 runs $y$ times, and each round of $4$ steps moves one unit from $R_2$ to $R_0$ and to $R_3$. Then instruction 2 finds $R_2 = 0$ and jumps to 6, in $1$ step. Now $R_0 = a + y$, $R_2 = 0$ and $R_3 = y$. The loop of instructions 6 to 8 runs $y$ times, and each round of $3$ steps moves one unit from $R_3$ back to $R_2$. Then instruction 6 finds $R_3 = 0$ and jumps to 1, in $1$ step. The total is $1 + 4y + 1 + 3y + 1 = 7y + 3$.

By induction on the number of rounds, the run reaches $(1; xy, 0, y, 0, 0)$ after $x(7y + 3)$ steps. Then instruction 1 finds $R_1 = 0$ and jumps to 9, which is halt.
:::

On the input $3, 4$ the run takes $3 \cdot 31 + 1 = 94$ steps and gives $12$. The number of steps grows like $7xy$, much faster than the size of the inputs written in decimal. Speed plays no part in this chapter. A program that computes a function is good enough, however slowly it runs, and Chapter 14 comes back to the speed.

The same idea gives truncated subtraction, the function $x \mathbin{\dot -} y$ that is $x - y$ when $x \ge y$ and $0$ otherwise. The program Monus of the package first takes one unit from $R_1$ for each unit of $R_2$, and then moves the rest of $R_1$ into $R_0$. On the input $5, 2$ it halts after $17$ steps with $3$.

## Division with remainder

For $x \in \mathbb{N}$ and $y \ge 1$, division with remainder gives the unique $q, s \in \mathbb{N}$ with $x = qy + s$ and $s < y$. The program Div counts the units of $x$ in rounds of $y$. In each round it moves the units of $R_2$ to $R_3$ one at a time, and takes one unit from $R_1$ for each. When $R_2$ runs out, a round is complete: it adds $1$ to $R_0$ and moves $R_3$ back to $R_2$. When $R_1$ runs out first, $R_3$ holds the units of the last, incomplete round, which are the remainder.

$$ \begin{array}{llcll} 1 & \mathrm{dec}(2, 5) & \quad & 6 & \mathrm{dec}(3, 1) \\ 2 & \mathrm{dec}(1, 9) & & 7 & \mathrm{inc}(2) \\ 3 & \mathrm{inc}(3) & & 8 & \mathrm{dec}(4, 6) \\ 4 & \mathrm{dec}(4, 1) & & 9 & \mathrm{halt} \\ 5 & \mathrm{inc}(0) & & & \end{array} $$ {#eq:rgm-div}

::: proposition prop:rgm-div (Division) {lean="none: the proof follows a run of the program step by step, and it is long"}
Let $x, y \in \mathbb{N}$. If $y \ge 1$, the run of Div of @eq:rgm-div on $x, y$ halts with the quotient $q$ of $x$ by $y$ in $R_0$ and the remainder $s$ in $R_3$. If $y = 0$, the run never halts. So Div computes the partial function $(x, y) \mapsto \lfloor x / y \rfloor$, undefined when $y = 0$.
:::

::: proof
Let $y \ge 1$. We claim that every time the run is at instruction 1, there are numbers $q$ and $s$ with $s \le y$ and $qy + s \le x$, and the registers hold
$$ R_0 = q, \quad R_1 = x - (qy + s), \quad R_2 = y - s, \quad R_3 = s, \quad R_4 = 0. $$
At the start this holds with $q = s = 0$. Suppose it holds at instruction 1. If $R_2 > 0$, so $s < y$, instruction 1 subtracts from $R_2$. If now $R_1 > 0$, instructions 2 to 4 subtract from $R_1$, add to $R_3$ and go back to 1, and the claim holds with $s + 1$ in place of $s$. If $R_1 = 0$, instruction 2 jumps to halt. If $R_2 = 0$, so $s = y$, instruction 1 jumps to 5, which adds $1$ to $R_0$, and instructions 6 to 8 move $R_3$ back to $R_2$, and then return to 1. The claim holds with $q + 1$ and $0$ in place of $q$ and $s$.

Each pass through instruction 2 lowers $R_1$, which cannot go below $0$, so the run halts. It halts at instruction 2 with $R_1 = 0$, that is $x = qy + s$, with $R_2 = y - s - 1$ after the subtraction at instruction 1, so $s < y$. So $q$ is the quotient and $s$ the remainder, and they sit in $R_0$ and $R_3$.

Let $y = 0$. At the start $R_2 = R_3 = 0$, so instruction 1 jumps to 5, $R_0$ gains $1$, and instruction 6 jumps back to 1, with $R_2 = R_3 = 0$ again. The run goes round these three instructions for ever.
:::

@fig:rgm-division follows the registers on the input $17, 5$. The run takes $124$ steps and ends at the configuration $(9; 3, 0, 2, 2, 0)$, with $17 = 3 \cdot 5 + 2$. The test `TestStatedRuns` of the package checks the $125$ configurations of this run. The program Rem of the package runs Div and then moves $R_3$ into $R_0$, so it computes the remainder $x \bmod y$; on $17, 5$ it halts after $138$ steps with $2$.

::: figure fig:rgm-division {fig=f5-rgm-division width=1.0}
The registers of Div on the input $17, 5$, against the step $t$. $R_1$ counts the $17$ down. $R_2$ and $R_3$ trade the $5$ back and forth: each time $R_2$ runs out, $R_0$ gains $1$ and $R_3$ pours back into $R_2$. At $t = 124$ the run halts with the quotient $3$ in $R_0$ and the remainder $2$ in $R_3$.
:::

The run of Div on $x, 0$ never halts, and it never repeats a configuration either, since $R_0$ grows by $1$ every three steps. This is the example promised in @sec:rgm-machines: a test for repeated configurations cannot by itself show that a run never halts. Whether some other test can is the halting problem of Chapter 6.

::: check chk:rgm-computable
1. Which partial function of one argument does the program $\mathrm{dec}(1, 3), \mathrm{dec}(2, 2)$ compute? Which of two arguments?
2. How many steps does Mult take on the input $0, y$, and on the input $x, 0$?
3. Is $x \mapsto x \mathbin{\dot -} 1$ total? Is $(x, y) \mapsto \lfloor x / y \rfloor$ total on $\mathbb{N}^2$? On $\mathbb{N} \times \{ 1, 2, 3, \dots \}$?
:::
