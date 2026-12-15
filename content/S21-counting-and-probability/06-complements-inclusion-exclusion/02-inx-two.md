---
title: "Two sets that overlap"
---

A class has 30 pupils. Of them, 18 play football and 15 play chess, and 7 pupils play both games. How many pupils play at least one of the two games? The sum $18 + 15 = 33$ is more than the class. The reason is that the 7 pupils who play both games are in the 18 and also in the 15, so the sum counts each of them twice. To count each pupil once, we subtract them once: $18 + 15 - 7 = 26$ pupils play at least one game, and $30 - 26 = 4$ pupils play neither.

## Union and intersection

::: definition def:inx-union (Union and intersection)
Let $A$ and $B$ be subsets of a set $U$. The **union** $A \cup B$ is the set of the elements that are in $A$ or in $B$ or in both. The **intersection** $A \cap B$ is the set of the elements that are in both $A$ and $B$.
:::

In mathematics, "$A$ or $B$" always includes the case "both". For the class, let $F$ be the set of the football players and $C$ the set of the chess players. Then $F \cup C$ is the set of the 26 pupils who play at least one game, and $F \cap C$ is the set of the 7 pupils who play both. When $A \cap B$ has no elements, we say that $A$ and $B$ do not overlap. Then the [[addition-principle]] gives $|A \cup B| = |A| + |B|$.

::: definition def:inx-venn (Venn diagram)
A **Venn diagram** of the subsets $A$ and $B$ of $U$ draws $U$ as a rectangle and $A$ and $B$ as two discs in it that overlap. The discs cut the rectangle into four regions: the elements in $A$ and not in $B$, in both, in $B$ and not in $A$, and in neither.
:::

@fig:inx-two shows the Venn diagram of the class, with the number of pupils in each region. Start from the middle. The intersection has 7 pupils. Then $18 - 7 = 11$ pupils play only football, $15 - 7 = 8$ play only chess, and $30 - 11 - 7 - 8 = 4$ play neither.

::: figure fig:inx-two {fig=s21-inx-two width=0.75}
The Venn diagram of a class of 30 pupils. The disc $F$ holds the 18 football players and the disc $C$ the 15 chess players. The numbers give the pupils in each region: 11 only in $F$, 7 in both, 8 only in $C$, and 4 outside both discs.
:::

## The rule for two sets

::: theorem thm:inx-two (Inclusion-exclusion for two sets)
Let $A$ and $B$ be finite sets. Then
$$ |A \cup B| = |A| + |B| - |A \cap B|. $$
:::

::: proof
Let $a$ be the number of elements in $A$ and not in $B$, let $b = |A \cap B|$, and let $c$ be the number of elements in $B$ and not in $A$. These three sets do not overlap, and together they make $A \cup B$. So by the [[addition-principle]], $|A \cup B| = a + b + c$. In the same way $|A| = a + b$ and $|B| = b + c$. Then
$$ |A| + |B| - |A \cap B| = (a + b) + (b + c) - b = a + b + c = |A \cup B|. $$
:::

In words: add the two sets, so that each element of the intersection is counted twice, and then subtract the intersection once. The name of the rule says the same. We include the sets, and then we exclude what we counted twice. With @prop:inx-complement, the elements in neither set number
$$ |U| - |A \cup B| = |U| - |A| - |B| + |A \cap B|. $$

::: example ex:inx-two-three (Multiples of 2 or 3)
How many of the numbers from 1 to 100 are divisible by 2 or by 3?

The multiples of $d$ from 1 to $N$ are $d, 2d, 3d, \dots$ up to the largest multiple that is not more than $N$. So there are as many of them as the whole part of $\frac{N}{d}$. Let $A$ be the set of the multiples of 2 and $B$ the set of the multiples of 3, from 1 to 100. Then $|A| = 50$ and $|B| = 33$, because $\frac{100}{3} = 33.3\ldots$. A number is divisible by both 2 and 3 exactly when it is divisible by 6, so $|A \cap B| = 16$. By @thm:inx-two, $|A \cup B| = 50 + 33 - 16 = 67$. The other $100 - 67 = 33$ numbers are divisible by neither 2 nor 3.
:::

::: example ex:inx-survey (Find the middle)
In a group of 40 students, 25 drink tea and 20 drink coffee. Eight students drink neither. How many drink both?

The students who drink tea or coffee number $40 - 8 = 32$. By @thm:inx-two, $32 = 25 + 20 - |T \cap K|$, where $T$ and $K$ are the tea drinkers and the coffee drinkers. So $|T \cap K| = 45 - 32 = 13$.
:::

The two tools of this chapter work well together. The next example uses @thm:inx-two for the complement.

::: example ex:inx-seven-eight (A 7 and an 8)
How many codes of 4 digits, from 0000 to 9999, contain at least one 7 and at least one 8?

The codes that we do not want have no 7 or have no 8. Let $A$ be the set of the codes with no 7, and $B$ the set of the codes with no 8. Then $|A| = |B| = 9^4 = 6561$. A code in $A \cap B$ has neither 7 nor 8, so $|A \cap B| = 8^4 = 4096$. By @thm:inx-two,
$$ |A \cup B| = 6561 + 6561 - 4096 = 9026. $$
The codes that we want are the complement of $A \cup B$, so there are $10\,000 - 9026 = 974$ of them.
:::

::: pitfall pit:inx-add (Adding sets that overlap)
Mai counts the numbers from 1 to 100 that are divisible by 2 or by 3 as $50 + 33 = 83$. She adds two sets that overlap, so she counts 6, 12, 18 and the other multiples of 6 twice. Before you add two counts, ask whether an object can be in both. If it can, subtract the intersection.
:::

::: check chk:inx-two
1. A survey asks 50 people. Of them, 32 have a cat, 21 have a dog, and 10 have both. How many have neither a cat nor a dog? Draw the Venn diagram.
2. How many of the numbers from 1 to 200 are divisible by 4 or by 6?
3. The sets $A$ and $B$ have $|A| = 12$, $|B| = 9$ and $|A \cup B| = 17$. Find $|A \cap B|$.
4. How many strings of 3 letters, from A to Z, start with a vowel or end with a vowel?
:::
