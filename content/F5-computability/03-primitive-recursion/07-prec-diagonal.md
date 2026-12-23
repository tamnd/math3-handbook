---
title: "A diagonal argument"
---

The Ackermann-Péter function escapes the primitive recursive functions by growth. There is a second way out, which needs no inequalities at all: number the terms, and change the diagonal. This argument is short, and it returns in every later chapter of the volume.

## Numbering the terms

A term is a finite tree, so it can be coded by a number with the codes of sequences of @prop:prec-coding. Let $[t]$ be the code of the term $t$:

- $[\operatorname{zero}] = \operatorname{code}(0)$ and $[\operatorname{succ}] = \operatorname{code}(1)$;
- $[\operatorname{proj}^k_i] = \operatorname{code}(2, k, i)$;
- $[g \circ (f_1, \dots, f_l)] = \operatorname{code}(3, [g], [f_1], \dots, [f_l])$;
- $[\operatorname{Rec}(f, g)] = \operatorname{code}(4, [f], [g])$ and $[\operatorname{Rec}(a, g)] = \operatorname{code}(5, a, [g])$.

Different terms get different codes, since a code determines its entries. Not every number is the code of a term: $0$ codes the empty sequence, $\operatorname{code}(2, 1, 3)$ would be a projection $\operatorname{proj}^1_3$ that does not exist, and $\operatorname{code}(4, [\operatorname{zero}], [\operatorname{zero}])$ has a step of the wrong arity. Whether a number $e$ codes a term, and the arity of that term, can be decided by decoding $e$ and checking its parts, as the Go function `Decode` does. Each entry of a code is smaller than the code, so the check calls itself only on smaller numbers and ends. The first codes of terms of arity $1$ are
$$ [\operatorname{zero}] = 1, \quad [\operatorname{succ}] = 2, \quad [\operatorname{proj}^1_1] = 76, \quad [\operatorname{zero} \circ \operatorname{zero}] = 88, $$
followed by $150$, $297$ and $462$ for $\operatorname{succ} \circ \operatorname{zero}$, $\operatorname{zero} \circ \operatorname{succ}$ and $\operatorname{succ} \circ \operatorname{succ}$. The eighth is $\operatorname{proj}^1_1 \circ \operatorname{zero}$, with the code $4\,769\,413$. The codes grow fast with the depth of a term: the term $\operatorname{add}$ of @prop:prec-arithmetic has a code of $196$ digits.

Let $f_0, f_1, f_2, \dots$ be the terms of arity $1$ in the order of their codes, and write $f_e$ also for the function of the term. Every unary primitive recursive function is $f_e$ for some $e$, in fact for infinitely many $e$. It has a term $t$ of arity $1$ by @def:prec-primitive-recursive, and $\operatorname{proj}^1_1 \circ t$, $\operatorname{proj}^1_1 \circ (\operatorname{proj}^1_1 \circ t)$, $\dots$ are other terms for the same function.

::: theorem thm:prec-diagonal (Diagonal function) {lean="none: the statement uses a numbering of the primitive recursive definitions, which Mathlib does not have"}
The function $d(e) = f_e(e) + 1$ is total and computable, and it is not primitive recursive.
:::

::: proof
*Not primitive recursive.* If $d$ were primitive recursive, then $d = f_e$ for some $e$. At the argument $e$ this gives $f_e(e) + 1 = d(e) = f_e(e)$, which is false.

*Total and computable.* To compute $d(e)$, first find the code of $f_e$: decode $c = 0, 1, 2, \dots$ in turn and count those that code terms of arity $1$, until the count reaches $e + 1$. The search ends, since $\operatorname{succ}, \operatorname{succ} \circ \operatorname{succ}, \dots$ are infinitely many terms of arity $1$. Then evaluate the term at $e$ by @alg:prec-eval, and add $1$. Each step is computable: decoding uses the functions of @prop:prec-coding, and the evaluation of a coded term at a coded list of arguments is a recursion over the subterms. As in the proof of @prop:prec-ackermann-computable, a macro program can run this recursion with a stack of pending tasks kept in one register as a code. Each task is a code of a subterm with its arguments, and the evaluation ends because each term is a finite tree and each recursion counts $y$ up to a fixed bound. So $d$ is computable, and it is defined at every $e$.
:::

@fig:prec-diagonal shows the first seven rows. The values in each row are those of a function in the list, and $d$ disagrees with row $e$ in the column $e$.

::: figure fig:prec-diagonal {fig=f5-prec-diagonal width=1.0}
The table $f_e(x)$ for the first seven terms of arity $1$ in the order of their codes, and $x = 0, \dots, 6$. The diagonal cells are tinted, with the values $0, 2, 2, 0, 1, 0, 8$. The last row is $d(x) = f_x(x) + 1$, that is $1, 3, 3, 1, 2, 1, 9$, and it differs from each row $e$ in the column $e$. The full table has a row for every unary primitive recursive function, and $d$ is in none of them.
:::

The test `TestDiagonal` of the Go package decodes the numbers in order, checks that $d(e) \ne f_e(e)$ and logs the values for $x \le 3$; the figure program computes the columns $x = 4, 5, 6$.

## What the argument shows

The proof used two things about the list $f_0, f_1, \dots$: each $f_e$ is total, and the function $(e, x) \mapsto f_e(x)$ is computable. Any list with these two properties can be diagonalized in the same way. So:

1. *No computable list of total functions contains every total computable function.* If $(e, x) \mapsto g_e(x)$ is total and computable, then $x \mapsto g_x(x) + 1$ is total and computable and differs from every $g_e$.
2. *The evaluator is not primitive recursive.* The function $E(e, x) = f_e(x)$ is total and computable. If it were primitive recursive, so would be $d(x) = \operatorname{succ}(E(x, x))$.

Point 2 is a second proof that the primitive recursive functions are not all the total computable functions. The proof by @thm:prec-ackermann-not-pr says more about where the gap is: it is a matter of growth, and a single nested recursion closes it for $A$. Point 1 says that no closing of gaps will finish the job. Add $A$ to the initial functions, and the diagonal argument applies to the larger class. Add any computable list of total functions, and it applies again.

The way out is to give up totality. Register programs can be listed by their codes, and a universal program can run the $e$-th program on $x$. For that list the diagonal argument gives no contradiction. The program that on the input $x$ runs the $x$-th program on $x$ and adds $1$ is itself in the list, say as number $e$. On the input $e$ it runs itself on $e$, and the only way out is that it runs forever: then neither side of the equation is defined, and there is nothing to compare. Chapter 4 adds an unbounded search $\mu$ to the rules, and the functions it gives are partial. Chapter 6 shows that whether a program halts cannot be decided, which is the price of the list being complete.

::: check chk:prec-diagonal
1. Check that $[\operatorname{proj}^1_1] = \operatorname{code}(2, 1, 1) = 76$, with $\operatorname{cons}(a, z) = 1 + \pi(a, z)$ and @eq:rgm-pairing.
2. Compute $d(7)$, with $f_7 = \operatorname{proj}^1_1 \circ \operatorname{zero}$.
3. The function $A(n, n)$ is total and computable. Why does the argument of @thm:prec-diagonal not show that it differs from every total computable function?
:::
