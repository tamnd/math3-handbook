---
title: Turing machines and polynomial time
---

## The one-tape machine

The word RAM of Chapter 1 counts the steps of real programs well. For lower bounds and for the classes of this chapter, a simpler model is easier to reason about. A. M. Turing introduced it in 1936 [@turing1937].

::: definition def:npc-turing-machine (Turing machine)
A **Turing machine** $M$ has a finite set $Q$ of states and a finite tape alphabet $\Gamma$ that contains $0$, $1$ and the blank $\sqcup$. The set $Q$ contains a start state $q_0$, an accepting state $q_{\mathrm{acc}}$ and a rejecting state $q_{\mathrm{rej}}$. The machine has a transition function
$$
\delta: (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma \to Q \times \Gamma \times \{\mathrm{L}, \mathrm{R}\} .
$$
The tape is a row of cells $0, 1, 2, \dots$. At the start the input $x$ is in the cells $0, \dots, |x| - 1$, all other cells hold $\sqcup$, the head is at cell 0 and the state is $q_0$. In a step with $\delta(q, a) = (q', b, D)$, where $a$ is the symbol under the head, the machine writes $b$, moves the head one cell left or right, and enters $q'$. A move left at cell 0 keeps the head at cell 0. The machine halts when it enters $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$, and it accepts $x$ in the first case.
:::

::: lean def:npc-turing-machine
:::

A configuration is the state, the contents of the tape and the place of the head. Each step changes the configuration in one place, and the run on $x$ is the sequence of configurations from the start. The machine is deterministic: each configuration has at most one successor. A machine decides $L$ if it halts on every input and accepts exactly the strings of $L$. Its time on $x$ is the number of steps of its run, and its running time is
$$
t_M(n) = \max \{ \text{time of } M \text{ on } x : |x| = n \} .
$$
The Go function `Run` carries out the steps. It stores $\delta$ as a map, and a pair $(q, a)$ with no entry sends the machine to $q_{\mathrm{rej}}$.

::: algorithm alg:npc-turing-run (Run a Turing machine)
Input: a machine $M$, a string $x$ and a bound $T$.

1. write $x$ on the tape, set $q = q_0$, the head $h = 0$ and $s = 0$
2. while $s < T$:
3. $\quad$ if $q = q_{\mathrm{acc}}$ or $q = q_{\mathrm{rej}}$: return the answer and $s$
4. $\quad$ let $\delta(q, \text{tape}[h]) = (q', b, D)$; write $b$ at $h$, move $h$ by $D$, set $q = q'$ and $s = s + 1$
5. return "not halted"
:::

```go file=examples/D12/np/turing.go region=turing-run
tape := []byte(input)
if len(tape) == 0 {
    tape = []byte{'_'}
}
state, head := m.Start, 0
for steps < limit {
    if state == m.Accept || state == m.Reject {
        return state == m.Accept, true, steps
    }
    a, ok := m.Delta[Key{state, tape[head]}]
    if !ok {
        return false, true, steps
    }
    tape[head] = a.Write
    head += a.Move
    if head < 0 {
        head = 0 // the head stays at the left end
    }
    if head == len(tape) {
        tape = append(tape, '_') // the tape grows to the right with blanks
    }
    state = a.State
    steps++
}
```

::: example ex:npc-palindromes (A machine for palindromes)
A palindrome reads the same in both directions, such as 1001. The machine of @fig:npc-turing decides the palindromes over $\{0, 1\}$. In the state $s$ it reads the first symbol $c$, replaces it by $\sqcup$, and enters $r_c$, which remembers $c$. In $r_c$ it runs right to the first blank and steps back, in the state $c_c$. If the last symbol is not $c$, there is no move and the machine rejects. Otherwise it erases the last symbol and runs left in the state $b$ to the first blank, and starts again one cell to the right. On an input of length $n$ each round costs at most $n + 2$ steps and removes two symbols. The worst case, a palindrome, takes exactly $(n + 1)(n + 2)/2$ steps. The tests of `Palindromes` check this for all strings with $n \le 12$.
:::

::: figure fig:npc-turing {fig=d12-npc-turing width=1.0}
Left: the tape of the palindrome machine after 3 steps on 1001. The first 1 is erased, and the head is at the fourth cell in the state $r_1$. Right: its table of moves. An entry gives the new state, the symbol written and the move; "$-$" means reject. The entry in the accent colour is the next move.
:::

A machine with several tapes decides no more problems in polynomial time. J. Hartmanis and R. E. Stearns showed that a machine with $k$ tapes that runs in time $t(n) \ge n$ can be simulated by a one-tape machine in time $O(t(n)^2)$ [@hartmanis1965], and @exr:npc-one-tape asks for a proof. Palindromes show that some loss is needed. A two-tape machine copies the input and compares it backwards in $O(n)$ steps. F. C. Hennie proved that every one-tape machine for palindromes needs $\Omega(n^2)$ steps [@hennie1965].

The word RAM is also simulated with a loss that is polynomial. The sketch: a machine with a few tapes stores the memory of the RAM as a list of pairs (address, contents) on one tape. A step of the RAM looks up its operands in the list, computes on numbers of $O(\log n)$ bits, and writes the result. After $T$ steps the list has at most $T$ pairs, so each step of the RAM costs at most $q(T + n)$ steps of the machine for a polynomial $q$, and the whole run at most $T q(T + n)$. A Turing machine is also a program, so the two models solve the same problems in polynomial time.

## The class P

::: definition def:npc-class-p (Polynomial time and the class P)
A machine runs in **polynomial time** if $t_M(n) = O(n^k)$ for a constant $k$. The **class P** is the set of the decision problems that some Turing machine decides in polynomial time.
:::

::: lean def:npc-class-p
:::

By the simulations above, P stays the same for machines with several tapes and for the word RAM with words of $O(\log n)$ bits. By @prop:npc-encodings it does not depend on the choice among polynomially related encodings. A. Cobham proposed in 1965 to take the functions computable in polynomial time as the feasible ones, and argued that this class does not depend on the model [@cobham1965]. In the same year J. Edmonds called an algorithm good if its time is bounded by a polynomial in the size of the input, and gave an algorithm of this kind for matchings in general graphs [@edmonds1965]. The thesis of Cobham and Edmonds identifies the problems that can be solved in practice with P.

The thesis is a rule of thumb, not a theorem. An algorithm of $n^{100}$ steps is in P and useless. An algorithm of $1.0001^n$ steps is exponential, and it is faster than one of $n^5$ steps for $2 \le n \le 10^5$. The rule still draws a line that does not move under changes of the model and of the encoding.

Many problems of this volume are in P, in their decision forms. A shortest path of weight at most $w$ exists by @alg:gra-bellman-ford, which takes $O(nm)$ steps. A flow of value at least $v$ exists by @thm:flw-edmonds-karp, in $O(nm^2)$ steps. A common subsequence of length at least $\ell$ exists by @alg:dyp-lcs, in $O(|x| |y|)$ steps. The numbers in the input are written in binary and each operation is a step of the word RAM, so these bounds are polynomial in the size. The knapsack table of @thm:dyp-knapsack is not, as @sec:npc-problems explained.

::: check chk:npc-turing
1. Run the palindrome machine on 010 and on 0110, and count the steps.
2. Change the machine so that it accepts the strings of the form $0^k 1^k$ with $k \ge 0$. How many steps does it take?
3. Is the problem "does $G$ have a path from $s$ to $t$?" in P? Name an algorithm.
:::
