---
title: Polynomial invariance
---

Polynomial time is the same on several tapes and on register programs, but not when multiplication costs one step.

::: definition def:pnp-time-class (Time classes)
A Turing machine *decides* $A \subseteq \{ 0, 1 \}^*$ if it halts on every word $w$, with $1$ under the head when $w \in A$ and $0$ when $w \notin A$. $\mathrm{TIME}(t)$ is the class of the sets decided by a one-tape machine $M$ with $t_M(n) = O(t(n))$, and
$$ \mathrm{P} = \bigcup_{k \ge 1} \mathrm{TIME}(n^k) . $$
:::

## Several tapes

::: theorem thm:pnp-multitape (Several tapes cost a square)
Let $M$ have $k$ tapes and decide $A$, with $t = t_M(n) \ge n \ge 1$. Then a one-tape machine decides $A$ in at most $(t + 1)(4t + 2k + 5) + 2t + 3 + c\,t$ steps on words of length $n$, for a constant $c$. So $A \in \mathrm{TIME}(t^2)$, and P does not change if machines may have several tapes.
:::

::: proof
Take $M'$ of @thm:turm-multitape and put $n \le t$ into @eq:turm-square-bound. The clean-up takes at most $c_0(n + t) \le 2c_0 t$ steps, so $c = 2c_0$ works. Since $t \ge 1$ the bound is at most $(4k + 23 + c) t^2$.
:::

The square cannot be removed in general: Pal2 takes $3n + 4$ steps, and by @thm:kolm-palindromes every one-tape machine for the palindromes needs time of order $n^2$.

## Register programs

With only $\mathrm{inc}$ and $\mathrm{dec}$, counting to $x$ takes $x$ steps, exponential in $\ell(x)$, so we use the arithmetic of @def:pnp-time.

::: theorem thm:pnp-register-cost (Register programs and machines)
Inputs and outputs are numbers in binary, with no leading zeros and $0$ as the empty word, and $n$ is the length of the input.

1. For every register program $P$ with arithmetic there are a machine $M$ with several tapes and a constant $c$ such that $M$ halts exactly when $P$ halts, with the same output. If the run of $P$ has logarithmic cost $C$, then $M$ takes at most $c(n + C)^2$ steps.
2. For every one-tape machine $M$ there are a register program $P$ without $\mathrm{mul}$ and a constant $c$ such that $P$ halts exactly when $M$ halts, with the tape of $M$ coded in its registers. If $M$ takes $t$ steps, $P$ has unit cost at most $c(n + t + 1)$ and logarithmic cost at most $c(n + t + 1)^2$.
:::

::: proof
1. $M$ keeps each register on its own tape in binary, lowest digit first, with three work tapes. An instruction charged $\lambda$ first copies its operands to work tapes, so that $i = j$ does no harm. One sweep with a carry or a borrow does $\mathrm{inc}$, $\mathrm{dec}$, $\mathrm{add}$, $\mathrm{sub}$ or $\mathrm{half}$ in at most $c_0 \lambda$ steps. $\mathrm{mul}$ adds a shifted copy of $R_j$ for each digit of $R_k$, at most $\lambda$ sweeps. Input and output take $O(n + C + 1)$ steps, and $\sum \lambda^2 \le (\sum \lambda)^2 = C^2$.
2. We follow @thm:turm-regm-simulates with the base $d = 2^b \ge |\Gamma|$ and the tape in the numbers $L$ and $R$ of @eq:turm-move-numbers. Multiplying by $d$ is $b$ instructions $\mathrm{add}(i, i, i)$, $\lfloor R / d \rfloor$ is $b$ instructions $\mathrm{half}$, and $R \bmod d = R \mathbin{\dot -} d \lfloor R / d \rfloor$. $P$ first moves the digits of its input into $R$ from the lowest, by $R := d R + i$ for the index $i$ of each, in $O(n)$ instructions. Then each step of $M$ costs at most $c$ instructions. The cells that are not blank lie in at most $n + t$ cells, so each instruction is charged at most $1 + 3b(n + t + 2)$.
:::

So a set is in P exactly when a register program decides it with logarithmic cost bounded by a polynomial in $n$. Part 2 gives the program, and part 1 with @thm:pnp-multitape gives one tape in time $O((n + C)^4)$.

## Unit cost

With unit cost, $\mathrm{mul}$ breaks this, since squaring doubles the length of a number in one step. The program Square is
$$ \mathrm{inc}(2), \ \mathrm{inc}(2), \ \mathrm{dec}(1, 6), \ \mathrm{mul}(2, 2, 2), \ \mathrm{dec}(3, 3), \ \mathrm{add}(0, 2, 3), \ \mathrm{halt} , $$
where $R_3 = 0$ makes $\mathrm{dec}(3, 3)$ a jump to line $3$.

::: proposition prop:pnp-unit-cost (Unit cost is not polynomial)
On the input $n$, Square has unit cost $3n + 4$ and outputs $2^{2^n}$, with $2^n + 1$ binary digits. Every Turing machine that computes $n \mapsto 2^{2^n}$ in binary takes at least $2^n + 1 - \ell(n)$ steps on $n$.
:::

::: proof
After $r$ passes through lines $3$ to $5$, of three instructions each, $R_1 = n - r$ and $R_2 = 2^{2^r}$. Then $\mathrm{dec}(1, 6)$ jumps and $\mathrm{add}$ copies $R_2$ to $R_0$, so the unit cost is $2 + 3n + 2$. The output has $2^n + 1$ cells that are not blank, and at most $\ell(n)$ of them held the input. A step writes one cell.
:::

Since $\ell(n) \le 3n + 4$, no polynomial in the unit cost bounds the time of a Turing machine, unlike the logarithmic cost of @thm:pnp-register-cost.

On the input $10$, `Run` gives Square the unit cost $34$ and the logarithmic cost $4188$, with $1025$ digits of output (@fig:pnp-unit-cost). Without $\mathrm{mul}$ the two costs are polynomially related (@exr:pnp-unit-add).

::: figure fig:pnp-unit-cost {fig=f5-pnp-unit-cost width=1.0}
Square on the inputs $n = 0, \dots, 10$, on a logarithmic scale. The unit cost $3n + 4$ grows slowly, while the length $2^n + 1$ of the output and the logarithmic cost double with each $n$.
:::

The **Cobham-Edmonds thesis** says that the problems that can be solved in practice are those in P [@cobham1965; @edmonds1965]. Like the Church-Turing thesis (@def:murec-church-turing) it cannot be proved, and $n^{100}$ steps are polynomial but too many.

::: check chk:pnp-invariance
1. A machine with three tapes runs in time $5n^2 + n$. What exponent does @thm:pnp-multitape give for one tape?
2. Why does the proof of @thm:pnp-register-cost copy the operands first?
3. What does Square output on the input $3$, and with what unit cost?
:::
