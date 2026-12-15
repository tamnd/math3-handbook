---
title: "Letters that repeat"
---

How many different words can you make from all six letters of BANANA? A "word" here is any order of the letters, with or without a meaning, such as NABANA or AAABNN.

If the six letters were all different, there would be $6! = 720$ words. But the three letters A are equal, and so are the two letters N. If we exchange two letters A, the word does not change. So 720 counts each word many times.

## Labels on the equal letters

Give the equal letters labels, so that all six letters are different:
$$ B, \ A_1, \ A_2, \ A_3, \ N_1, \ N_2. $$
These six labelled letters have $6! = 720$ arrangements. Now remove the labels from an arrangement, for example from $A_2 N_1 A_3 B A_1 N_2$. The result is the word ANABAN.

How many labelled arrangements give the same word? Take the word BANANA. The labels $1, 2, 3$ can go on its three letters A in $3! = 6$ orders. For each of them, the labels $1, 2$ can go on its two letters N in $2! = 2$ orders. So $6 \cdot 2 = 12$ labelled arrangements give BANANA, as @fig:pmn-banana shows. The same reasoning holds for each word.

::: figure fig:pmn-banana {fig=s21-pmn-banana width=0.7}
The 12 labelled arrangements that give the word BANANA when the labels are removed. The labels on the letters A take $3! = 6$ orders, and the labels on the letters N take $2! = 2$ orders.
:::

So the 720 labelled arrangements fall into groups of 12, one group for each word. The number of words is $\frac{720}{12} = 60$.

::: theorem thm:pmn-repeats (Arrangements with repeated objects)
There are $n$ objects of $r$ kinds: $n_1$ objects of the first kind, $n_2$ of the second kind, and so on up to $n_r$ of the last kind, with $n_1 + n_2 + \dots + n_r = n$. Objects of the same kind are equal. Then the number of different arrangements of the $n$ objects is
$$ \frac{n!}{n_1! \, n_2! \cdots n_r!}. $$
:::

::: proof
Let $W$ be the number of different arrangements. Give the objects of each kind labels, so that the $n$ objects become different. By @thm:pmn-orders the labelled objects have $n!$ arrangements.

Each labelled arrangement gives one arrangement when we remove the labels. Fix one arrangement without labels. The labels of the first kind can go on its objects of the first kind in $n_1!$ orders, the labels of the second kind in $n_2!$ orders, and so on. By @cor:mpr-steps exactly $n_1! \, n_2! \cdots n_r!$ labelled arrangements give this arrangement. So $n! = W \cdot n_1! \, n_2! \cdots n_r!$. Divide by the product of the factorials.
:::

A kind with one object adds the factor $1! = 1$, so it does not change the count. For BANANA, $\frac{6!}{1! \, 3! \, 2!} = 60$.

::: example ex:pmn-mississippi (MISSISSIPPI)
The word MISSISSIPPI has 11 letters: one M, four I, four S and two P. So it has
$$ \frac{11!}{1! \, 4! \, 4! \, 2!} = \frac{39\,916\,800}{1 \cdot 24 \cdot 24 \cdot 2} = 34\,650 $$
different arrangements.
:::

::: example ex:pmn-steps (Strings of R and U)
How many strings of length 5 have three letters R and two letters U?

By @thm:pmn-repeats there are $\frac{5!}{3! \, 2!} = \frac{120}{6 \cdot 2} = 10$. In dictionary order with R before U, they are
$$ RRRUU, \ RRURU, \ RRUUR, \ RURRU, \ RURUR, \ RUURR, \ URRRU, \ URRUR, \ URURR, \ UURRR. $$
A string of this kind is fixed when you know the two places of the letters U. Chapter 3 counts such choices of places, and Chapter 4 reads R as a step to the right and U as a step up.
:::

::: pitfall pit:pmn-divide-wrong (Divide only for equal objects)
Six people sit in a row, and two of them are twins. Jo divides $6!$ by $2!$ "because the twins look the same". But the twins are two different people, and an exchange of the twins gives a different seating. There are $6! = 720$ seatings. Divide only when an exchange of two objects gives the same result.
:::

::: check chk:pmn-repeats
1. How many different arrangements has the word LEVEL?
2. List the different arrangements of $A, A, B, B, B$, and check your list with @thm:pmn-repeats.
3. How many different arrangements has the word COFFEE?
4. How many strings of 7 digits use the digits 1, 1, 1, 2, 2, 3, 3?
:::
