---
title: The word RAM
---

Count the steps of a short loop. To add the numbers $a[1], \dots, a[n]$, set $s = 0$, then for $i = 1, \dots, n$ read $a[i]$ and add it to $s$. Each pass reads one number, adds it, increases $i$ and compares $i$ with $n$. That is four steps, so the loop costs about $4n$ steps. But is a step of a computer this simple? Can it add two numbers of any size in one step? The answer depends on a model of the machine, and this section fixes one.

## Algorithms and the model

An algorithm is a finite list of exact instructions. It takes an input, does the instructions one at a time, stops after finitely many of them, and gives an output. D1 measured the running time of an algorithm as the number of its steps in the worst case (@def:running-time), but it did not say what a step is. A step must be an operation that a real computer does in a fixed time, whatever the input.

::: definition def:amz-word-ram (The word RAM)
Let $w \geq 1$ be an integer, the word size. The **word RAM** has a memory of words $M[0], M[1], M[2], \dots$ and a fixed number of registers, and each word and each register holds an integer from 0 to $2^w - 1$. In one step it does one of these operations:

1. read the word $M[j]$ into a register, or write a register into $M[j]$, where the address $j$ is in a register;
2. add, subtract, multiply or divide with remainder two registers, compare them, or combine them bit by bit;
3. jump to another instruction of the program, if a comparison holds or in all cases.

An input of size $n$ fills $n$ words, and we assume $w \geq \log_2 n$. The cost of a run is its number of steps.
:::

::: lean def:amz-word-ram
:::

@fig:amz-ram shows the machine. An array $a[1..n]$ fills the words with consecutive addresses from a start address $b$ on, so $a[i]$ is at the address $b + i - 1$. One addition gives the address, and one read gives $a[i]$. This is the random access that gives the model its name: each word costs the same to read, wherever it is.

::: figure fig:amz-ram {fig=d12-amz-ram width=0.9}
The word RAM. The processor has a few registers and does the operations of a step. The memory is a row of words of $w$ bits with the addresses 0, 1, 2 and so on. Here the array $a[1..5]$ starts at the address 100, and one step reads $a[3]$ from the address 102 into the register $r_3$.
:::

The condition $w \geq \log_2 n$ says that a word can hold the address of each item of the input. Without it, the machine could not even reach the last item in one step. A real computer has $w = 64$, which is more than $\log_2 n$ for every input that fits into a memory.

::: pitfall pit:amz-huge-words (Words of unlimited size)
If a word could hold an integer of any size, then the model would be far too strong. Start with $x = 2$ and square $x$ in each step. After $k$ steps, $x = 2^{2^k}$, a number with $2^k + 1$ bits. No real computer does that in $k$ steps. The bound on $w$ forbids it: a product that does not fit into $w$ bits must be computed in pieces, at a cost that grows with its length.
:::

## The running time made exact

The running time $T(n)$ of D1 is now a definite function: the largest number of steps of the word RAM over all inputs of size $n$. The exact count still depends on small choices, such as whether $i \leftarrow i + 1$ and the test $i \leq n$ are one step or two. These choices change the count by a constant factor at most. So a bound such as $T(n) = O(n)$ or $T(n) = \Theta(n \log n)$ does not depend on them, and we state most costs in this form. For example, the sum of the first paragraph costs $\Theta(n)$ steps, and binary search costs $O(\log n)$ steps by @prop:asy-binary-search.

Some sections count only one kind of operation, such as the comparisons of a sorting algorithm or the bits that a counter flips. This count is then a lower bound for the number of steps, and often a constant fraction of it.

## The bit model

The integers of the word RAM have at most $w$ bits. An integer with $m$ bits fills $\lceil m/w \rceil$ words, and the arithmetic of such integers is done word by word. For the arithmetic of large numbers we count the operations on single bits instead, as in school. In this bit model the schoolbook method adds two $m$-bit numbers with $O(m)$ bit operations and multiplies them with $O(m^2)$. Chapter 3 multiplies them faster. This book says so when it uses the bit model.

## Pseudocode

The algorithms of this book are written in the form of D1, in numbered lines. The text "set $x = y$" gives the variable $x$ the value $y$, and the lines that a loop repeats are indented. In the pseudocode, arrays are indexed from 1, so $a[1..n]$ has the items $a[1], \dots, a[n]$. The Go programs index them from 0, as Go does. Each line of pseudocode costs $O(1)$ steps, unless it calls another algorithm or loops over a range. Each Go program of the chapter has a field or a result `Steps` that counts its steps, so that the tests can compare the counted cost with the proved bound.

::: check chk:amz-ram
1. In the sum of the first paragraph, one more step computes the address of $a[i]$ before each read, and two steps set $s$ and $i$ at the start. How many steps does the sum cost?
2. An array $a[1..n]$ of 2-word items starts at the address $b$. At which address does $a[i]$ start?
3. Why does the word RAM with $w = \log_2 n$ not allow the squaring trick of @pit:amz-huge-words for long?
:::
