---
title: Direct proof with even and odd integers
---

The dots of @fig:pf-even-odd give the idea. To turn it into a proof we need words for "pairs of dots" and "one dot left over". The words are the following two definitions.

::: definition def:even (Even integer)
An integer $n$ is an **even integer** if there is an integer $k$ with $n = 2k$.
:::

::: lean def:even
:::

::: definition def:odd (Odd integer)
An integer $n$ is an **odd integer** if there is an integer $k$ with $n = 2k + 1$.
:::

::: lean def:odd
:::

Each definition is a statement with "there exists", as in @sec:for-all-there-exists. So to show that a number is even, you give a witness $k$. The number 14 is even, with the witness $k = 7$. The number 0 is even, with $k = 0$, and $-6$ is even, with $k = -3$. The number 7 is odd, with $k = 3$, since $7 = 2 \cdot 3 + 1$. The number $-3$ is odd, with $k = -2$, since $-3 = 2 \cdot (-2) + 1$.

A non-example: is $\frac12 \cdot 2 = 1$ a proof that 1 is even? No. The witness must be an integer, and $\frac12$ is not one. The definitions speak only of integers, so a fraction such as $\frac32$ is neither even nor odd.

::: proposition prop:even-or-odd (Even or odd)
Each integer is even or odd, and no integer is both.
:::

::: proof
Let $n$ be an integer. Division with remainder gives integers $q$ and $r$ with $n = 2q + r$ and $r = 0$ or $r = 1$. If $r = 0$, then $n = 2q$ is even. If $r = 1$, then $n = 2q + 1$ is odd.

Now suppose that $n$ is both even and odd. Then $n = 2k$ and $n = 2l + 1$ for some integers $k$ and $l$. So $2k = 2l + 1$, and $k - l = \frac12$. But $k - l$ is an integer, and $\frac12$ is not. This is impossible, so no integer is both even and odd.
:::

::: lean prop:even-or-odd
:::

By @prop:even-or-odd, "$n$ is not even" means "$n$ is odd", and "$n$ is not odd" means "$n$ is even". We use this often.

## The method

A **direct proof** of "if $P$, then $Q$" assumes $P$ and reaches $Q$ by a chain of steps. In practice it has three parts:

1. Write what the hypothesis says, with the definitions unfolded.
2. Write what the conclusion says, with the definitions unfolded. This tells you what to aim for.
3. Join the two with algebra.

Here is the proof of the opening, in this shape.

::: proposition prop:sum-of-odds-even (Odd plus odd)
The sum of two odd integers is even.
:::

::: proof
Let $m$ and $n$ be odd integers. By @def:odd there are integers $k$ and $l$ with $m = 2k + 1$ and $n = 2l + 1$. Then
$$ m + n = 2k + 1 + 2l + 1 = 2k + 2l + 2 = 2(k + l + 1) . $$
The number $k + l + 1$ is an integer, because sums of integers are integers. So $m + n = 2j$ with the integer $j = k + l + 1$, and $m + n$ is even by @def:even.
:::

::: lean prop:sum-of-odds-even
:::

Compare the proof with @fig:pf-even-odd. The "$+1$" in $2k + 1$ is the spare dot, and the two "$+1$" together make the pair "$+2$". The algebra says the same thing as the picture, but it says it for all odd integers at once.

::: proposition prop:pf-odd-product (Odd times odd)
The product of two odd integers is odd.
:::

::: proof
Let $m = 2k + 1$ and $n = 2l + 1$ with integers $k$ and $l$. Then
$$ mn = (2k + 1)(2l + 1) = 4kl + 2k + 2l + 1 = 2(2kl + k + l) + 1 . $$
Here $2kl + k + l$ is an integer, so $mn$ is odd.
:::

::: lean prop:pf-odd-product
:::

With $m = n$ the proposition says that the square of an odd integer is odd. In the same way, the product of an even integer with any integer is even: if $m = 2k$, then $mn = 2(kn)$.

::: example ex:pf-scratch (Scratch work first)
Claim: if $n$ is odd, then $n^2 - 1$ is a multiple of 8. Try some numbers first: $3^2 - 1 = 8$, $5^2 - 1 = 24$ and $7^2 - 1 = 48$. This is scratch work. It suggests the claim, but it is not the proof.

Proof. Let $n = 2k + 1$ with an integer $k$. Then
$$ n^2 - 1 = 4k^2 + 4k = 4k(k + 1) . $$
One of the two integers $k$ and $k + 1$ is even, so $k(k + 1) = 2j$ for an integer $j$. (@sec:proof-by-cases proves this step in full.) So $n^2 - 1 = 8j$.
:::

::: pitfall pit:pf-same-letter (One letter for two numbers)
"Let $m$ and $n$ be odd, say $m = 2k + 1$ and $n = 2k + 1$." This is wrong: it makes $m$ and $n$ equal. The witness for $m$ and the witness for $n$ can be different, so they need different letters, such as $k$ and $l$. A proof with one letter proves the claim only for $m = n$.
:::

::: check chk:pf-direct
1. Give a witness that shows that $-11$ is odd, and one that shows that 100 is even.
2. Prove that the sum of an even integer and an odd integer is odd.
3. In the proof of @prop:sum-of-odds-even, which step uses that the sum of integers is an integer? Why is this step needed?
:::
