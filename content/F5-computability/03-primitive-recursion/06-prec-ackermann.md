---
title: "The Ackermann-Péter function"
---

Addition iterates the successor, multiplication iterates addition, and powers iterate multiplication. Each step up the ladder is a new primitive recursion. A function that takes the rung of the ladder as an argument climbs all of them at once, and it is no longer primitive recursive. This is the function of @fig:prec-opening.

::: definition def:prec-ackermann (Ackermann-Péter function)
The **Ackermann-Péter function** $A \colon \mathbb{N}^2 \to \mathbb{N}$ is given by
$$ A(0, n) = n + 1, \qquad A(m + 1, 0) = A(m, 1), \qquad A(m + 1, n + 1) = A(m, A(m + 1, n)). $$ {#eq:prec-ackermann}
:::

::: lean def:prec-ackermann
:::

The equations define a function. Order the pairs lexicographically: $(m', n') < (m, n)$ when $m' < m$, or $m' = m$ and $n' < n$. Each equation gives $A(m, n)$ from values at smaller pairs: $(m, 1)$ and $(m, A(m + 1, n))$ are below $(m + 1, \cdot)$, and $(m + 1, n)$ is below $(m + 1, n + 1)$. The lexicographic order on $\mathbb{N}^2$ has no infinite descending chain, so induction along it proves that there is exactly one function that satisfies @eq:prec-ackermann. The recursion is *nested*: the second argument of the outer call is a value of the function.

## The rows

Fix $m$ and write $A_m$ for the row $n \mapsto A(m, n)$. By the last two equations,
$$ A(m + 1, n) = A_m^{(n + 1)}(1), $$ {#eq:prec-ackermann-iterate}
the row $A_m$ applied $n + 1$ times to $1$, by induction on $n$. So each row iterates the row before it. From $A_0(n) = n + 1$ we get $A(1, n) = 1 + (n + 1) = n + 2$. Then $A(2, n)$ is $1$ with $2$ added $n + 1$ times, so $A(2, n) = 2n + 3$. In the same way $A(3, n) = 2^{n + 3} - 3$, and $A(4, n)$ is a tower of $n + 3$ twos less $3$ (@exr:prec-row-three, @exr:prec-ackermann-rows). @fig:prec-growth draws the rows on a scale of $\log_2$.

::: figure fig:prec-growth {fig=f5-prec-growth width=1.0}
The rows $n \mapsto A(m, n)$ for $m = 0, 1, 2, 3$ and $n \le 12$, on the scale $\log_2 A(m, n)$. The first three rows grow by at most $2$ at each step, and they stay below $2^5$. The row $m = 3$, $2^{n + 3} - 3$, is close to a straight line. The row $m = 4$ has the hollow points $A(4, 0) = 13$ and $A(4, 1) = 65\,533$; the arrow points to its next value $2^{65\,536} - 3$, far off the page.
:::

## A program with a stack

The equations @eq:prec-ackermann can be run by a recursive function, as the Go function `Ack` does. To see what the recursion stores, replace it by an explicit stack of numbers. A pair $m, n$ on the top of the stack stands for the value $A(m, n)$, still to be computed.

::: algorithm alg:prec-ackermann (Ackermann-Péter by a stack)
Input: $m, n \in \mathbb{N}$. Output: $A(m, n)$.

1. let the stack be $m, n$, with $n$ on top
2. while the stack holds at least two numbers: pop the top two, $m'$ below $n'$, and
   - if $m' = 0$, push $n' + 1$;
   - if $m' > 0$ and $n' = 0$, push $m' - 1$ and then $1$;
   - if $m' > 0$ and $n' > 0$, push $m' - 1$, then $m'$, then $n' - 1$
3. return the one number left on the stack
:::

The three cases are the three equations. The last one pushes $m' - 1$ to wait for the value of $A(m', n' - 1)$, which the pair $m', n' - 1$ above it computes. The function `AckStack` of the package carries this out:

```go file=examples/F5/prec/ackermann.go region=stack
// AckStack computes A(m, n) with an explicit stack (alg:prec-ackermann).
// The stack starts as m, n. Each step pops the top two numbers m', n' and
// pushes n' + 1 when m' = 0, the pair m' - 1, 1 when n' = 0, and the triple
// m' - 1, m', n' - 1 otherwise. The run ends when one number is left. If
// show is not nil, it is called with the stack before each step and at the end.
func AckStack(m, n int, show func([]int)) (value, steps, height int) {
    s := []int{m, n}
    for len(s) > 1 {
        if show != nil {
            show(s)
        }
        height = max(height, len(s))
        a, b := s[len(s)-2], s[len(s)-1]
        s = s[:len(s)-2]
        switch {
        case a == 0:
            s = append(s, b+1)
        case b == 0:
            s = append(s, a-1, 1)
        default:
            s = append(s, a-1, a, b-1)
        }
        steps++
    }
    if show != nil {
        show(s)
    }
    return s[0], steps, height
}
```

@fig:prec-ackermann-stack shows the run on $2, 1$. It takes $14$ steps, and the stack grows to $5$ numbers.

::: figure fig:prec-ackermann-stack {fig=f5-prec-ackermann-stack width=1.0}
The stack of @alg:prec-ackermann on the input $2, 1$, one column for each step $t = 0, \dots, 14$, with the bottom of the stack at the bottom and the two numbers that the next step pops tinted. The first steps give $1, 2, 0$ and $1, 1, 1$. The stack is highest, $5$ numbers, at the steps $9$ and $10$, and at step $14$ it holds only $A(2, 1) = 5$.
:::

::: proposition prop:prec-ackermann-computable (The Ackermann-Péter function is computable)
1. For every list $s$ of numbers and all $m, n$, the run of @alg:prec-ackermann from the stack $s, m, n$ reaches the stack $s, A(m, n)$, without changing $s$ on the way. In particular, on the input $m, n$ it halts with $A(m, n)$.
2. $A$ is a total computable function.
:::

::: proof
1. By induction on $(m, n)$ in the lexicographic order. If $m = 0$, one step gives $s, n + 1$. If $m > 0$ and $n = 0$, one step gives $s, m - 1, 1$, and by induction, since $(m - 1, 1) < (m, 0)$, the run then reaches $s, A(m - 1, 1) = s, A(m, 0)$. If $m, n > 0$, one step gives $s, m - 1, m, n - 1$. By induction for the pair $(m, n - 1)$ with the list $s, m - 1$ below it, the run reaches $s, m - 1, A(m, n - 1)$. By induction for $(m - 1, A(m, n - 1))$, which is below $(m, n)$, it then reaches $s, A(m - 1, A(m, n - 1)) = s, A(m, n)$. In no case does the run touch $s$, since it pops only numbers that it pushed above $s$.
2. $A$ is total by its definition. A register program can keep the stack $a_1, \dots, a_k$, with $a_k$ on top, in one register as the number $\operatorname{code}(a_k, \dots, a_1)$ of @prop:prec-coding, top first. Then popping is $\operatorname{hd}$ and $\operatorname{tl}$, pushing $a$ is $z \mapsto \operatorname{cons}(a, z)$, and the test for two numbers is $\operatorname{lh}(z) \ge 2$. These are computable by @prop:prec-coding and @thm:prec-computable. So @alg:prec-ackermann is a macro program with a loop, and @prop:rgm-macro turns it into a register program. By part 1 it computes $A$.
:::

::: lean prop:prec-ackermann-computable
:::

The number of passes of the loop of this program is not known in advance, and it grows with $A$. A step raises the largest number on the stack by at most $1$, so the run takes at least $A(m, n) - \max(m, n)$ steps (@exr:prec-compute). Let $N(m, n)$ be the number of steps. By the proof of part 1,
$$ N(0, n) = 1, \qquad N(m + 1, 0) = 1 + N(m, 1), \qquad N(m + 1, n + 1) = 1 + N(m + 1, n) + N(m, A(m + 1, n)). $$
So $N(1, n) = 2n + 2$, and the rows $m = 2$ and $m = 3$ begin

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $N(2, n)$ | $5$ | $14$ | $27$ | $44$ | $65$ | $90$ |
| $N(3, n)$ | $15$ | $106$ | $541$ | $2432$ | $10\,307$ | $42\,438$ |

In these runs the highest stack holds $A(m, n)$ numbers, for instance $5$ for $A(2, 1)$ and $253$ for $A(3, 5)$. The run for $A(4, 1) = 65\,533$ takes $2\,862\,984\,010$ steps. The function `AckSteps` computes $N$ by the recursion, and the test `TestAckermann` checks it against `AckStack`.

## Growth

The proof that $A$ is not primitive recursive compares growth. It needs a few inequalities, each a short induction.

::: proposition prop:prec-ackermann-monotone (Monotonicity)
For all $m, n$:

1. $A(m, n) > n$;
2. $A(m, n + 1) > A(m, n)$;
3. $A(m + 1, n) \ge A(m, n + 1)$;
4. $A(m + 1, n) > A(m, n)$, and $A(m, 0) \ge m + 1$;
5. for all $m_1, m_2$, with $K = \max(m_1, m_2)$, $A(m_1, A(m_2, n)) < A(K + 2, n)$.

By parts 2 and 4, $A(m, n) \le A(m', n')$ whenever $m \le m'$ and $n \le n'$.
:::

::: proof
1. By induction on $m$, and for each $m$ on $n$. $A(0, n) = n + 1 > n$. $A(m + 1, 0) = A(m, 1) > 1 > 0$. $A(m + 1, n + 1) = A(m, A(m + 1, n)) > A(m + 1, n) > n$, so $A(m + 1, n + 1) \ge n + 2$.
2. $A(0, n + 1) = n + 2 > n + 1$. $A(m + 1, n + 1) = A(m, A(m + 1, n)) > A(m + 1, n)$ by part 1.
3. By induction on $n$. For $n = 0$ both sides are $A(m, 1)$. For $n + 1$: by induction $A(m + 1, n) \ge A(m, n + 1) > n + 1$, so $A(m + 1, n) \ge n + 2$. Then $A(m + 1, n + 1) = A(m, A(m + 1, n)) \ge A(m, n + 2)$, by part 2.
4. $A(m + 1, n) \ge A(m, n + 1) > A(m, n)$, by parts 3 and 2. So $A(m, 0)$ grows strictly with $m$ from $A(0, 0) = 1$, and $A(m, 0) \ge m + 1$.
5. By the remark after the statement, $A(m_1, A(m_2, n)) \le A(K, A(K, n))$. By part 4, $A(K, n) < A(K + 1, n)$, so by part 2, $A(K, A(K, n)) < A(K, A(K + 1, n)) = A(K + 1, n + 1)$. By part 3, $A(K + 1, n + 1) \le A(K + 2, n)$.
:::

::: lean prop:prec-ackermann-monotone
:::

::: theorem thm:prec-ackermann-dominates (Ackermann-Péter dominates) {lean="none: Mathlib has the bound by the Ackermann-Péter function only for functions of one argument"}
For every primitive recursive function $f \colon \mathbb{N}^k \to \mathbb{N}$ there is a number $m$ such that $f(x) < A(m, \max x)$ for all $x \in \mathbb{N}^k$.
:::

::: proof
By induction on terms. Call $m$ a *bound* for $f$ when $f(x) < A(m, \max x)$ for all $x$. If $m$ is a bound, so is every $m' \ge m$, by part 4 of @prop:prec-ackermann-monotone. Below, parts refer to that proposition, and the rows $A(1, n) = n + 2$ and $A(2, n) = 2n + 3$ are those of @eq:prec-ackermann-iterate.

*Initial functions.* $\operatorname{zero}(x) = 0 < A(0, x)$, $\operatorname{succ}(x) = x + 1 < x + 2 = A(1, x)$, and $\operatorname{proj}^k_i(x) = x_i \le \max x < A(0, \max x)$.

*Composition.* Let $h = g \circ (f_1, \dots, f_l)$, and let $K$ be at least a bound for each of $g, f_1, \dots, f_l$. Let $y = (f_1(x), \dots, f_l(x))$. Then $\max y < A(K, \max x)$, so by part 2,
$$ h(x) = g(y) < A(K, \max y) < A(K, A(K, \max x)) < A(K + 2, \max x), $$
the last step by part 5. So $K + 2$ is a bound for $h$.

*Recursion.* Let $h = \operatorname{Rec}(f, g)$, and let $M$ be at least a bound for $f$ and for $g$. Write $s = \max x$. We show by induction on $y$ that
$$ h(x, y) < A(M + 1, s + y). $$ {#eq:prec-dominate-step}
For $y = 0$, $h(x, 0) = f(x) < A(M, s) \le A(M + 1, s)$. For the step, the arguments $x$, $y$ and $h(x, y)$ of $g$ are all smaller than $A(M + 1, s + y)$: the first two are at most $s + y$, which is smaller by part 1, and the third by induction. So by part 2,
$$ \begin{aligned} h(x, y + 1) &= g(x, y, h(x, y)) < A(M, \max(s, y, h(x, y))) \\ &< A(M, A(M + 1, s + y)) = A(M + 1, s + y + 1). \end{aligned} $$
Now let $t = \max(x, y) = \max(s, y)$. Then $s + y \le 2t < A(2, t)$. With $K = \max(M + 1, 2)$, @eq:prec-dominate-step and parts 2 and 5 give
$$ h(x, y) < A(M + 1, A(2, t)) \le A(K, A(K, t)) < A(K + 2, t). $$
So $K + 2$ is a bound for $h$.

For $h = \operatorname{Rec}(a, g)$, let $M$ be at least a bound for $g$ and at least $a$. Then $h(y) < A(M + 1, y)$ for all $y$: for $y = 0$, $h(0) = a < a + 1 \le A(a, 0) \le A(M + 1, 0)$ by part 4; and $h(y + 1) = g(y, h(y)) < A(M, \max(y, h(y))) < A(M, A(M + 1, y)) = A(M + 1, y + 1)$, since $y < A(M + 1, y)$ by part 1. So $M + 1$ is a bound for $h$.
:::

@fig:prec-domination shows the theorem at work on the factorial. The row $m = 3$ stays above $n!$ only up to $n = 5$, and the row $m = 4$ stays above it for every $n$.

::: figure fig:prec-domination {fig=f5-prec-domination width=1.0}
The factorial against two rows of $A$, on the scale $\log_2$. The factorial is below the row $A(3, n) = 2^{n + 3} - 3$ for $n \le 5$ and above it from $n = 6$ on, where $6! = 720 > A(3, 6) = 509$. The row $m = 4$ starts at $A(4, 0) = 13$ and $A(4, 1) = 65\,533$, and its value $A(4, 2) = 2^{65\,536} - 3$ is above $12!$ and far beyond. @thm:prec-ackermann-dominates promises a row that stays above $n!$ for every $n$.
:::

::: theorem thm:prec-ackermann-not-pr (Ackermann-Péter is not primitive recursive)
The function $n \mapsto A(n, n)$ is not primitive recursive, and neither is $A$. Both are total and computable.
:::

::: proof
Suppose that $d(n) = A(n, n)$ is primitive recursive. By @thm:prec-ackermann-dominates there is an $m$ with $d(n) < A(m, n)$ for all $n$. At $n = m$ this says $A(m, m) < A(m, m)$, which is false. If $A$ were primitive recursive, so would be $d = A \circ (\operatorname{proj}^1_1, \operatorname{proj}^1_1)$. Both are computable by @prop:prec-ackermann-computable.
:::

::: lean thm:prec-ackermann-not-pr
:::

So the primitive recursive functions are not all the total computable functions. By @thm:prec-loop, no LOOP program computes $A$, whatever its depth: the program of @alg:prec-ackermann needs a loop whose number of passes is not known when it starts.

## Link: union-find in D12

D12 analysed the union-find structure with a function of its own, $A_0(j) = j + 1$ and $A_k(j) = A_{k - 1}^{(j + 1)}(j)$ (@def:dsu-ackermann), and promised that F5 would show such a function to be computable but not primitive recursive. Its recursion has the shape of @eq:prec-ackermann-iterate, but it starts the iteration from $j$ rather than from $1$.

The two functions are close. Write $A'_k$ for the function of D12 in this paragraph. We claim that $A(k, j) \le A'_k(j)$ for all $k$ and all $j \ge 1$. For $k = 0$ both are $j + 1$. Suppose the claim for $k$. D12 proved that $A'_k$ is increasing (@prop:dsu-ackermann-values), and so is the row $A_k$ here, by @prop:prec-ackermann-monotone. For $j \ge 1$,
$$ A(k + 1, j) = A_k^{(j + 1)}(1) \le A_k^{(j + 1)}(j) \le {A'_k}^{(j + 1)}(j) = A'_{k + 1}(j). $$
The first step uses that $A_k$ is increasing. The second compares the iterates one application at a time: if $a \le b$ and $a \ge 1$, then $A_k(a) \le A'_k(a) \le A'_k(b)$.

So $A'_k(k) \ge A(k, k)$ for $k \ge 1$, and the diagonal $k \mapsto A'_k(k)$ of D12 is not primitive recursive either. If it were, @thm:prec-ackermann-dominates would give an $m \ge 1$ with $A'_n(n) < A(m, n)$ for all $n$, and at $n = m$, $A(m, m) \le A'_m(m) < A(m, m)$. The same diagonal argument applies to any function that grows at least as fast as $A(n, n)$. Its inverse grows slowly for the same reason as the inverse $\alpha$ of D12: since $A(4, 4) \ge A(4, 2) = 2^{65\,536} - 3$, the least $k$ with $A(k, k) \ge n$ is at most $4$ for every $n \le 2^{65\,536} - 3$.

::: check chk:prec-ackermann
1. Compute $A(1, 2)$ and $A(2, 2)$ from @eq:prec-ackermann, and check them against the rows.
2. Write the stacks of @alg:prec-ackermann on the input $1, 2$. How many steps does the run take?
3. In the proof of @thm:prec-ackermann-dominates, which bound does the theorem give for $\operatorname{add} = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$? Is a smaller bound true?
:::
