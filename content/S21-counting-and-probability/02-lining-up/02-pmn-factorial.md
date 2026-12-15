---
title: "The factorial"
---

The products $n \cdot (n - 1) \cdots 2 \cdot 1$ come back in almost every count of this book. They get a short name and a symbol.

::: definition def:pmn-factorial (Factorial)
For a whole number $n \ge 1$, the number $n!$ is the product
$$ n! = n \cdot (n - 1) \cdot (n - 2) \cdots 2 \cdot 1. $$
Also $0! = 1$. We read $n!$ as "$n$ factorial".
:::

The number $n!$ is the **factorial** of $n$. With this symbol, @thm:pmn-orders says that a set of $n$ objects has $n!$ arrangements. The first factorials are in the table.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $n!$ | 1 | 1 | 2 | 6 | 24 | 120 | 720 | 5040 | 40 320 | 362 880 | 3 628 800 |

## A rule for the next factorial

Each factorial is the previous factorial times one more factor. This rule is the fastest way to fill the table.

::: proposition prop:pmn-step (From one factorial to the next)
For each whole number $n \ge 1$,
$$ n! = n \cdot (n - 1)!. $$
:::

::: proof
For $n \ge 2$, the product $(n - 1)!$ is $(n - 1) \cdots 2 \cdot 1$, and $n!$ is the same product with one more factor $n$ at the front. For $n = 1$, both sides are 1, because $0! = 1$.
:::

Why is $0! = 1$ a good choice? There are two reasons. First, @prop:pmn-step for $n = 1$ says $1! = 1 \cdot 0!$, and this holds only if $0! = 1$. Second, a set with no objects has exactly one arrangement: the empty list. So the count "$n$ objects have $n!$ arrangements" stays true for $n = 0$.

## Large numbers

::: example ex:pmn-guests (Ten guests in a row)
At the start of the chapter, ten guests sit on ten chairs in a row. By @thm:pmn-orders there are $10! = 3\,628\,800$ orders. If the guests meet once each evening and use a new order each time, they need 3 628 800 evenings. This is more than 9900 years.
:::

Factorials grow faster than the powers of a fixed number. For example, $10! > 10^6$, and $20!$ is about $2.4 \cdot 10^{18}$. A pack of 52 playing cards has $52!$ orders, and $52!$ is about $8.07 \cdot 10^{67}$, a number with 68 digits.

To compute a quotient of factorials, do not compute the factorials. Cancel the common factors first.

::: example ex:pmn-cancel (Quotients of factorials)
$$ \frac{10!}{8!} = \frac{10 \cdot 9 \cdot 8!}{8!} = 10 \cdot 9 = 90, \qquad \frac{100!}{98!} = 100 \cdot 99 = 9900. $$
In the same way, $\frac{(n + 1)!}{n!} = n + 1$ for each whole number $n \ge 0$.
:::

## Objects that stay together

::: example ex:pmn-together (Two friends side by side)
Six friends sit in a row of 6 chairs. Ann and Ben want to sit next to each other. In how many orders can the friends sit?

Tie Ann and Ben together into one block. Then there are 5 units to arrange: the block and the 4 other friends. They have $5! = 120$ orders. For each of these orders, the block can be "Ann, Ben" or "Ben, Ann". So there are $2 \cdot 120 = 240$ orders with Ann next to Ben.

All the orders number $6! = 720$. So in $720 - 240 = 480$ orders, Ann and Ben do not sit side by side.
:::

::: pitfall pit:pmn-factorial-algebra (Factorials do not obey the rules of products)
The factorial of a product or a sum is not found from the factorials of the parts. For example, $(2 \cdot 3)! = 720$, but $2 \cdot 3! = 12$. Also $(2 + 3)! = 120$, but $2! + 3! = 8$. And $\frac{6!}{3!} = 120$, not $2!$. Write out the products when you are not sure.
:::

::: check chk:pmn-factorial
1. Compute $7!$ and $\frac{8!}{6!}$.
2. Write $\frac{(n + 2)!}{n!}$ as a product of two factors.
3. In how many orders can 7 people sit in a row if Kim must sit at one of the two ends?
4. Explain in your own words why $0! = 1$.
:::
