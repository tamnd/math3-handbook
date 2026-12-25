---
title: A short Cook-Levin theorem
---

The proof of @thm:ckl-cook-levin writes down a tableau: the content of each reachable cell at each of the $T$ steps. This needs about $T^2$ variables. But in one step only the cells under the heads change, and the formula pays for each copy of the others.

So we write down for each step only what the machine sees. A symbol that it reads was written when the head was last on this cell. We must know when that was, and for an oblivious machine we know it in advance. S. A. Cook used this in 1988 to write formulas of length close to $T \log T$ [@cook1988]. @fig:npcr-sizes compares the two sizes.

::: figure fig:npcr-sizes {fig=d14-npcr-sizes width=0.8}
The numbers $T^2$ and $T \log T$ for $T$ from $10^2$ to $10^8$, on logarithmic axes.
:::

## What is an accepting path?

Let $N$ be a nondeterministic machine with the transition functions $\delta_0$ and $\delta_1$ (@sec:tihi-ntime). A step is a *guess step* if $\delta_0$ and $\delta_1$ do different things for the present state and symbols. At the other steps the choice has no effect. From now on a *path* of $N$ on $x$ has the choice $0$ at each step that is not a guess step, and it ends when $N$ halts. So a deterministic machine has one path, and a machine that guesses a word $y$ of a fixed length and checks it has one accepting path for each $y$ that passes.

::: lemma lem:npcr-timetable (A nondeterministic machine with a timetable) {lean="none: no such machines in Mathlib"}
For each nondeterministic machine $N$ there is a nondeterministic machine $Z$ with two work tapes that runs in rounds $1, 2, 3, \dots$ without an end and has the following properties.

1. After round $r$ the state of $Z$ holds the state of $N$ after $r$ steps, or the answer of $N$ if $N$ has halted. The choice in one fixed step of round $r$ is the choice of $N$ in step $r$, and only this step can be a guess step of $Z$. So the paths of $N$ correspond one to one to the paths of $Z$.
2. The first $r$ rounds take $L(r) = O(r (1 + \log r))$ steps. The positions of the heads after $s$ steps depend only on $n$ and $s$.
3. From the binary numerals of $n$, $r$ and $s$ one can compute $L(r)$ and the positions before step $s$. One can also compute, for each work tape, the last step before $s$ at which its head was on the same cell. All this takes time polynomial in $\log(n + 2) + \log(r + s + 1)$.
:::

::: proof
*1 and 2.* Let $Z$ do the simulation with zones of @lem:tihi-zones for $N$. Round $1$ begins with a constant number of steps that set up the cell $0$ and the zones $0$. In the next step, and in the first step of each round $r \geq 2$, the machine $Z$ reads the symbols of $N$ in the cell $0$ and does what $\delta_0$ or $\delta_1$ of $N$ says, by its own choice. It keeps the new state and the moves of the heads in its state. So the two transition functions of $Z$ differ at this step exactly if it is a guess step of $N$. All other steps set up zones or move blocks, and their transitions are the same for both choices. Obliviousness and the bound for the time are proved in @lem:tihi-zones, and the proof does not use that the next step of $N$ is unique.

*3.* The type of a round $t$ says which largest power $2^\nu$ divides $t$, and if $t$ is a power of $2$. Rounds of the same type move the work heads in the same way, starting from the cell $0$. Such a round consists of $O(1 + \nu)$ runs, and in a run each head stays or goes one cell per step in one direction. The ends of the runs are explicit numbers. So $L(r)$ and the positions are explicit sums with $O(\log r)$ and $O(\log s)$ terms, as in @cor:tihi-timetable.

Let the step $s$ lie in round $t$, with a work head on the cell $q$. The last earlier visit of $q$ is in round $t$ or in an earlier round. All rounds of a type visit the same cells, so for each type only the last round before $t$ matters. There are $O(\log t)$ types with $O(\log t)$ runs each, and for each run one comparison and one subtraction give if and when it visits $q$. The latest of these times is the answer.
:::

::: example ex:npcr-snapshots (A machine that runs to and fro)
A small oblivious machine needs no zones. The machine $N_{3,5}$ accepts the binary numerals of the multiples of $3$ or $5$, with zeros in front allowed. Both heads go right over the $n$ letters of $x$, and meanwhile $N_{3,5}$ guesses a word $y$ of $n$ letters and writes it on the work tape. On the blank behind $x$ it guesses a factor $d$, where the choice $0$ means $3$ and the choice $1$ means $5$. Then the heads go back, and the state holds the carry of the multiplication $d \cdot y$, digit by digit. If a digit of $d \cdot y$ is not the digit of $x$, or if there is a carry at the end, $N_{3,5}$ rejects.

This takes $2n + 2$ steps. For $x = 110$, the number $6 = 3 \cdot 2$, the only accepting path guesses $y = 010$ and $d = 3$.

| Step | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| State | guess | guess | guess | guess | $3$, carry $0$ | $3$, carry $0$ | $3$, carry $1$ | $3$, carry $0$ |
| Input | $1$ | $1$ | $0$ | blank | $0$ | $1$ | $1$ | blank |
| Work | blank | blank | blank | blank | $0$ | $1$ | $0$ | blank |
| Choice | $0$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |

The work symbols in the steps $5$, $6$ and $7$ were written in the steps $3$, $2$ and $1$. In all other steps the head sees a new cell. @fig:npcr-snapshots shows this. The arrows are the same for all $x$ of length $3$. For $x = 1111$, the number $15$, there are two accepting paths, and for $x = 111$ there is none.
:::

::: figure fig:npcr-snapshots {fig=d14-npcr-snapshots width=0.95}
Above, the position of the two heads of $N_{3,5}$ before each of the eight steps for $n = 3$. Below, the eight snapshots for $x = 110$. An arrow goes from a snapshot to the last earlier step at which the work head was on the same cell.
:::

A *snapshot* is a column of this table: the state, the symbols under all heads, and the choice. For a fixed machine, a snapshot is a word of $w$ bits, where $w$ is a constant.

## Conditions with a bounded number of variables

The formula will be a list of conditions on a bounded number of bits. We need each as clauses with three literals, without losing uniqueness.

::: lemma lem:npcr-determined (A condition as a 3-CNF) {lean="none: tested in the program"}
Let $g$ be a Boolean function of $m \geq 1$ variables. There are $3 \cdot 2^m - 3$ clauses with at most three literals in these variables and $2^m - 1$ new ones with the following property. If $g(v) = 1$, then exactly one choice of values for the new variables makes all clauses true. If $g(v) = 0$, then no choice does.
:::

::: proof
Take the *decision tree* of $g$: a complete binary tree of height $m$ that asks for $v_1$ at the root, for $v_2$ below it, and so on. A leaf holds the value of $g$. Each of the $2^m - 1$ inner nodes gets a new variable $u$, which shall be the value that we reach from this node. If the node asks for $v$ and the nodes below have the values $a$ (for $v = 1$) and $b$ (for $v = 0$), then we write four clauses:
$$ \neg v \vee \neg a \vee u, \qquad \neg v \vee a \vee \neg u, \qquad v \vee \neg b \vee u, \qquad v \vee b \vee \neg u . $$ {#eq:npcr-choose}
They say that $u = a$ if $v = 1$, and $u = b$ if $v = 0$. Add one more clause that is only the variable of the root. So $v_1, \dots, v_m$ determine all $u$, and the root has the value $g(v)$.

At the $2^{m-1}$ lowest inner nodes $a$ and $b$ are constants, and two of the four clauses are true and can be left out. The other $2^{m-1} - 1$ inner nodes have four clauses. This gives $4 (2^{m-1} - 1) + 2 \cdot 2^{m-1} + 1 = 3 \cdot 2^m - 3$ clauses.
:::

In the program, `node(i)` returns the node for the values of the first `i` variables, and `choose` writes two of the clauses of @eq:npcr-choose. With `merge` equal nodes are used only once.

```go file=examples/D14/npsets/formula.go region=condition
// Condition adds clauses that say "g is true on the variables vars". It builds the decision tree
// of g from the leaves to the root. An inner node has a new variable u, and the clauses say
// u = a if v is true, and u = b if v is false, for the next variable v and the nodes a, b below.
// If merge is true, equal nodes are shared, and a node with a = b is left out.
func (f *CNF) Condition(vars []int, g func([]bool) bool, merge bool) {
    seen := map[[3]int]int{}
    x := make([]bool, len(vars))
    var node func(i int) int
    node = func(i int) int {
        if i == len(vars) {
            if g(x) {
                return yes
            }
            return no
        }
        x[i] = true
        a := node(i + 1)
        x[i] = false
        b := node(i + 1)
        key := [3]int{vars[i], a, b}
        if merge && a == b {
            return a
        }
        if u, ok := seen[key]; merge && ok {
            return u
        }
        u := f.fresh()
        seen[key] = u
        f.choose(vars[i], u, a)
        f.choose(-vars[i], u, b)
        return u
    }
    switch root := node(0); root {
    case yes:
    case no:
        f.clause() // the empty clause: g is never true
    default:
        f.clause(root)
    }
}
```

## The formula

::: theorem thm:npcr-short-cook-levin (Short Cook-Levin theorem) {lean="none: no such machines in Mathlib"}
Let $T$ be time-constructible, and let $N$ be a nondeterministic machine that decides $A$ in time $c \, T$. For each $n$ there is a formula $\Phi_n$ with the variables $z_1, \dots, z_n$ and others. It consists of $O(T(n) \log T(n))$ clauses with at most three literals. For a word $x$ of length $n$, let $\varphi_x$ be $\Phi_n$ together with $n$ clauses of one literal that fix $z_1 \dots z_n = x$.

1. The satisfying assignments of $\varphi_x$ correspond one to one to the accepting paths of $N$ on $x$. So $\varphi_x$ is satisfiable exactly if $x \in A$.
2. A machine computes $\varphi_x$ from $x$ in time polynomial in $T(n)$.
3. If $\operatorname{bin}(T(n))$ can be computed from $\operatorname{bin}(n)$ in time polynomial in $\log T(n)$, then the $j$-th clause of $\Phi_n$, or the answer that there is none, can be computed from $\operatorname{bin}(n)$ and $\operatorname{bin}(j)$ in time polynomial in $\log T(n)$.
:::

The formula guesses the snapshots of the machine $Z$ of @lem:npcr-timetable. Each snapshot is determined by the one before, by those of the last visits, and by its choice bit.

::: proof
*The variables.* Let $R = c \, T(n)$ and $L = L(R) = O(T(n) \log T(n))$. For each step $s = 1, \dots, L$ of $Z$ there are $w$ variables $K_s$ for the snapshot before this step. They code the state, the symbol on the input tape, the two symbols on the work tapes and the choice. For $i = 1, 2$ let $p_i(s) < s$ be the last step before $s$ at which the head of the work tape $i$ was on the same cell, or $0$ if there is none (@lem:npcr-timetable).

*The conditions.* A condition is false if a word that it uses is not the code of a state or of a symbol.

1. $K_1$ has the start state.
2. For $s > 1$, the state in $K_s$ is the state into which the step in $K_{s-1}$ leads.
3. For $i = 1, 2$, the $i$-th work symbol in $K_s$ is the symbol that the step in $K_{p_i(s)}$ writes on the tape $i$. If $p_i(s) = 0$, it is a blank.
4. If the input head is on the cell $j$ with $1 \leq j \leq n$, then the input symbol in $K_s$ is $z_j$. If $j = 0$ or $j = n + 1$, it is a blank.
5. The choice bit in $K_s$ is $0$, or the step is a guess step.
6. The step in $K_L$ leads to a state that holds the answer yes.

Each condition is a Boolean function of at most $2w$ variables. We write it with @lem:npcr-determined, each time with new variables of its own. All these clauses together are $\Phi_n$. The Conditions 2 to 5 are at most $5$ for each step, and Conditions 1 and 6 occur once. So there are $O(L)$ clauses.

*One to one.* Fix $z = x$. Take an accepting path of $N$ on $x$ and the corresponding path of $Z$. Its first $L$ snapshots satisfy all conditions, because after $R$ rounds $N$ has halted, and they determine the other variables. Conversely let an assignment satisfy $\varphi_x$. We show by induction on $s$ that $K_1, \dots, K_s$ are the first $s$ snapshots of $Z$ on $x$ for the choices that they contain. The state in $K_s$ is right by Condition 1 or 2, and the input symbol by Condition 4. Condition 3 gives the right work symbol, since $K_{p_i(s)}$ is right by the induction hypothesis. By Condition 5 the choices form a path as we have defined it, and by Condition 6 this path accepts. The path determines all snapshots, these determine the other variables, and different paths have different choice bits.

*The time.* A machine computes $T(n)$ in $O(T(n))$ steps and writes the conditions with the timetable. This proves 2.

For 3, the numbers of the clauses and of the variables must be known in advance. Condition 1 belongs to the step $1$ and Condition 6 to the step $L$. There are constants $C$ and $D$ such that the conditions of one step have at most $C$ clauses and at most $D - w$ new variables. First number $z_1, \dots, z_n$. Then reserve $D$ consecutive numbers for each step $s$, for $K_s$ and for the new variables of its conditions. Some numbers do not occur in the formula. An assignment gives values only to the variables that occur, so Part 1 stays true.

Repeat clauses so that each step has exactly $C$ of them. Then $\Phi_n$ has $CL$ clauses. Given $n$ and $j$, compute $R$ and $L$. If $j > CL$, there is no such clause. Otherwise the $j$-th clause belongs to the step $s = \lceil j / C \rceil$. Compute the positions and $p_1(s), p_2(s)$, and write the $C$ clauses of this step. All numbers have $O(\log T(n))$ digits, because $n < T(n)$. By @lem:npcr-timetable the time is polynomial in $\log T(n)$.
:::

That $T$ is constructible is used only to find $R$. The machine $Z$ needs no clock, since the formula speaks about $L$ steps. The hypothesis of Part 3 holds for the usual bounds, for example for those of Part 2 of @prop:tihi-constructible.

::: example ex:npcr-sizes (One million steps)
For $T = 10^6$ a tableau has at least $T^2 = 10^{12}$ cells. The number $T \log T = 10^6 \cdot 19.93 \approx 2 \cdot 10^7$ is $50\,000$ times smaller.

The program writes the formula for $N_{3,5}$ with $w = 9$ bits in a snapshot and $L = 2n + 2$. With complete decision trees, $\varphi_x$ has $58\,405 n + 29\,253$ clauses (@exr:npcr-clause-count). If equal nodes are used once, $878 n + 509$ clauses are left. For $n = 3$ these are $3143$ clauses with $962$ variables. For all words $x$ with at most six letters, the test finds as many satisfying assignments of $\varphi_x$ as accepting paths.
:::

::: remark rem:npcr-three-sat (Three literals in each clause)
The $\mathrm{3SAT}$ of D12 wants exactly three literals on different variables in each clause. Take three new variables $a, b, c$ and the seven clauses on them that contain at least one positive literal. They force $a = b = c = 1$. Then add $\neg a$ to each clause with two literals, and $\neg a$ and $\neg b$ to each clause with one. The number of satisfying assignments stays the same.
:::

Only the last $n$ clauses depend on $x$, and each clause of $\Phi_n$ can be computed without the others. The later chapters use this uniform shape. The proof does not relativize in this form: for a machine with an oracle, no condition with a bounded number of bits can check the answer to a long question.

::: check chk:npcr-short
1. Which steps of $N_{3,5}$ are guess steps? How many paths does $N_{3,5}$ have on a word of length $3$?
2. Find $p(s)$ for $N_{3,5}$ and all $s = 1, \dots, 2n + 2$.
3. Which condition would be false for a tableau in which one cell changes although no head is on it? Why does our formula need no such condition?
:::
