---
title: The jump
---

The diagonal of the sets c.e. in $A$ gives a set harder than $A$.

::: definition def:ahier-jump (Turing jump)
The **Turing jump** of a set $A$ is $A' = \{ e : \varphi^A_e(e) \downarrow \}$. Its iterates are $A^{(0)} = A$ and $A^{(n + 1)} = (A^{(n)})'$. In particular $\emptyset^{(n)}$ is the $n$-th jump of the empty set, and $\emptyset'' = \emptyset^{(2)}$.
:::

::: lean def:ahier-jump
:::

With the oracle $\emptyset$ every answer is no, so an oracle program acts as an ordinary program.

::: proposition prop:ahier-empty-jump ($\emptyset'$ is $K$) {lean="none: the proof needs a universal oracle machine, which this library has not stated yet"}
$\emptyset' \le_1 K$ and $K \le_1 \emptyset'$.
:::

::: proof
Given an oracle program $e$, replace each $\mathrm{ask}(r, k)$ by $\mathrm{dec}(z, k)$, with $z \ne 1$ a register that the program does not use. Then $R_z$ stays $0$, so the new instruction jumps to $k$, as $\mathrm{ask}(r, k)$ does with the oracle $\emptyset$. The new program $P_{e^*}$ runs as program $e$ with the oracle $\emptyset$, and $e \mapsto e^*$ is computable. So $e \in \emptyset' \iff \varphi_{e^*}(e) \downarrow$. By the s-m-n theorem and padding (@prop:halt-padding) there is an injective computable $h$ with $\varphi_{h(e)}(y) \simeq \varphi_{e^*}(e)$ for all $y$. Then $e \in \emptyset' \iff h(e) \in K$. Conversely, let $d^\circ$ be program $d$ with the same instructions, read as an oracle program. It never asks, and $d \mapsto d^\circ$ is computable. So $d \in K \iff \varphi^\emptyset_{d^\circ}(d) \downarrow$, and the s-m-n theorem and padding for oracle programs give $K \le_1 \emptyset'$ in the same way.
:::

The Go function `Plain` makes this replacement. On the oracle programs $0, \dots, 19999$ and the inputs $0$, $1$ and $2$, the two runs agree for $300$ steps.

::: theorem thm:ahier-jump (Jump theorem) {lean="none: the proof needs a universal oracle machine, which this library has not stated yet"}
For every set $A$:

1. $A'$ is c.e. in $A$;
2. $A'$ is not computable in $A$, so $A <_T A'$;
3. a set $B$ is c.e. in $A$ if and only if $B \le_1 A'$.
:::

::: proof
1. The universal oracle program, run on $(e, e)$ with the oracle $A$, halts exactly on $A'$.
2. If $\chi_{A'} = \varphi^A_d$, let oracle program $p$ on input $e$ compute $\varphi^A_d(e)$, loop if it is $1$ and halt if it is $0$. Then $p \in A' \iff \varphi^A_p(p) \downarrow \iff \varphi^A_d(p) = 0 \iff p \notin A'$, a contradiction, as in @thm:halt-halting. On the other hand $A \le_1 A'$: by the s-m-n theorem and padding, let $g(x)$ be the oracle program that ignores its input, asks whether $x \in A$, and halts on yes and loops on no, with $g$ injective. Then $g(x) \in A' \iff x \in A$. So $A <_T A'$.
3. If $f$ reduces $B$ to $A'$, then $x \in B$ exactly when the program of part 1 halts on $f(x)$. Conversely, let $B = W^A_c$. By the s-m-n theorem and padding there is an injective computable $f$ such that $\varphi^A_{f(x)}(y) \simeq \varphi^A_c(x)$ for all $y$: the program $f(x)$ ignores its input. Then $f(x) \in A' \iff \varphi^A_{f(x)}(f(x)) \downarrow \iff x \in B$.
:::

Part 3 with $A = \emptyset$ says again that $K$ is $\Sigma_1$-complete, via @prop:ahier-empty-jump.

::: proposition prop:ahier-jump-monotone (The jump is monotone) {lean="none: the proof needs a universal oracle machine, which this library has not stated yet"}
If $A \le_T B$, then $A' \le_1 B'$. So $A \equiv_T B$ implies $A' \equiv_T B'$.
:::

::: proof
$A'$ is c.e. in $A$ by part 1 of @thm:ahier-jump, so it is c.e. in $B$ by part 3 of @prop:ahier-preorder. Part 3 of @thm:ahier-jump gives $A' \le_1 B'$.
:::

So $\emptyset <_T \emptyset' <_T \emptyset'' <_T \cdots$, and the next section places these jumps in the hierarchy.

::: check chk:ahier-jump
1. Is $\emptyset'$ c.e.? Is $\emptyset''$ c.e.?
2. If $A$ is decidable, what is $A'$ up to $\equiv_T$?
3. Does $A \le_m B$ imply $A' \le_m B'$?
:::
