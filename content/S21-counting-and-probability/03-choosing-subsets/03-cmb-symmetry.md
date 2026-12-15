---
title: "Choosing what to leave out"
---

A class has 30 students, and 28 of them go on a trip. In how many ways can the teacher choose the 28 students? The formula gives $\binom{30}{28} = \frac{30!}{28! \, 2!}$. But there is a shorter way to see the answer. To choose the 28 students who go is the same as to choose the 2 students who stay. So the answer is $\binom{30}{2} = \frac{30 \cdot 29}{2} = 435$.

::: theorem thm:cmb-symmetry (Symmetry)
Let $0 \le k \le n$. Then
$$ \binom{n}{k} = \binom{n}{n - k}. $$
:::

::: proof
First, a proof by counting. Let $S$ be a set of $n$ objects. Match each subset $A$ of $k$ elements with the subset of the objects that are not in $A$. This second subset has $n - k$ elements. Different subsets $A$ leave out different objects, so different subsets get different matches. Each subset $B$ of $n - k$ elements is the match of the subset of the objects not in $B$. So the match is one to one, and the two kinds of subsets have the same number.

Second, a proof by algebra. By @thm:cmb-formula,
$$ \binom{n}{n - k} = \frac{n!}{(n - k)! \, \bigl(n - (n - k)\bigr)!} = \frac{n!}{(n - k)! \, k!} = \binom{n}{k}. $$
:::

@fig:cmb-symmetry shows the match for $n = 5$ and $k = 2$. Each column of 5 dots shows one subset of 2 elements in colour. The other 3 dots of the column are the matching subset of 3 elements.

::: figure fig:cmb-symmetry {fig=s21-cmb-symmetry width=1}
The 10 subsets of 2 elements of $\{1, 2, 3, 4, 5\}$, with the 2 chosen dots in colour. The hollow dots in each column form a subset of 3 elements. So $\binom{5}{2} = \binom{5}{3} = 10$.
:::

::: example ex:cmb-short (Use the smaller number)
$\binom{100}{98} = \binom{100}{2} = \frac{100 \cdot 99}{2} = 4950$. Also $\binom{20}{17} = \binom{20}{3} = \frac{20 \cdot 19 \cdot 18}{6} = 1140$.
:::

## All the subsets

By @thm:mpr-subsets a set of $n$ elements has $2^n$ subsets. Each of them has some number $k$ of elements, from 0 to $n$. If we sort the subsets by their number of elements, the addition principle gives a new identity.

::: corollary cor:cmb-sum (The sum of the binomial coefficients)
For each whole number $n \ge 0$,
$$ \binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{n} = 2^n. $$
:::

::: proof
Sort the subsets of a set of $n$ elements into groups by their number of elements. The group of the subsets with $k$ elements has $\binom{n}{k}$ members, and each subset is in exactly one group. By @thm:mpr-addition the total is the sum on the left. By @thm:mpr-subsets the total is $2^n$.
:::

For $n = 4$ this says $1 + 4 + 6 + 4 + 1 = 16$. Chapter 5 proves the same identity by algebra, from the binomial theorem (@prop:bnt-row-sum).

::: pitfall pit:cmb-not-fraction ($\binom{n}{k}$ is not a fraction)
The symbol $\binom{6}{2}$ has no line between 6 and 2. It is not $\frac{6}{2} = 3$. It is the number of subsets of 2 elements of a set of 6 elements, and $\binom{6}{2} = 15$. Also, $\binom{n}{k}$ is not $\binom{k}{n}$: the larger number is on top.
:::

::: check chk:cmb-symmetry
1. Compute $\binom{50}{48}$ and $\binom{15}{12}$.
2. A pizza place has 10 toppings, and a pizza has 7 of them. In how many ways can you choose the toppings? Explain with the toppings that you leave out.
3. Check @cor:cmb-sum for $n = 5$.
4. How many subsets of $\{1, 2, \dots, 7\}$ have an odd number of elements? Use the symmetry, and compare the subsets with $k$ and with $7 - k$ elements.
:::
