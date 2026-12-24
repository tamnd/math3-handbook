---
title: Computing
---

What does the order $<_{\mathbf{L}}$ look like at its start? The first stages of $\mathbf{L}$ are finite, so a program can write the order down. It can also show why the guessing of @sec:gchl-diamond is impossible in finitely many steps.

## The first 65536 sets

For finite $n$ we have $L_n = V_n$ (@prop:cstr-levels). So $L_4$ has 16 elements and $L_5$ has $2^{16} = 65536$. We represent a set by its Ackermann code $\#x$, as in Section 1.9. The codes $0, \dots, 15$ are the elements of $L_4$.

A direct use of @def:gchl-order would need all codes of formulas, and most of them are huge numbers. The method works for every list of formulas that is long enough to define all new sets. So we fix a short list. Let $E_k$ be the formula
$$ x_0 = x_1 \ \vee \ x_0 = x_2 \ \vee \ \dots \ \vee \ x_0 = x_k , $$ {#eq:gchl-list}
and let $E_0$ be a false formula. The *short list* is $E_0, E_1, E_2, \dots$ Over a finite stage it defines every subset: a set with $k$ elements is defined by $E_k$, with its elements as the parameters. So for a stage with $m$ elements the finite list $E_0, \dots, E_m$ is enough.

::: algorithm alg:gchl-order (The next stage in its order)
Input: the elements of $L_n$ in their order, and a finite list of formulas that defines each subset of $L_n$. Output: the elements of $L_{n+1}$ in their order.

1. Start the output with the elements of $L_n$ in their order.
2. For each formula $\varphi$ in the list, in the order of the list:
   1. For each sequence $a$ of parameters from $L_n$, in the order of sequences, let $x = D(L_n, \varphi, a)$. If $x$ is not in the output yet, put it at the end of the output.
3. Stop.
:::

The algorithm is correct: the set $x$ enters the output at the first pair $(\varphi, a)$ that defines it. In the program, `Define` computes $D(L_n, \varphi, a)$ as a code.

```go file=examples/F9/diamond/diamond.go region=next
next := append([]uint64{}, stage...)
seen := map[uint64]bool{}
for _, x := range stage {
    seen[x] = true
}
for _, f := range list {
    sequences(stage, f.Params, f.Sorted, func(a []uint64) {
        if x := Define(stage, f, a); !seen[x] {
            seen[x] = true
            next = append(next, x) // f and a are the first name of x
        }
    })
}
return next
```

For the formula $E_k$ the program goes only through the strictly increasing sequences. The first name of a set with $k$ elements is the list of its elements in increasing order. A sequence with a repetition gives a smaller set, which has an earlier formula. So there are $2^{16}$ sequences in total for the step from $L_4$ to $L_5$, and not $16^{16}$ for one formula.

::: example ex:gchl-first-sets (The first 16 sets)
With the short list the order of $L_4$ is, by codes,
$$ 0, 1, 2, 3 \ | \ 4, 8 \ | \ 5, 9, 6, 10, 12 \ | \ 7, 11, 13, 14 \ | \ 15 . $$
The first four are the elements of $L_3$. After them come the new sets with one element, then the new ones with two, three and four elements. The set with code 9 comes before the set with code 6. Indeed, $9 = 1 + 8$ is the code of the set with the elements $0$ and $2$, and $6 = 2 + 4$ is the code of the set with the elements $1$ and $\{1\}$. The first parameter decides, and $0 <_{\mathbf{L}} 1$.

*Another list.* Put the formula $x_0 \notin x_1$ in front of the short list, and call the result the *long list*. Now the complement of each old set is defined by the first formula. The order of $L_4$ becomes
$$ 0, 1 \ | \ 3, 2 \ | \ 15, 14, 12, 13 \ | \ 8, 4, 9, 5, 10, 6, 11, 7 . $$
Already in $L_3$ the sets $\{1\}$ (code 2) and $2 = \{0, 1\}$ (code 3) have changed their places.
:::

This table gives the places of five sets among the first 65536, if we count from 0:

| Set | Code | Place, short list | Place, long list |
| --- | --- | --- | --- |
| $2$ | 3 | 3 | 2 |
| $3$ | 11 | 12 | 14 |
| $V_3$ | 15 | 15 | 4 |
| $4$ | 2059 | 718 | 724 |
| $V_4$ | 65535 | 65535 | 16 |

So *the order depends on the list of formulas*, and even on their order in the list. The stages do not. In both orders the first 16 places belong to $L_4$. A theorem about $<_{\mathbf{L}}$ uses only what is true for each list that an absolute formula defines: it is a well-order, the stages are initial segments, and the order is absolute.

At the stage $\omega$ the short list is not enough. It defines only the finite sets, and $L_{\omega + 1}$ contains the set of the even numbers too. From there on we need all formulas.

## A guessing game with an end

We play the game of @sec:gchl-diamond with finite numbers. A set $A \subseteq \{0, \dots, n - 1\}$ is shown from below. At each place $k = 1, \dots, n$ we have one guess $A_k \subseteq \{0, \dots, k - 1\}$ for the set $A \cap k$, where $k = \{0, \dots, k - 1\}$. The guesses are fixed in advance. Can each $A$ be caught at least once?

::: proposition prop:gchl-finite-game (In the finite game some set escapes)
Let $n \ge 1$, and let $A_k \subseteq k$ for $k = 1, \dots, n$. Then the set
$$ A = \{k - 1 : 1 \le k \le n, \ k - 1 \notin A_k\} $$ {#eq:gchl-diagonal}
satisfies $A \cap k \ne A_k$ for each $k = 1, \dots, n$.
:::

::: proof
The number $k - 1$ is in $A$ exactly if it is not in $A_k$. As $k - 1 < k$, the sets $A \cap k$ and $A_k$ differ at $k - 1$.
:::

This is the diagonal argument of Cantor. In the program it is one loop:

```go file=examples/F9/diamond/diamond.go region=evader
var a uint64
for k := 1; k < len(guess); k++ {
    if !hfset.In(uint64(k-1), guess[k]) {
        a |= 1 << (k - 1) // k-1 is not in the guess at k, so it goes into A
    }
}
return a
```

How many sets escape? It depends on the guesses. If we guess the even numbers below $k$ at each $k$, then exactly the sets without $0$ are caught at no place, and there are $2^{n-1}$ of them. This is 32768 for $n = 16$. If we guess $A_k = \{k - 1\}$, then $A$ is caught at $k$ exactly if $k - 1$ is the least element of $A$. So only the empty set escapes. By the proposition no list does better.

Why does the same argument not refute $\Diamond$? The set $A$ escapes the guess at $k$ with the question "is $k - 1$ in $A$?", and this question belongs to $k$ only. On $\omega_1$ there is such a question for each successor ordinal $\alpha + 1$: "is $\alpha$ in $A$?" So for each sequence of guesses there is a set that is caught at no successor ordinal. At a limit ordinal $\alpha$ no question is left. The set $A \cap \alpha$ is known when the questions below $\alpha$ are answered. This is the reason why the proof of @thm:gchl-diamond looks at limit ordinals only.

The finite game shows this idea and nothing more. It proves nothing about $\Diamond$. In fact, the finite game is the same in all models of ZFC, and $\Diamond$ is true in some of them and false in others, if ZFC is consistent.

::: check chk:gchl-computing
1. In the order of the short list, which set comes directly after the 16 elements of $L_4$?
2. Which set does $E_2$ define over $L_3$ with the parameters $(1, 1)$? Why does the program not need this sequence?
3. Give the set $A$ of @eq:gchl-diagonal for $n = 4$ and the guesses $A_k = \{k - 1\}$.
4. Suppose that we may write two guesses at each place $k$. For which $n$ can we catch each set?
:::
