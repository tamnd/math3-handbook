---
title: Polynomial invariance
---

A set of words is decided in polynomial time on one model exactly when it is on the others. This section proves it for several tapes and for register programs, and shows what goes wrong when multiplication costs one step.

::: definition def:pnp-time-class (Time classes)
A Turing machine *decides* a set $A \subseteq \{ 0, 1 \}^*$ if it halts on every word $w$, with $1$ under the head when $w \in A$ and $0$ when $w \notin A$. For a function $t \colon \mathbb{N} \to \mathbb{N}$, $\mathrm{TIME}(t)$ is the class of the sets decided by a one-tape machine $M$ with $t_M(n) = O(t(n))$. A machine runs in *polynomial time* if $t_M(n) = O(n^k)$ for some $k$, and
$$ \mathrm{P} = \bigcup_{k \ge 1} \mathrm{TIME}(n^k) . $$
:::

This is the class P of D12 (@def:npc-class-p), whose one-tape machine (@def:npc-turing-machine) differs from ours only in its accepting and rejecting states.

## Several tapes

::: theorem thm:pnp-multitape (Several tapes cost a square)
Let $M$ have $k$ tapes and decide $A$, with $t = t_M(n) \ge n \ge 1$. Then a one-tape machine decides $A$ in at most $(t + 1)(4t + 2k + 5) + 2t + 3 + c\,t$ steps on words of length $n$, for a constant $c$. So $A \in \mathrm{TIME}(t^2)$, and P does not change if machines may have several tapes.
:::

::: proof
@thm:turm-multitape gives a one-tape machine $M'$ that halts with the tape of $M$ and takes at most @eq:turm-square-bound steps, then $O(n + t)$ steps to clean up. Put $n \le t$ into @eq:turm-square-bound: $2n + 2t + 2k + 5 \le 4t + 2k + 5$ and $2n + 3 \le 2t + 3$. The clean-up is at most $c_0(n + t) \le 2c_0 t$ steps, so $c = 2c_0$ gives the bound. It is at most $(4k + 23 + c) t^2$, since $1 \le t$. A machine with $k$ tapes in time $O(n^j)$ becomes one with one tape in time $O(n^{2j})$, and $n^{2j}$ is a polynomial.
:::

The square cannot be removed in general. Pal2 decides the palindromes in $3n + 4$ steps with two tapes, and by @thm:kolm-palindromes every one-tape machine for them needs time of order $n^2$. Crossing sequences, which prove that bound, are the reason the step from $k$ tapes to one is quadratic.

## Register programs

A register program with only $\mathrm{inc}$ and $\mathrm{dec}$ needs $x$ steps to count to $x$, which is exponential in $\ell(x)$. The arithmetic of @def:pnp-time fixes this, and the logarithmic cost charges the instructions by the lengths of the numbers.

::: theorem thm:pnp-register-cost (Register programs and machines)
Inputs and outputs are numbers in binary.

1. For every register program $P$ with arithmetic there are a Turing machine $M$ with several tapes and a constant $c$ with the following property. On every input of binary length $n$, $M$ halts exactly when $P$ halts, with the same output. If the run of $P$ has logarithmic cost $C$, then $M$ takes at most $c(n + C)^2$ steps, and at most $c(n + C)$ if $P$ has no $\mathrm{mul}$.
2. For every one-tape Turing machine $M$ there are a register program $P$ without $\mathrm{mul}$ and a constant $c$ with the following property. On every input $w$ of length $n$, coded as a number, $P$ halts exactly when $M$ halts, with the tape of $M$ coded in its registers. If $M$ takes $t$ steps, the unit cost of $P$ is at most $c(t + 1)$ and its logarithmic cost at most $c(t + 1)(n + t + 1)$.
:::

::: proof
1. $M$ has a tape for each register that $P$ names, an input tape and three work tapes. A register is kept in binary, lowest digit first, from the left end of its tape, and between two instructions every head is at the left end. Copying the inputs takes $O(n)$ steps. Consider an instruction that names registers of lengths $a$, $b$ and $e$, so it is charged $\lambda = 1 + a + b + e$. The operands are first copied to work tapes, so that $i = j$ does no harm. $\mathrm{inc}$ and $\mathrm{dec}$ walk along the carry or the borrow and back. $\mathrm{add}$ and $\mathrm{sub}$ make one sweep with a carry. $\mathrm{half}$ copies all digits but the first. Each then erases $R_i$ and copies the result back, at most $c_0 \lambda$ steps for a constant $c_0$. $\mathrm{mul}$ adds a shifted copy of $R_j$ for each digit $1$ of $R_k$, at most $e$ additions of at most $c_0(b + e)$ steps each, so at most $c_0 \lambda^2$. By induction on the instructions, the tapes hold the registers of $P$ after each one. The result of an instruction has at most $b + e + 1 \le \lambda$ digits, so the output has at most $C + 1$ digits and takes $O(C + 1)$ steps to copy. Since $\sum \lambda^2 \le (\sum \lambda)^2 = C^2$, the total is at most $c(n + C)^2$, and without $\mathrm{mul}$ it is at most $c(n + C)$.
2. We follow @thm:turm-regm-simulates with the base $d = 2^b \ge |\Gamma|$, keeping the tape in the two numbers $L$ and $R$ of @eq:turm-move-numbers. Multiplying by $d$ is $b$ instructions $\mathrm{add}(i, i, i)$. $\lfloor R / d \rfloor$ is $b$ instructions $\mathrm{half}$, and $R \bmod d = R \mathbin{\dot -} d \lfloor R / d \rfloor$. The test of the digit under the head against $0, \dots, d - 1$ takes a fixed number of $\mathrm{sub}$ and $\mathrm{dec}$. So each step of $M$ costs at most $c$ instructions, with $c$ depending only on $M$. After $s \le t$ steps the cells that are not blank lie in an interval of at most $n + t$ cells. So $L$ and $R$ have at most $n + t + 1$ digits in base $d$, and every register stays below $b(n + t + 2)$ binary digits. Each instruction is charged at most $1 + 3b(n + t + 2)$, which gives both bounds for a larger $c$.
:::

So a set is in P exactly when some register program with arithmetic decides it with a logarithmic cost bounded by a polynomial in the length of the input: part 2 gives the program, and part 1 with @thm:pnp-multitape gives a one-tape machine in time $O((n + C)^4)$.

## Unit cost

With unit cost, $\mathrm{mul}$ breaks this. Squaring doubles the length of a number in one step, so a few steps build numbers that no machine can even write in polynomial time. The program Square is
$$ \mathrm{inc}(2), \ \mathrm{inc}(2), \ \mathrm{dec}(1, 6), \ \mathrm{mul}(2, 2, 2), \ \mathrm{dec}(3, 3), \ \mathrm{add}(0, 2, 3), \ \mathrm{halt} . $$
$R_3$ stays $0$, so $\mathrm{dec}(3, 3)$ is a jump to line $3$.

::: proposition prop:pnp-unit-cost (Unit cost is not polynomial)
On the input $n$, Square has unit cost $3n + 4$ and halts with $2^{2^n}$, a number with $2^n + 1$ binary digits. Every Turing machine that computes $n \mapsto 2^{2^n}$ in binary takes at least $2^n + 1 - \ell(n)$ steps on $n$. So no polynomial bounds the time of a Turing machine in terms of the unit cost of a program with $\mathrm{mul}$.
:::

::: proof
The invariant is: after $r$ passes through lines $3$ to $5$, $R_1 = n - r$ and $R_2 = 2^{2^r}$. For $r = 0$, the two $\mathrm{inc}$ give $R_2 = 2 = 2^{2^0}$. A pass with $R_1 > 0$ lowers $R_1$ and squares $R_2$, and $(2^{2^r})^2 = 2^{2^{r + 1}}$. Each pass carries out $3$ instructions. After $n$ passes $\mathrm{dec}(1, 6)$ jumps, and $\mathrm{add}(0, 2, 3)$ copies $R_2$ to $R_0$. The unit cost is $2 + 3n + 2 = 3n + 4$.

The output $1 0^{2^n}$ has $2^n + 1$ cells that are not blank. At most $\ell(n)$ of them held input symbols, so at least $2^n + 1 - \ell(n)$ cells were written. A step writes one cell, so the run has at least that many steps. This grows faster than every polynomial in $3n + 4$.
:::

The function `Run` of the Go package counts both costs. On the input $10$, Square has unit cost $34$ and logarithmic cost $4188$, and its output has $1025$ digits. Without $\mathrm{mul}$ the two costs are polynomially related (@exr:pnp-unit-add), since $\mathrm{add}$ adds at most one digit to the longest register. @fig:pnp-unit-cost shows the gap.

::: figure fig:pnp-unit-cost {fig=f5-pnp-unit-cost width=1.0}
Square on the inputs $n = 0, \dots, 10$, on a logarithmic scale. The unit cost $3n + 4$ grows slowly, while the number of binary digits of the output, $2^n + 1$, and the logarithmic cost double with each step of $n$. At $n = 10$ they are $34$, $1025$ and $4188$.
:::

The **Cobham-Edmonds thesis** says that the problems that can be solved in practice are those in P. Cobham proposed the class P in 1965 [@cobham1965], and in the same year Edmonds called algorithms with polynomial time good [@edmonds1965]. The theorems of this section show that the class does not depend on the model, as long as the cost of a step is bounded by the length of the numbers it handles. Like the Church-Turing thesis (@def:murec-church-turing) it cannot be proved. Unlike it, it has exceptions: $n^{100}$ steps are polynomial but too many in practice.

::: check chk:pnp-invariance
1. A machine with three tapes runs in time $5n^2 + n$. What exponent does @thm:pnp-multitape give for one tape?
2. Why does the proof of @thm:pnp-register-cost copy the operands before it writes $R_i$?
3. What does Square output on the input $3$, and with what unit cost?
:::
