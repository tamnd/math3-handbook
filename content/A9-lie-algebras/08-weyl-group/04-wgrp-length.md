---
title: Length
---

An element of $W$ is a product of simple reflections in many ways. How short can such a product be, and how do we see this without a search?

## Words

A word is a finite sequence $(i_1, \dots, i_k)$ of indices from $1$ to $\ell$. Its product is $s_{i_1}s_{i_2}\cdots s_{i_k}$, and on a vector its last letter $s_{i_k}$ acts first. By @thm:wgrp-generated every $w \in W$ is the product of a word.

::: definition def:wgrp-length (Length)
The **length in the Weyl group** of $w \in W$ is the smallest $k$ such that $w$ is a product of $k$ simple reflections. We write $\ell(w)$. A shortest word of $w$ is a word with $\ell(w)$ letters and the product $w$.
:::

::: lean def:wgrp-length
:::

The length depends on the base. We have $\ell(w) = 0$ only for $w = e$, and $\ell(w) = 1$ exactly for the simple reflections. The word in the opposite order gives $w^{-1}$, so $\ell(w^{-1}) = \ell(w)$.

Each reflection has the determinant $-1$. So $\det w = (-1)^k$ for every word of $w$ with $k$ letters, and the lengths of all words of $w$ have the same parity. Multiplication by one simple reflection changes $\ell$ by at most $1$ and changes the parity. So $\ell(ws_i)$ is $\ell(w) + 1$ or $\ell(w) - 1$.

The length is a distance in a [[cayley-graph|Cayley graph]] (@def:cos-cayley-graph). Draw a vertex for each element of $W$, and a line between $w$ and $ws_i$ for each $i$. Then $\ell(w)$ is the smallest number of lines from $e$ to $w$ (@fig:wgrp-cayley-a2).

::: figure fig:wgrp-cayley-a2 {fig=a9-wgrp-cayley-a2 width=0.5}
The Cayley graph of $W(A_2)$ is a hexagon. A thick solid line joins $w$ and $ws_1$, and a thin dashed line joins $w$ and $ws_2$. The elements at the distances $0$, $1$, $2$, $3$ from $e$ number $1$, $2$, $2$, $1$.
:::

## Roots that become negative

For $w \in W$ let
$$ \operatorname{Inv}(w) = \{\beta \in \Phi^+ : w\beta \in \Phi^-\} , \qquad n(w) = \lvert\operatorname{Inv}(w)\rvert . $$ {#eq:wgrp-inversions}
For example $\operatorname{Inv}(s_i) = \{\alpha_i\}$, by @lem:wgrp-simple-permutes. @fig:wgrp-inversions shows a set with two elements.

::: figure fig:wgrp-inversions {fig=a9-wgrp-inversions width=1}
(a) The positive roots of $A_2$. (b) Their images under $w = s_1s_2$. The two roots drawn thick, $\alpha_2$ and $\alpha_1 + \alpha_2$, go to $-\alpha_1 - \alpha_2$ and $-\alpha_1$, so they form $\operatorname{Inv}(w)$. The third root $\alpha_1$ goes to $\alpha_2$. The dashed line separates the positive roots from the negative ones.
:::

What happens when we multiply $w$ on the right by $s_i$? The map $s_i$ permutes the positive roots $\beta \neq \alpha_i$. For such a root $ws_i(\beta) = w(s_i\beta)$, so $\beta \in \operatorname{Inv}(ws_i)$ exactly when $s_i\beta \in \operatorname{Inv}(w)$. And $ws_i(\alpha_i) = -w\alpha_i$, so $\alpha_i$ is in exactly one of the two sets. This gives
$$ n(ws_i) = \begin{cases} n(w) + 1 & \text{if } w\alpha_i \in \Phi^+ , \\ n(w) - 1 & \text{if } w\alpha_i \in \Phi^- . \end{cases} $$ {#eq:wgrp-step}
In the first case $\operatorname{Inv}(ws_i) = s_i\operatorname{Inv}(w) \cup \{\alpha_i\}$. Since $n(e) = 0$, a product of $k$ simple reflections has $n(w) \leq k$. So $n(w) \leq \ell(w)$.

## Deleting letters

::: lemma lem:wgrp-deletion (The deletion condition) {lean="none: Mathlib has Coxeter systems, but does not make the Weyl group of a root system one"}
Let $w = s_{i_1}s_{i_2}\cdots s_{i_k}$.

1. If $w\alpha_j \in \Phi^-$ for a simple root $\alpha_j$, then $ws_j$ is the product of the word $(i_1, \dots, i_k)$ with one letter omitted.
2. If $n(w) < k$, then $w$ is the product of the word $(i_1, \dots, i_k)$ with two letters omitted. In particular this holds if the word is not a shortest word of $w$.
:::

::: proof
1. Follow the root $\alpha_j$ through the word from right to left: put $\beta_k = \alpha_j$ and $\beta_{a-1} = s_{i_a}\beta_a$ for $a = k, \dots, 1$. Then $\beta_k$ is positive and $\beta_0 = w\alpha_j$ is negative. So there is $a$ such that $\beta_a$ is positive and $\beta_{a-1} = s_{i_a}\beta_a$ is negative. By @lem:wgrp-simple-permutes this happens only for $\beta_a = \alpha_{i_a}$. Let $u = s_{i_{a+1}}\cdots s_{i_k}$. Then $u\alpha_j = \beta_a = \alpha_{i_a}$, and part 3 of @prop:wgrp-finite gives $us_ju^{-1} = s_{i_a}$, so $s_{i_a}u = us_j$. So
$$ ws_j = s_{i_1}\cdots s_{i_{a-1}}\, s_{i_a}u\, s_j = s_{i_1}\cdots s_{i_{a-1}}\, us_js_j = s_{i_1}\cdots s_{i_{a-1}}\, s_{i_{a+1}}\cdots s_{i_k} , $$ {#eq:wgrp-exchange}
which is the word without its letter $i_a$.

2. Let $w_b = s_{i_1}\cdots s_{i_b}$ for $0 \leq b \leq k$. By @eq:wgrp-step the number $n(w_b)$ changes by $1$ at each step. It starts at $0$ and ends at $n(w) < k$, so it does not go up at every step. So there is $b$ with $w_{b-1}\alpha_{i_b} \in \Phi^-$. By part 1, $w_b = w_{b-1}s_{i_b}$ is the product of $(i_1, \dots, i_{b-1})$ with one letter omitted. Append $i_{b+1}, \dots, i_k$: the product is $w$, and two letters are missing. If the word is not a shortest word, then $n(w) \leq \ell(w) < k$.
:::

Part 1 is called the exchange property. We can write it as $w = s_{i_1}\cdots s_{i_{a-1}}s_{i_{a+1}}\cdots s_{i_k}s_j$. The new letter $j$ at the end replaces the letter $i_a$ in the word.

::: example ex:wgrp-shorten (Shortening a word)
In $A_2$ take the word $s_2s_1s_2s_1$. Follow $n$ with @eq:wgrp-step. We have $s_2(\alpha_1) = \alpha_1 + \alpha_2$ and $s_2s_1(\alpha_2) = s_2(\alpha_1 + \alpha_2) = \alpha_1$, so $n$ is $1$, $2$, $3$ after three letters. Then $s_2s_1s_2(\alpha_1) = s_2s_1(\alpha_1 + \alpha_2) = s_2(\alpha_2) = -\alpha_2$ is negative, so $b = 4$. We follow $\alpha_1$ from the right: $\alpha_1 \mapsto \alpha_1 + \alpha_2 \mapsto \alpha_2 \mapsto -\alpha_2$. The sign changes at the first letter of the word, so $a = 1$. We omit the first and the fourth letter and get $s_2s_1s_2s_1 = s_1s_2$.
:::

## The length formula

::: proposition prop:wgrp-length-inversions (Length and inversions) {lean="none: needs the Weyl group as a Coxeter system with its length, which Mathlib does not give for root systems"}
Let $w \in W$.

1. $\ell(w) = n(w)$: the length is the number of positive roots that $w$ sends to negative roots.
2. $\ell(ws_i) = \ell(w) + 1$ if $w\alpha_i$ is positive, and $\ell(ws_i) = \ell(w) - 1$ if $w\alpha_i$ is negative.
3. If $(i_1, \dots, i_k)$ is a shortest word of $w$, then $\operatorname{Inv}(w)$ consists of the $k$ roots $s_{i_k}s_{i_{k-1}}\cdots s_{i_{a+1}}(\alpha_{i_a})$ with $1 \leq a \leq k$.
:::

::: proof
1. We know that $n(w) \leq \ell(w)$. If $n(w) < \ell(w)$, then @lem:wgrp-deletion omits two letters from a shortest word of $w$ and leaves the product $w$. This is a contradiction.

2. This is part 1 with @eq:wgrp-step.

3. Let $w_b = s_{i_1}\cdots s_{i_b}$. Since $n(w) = k$, the number $n(w_b)$ goes up at each of the $k$ steps. So $\operatorname{Inv}(w_b) = s_{i_b}\operatorname{Inv}(w_{b-1}) \cup \{\alpha_{i_b}\}$ for $1 \leq b \leq k$. Induction on $b$ gives the list for $w_b$, and $b = k$ is the claim.
:::

So $\ell(w) \leq N$ for all $w$. To find a length we need no search.

::: algorithm alg:wgrp-length (The length of an element)
Input: a word with the product $w$, and the positive roots by their coefficients in $\Delta$. Output: $\ell(w)$.

1. For each positive root $\beta$ apply the letters of the word to $\beta$, the last letter first.
2. Return the number of the $\beta$ whose image has a negative coefficient.
:::

```go file=examples/A9/weyl/weyl.go region=length
for _, b := range pos {
    if Negative(Apply(a, word, b)) {
        n++
    }
}
```

In $A_n$ the formula is about permutations. The positive roots are $\varepsilon_i - \varepsilon_j$ with $i < j$, and $w(\varepsilon_i - \varepsilon_j) = \varepsilon_{w(i)} - \varepsilon_{w(j)}$. So $\ell(w)$ is the number of pairs $i < j$ with $w(i) > w(j)$, the inversions of the permutation. For the permutation $3142$ the pairs of values in the wrong order are $31$, $32$ and $42$, so the length is $3$.

@fig:wgrp-length-a3 shows the numbers $1, 3, 5, 6, 5, 3, 1$ of elements of each length in $W(A_3)$. To count them in another type, run @alg:wgrp-orbit from the point with $p_j = 1$ for all $j$. The next section shows that this orbit has one point for each element of $W$. The number of steps to the point $wv$ is $\ell(w)$.

::: figure fig:wgrp-length-a3 {fig=a9-wgrp-length-a3 width=1}
The $24$ elements of $W(A_3) = S_4$ in rows by length, each written as the list $w(1)w(2)w(3)w(4)$. The length is on the left, and the number of elements of this length is on the right. The $36$ lines join $w$ and $ws_i$, which exchanges two neighboring places of the list.
:::

::: check chk:wgrp-length
1. Find the length of $s_1s_2s_1s_2s_1$ in $W(B_2)$ and in $W(A_2)$.
2. The permutation $w = 4231$ is a transposition in $S_4$. What is its length?
3. Let $\ell(w) = 5$ and $w\alpha_1 \in \Phi^-$. What are $\ell(ws_1)$ and $\ell(w^{-1})$? Does $w$ have a shortest word that ends with $s_1$?
:::
