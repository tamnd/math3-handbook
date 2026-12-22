---
title: Functions, subsets and words
---

A lock on a bicycle has three wheels, each with the digits 0 to 9. A setting of the lock is a list of three digits, such as 0 4 7, and the product rule gives $10^3 = 1000$ settings. The digits may repeat and their order matters: 0 4 7 and 7 4 0 open different locks. Lists of this kind appear everywhere in counting, so they get a name.

::: definition def:word (Word)
Let $A$ be a finite set, the [alphabet]{.idx}, and let $k \ge 0$ be an integer. A **word** of length $k$ over $A$ is a list $(a_1, a_2, \dots, a_k)$ of elements of $A$, written $a_1a_2 \cdots a_k$. The set of these words is $A^k$. For $k = 0$ there is one word, the [empty word]{.idx}.
:::

::: lean def:word
:::

The settings of the lock are the words of length 3 over $\{0, 1, \dots, 9\}$. The [binary words]{.idx} of length 3 are the words over $\{0, 1\}$: 000, 001, 010, 011, 100, 101, 110, 111. A strand of DNA is a word over $\{\mathrm{A}, \mathrm{C}, \mathrm{G}, \mathrm{T}\}$. A non-example: the set $\{0, 4, 7\}$ is not a word, since it has no order, and $\{0, 4, 7\} = \{7, 4, 0\}$.

A word $a_1 \cdots a_k$ is the same thing as a function from $[k]$ to $A$, namely $i \mapsto a_i$, as F1 Chapter 5 reads a sequence. So counting words is a case of counting functions.

## Counting functions

@fig:function-arrows draws all the functions from $\{1, 2\}$ to $\{a, b, c\}$. Each one sends 1 somewhere and 2 somewhere. Write the function as the word $f(1)f(2)$. The nine words $aa, ab, \dots, cc$ are all the words of length 2 over $\{a, b, c\}$, and there are $3 \cdot 3 = 9$ of them.

::: figure fig:function-arrows {fig=d1-function-arrows width=0.95}
The nine functions from $\{1, 2\}$ to $\{a, b, c\}$, each named by its word $f(1)f(2)$. The element 1 has three places to go, and for each of them the element 2 has three places to go.
:::

::: theorem thm:count-functions (Counting functions)
Let $A$ and $B$ be finite sets with $\lvert A \rvert = m$ and $\lvert B \rvert = n$. The set $B^A$ of all functions from $A$ to $B$ has $n^m$ elements. In particular $\lvert A^k \rvert = \lvert A \rvert^k$.
:::

::: proof
List the elements of $A$ as $a_1, \dots, a_m$. A function $f \colon A \to B$ gives the list $(f(a_1), \dots, f(a_m))$, and each list $(b_1, \dots, b_m)$ of elements of $B$ comes from exactly one function, the one with $f(a_i) = b_i$. So $f \mapsto (f(a_1), \dots, f(a_m))$ is a bijection from $B^A$ to the set of lists of length $m$ over $B$. Each place of such a list has $n$ options, whatever the other places hold, so the product rule (@thm:product-rule) counts $n^m$ lists. @prop:cnt-same-size gives $\lvert B^A \rvert = n^m$. The words of length $k$ over $A$ are the functions from $[k]$ to $A$, so $\lvert A^k \rvert = \lvert A \rvert^k$.
:::

::: lean thm:count-functions
:::

The theorem explains the notation $B^A$: its size is $\lvert B \rvert^{\lvert A \rvert}$. Mind the direction: the base is the size of the target. A function from a set of 3 to a set of 4 makes 3 choices with 4 options each, so there are $4^3 = 64$ such functions, while there are $3^4 = 81$ functions in the other direction.

The small cases follow the same rule. If $A = \varnothing$ there is exactly one function from $A$ to $B$, the empty function, and $n^0 = 1$. If $A$ is not empty and $B = \varnothing$, there is no function, and $0^m = 0$ for $m \ge 1$. The case $A = B = \varnothing$ has one function, which is why counting takes $0^0 = 1$.

## Counting subsets

Each subset $S$ of a set $A$ answers one yes or no question for each element: is it in $S$? Write 1 for yes and 0 for no. For $A = [3]$, the subset $\{1, 3\}$ becomes the word 101, and the empty set becomes 000. @fig:subsets-bits lists all eight subsets of $[3]$ with their words.

::: figure fig:subsets-bits {fig=d1-subsets-bits width=0.7}
The eight subsets of $\{1, 2, 3\}$ and their binary words. Position $i$ of the word is 1, a filled cell, exactly when $i$ is in the subset. The rows follow the binary numbers 0 to 7 read from right to left, the order of @alg:enumerate-subsets.
:::

The rule "1 if in $S$, 0 if not" is the [indicator function]{.idx} of $S$, the function $\chi_S \colon A \to \{0, 1\}$ with $\chi_S(x) = 1$ for $x \in S$ and $\chi_S(x) = 0$ for $x \notin S$.

::: theorem thm:count-subsets (Counting subsets)
Let $A$ be a finite set with $n$ elements. Its [[power-set|power set]] $\mathcal{P}(A)$ has $2^n$ elements.
:::

::: proof
The map $S \mapsto \chi_S$ sends each subset of $A$ to a function from $A$ to $\{0, 1\}$. It is a bijection. Its inverse sends a function $g \colon A \to \{0, 1\}$ to the subset $\{x \in A : g(x) = 1\}$, and the two maps undo each other: the subset of $\chi_S$ is $S$, and the indicator of $\{x : g(x) = 1\}$ is $g$. By @thm:count-functions there are $2^n$ functions from $A$ to $\{0, 1\}$, so $\lvert \mathcal{P}(A) \rvert = 2^n$ by @prop:cnt-same-size.
:::

::: lean thm:count-subsets
:::

Conditions on the subsets often turn into fixed places of the word. The subsets of $[10]$ that contain 1 and do not contain 2 have the words that start with 10. The other 8 places are free, so there are $2^8 = 256$ such subsets.

## Listing them with a program

The proof of @thm:count-subsets is also a method to list the subsets. Run through the numbers 0 to $2^n - 1$ and read each one in binary: bit $i$ says whether the element $i + 1$ is in the subset.

::: algorithm alg:enumerate-subsets (All subsets of $[n]$)
1. for each integer $\mathit{mask}$ from 0 to $2^n - 1$:
2. $\quad S \gets \varnothing$
3. $\quad$ for $i$ from 0 to $n - 1$: if bit $i$ of $\mathit{mask}$ is 1, add $i + 1$ to $S$
4. $\quad$ output $S$
:::

::: lean alg:enumerate-subsets
:::

```go file=examples/D1/enumerate/enumerate.go region=subsets
for mask := 0; mask < 1<<n; mask++ {
    s := []int{}
    for i := 0; i < n; i++ {
        if mask&(1<<i) != 0 { // bit i stands for the element i + 1
            s = append(s, i+1)
        }
    }
    all = append(all, s)
}
```

For the words over an alphabet with $m$ letters, think of an odometer with $k$ wheels. Each step turns the last wheel by one letter. When a wheel passes its last letter it turns over to the first, and the wheel to its left moves on by one. The list ends when every wheel turns over at once.

::: algorithm alg:cnt-enumerate-words (All words of length $k$)
1. set each of the $k$ wheels to the first letter
2. repeat:
3. $\quad$ output the word on the wheels
4. $\quad$ from the right, turn each wheel that shows the last letter back to the first letter
5. $\quad$ if no wheel is left, stop; otherwise move the next wheel on by one letter
:::

::: lean alg:cnt-enumerate-words
:::

```go file=examples/D1/enumerate/enumerate.go region=words
for {
    for i, j := range idx {
        w[i] = alphabet[j]
    }
    all = append(all, string(w))
    i := k - 1
    for i >= 0 && idx[i] == m-1 {
        idx[i] = 0 // this wheel turns over to the first letter
        i--
    }
    if i < 0 {
        return all // every wheel turned over: the list is complete
    }
    idx[i]++
}
```

The tests in `examples/D1/enumerate/` check the counts $2^n$ and $m^k$ for small cases, and check that no subset and no word appears twice. A list of all subsets is practical only for small $n$: for $n = 30$ there are more than $10^9$ of them, and for $n = 300$ the number $2^{300}$ is larger than $10^{90}$. Counting is the way to know how many objects there are without a list.

::: pitfall pit:cnt-direction (The base and the exponent)
The number of functions from $A$ to $B$ is $\lvert B \rvert^{\lvert A \rvert}$. A quick test catches a swap: if $\lvert A \rvert = 1$, a function is the choice of one element of $B$, so the count must be $\lvert B \rvert$.
:::

::: pitfall pit:cnt-set-or-word (Sets and words)
The subset $\{1, 2\}$ and the subset $\{2, 1\}$ are equal, but the words 12 and 21 differ. The words of length 2 over $[3]$ number 9, the subsets of $[3]$ with 2 elements number 3. Before you count, decide whether order and repeats matter.
:::

::: check chk:cnt-functions
1. How many functions go from a set of 3 elements to a set of 4 elements? How many go the other way?
2. How many subsets of $[6]$ contain neither 1 nor 6?
3. How many words of length 5 over $\{a, b, c\}$ begin and end with $a$?
:::
