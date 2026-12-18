---
title: The s-m-n theorem
---

The universal program takes a program as an input. The **s-m-n theorem** goes the other way: it fixes some inputs of a program and returns a new program, computed from the old one. Together the two let programs be built from other programs by computation on their numbers. This is the tool behind every reduction in the rest of the volume.

::: theorem thm:halt-smn (s-m-n theorem)
For all $m, n \ge 1$ there is a primitive recursive function $s^m_n \colon \mathbb{N}^{m + 1} \to \mathbb{N}$ such that for all $e$, all $a \in \mathbb{N}^m$ and all $y \in \mathbb{N}^n$,
$$ \varphi^{(n)}_{s^m_n(e, a)}(y) \simeq \varphi^{(m + n)}_e(a, y). $$ {#eq:halt-smn}
:::

The program $P_{s^m_n(e, a)}$ is $P_e$ with its first $m$ inputs fixed to $a$. It is built in three parts.

::: algorithm alg:halt-smn (Fix the first inputs)
1. input: a program $P$ with $p$ instructions, $n$, and $a_1, \dots, a_m$
2. $z \leftarrow$ one more than the largest of $m + n$ and the registers that $P$ names; $Q \leftarrow$ the empty program
3. for $i = n, n - 1, \dots, 1$: with $s$ the length of $Q$ plus one, append $\mathrm{dec}(i, s + 3)$, $\mathrm{inc}(i + m)$, $\mathrm{dec}(z, s)$
4. for $j = 1, \dots, m$: append $a_j$ copies of $\mathrm{inc}(j)$
5. $h \leftarrow$ the length of $Q$; append the instructions of $P$, with each jump target $k \ge 1$ of a $\mathrm{dec}$ replaced by $k + h$
6. return $Q$
:::

The block of step 3 moves $R_i$ to $R_{i + m}$: the test $\mathrm{dec}(i, s + 3)$ takes a unit away or leaves the block, and $\mathrm{dec}(z, s)$ is "go to $s$", since nothing increases $R_z$. The blocks run from $i = n$ down, so $R_{i + m}$ is empty when $R_i$ moves into it. Step 4 writes $a$ into $R_1, \dots, R_m$, and step 5 runs $P$, with its jumps moved by the length $h$ of the prefix. A jump to $0$ stays at $0$ and a jump past the end of $P$ stays past the end of $Q$, so $Q$ halts exactly where $P$ does. In Go:

```go file=examples/F5/univ/univ.go region=smn
m := len(a)
z := max(p.MaxReg(), m+n) + 1 // a register that stays 0
var q regm.Program
for i := n; i >= 1; i-- { // move R_i into R_(i+m)
    s := len(q) + 1
    q = append(q, regm.D(i, s+3), regm.I(i+m), regm.D(z, s))
}
for j, aj := range a {
    for range aj {
        q = append(q, regm.I(j+1))
    }
}
h := len(q)
for _, in := range p {
    if in.Op == regm.Dec && in.K >= 1 {
        in.K += h
    }
    q = append(q, in)
}
return q
```

@fig:halt-smn shows Add with its first input fixed to $2$. The tests of the package check @eq:halt-smn for Add, Mult, Monus and Rem with $m = n = 1$, $a \le 4$ and $y \le 5$, and for every $e < 5000$ on three inputs up to $2$, with $(m, n) = (2, 1)$ and $(1, 2)$.

::: figure fig:halt-smn {fig=f5-halt-smn width=1.0}
Left, the program Add. Right, $s^1_1(e_{\mathrm{Add}}, 2)$: a block that moves $R_1$ to $R_2$ with $R_4$ as an empty register, two instructions $\mathrm{inc}(1)$, and Add with every jump moved by $5$. Arrows mark the jumps. On the input $y$ it computes $2 + y$.
:::

::: proof (of @thm:halt-smn)
By the argument above, the program $Q$ of @alg:halt-smn on the input $y$ reaches instruction $h + 1$ with $a$ in $R_1, \dots, R_m$, $y$ in $R_{m + 1}, \dots, R_{m + n}$ and every other register $0$. From there it runs as $P_e$ runs on $(a, y)$, so it computes $\varphi^{(m + n)}_e(a, y)$. Let $s^m_n(e, a)$ be the number of $Q$ for $P = P_e$.

It remains to see that $s^m_n$ is primitive recursive. The entries of $e$ are at most $e$, and $\operatorname{entry}$, $\operatorname{lh}$, $\pi_1$ and $\pi_2$ are primitive recursive (@prop:prec-coding). So the largest register that $P_e$ names is a bounded maximum over at most $e$ entries, and $z$ is primitive recursive in $e$. The length of $Q$ is $L = 3n + a_1 + \dots + a_m + \operatorname{lh}(e)$, and its $\ell$-th instruction number $q(e, a, \ell)$ is given by cases on $\ell$. Each case is a primitive recursive function: a fixed number in the blocks of step 3, $2j + 1$ in step 4, and in step 5 the entry $c = \operatorname{entry}(e, \ell - h)$, replaced by $2\pi(\pi_1(d), \pi_2(d) + h) + 2$ when $c = 2d + 2$ with $\pi_2(d) \ge 1$. Finally the number of $Q$ comes from the recursion $w_0 = 0$, $w_{t + 1} = 1 + \pi(q(e, a, L - t), w_t)$, which builds the code from the last instruction back to the first, so it is $w_L$. By @thm:prec-closure each step is primitive recursive.
:::

Mathlib has the case $m = n = 1$ for its codes, with pairs in place of several inputs. `Nat.Partrec.Code.curry c n` is a code whose function sends $x$ to the value of `c` on the pair `Nat.pair n x`, and `Nat.Partrec.Code.smn` states that some computable `f` does this for all codes.

The theorem is used in one pattern, again and again. To show that a function $g(a)$ to program numbers is computable, write down a program of $m + n$ inputs that, on $(a, y)$, does what $P_{g(a)}$ should do on $y$; let $e$ be its number; then $g(a) = s^m_n(e, a)$. For example, for each $a$ the program "on $y$, run $P_a$ on $a$, then output $0$" has a number $g(a)$, and $g$ is primitive recursive: $g(a) = s^1_1(e, a)$ where $P_e$ on $(a, y)$ runs $\Phi(a, a)$ and then outputs $0$. $P_{g(a)}$ halts on every $y$ if $\varphi_a(a) \downarrow$, and on no $y$ otherwise. Chapter 7 builds its reductions in this way.

::: check chk:halt-smn
1. Write the program $s^1_1(e_{\mathrm{Add}}, 0)$. How many instructions does it have?
2. Why do the blocks of step 3 run from $i = n$ down to $1$? Find an input on which the order $i = 1, \dots, n$ goes wrong, for $m = 1$ and $n = 2$.
3. Let $P_e$ compute $x \cdot y$. What function does $s^1_1(e, 3)$ compute?
:::
