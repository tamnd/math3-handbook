---
title: "Pascal's rule"
---

In @fig:pas-opening each number inside a row is the sum of the two numbers above it. With binomial coefficients, the two numbers above place $k$ of row $n$ are in places $k - 1$ and $k$ of row $n - 1$. The equation of these three numbers is **Pascal's rule**.

::: theorem thm:pas-rule (Pascal's rule)
Let $n$ and $k$ be whole numbers with $1 \le k \le n - 1$. Then
$$ \binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}. $$
:::

::: proof
First, a proof by counting. Let $S$ be a set of $n$ objects, and fix one object $x$ in $S$. We sort the subsets of $k$ elements of $S$ into two groups.

The first group holds the subsets that contain $x$. Such a subset has $k - 1$ more elements, chosen from the $n - 1$ objects other than $x$. So the first group has $\binom{n - 1}{k - 1}$ subsets.

The second group holds the subsets that do not contain $x$. Such a subset has all its $k$ elements in the $n - 1$ objects other than $x$. So the second group has $\binom{n - 1}{k}$ subsets.

Each subset is in exactly one group. By the addition principle (@thm:mpr-addition) the number of all the subsets is the sum of the two numbers. This number is also $\binom{n}{k}$.

Second, a proof by algebra. By @thm:cmb-formula, and with $k! = k \cdot (k - 1)!$ and $(n - k)! = (n - k) \cdot (n - k - 1)!$,
$$ \binom{n - 1}{k - 1} = \frac{(n - 1)!}{(k - 1)! \, (n - k)!} = \frac{(n - 1)! \cdot k}{k! \, (n - k)!}, \qquad \binom{n - 1}{k} = \frac{(n - 1)!}{k! \, (n - k - 1)!} = \frac{(n - 1)! \cdot (n - k)}{k! \, (n - k)!}. $$
The two fractions have the same denominator, so
$$ \binom{n - 1}{k - 1} + \binom{n - 1}{k} = \frac{(n - 1)! \cdot (k + n - k)}{k! \, (n - k)!} = \frac{(n - 1)! \cdot n}{k! \, (n - k)!} = \frac{n!}{k! \, (n - k)!} = \binom{n}{k}. $$
:::

The proof by counting tells why the rule is true. The proof by algebra checks it with the formula.

::: example ex:pas-committee (A committee with or without Ana)
A club has 10 members, and Ana is one of them. A committee of 4 members either contains Ana or does not. With Ana, we choose 3 more members from the other 9 members, in $\binom{9}{3} = 84$ ways. Without Ana, we choose all 4 members from the other 9 members, in $\binom{9}{4} = 126$ ways. So there are $84 + 126 = 210$ committees, and $\binom{10}{4} = 210$.
:::

## The triangle of sums

Now we can answer the question at the start of the chapter.

::: corollary cor:pas-sums (The triangle of sums)
Build rows of numbers as in @fig:pas-opening: row 0 is the number 1, each row starts and ends with 1, and each other number is the sum of the two numbers above it. Then the number in place $k$ of row $n$ is $\binom{n}{k}$.
:::

::: proof
We use induction on $n$. Row 0 is $1 = \binom{0}{0}$. Let $n \ge 1$, and suppose that row $n - 1$ holds the numbers $\binom{n - 1}{0}, \dots, \binom{n - 1}{n - 1}$. The ends of row $n$ are $1 = \binom{n}{0}$ and $1 = \binom{n}{n}$. For $1 \le k \le n - 1$, the number in place $k$ of row $n$ is $\binom{n - 1}{k - 1} + \binom{n - 1}{k}$, and this is $\binom{n}{k}$ by @thm:pas-rule.
:::

So we can find binomial coefficients with additions only. This is often faster than the formula for small rows.

::: example ex:pas-row-ten (Row 10 from row 9)
Row 9 is $1, 9, 36, 84, 126, 126, 84, 36, 9, 1$. Add each pair of neighbours:
$$ 1, \ \ 1 + 9 = 10, \ \ 9 + 36 = 45, \ \ 36 + 84 = 120, \ \ 84 + 126 = 210, \ \ 126 + 126 = 252, \ \ \dots $$
By symmetry, row 10 is $1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1$. So $\binom{10}{4} = 210$, as in @ex:pas-committee.
:::

The rule also explains @ex:pas-row-sums. Each number of row $n - 1$ is added into two numbers of row $n$: the number below it on the left and the number below it on the right. So the sum of row $n$ is double the sum of row $n - 1$.

::: pitfall pit:pas-rule-ends (The rule is for the numbers inside a row)
Pascal's rule needs $1 \le k \le n - 1$. For $k = 0$ the right side has $\binom{n - 1}{-1}$, and a set has no subsets with $-1$ elements. The ends of each row are 1 by the definition, not by the rule. Also, the two numbers that we add are in row $n - 1$, not in row $n$: in the rule, both lower numbers are $n - 1$.
:::

::: check chk:pas-rule
1. $\binom{11}{4} = 330$ and $\binom{11}{5} = 462$. Find $\binom{12}{5}$.
2. Write row 11 of the triangle from row 10.
3. A class of 15 students has Bo in it. How many teams of 6 students contain Bo? How many do not? Check that the sum is $\binom{15}{6} = 5005$.
:::
