---
title: Solutions
---

## Check yourself

::: answer chk:halt-indices
1. All twenty programs halt on every input. $P_2$, $P_5$, $P_{14}$ and $P_{18}$ compute the constant $1$, $P_9$ computes the constant $2$, and the other fifteen compute the constant $0$.
2. $P_{11} = \mathrm{dec}(1, 0)$ leaves the program after one step, whatever $R_1$ holds, so $W_{11} = \mathbb{N}$. $P_2 = \mathrm{inc}(0)$, and $\operatorname{pad}(2) = 1 + \pi(1, \operatorname{code}(0)) = 1 + \pi(1, 1) = 5$, the program $\mathrm{inc}(0), \mathrm{halt}$.
3. The new program halts at once on every input and computes the constant $0$, which is not $\varphi_e$ in general.
:::

::: answer chk:halt-universal
1. $G = 2^2 \cdot 3^0 \cdot 5^1 = 20$. $90 = 2 \cdot 3^2 \cdot 5$ codes $R_0 = 1$, $R_1 = 2$, $R_2 = 1$.
2. $24 = 2 \cdot 11 + 2$ and $11 = \pi(3, 1)$, so $c$ is $\mathrm{dec}(3, 1)$. $R_3$ goes with $p_4 = 7$, which does not divide $10$, so $R_3 = 0$ and the interpreter jumps to $1$ with $G = 10$.
3. $t + 1$: one round for each step, and a last round that fetches a $\mathrm{halt}$ or finds the label outside the program.
:::

::: answer chk:halt-smn
1. Add uses $R_0, \dots, R_3$, so $z = 4$, and $h = 3$: $\mathrm{dec}(1, 4)$, $\mathrm{inc}(2)$, $\mathrm{dec}(4, 1)$, then Add with its jumps moved by $3$: $\mathrm{dec}(1, 7)$, $\mathrm{inc}(0)$, $\mathrm{dec}(3, 4)$, $\mathrm{dec}(2, 10)$, $\mathrm{inc}(0)$, $\mathrm{dec}(3, 7)$, $\mathrm{halt}$. That is $3 + 0 + 7 = 10$ instructions.
2. The block for $i$ adds $R_i$ to $R_{i + m}$, so $R_{i + m}$ must be empty. From $i = n$ down, $R_{i + m}$ has already been moved on or lies above the inputs. With the order $1, 2$ for $m = 1$, $n = 2$ and inputs $y_1, y_2$, the first block adds $y_1$ to $R_2 = y_2$ and the second moves $y_1 + y_2$ to $R_3$. Every input with $y_1 > 0$ goes wrong.
3. $y \mapsto 3y$, by @eq:halt-smn.
:::

::: answer chk:halt-halting
1. $P_0$ is the empty program and halts at once, so $0 \in K$. $22 \notin K$, since $P_{22}$ loops on every input. $P_{56}$ loops on $0$, so $\pi(56, 0) \notin K_0$.
2. Then $D$ halts on every input and $d \in K$. Its output $1 - \chi_K(d) = 0$ contradicts nothing: the proof needs $D$ to halt exactly when $e \notin K$.
3. $e \mapsto \pi(e, 0)$ is computable, and $P_e$ halts on $0$ exactly when $\pi(e, 0) \in K_0$. So $\chi(e) = \chi_{K_0}(\pi(e, 0))$.
:::

::: answer chk:halt-consequences
1. $A_1, \sqcup \mapsto 1, \mathrm{L}, A_2$; $A_2, \sqcup \mapsto 1, \mathrm{L}, B$; $B, \sqcup \mapsto \sqcup, \mathrm{R}, h$. The run writes $1$ in the cells $0$ and $-1$, moves to $-2$, steps back to $-1$ and enters $h$ after $3$ steps, with the head on the first $1$ of $11$.
2. $g$ is partial computable, so $g = \varphi_i$ for some $i$. Then $g(i) \simeq g(i) + 1$ holds when both sides are undefined, and it shows only that $i \notin K$.
3. $f$ may be small or not increasing. For $f = 0$ the bound says $\Sigma(x + 1 + 2C) \ge 0$. $F$ is at least $x^2$ and increasing, which makes $F(F(x))$ beat $f$ at the number of states used.
:::

::: answer chk:halt-dovetail
1. The run on $6 = 2 \cdot 3$ takes $10$ steps, so $6$ is listed at stage $16$. At stage $3$ the input $0$ is already listed, and the budgets $2, 1, 0$ of $x = 1, 2, 3$ are too small: nothing is listed.
2. $P_{56}$ halts on $x \ge 1$ after $1$ step and loops on $0$. So $1, 2, 3, \dots$ are listed at the stages $2, 3, 4, \dots$.
3. The programs made only of $\mathrm{halt}$ instructions, $P_1, P_3, P_{10}, \dots$, halt on every input, and so on their own numbers.
:::

::: answer chk:halt-practice
1. $6, 3, 10, 5, 16, 8, 4, 2, 1$: $8$ steps.
2. Yes. The measure is $n$, which decreases by $1$ in each round and stays at least $0$ while the loop runs.
3. A definition $f(n) = f(n) + 1$, accepted on the user's word, would prove $0 = 1$. And by @thm:halt-halting no checker can confirm every true claim of termination.
:::

## Exercises

::: solution exr:halt-index-short
$\#\mathrm{dec}(1, 3) = 2\pi(1, 3) + 2 = 2 \cdot 13 + 2 = 28$ and $\operatorname{code}(1) = 1 + \pi(1, 0) = 2$, so the number is $1 + \pi(28, 2) = 1 + 465 + 2 = 468$. On $x > 0$ the program takes a unit and adds $1$ to $R_0$; on $x = 0$ it jumps to $3$ and halts. It computes $1$ for $x > 0$ and $0$ for $x = 0$.

$99 = \pi(5, 8)$, so the first instruction is $5 = \#\mathrm{inc}(2)$ and the rest has the number $8$. Then $7 = \pi(2, 1)$ gives $2 = \#\mathrm{dec}(0, 0)$, and $1 = \operatorname{code}(0)$ gives $\mathrm{halt}$. $P_{100} = \mathrm{inc}(2), \mathrm{dec}(0, 0), \mathrm{halt}$ jumps to $0$ at its second step and computes the constant $0$.
:::

::: solution exr:halt-first-partial
Each $P_e$ with $e < 20$ consists of $\mathrm{halt}$, $\mathrm{inc}$, $\mathrm{dec}(0, 0)$ and $\mathrm{dec}(1, 0)$. The two $\mathrm{dec}$ instructions leave the program or go on to the next line, so every run moves forward and ends. $P_{20}$ and $P_{21}$ halt on every input too, and $P_{22} = \mathrm{dec}(0, 1)$ loops on every input. So $22$ is the least, with $W_{22} = \emptyset$.
:::

::: solution exr:halt-successor
$\mathrm{inc}(0), \mathrm{dec}(1, 5), \mathrm{inc}(0), \mathrm{dec}(2, 2)$ adds $1$ first and then moves $R_1$ into $R_0$, with $\mathrm{dec}(2, 2)$ as "go to $2$". $\mathrm{dec}(1, 4), \mathrm{inc}(0), \mathrm{dec}(2, 1), \mathrm{inc}(0)$ moves first and adds $1$ at the end. If $e$ is either number, $e < \operatorname{pad}(e) < \operatorname{pad}(\operatorname{pad}(e)) < \cdots$ are indices of the successor by @prop:halt-padding.
:::

::: solution exr:halt-universal-loop
$\#\mathrm{dec}(0, 1) = 2\pi(0, 1) + 2 = 6$, and all registers are $0$, so $G = 1$. Each round fetches $L = 1$, $C = 6$, finds that $p_1 = 2$ does not divide $G = 1$, and jumps to $1$. The rows are $(1, 6, 1)$, $(1, 6, 1)$, $(1, 6, 1)$, and so on. The state of the interpreter comes back after each round, so it never halts.
:::

::: solution exr:halt-zero-input
By @thm:halt-universal, $(e, y) \mapsto \Phi(e, e)$ is computable; let $q$ be an index. Put $g(e) = s^1_1(q, e)$. Then $\varphi_{g(e)}(y) \simeq \Phi(e, e)$ for every $y$, so $\varphi_{g(e)}(0) \downarrow$ exactly when $e \in K$. If the set were decidable, $\chi_K(e)$ would be its characteristic function at $g(e)$, and $K$ would be decidable.
:::

::: solution exr:halt-total-set
$P_{g(a)}$ runs $P_a$ on $a$ and ignores its input, so $\varphi_{g(a)}$ is total when $a \in K$ and nowhere defined when $a \notin K$. Thus $a \in K$ exactly when $g(a)$ is in the set, and $g$ is primitive recursive. A decision for the set would decide $K$.
:::

::: solution exr:halt-k-range
$K$ is infinite by @chk:halt-dovetail. Let $f(n)$ be the $(n + 1)$-th number that @alg:halt-dovetail lists for $K$: run the stages until $n + 1$ numbers are listed. Since $K$ is infinite, this ends for every $n$, so $f$ is total and computable, and its values are exactly the members of $K$ by @prop:halt-dovetail.
:::

::: solution exr:halt-s-blank
1. Given a machine with $n$ states, run it on the blank tape for $S(n)$ steps. If it halts, it halts within $S(n)$ steps, by the definition of $S$. So it halts exactly when it has halted by then.
2. Let $g$ be as in @exr:halt-zero-input, so that $P_{g(e)}$ halts on $0$ exactly when $e \in K$. The proof of @thm:turm-equivalence compiles $P_{g(e)}$ into a Turing machine by an algorithm, and the steps of @exr:turm-two-symbols-proof and of the proof of @thm:halt-busy-beaver put it into the form of @def:turm-busy-beaver. Its run on the blank tape, the input $0$ in unary, halts exactly when $e \in K$. A decision for the blank tape would decide $K$.
:::

::: solution exr:halt-two-values
$\psi$ is computed by evaluating $\Phi(e, e)$ and returning $1$ if the value is $0$ and $0$ otherwise. Let $g$ be a total computable extension with index $d$. Then $\varphi_d(d) = g(d)$ is defined, so $\psi(d)$ is defined. If $g(d) = 0$, then $\psi(d) = 1 \ne g(d)$. If $g(d) \ne 0$, then $\psi(d) = 0 \ne g(d)$. Both contradict $g(d) = \psi(d)$.
:::

::: solution exr:halt-smn-length
The program of $s^m_n(e, a)$ has $3n$ moving instructions, then $a_1$ copies of $\mathrm{inc}(1)$, up to $a_m$ copies of $\mathrm{inc}(m)$, then $P_e$ shifted by $h = 3n + \sum a_j$. If $\sum a_j \ne \sum a'_j$, the programs have different lengths. Otherwise they first differ at the block of the first $j$ with $a_j \ne a'_j$. Different programs have different numbers (@prop:rgm-numbering).

Shifting a jump target $k \ge 1$ to $k + h$ increases $\#\mathrm{dec}(r, k)$, since $\pi$ increases in each argument. So the shifted $P_e$ has a number at least $e$, as $1 + \pi(a, c)$ increases in $a$ and $c$. Each instruction put in front raises the number, since $1 + \pi(b, c) > c$, and $n \ge 1$ puts some in front. If $f$ has index $e$, let $e'$ be an index of $(a, y) \mapsto f(y)$. Then the numbers $s^1_1(e', a)$ for $a = 0, 1, 2, \dots$ are distinct indices of $f$.
:::

::: solution exr:halt-turing1937
Turing's machines compute real numbers by printing digits for ever, so the useful ones are those that never stop printing. A machine that halts, or runs without printing, is "circular". He supposes a machine $\mathcal{D}$ that decides circle-freeness from a description number. He then builds $\mathcal{H}$, which goes through $N = 1, 2, \dots$, uses $\mathcal{D}$ to keep the circle-free machines, and prints the $R(N)$-th digit of the $R(N)$-th of them, where $R(N)$ counts the circle-free machines up to $N$. $\mathcal{H}$ is circle-free. At its own number $K$, it must compute the first $R(K)$ digits of its own output and print the $R(K)$-th, and that digit is never found. So $\mathcal{H}$ is circular, a contradiction. Like $D$, $\mathcal{H}$ asks the supposed decider about itself. The roles of halting and not halting are exchanged, since for Turing a machine that halts is the one that fails.
:::

::: solution exr:halt-rado1962
Suppose that $\Sigma$ is computable. Then so is $g(x) = \Sigma(2x) + 1$. As in the proof of @thm:halt-busy-beaver, some machine with $C$ states computes $g$, and $\mathrm{Wr}_x$ followed by it is a machine with $x + 1 + C$ states that leaves $\Sigma(2x) + 1$ ones. Take $x = C + 1$. Then $x + 1 + C = 2x$, and $\Sigma(2x) \ge \Sigma(2x) + 1$, which is false.
:::

::: solution exr:halt-compute
1. The outputs are $x y$ in each case. The number of rounds is one more than the number of steps of the direct run, $3x + 1 + 7xy$: for $x = y = 3$, $73$ steps and $74$ rounds.
2. The inputs $1, 2, \dots, 19$, each after $1$ step, at the stages $2, 3, \dots, 20$. The input $0$ is never listed.
3. The values are $0, 3, 6, \dots, 30$.
:::

::: solution exr:halt-lean
```lean
example : ¬ComputablePred fun c => (Nat.Partrec.Code.eval c 0).Dom :=
  ComputablePred.halting_problem 0
```

`ComputablePred.halting_problem_re n` says that the same predicate is computably enumerable. That is what dovetailing shows (@prop:halt-dovetail): the codes that halt on $n$ can be listed. `Nat.Partrec.Code.eval_part` says that the evaluation of a code at an input is a partial computable function of both. That is @thm:halt-universal.
:::
