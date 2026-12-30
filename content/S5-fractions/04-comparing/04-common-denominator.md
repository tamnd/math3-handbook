---
title: Cut the parts again
---

The quick ways do not work for every pair. Look at $\frac{3}{4}$ and $\frac{5}{7}$ again. They have different numerators and different denominators. Both are more than a half. Both are less than 1. And the missing pieces, $\frac{1}{4}$ and $\frac{2}{7}$, are not both one part. We need a way that works for every pair.

## The same amount with smaller parts

The idea is to cut the parts again, into smaller equal parts. Look at @fig:cmp-cut-strip. The top strip shows $\frac{2}{3}$. In the bottom strip, we cut each third into 2 equal parts. Now the strip has 6 equal parts, and 4 of them are shaded.

::: figure fig:cmp-cut-strip {fig=s5-cmp-cut-strip width=0.95}
The top strip shows $\frac{2}{3}$. In the bottom strip, each third is cut into 2 equal parts, so it shows $\frac{4}{6}$. The shaded part has the same length.
:::

We did not add or take away any of the strip. The shaded part has the same length. Only the names of the parts changed. So $\frac{2}{3}$ and $\frac{4}{6}$ are the same amount: $\frac{2}{3} = \frac{4}{6}$. When we cut each part into 2, the number of all the parts doubles, and the number of shaded parts doubles too. In Chapter 3 you learned more about fractions that name the same amount.

## Compare two thirds and three quarters

Now compare $\frac{2}{3}$ and $\frac{3}{4}$. We want both fractions to have parts of the same size.

- Cut each third into 4 equal parts. Then the whole has $3 \times 4 = 12$ parts, and 2 thirds become $2 \times 4 = 8$ parts. So $\frac{2}{3} = \frac{8}{12}$.
- Cut each quarter into 3 equal parts. Then the whole has $4 \times 3 = 12$ parts, and 3 quarters become $3 \times 3 = 9$ parts. So $\frac{3}{4} = \frac{9}{12}$.

Now both fractions are twelfths, and we compare the numerators: $\frac{8}{12} < \frac{9}{12}$. So $\frac{2}{3} < \frac{3}{4}$.

A denominator that both fractions can have is a **common denominator**. Here 12 is a common denominator of $\frac{2}{3}$ and $\frac{3}{4}$. The word "common" means "shared". A common denominator is a common multiple of the two denominators: 12 is a multiple of 3 and a multiple of 4.

## The two jugs

Now we can answer the question about the jugs. Compare $\frac{3}{4}$ and $\frac{5}{7}$. A common multiple of 4 and 7 is $4 \times 7 = 28$. Look at @fig:cmp-cut-again. Each square is cut into 4 columns and 7 rows, so into 28 equal small rectangles.

::: figure fig:cmp-cut-again {fig=s5-cmp-cut-again width=0.9}
Two squares of the same size, each cut into 28 equal small rectangles. (a) 3 of the 4 columns are shaded: 21 small rectangles. (b) 5 of the 7 rows are shaded: 20 small rectangles.
:::

- In (a), 3 of the 4 columns are shaded. That is $\frac{3}{4}$. Each column has 7 small rectangles, so the shaded part is $3 \times 7 = 21$ small rectangles: $\frac{3}{4} = \frac{21}{28}$.
- In (b), 5 of the 7 rows are shaded. That is $\frac{5}{7}$. Each row has 4 small rectangles, so the shaded part is $5 \times 4 = 20$ small rectangles: $\frac{5}{7} = \frac{20}{28}$.

21 is more than 20. So $\frac{3}{4} > \frac{5}{7}$. Jug A has more juice. The difference is one small rectangle, $\frac{1}{28}$ of a jug. That is why the eye could not see it. Kim's idea, "bigger numbers, bigger fraction", gave the wrong answer.

::: proposition prop:cmp-common-denominator (Every pair can be compared)
To compare two fractions, give them a common denominator. The product of the two denominators is always a common denominator. Then the fraction with the larger numerator is the larger fraction.
:::

::: proof (Why it works)
Take the square of @fig:cmp-cut-again. Cut it into columns for the first denominator and into rows for the second. All the small rectangles have the same size, and their number is the product of the denominators. Each fraction now covers a whole number of small rectangles. So both fractions are counts of the same small part, and we compare the counts, as in @sec:same-size-parts.
:::

## A smaller common denominator

The product of the denominators always works, but sometimes a smaller number also works. To compare $\frac{5}{6}$ and $\frac{3}{4}$, the product is 24. But 12 is also a multiple of 6 and of 4, and it is smaller.

::: example ex:cmp-twelfths (Five sixths and three quarters)
Compare $\frac{5}{6}$ and $\frac{3}{4}$. The multiples of 6 are 6, 12, 18, 24. The multiples of 4 are 4, 8, 12, 16. The first common multiple is 12. Cut each sixth into 2 parts: $\frac{5}{6} = \frac{10}{12}$. Cut each quarter into 3 parts: $\frac{3}{4} = \frac{9}{12}$. So $\frac{5}{6} > \frac{3}{4}$, by $\frac{1}{12}$.
:::

::: example ex:cmp-one-is-multiple (One denominator is a multiple of the other)
Compare $\frac{3}{5}$ and $\frac{7}{10}$. 10 is a multiple of 5, so 10 is a common denominator. Change only the first fraction: cut each fifth into 2 parts, $\frac{3}{5} = \frac{6}{10}$. Then $\frac{6}{10} < \frac{7}{10}$, so $\frac{3}{5} < \frac{7}{10}$.
:::

::: pitfall pit:cmp-change-both (Change the numerator too)
When you change the denominator, change the numerator in the same way. If each part is cut into 3, then the number of all the parts and the number of the parts you take are both 3 times as large. $\frac{3}{4}$ is not $\frac{3}{12}$. It is $\frac{9}{12}$.
:::

::: check chk:cmp-common-denominator
1. Give $\frac{1}{3}$ and $\frac{2}{5}$ the common denominator 15. Which fraction is larger?
2. Find the smallest common denominator of $\frac{3}{8}$ and $\frac{5}{12}$.
3. Which is larger, $\frac{4}{9}$ or $\frac{1}{3}$?
:::
