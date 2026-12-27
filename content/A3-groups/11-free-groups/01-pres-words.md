---
title: Words
---

In a group, the product $a b a^{-1} a b^{-1} b^{-1} b a$ equals $a^2$, whatever $a$ and $b$ are: cancel $a^{-1} a$, then $b b^{-1}$, then $b^{-1} b$. You can also cancel in another order, and @fig:pres-reduction shows two orders that end at the same word $a a$. This section proves that the end result never depends on the order. That fact is what makes the free group possible.

::: figure fig:pres-reduction {fig=a3-pres-reduction width=0.95}
The word $a b a^{-1} a b^{-1} b^{-1} b a$ reduced in two orders. (a) Each step cancels the first pair of a letter and its inverse. (b) Each step cancels the last pair. Both orders end at $a a$.
:::

## Letters and words

We work with formal symbols, not with elements of a group. Let $S$ be a set. For each $s \in S$ take a new symbol $s^{-1}$, and let $S^{-1}$ be the set of these symbols. A letter is an element of $S \cup S^{-1}$. For a letter $x$ we write $x^{-1}$ for its partner: the partner of $s$ is $s^{-1}$, and the partner of $s^{-1}$ is $s$.

::: definition def:pres-word (Word)
Let $S$ be a set. A word in $S$ is a finite sequence $x_1 x_2 \cdots x_n$ of letters from $S \cup S^{-1}$. The number $n$ is its length. The word of length 0 is the empty word, written $1$. The product of two words is the word obtained by writing one after the other.
:::

::: lean def:pres-word
:::

So $a b^{-1} a$ and $a a b^{-1}$ are different words of length 3, and the product of $a b$ and $b^{-1} a$ is $a b b^{-1} a$. We write $a^3$ for $a a a$ and $a^{-2}$ for $a^{-1} a^{-1}$. The inverse of the word $w = x_1 \cdots x_n$ is the word $w^{-1} = x_n^{-1} \cdots x_1^{-1}$.

## Reduction

::: definition def:pres-reduced (Reduced word)
A word is a **reduced word** when no letter in it stands next to its partner, that is, when it contains no $x x^{-1}$. An elementary reduction deletes one such pair $x x^{-1}$ from a word. A reduced form of a word $w$ is a reduced word that you reach from $w$ by elementary reductions.
:::

::: lean def:pres-reduced
:::

Each elementary reduction shortens a word by 2, so after at most $n/2$ steps you reach a reduced word. Different choices of pairs give different paths, as in @fig:pres-reduction. The theorem says that all paths end at the same place.

::: theorem thm:pres-reduced-unique (One reduced form)
Every word has exactly one reduced form.
:::

::: proof
Let $R$ be the set of reduced words. For each letter $x$ define a map $L_x : R \to R$ by
$$ L_x(w) = \begin{cases} x w & \text{if } w \text{ does not start with } x^{-1}, \\ w' & \text{if } w = x^{-1} w' . \end{cases} $$
In the first case $x w$ is reduced, since $w$ is reduced and its first letter is not $x^{-1}$. In the second case $w'$ is reduced, as a part of $w$. So $L_x$ maps $R$ to $R$.

The maps $L_x$ and $L_{x^{-1}}$ are inverse to each other. Take $w \in R$. If $w$ starts with $x^{-1}$, write $w = x^{-1} w'$. Then $L_x(w) = w'$, and $w'$ does not start with $x$, since $w$ is reduced. So $L_{x^{-1}}(w') = x^{-1} w' = w$. If $w$ does not start with $x^{-1}$, then $L_x(w) = x w$ starts with $x$, and $L_{x^{-1}}(x w) = w$. This shows $L_{x^{-1}} \circ L_x = \mathrm{id}$, and the same argument with $x^{-1}$ in place of $x$ gives $L_x \circ L_{x^{-1}} = \mathrm{id}$.

For a word $w = x_1 \cdots x_n$ put $L_w = L_{x_1} \circ \cdots \circ L_{x_n}$, with $L_1 = \mathrm{id}$. An elementary reduction deletes some $x x^{-1}$, and $L_x \circ L_{x^{-1}} = \mathrm{id}$, so it does not change $L_w$. Hence $L_w = L_r$ for every reduced form $r$ of $w$.

Finally $L_r(1) = r$ for a reduced word $r = y_1 \cdots y_m$. Indeed, apply the maps from the right. $L_{y_m}(1) = y_m$. If $L_{y_{k+1}} \circ \cdots \circ L_{y_m}(1) = y_{k+1} \cdots y_m$, then $y_{k+1} \neq y_k^{-1}$ because $r$ is reduced, so $L_{y_k}$ puts $y_k$ in front. So every reduced form $r$ of $w$ equals $L_w(1)$, and $w$ has only one reduced form.
:::

::: lean thm:pres-reduced-unique
:::

We write $\operatorname{red}(w)$ for the reduced form of $w$. Two consequences follow at once. If $w$ reduces to $w'$ by elementary reductions, then $\operatorname{red}(w) = \operatorname{red}(w')$. And $\operatorname{red}(u v) = \operatorname{red}(\operatorname{red}(u) \operatorname{red}(v))$, since you may first reduce the two halves and then go on.

## Reduction with a stack

You do not need to search for pairs. Read the word from left to right and keep the letters read so far on a stack.

::: algorithm alg:pres-reduce (Free reduction)
Input: a word $w = x_1 \cdots x_n$. Output: $\operatorname{red}(w)$.

1. Start with an empty stack.
2. For $i = 1, \dots, n$: if the top of the stack is $x_i^{-1}$, remove it. Otherwise put $x_i$ on top.
3. Return the stack, read from bottom to top.
:::

The stack is a reduced word at every step: a new letter goes on top only when it is not the partner of the old top. Each removal is an elementary reduction of the word "stack, then the unread letters". So the output is a reduced form of $w$, and by @thm:pres-reduced-unique it is the reduced form. The algorithm takes $n$ steps. The package `toddcoxeter` writes a letter as a nonzero integer, with $-x$ for the partner of $x$.

```go file=examples/A3/toddcoxeter/toddcoxeter.go region=reduce
var stack Word
for _, x := range w {
    if n := len(stack); n > 0 && stack[n-1] == -x {
        stack = stack[:n-1] // x cancels the letter on top
    } else {
        stack = append(stack, x)
    }
}
return stack
```

On the word of @fig:pres-reduction the stack grows to $a b a^{-1}$, shrinks to $a b$ and then to $a$, grows to $a b^{-1}$, shrinks to $a$ again, and ends as $a a$.

::: check chk:pres-words
1. Reduce $a b b^{-1} a^{-1} b$ and $a^{-1} b a b^{-1} b a^{-1}$.
2. Show that a word and its inverse have reduced forms that are inverse to each other.
3. How many reduced words of length 2 are there in the letters $a, a^{-1}, b, b^{-1}$?
:::
