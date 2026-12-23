---
title: "Primitive recursion"
---

F1 defined sequences by a start value and a rule that gives each value from the one before (@prop:recursion-unique). Primitive recursion is that definition with a parameter $x$ carried along, and with a start and a rule taken from the class.

::: definition def:prec-primitive-recursion (Primitive recursion)
Let $k \ge 1$, $f \colon \mathbb{N}^k \to \mathbb{N}$ and $g \colon \mathbb{N}^{k + 2} \to \mathbb{N}$. The function $h = \operatorname{Rec}(f, g) \colon \mathbb{N}^{k + 1} \to \mathbb{N}$ defined by **primitive recursion** from $f$ and $g$ is given by
$$ h(x, 0) = f(x), \qquad h(x, y + 1) = g(x, y, h(x, y)). $$ {#eq:prec-schema}
For a number $a$ and $g \colon \mathbb{N}^2 \to \mathbb{N}$, the function $h = \operatorname{Rec}(a, g) \colon \mathbb{N} \to \mathbb{N}$ is given by $h(0) = a$ and $h(y + 1) = g(y, h(y))$.
:::

::: lean def:prec-primitive-recursion
:::

For each fixed $x$, the sequence $y \mapsto h(x, y)$ is defined by a start value and a rule, so @prop:recursion-unique shows that at most one function satisfies @eq:prec-schema. One function does: compute $h(x, 0)$, then $h(x, 1)$, and so on up to $h(x, y)$, and take the last value as $h(x, y)$. This loop is the algorithm of the schema. @fig:prec-schema runs it for the multiplication defined below.

::: figure fig:prec-schema {fig=f5-prec-schema width=1.0}
The schema @eq:prec-schema as a loop, for $h = \operatorname{mult}$ and $x = 3$. The start $f(x) = 0$ gives $h(3, 0)$, and each arrow applies the step $g(x, y, \cdot)$ once, which adds $x$. After $y = 4$ arrows the loop holds $h(3, 4) = 12$. The number of arrows is the last argument, known before the loop starts.
:::

::: definition def:prec-primitive-recursive (Primitive recursive function)
The **primitive recursive functions** form the smallest class of functions that contains the initial functions of @def:prec-initial and is closed under composition and under primitive recursion in both forms of @def:prec-primitive-recursion.
:::

::: lean def:prec-primitive-recursive
:::

"Smallest" means: a function is primitive recursive exactly when a term built from $\operatorname{zero}$, $\operatorname{succ}$, the projections, composition and the two forms of $\operatorname{Rec}$ denotes it. The set of functions that terms denote contains the initial functions and is closed under the rules, and every class with these properties contains it. To prove that every primitive recursive function has a property, it suffices to show that the initial functions have it and that the rules keep it. This is *induction on terms*, and most proofs of this chapter use it.

## Arithmetic

::: proposition prop:prec-arithmetic (Arithmetic is primitive recursive)
The functions $x + y$, $x \cdot y$, $x^y$ with $x^0 = 1$, and $x!$ are primitive recursive. So are the predecessor $\operatorname{pred}(x) = x \mathbin{\dot -} 1$ and the truncated subtraction $x \mathbin{\dot -} y$, which is $x - y$ if $x \ge y$ and $0$ otherwise. So are the sign $\operatorname{sg}(x)$, which is $0$ for $x = 0$ and $1$ otherwise, and the functions $\overline{\operatorname{sg}}(x) = 1 \mathbin{\dot -} \operatorname{sg}(x)$, $|x - y|$, $\min(x, y)$ and $\max(x, y)$.
:::

::: proof
We give a recursion for each, with the step in terms of functions already treated. The projections that pick out the arguments are left implicit, as agreed in @sec:prec-initial.

- $\operatorname{add}(x, 0) = x$ and $\operatorname{add}(x, y + 1) = \operatorname{succ}(\operatorname{add}(x, y))$. As a term, $\operatorname{add} = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$.
- $\operatorname{mult}(x, 0) = 0$ and $\operatorname{mult}(x, y + 1) = \operatorname{add}(\operatorname{mult}(x, y), x)$, so $\operatorname{mult} = \operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$.
- $\operatorname{pow}(x, 0) = 1$ and $\operatorname{pow}(x, y + 1) = \operatorname{mult}(\operatorname{pow}(x, y), x)$.
- $0! = 1$ and $(y + 1)! = \operatorname{mult}(y + 1, y!)$, so $y \mapsto y! = \operatorname{Rec}(1, \operatorname{mult} \circ (\operatorname{succ} \circ \operatorname{proj}^2_1, \operatorname{proj}^2_2))$.
- $\operatorname{pred}(0) = 0$ and $\operatorname{pred}(y + 1) = y$, so $\operatorname{pred} = \operatorname{Rec}(0, \operatorname{proj}^2_1)$.
- $x \mathbin{\dot -} 0 = x$ and $x \mathbin{\dot -} (y + 1) = \operatorname{pred}(x \mathbin{\dot -} y)$.
- $\operatorname{sg}(0) = 0$ and $\operatorname{sg}(y + 1) = 1$, a recursion whose step is the constant $1$. Then $\overline{\operatorname{sg}}(x) = 1 \mathbin{\dot -} \operatorname{sg}(x)$ is a composition.
- $|x - y| = (x \mathbin{\dot -} y) + (y \mathbin{\dot -} x)$, $\min(x, y) = x \mathbin{\dot -} (x \mathbin{\dot -} y)$ and $\max(x, y) = x + (y \mathbin{\dot -} x)$ are compositions.

Each equation holds by the definition of the function on the left, for instance $x \mathbin{\dot -} (y + 1) = (x \mathbin{\dot -} y) \mathbin{\dot -} 1$. By @prop:recursion-unique the recursion defines that function.
:::

::: lean prop:prec-arithmetic
:::

A term is a tree, and @fig:prec-tree draws the term for $\operatorname{mult}$. Its inner nodes are the rules, and its leaves are initial functions. The same function has other terms; for instance $\operatorname{mult} \circ (\operatorname{proj}^2_2, \operatorname{proj}^2_1)$ also denotes $x \cdot y$, by the commutative law, but it computes it in another way.

::: figure fig:prec-tree {fig=f5-prec-tree width=1.0}
The term $\operatorname{mult} = \operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$ as a tree, with the arity of each rule node in brackets. The subtree $\operatorname{add} = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$ has $5$ nodes and the whole tree has $10$. A composition node lists $g$ first and then $f_1, \dots, f_l$.
:::

## Evaluation

A term is a program, and its evaluation is a recursive walk over the tree.

::: algorithm alg:prec-eval (Evaluate a term)
Input: a well-formed term $t$ of arity $k$, and $x \in \mathbb{N}^k$. Output: the value $t(x)$.

1. if $t = \operatorname{zero}$, return $0$; if $t = \operatorname{succ}$, return $x_1 + 1$; if $t = \operatorname{proj}^k_i$, return $x_i$
2. if $t = g \circ (f_1, \dots, f_l)$: for $j = 1, \dots, l$ let $y_j \leftarrow \operatorname{Eval}(f_j, x)$; return $\operatorname{Eval}(g, y_1, \dots, y_l)$
3. if $t = \operatorname{Rec}(f, g)$ and $x = (x', y)$: let $v \leftarrow \operatorname{Eval}(f, x')$; for $i = 0, 1, \dots, y - 1$ let $v \leftarrow \operatorname{Eval}(g, x', i, v)$; return $v$
4. if $t = \operatorname{Rec}(a, g)$ and $x = (y)$: let $v \leftarrow a$; for $i = 0, 1, \dots, y - 1$ let $v \leftarrow \operatorname{Eval}(g, i, v)$; return $v$
:::

The method `Eval` of the package carries this out. It counts its own calls, one for each node that it visits, so that the cost of a term can be measured:

```go file=examples/F5/prec/prec.go region=eval
// Eval returns t(x) and adds to *calls the number of applications of
// initial functions and of rules that the evaluation makes, one for each
// call of eval. The recursion runs as a loop that counts y up from 0.
func (t *Term) Eval(calls *int, x ...int) int {
    *calls++
    switch t.Kind {
    case KZero:
        return 0
    case KSucc:
        return x[0] + 1
    case KProj:
        return x[t.I-1]
    case KComp:
        ys := make([]int, len(t.Sub)-1)
        for j, f := range t.Sub[1:] {
            ys[j] = f.Eval(calls, x...)
        }
        return t.Sub[0].Eval(calls, ys...)
    case KRec:
        k := len(x) - 1
        h := t.Sub[0].Eval(calls, x[:k]...)
        for y := 0; y < x[k]; y++ {
            h = t.Sub[1].Eval(calls, append(append([]int{}, x[:k]...), y, h)...)
        }
        return h
    default: // KRec0
        h := t.A
        for y := 0; y < x[0]; y++ {
            h = t.Sub[0].Eval(calls, y, h)
        }
        return h
    }
}
```

On $\operatorname{add}(x, y)$ the walk makes $3y + 2$ calls: one for the root, one for $\operatorname{proj}^1_1$, and three for each pass of the loop, for the composition, the projection and the successor. On $\operatorname{mult}(x, y)$ it makes $2 + y(3x + 5)$ calls, since pass $i$ costs three calls and then an addition with the last argument $x$. So $\operatorname{mult}(3, 4)$ takes $58$ calls and $\operatorname{mult}(2, 3)$ takes $35$. The factorial $4! = 24$ takes $178$ calls. The terms of this section compute by counting in units, as register programs do, and the costs grow with the values.

::: theorem thm:prec-computable (Primitive recursive functions are computable) {lean="none: the proof needs register programs for the basic functions and the rules, which this library has not stated yet"}
Every primitive recursive function is total and computable by a register program.
:::

::: proof
By induction on terms. The initial functions are total, and each is computed by a short register program. The program for $\operatorname{zero}$ halts at once, one for $\operatorname{succ}$ moves $R_1$ into $R_0$ and adds $1$, and one for $\operatorname{proj}^k_i$ moves $R_i$ into $R_0$.

A composition $g \circ (f_1, \dots, f_l)$ of total computable functions is total, and it is computable by @prop:rgm-macro.

Let $h = \operatorname{Rec}(f, g)$ with $f$ and $g$ total and computed by programs $F$ and $G$. The function $h$ is total: for each $x$, induction on $y$ shows that $h(x, y)$ is defined. Take three fresh registers $c$, $d$ and $e$. The macro program first sets $R_c \leftarrow F(R_1, \dots, R_k)$, $R_d \leftarrow 0$ and $R_e \leftarrow R_{k + 1}$. Then it runs a loop: if $R_e = 0$, leave the loop; otherwise subtract $1$ from $R_e$, set $R_c \leftarrow G(R_1, \dots, R_k, R_d, R_c)$, add $1$ to $R_d$, and go back. After the loop it sets $R_0 \leftarrow R_c$ and halts. The test and the subtraction are one instruction $\mathrm{dec}(e, \cdot)$. By induction on the passes, after pass $i$ the register $R_c$ holds $h(x, i)$ and $R_d$ holds $i$, and the loop makes $y$ passes. So the program halts with $h(x, y)$ in $R_0$, and @prop:rgm-macro turns it into a register program. The form $\operatorname{Rec}(a, g)$ is the same with $R_c \leftarrow a$ at the start.
:::

Every primitive recursive function is total because the number of passes of the loop of a recursion is known when it starts. This is the property that the register programs of Chapter 1 lack: a loop with $\mathrm{dec}$ and a jump may run for ever.

::: check chk:prec-recursion
1. Write $\operatorname{pow}$ as a term, in the style of the term for $\operatorname{mult}$.
2. Let $h = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{mult} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_3))$. Compute $h(2, 0)$, $h(2, 1)$, $h(2, 2)$ and $h(2, 3)$, and give a formula for $h(x, y)$.
3. How many calls does @alg:prec-eval make on $\operatorname{add}(5, 4)$, and on $\operatorname{add}(4, 5)$?
:::
