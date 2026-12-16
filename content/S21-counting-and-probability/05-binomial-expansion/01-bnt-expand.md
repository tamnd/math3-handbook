---
title: "Multiply out the brackets"
---

In S15 you multiplied out $(a + b)^2$. Let us go one power higher, and watch where each term comes from.

## The first powers

Multiply $(a + b)^2 = a^2 + 2ab + b^2$ by $a + b$:
$$ (a + b)^3 = a^3 + 2a^2 b + ab^2 + a^2 b + 2ab^2 + b^3 = a^3 + 3a^2 b + 3ab^2 + b^3. $$
Multiply again by $a + b$:
$$ (a + b)^4 = a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4. $$
The numbers in front of the terms are 1, 2, 1, then 1, 3, 3, 1, then 1, 4, 6, 4, 1. These are rows 2, 3 and 4 of Pascal's triangle. This method gives each power from the one before, but it is slow for $(a + b)^{10}$. We want to know the numbers in advance.

## One letter from each bracket

Write $(a + b)^3$ as a product of three brackets, $(a + b)(a + b)(a + b)$. To multiply it out, we take one letter from the first bracket, one from the second and one from the third, and multiply the three letters. We do this in all possible ways, and add all the products.

Each way to take the letters is a string of three letters a and b. For example, the string $aba$ takes $a$ from the first bracket, $b$ from the second and $a$ from the third, and it gives the product $a \cdot b \cdot a = a^2 b$. @fig:bnt-tree shows all the strings as a tree. By the multiplication principle there are $2 \cdot 2 \cdot 2 = 8$ strings, so before we collect the terms, $(a + b)^3$ is a sum of 8 products.

::: figure fig:bnt-tree {fig=s21-bnt-tree width=0.8}
The tree of choices for $(a + b)(a + b)(a + b)$. At each bracket the tree takes $a$ or $b$. The 8 ends are the 8 strings, and each string gives one product. One string gives $a^3$, three give $a^2 b$, three give $ab^2$ and one gives $b^3$.
:::

Now collect. The product of a string depends only on how many letters $b$ it has. The strings $aab$, $aba$ and $baa$ have one letter $b$, and all three give $a^2 b$. So the coefficient of $a^2 b$ is 3, the number of strings with exactly one $b$. In the same way, the coefficient of $ab^2$ is the number of strings with exactly two letters $b$, which is also 3.

::: proposition prop:bnt-strings (Products in $(a + b)^n$)
Let $n \ge 1$. Multiply out $(a + b)^n$ as the product of $n$ brackets, and do not collect the terms yet. Then there is one product for each string of $n$ letters a and b, so there are $2^n$ products. The product of a string with $k$ letters b and $n - k$ letters a is $a^{n-k} b^k$. So the coefficient of $a^{n-k} b^k$ in $(a + b)^n$ is the number of strings of length $n$ with exactly $k$ letters b.
:::

::: proof
Multiplying out a product of brackets means: take one term from each bracket in each possible way, multiply the terms that we took, and add all the products. A way to take one letter from each of the $n$ brackets is a string of length $n$, in which letter number $i$ is the letter that we take from bracket number $i$. By the multiplication principle there are $2^n$ such strings. The order of the factors in a product does not matter, so a string with $k$ letters b and $n - k$ letters a gives $a^{n-k} b^k$. When we collect the terms, $a^{n-k} b^k$ gets one for each such string.
:::

::: example ex:bnt-four (The term $a^2 b^2$ of $(a + b)^4$)
The strings of length 4 with exactly two letters b are
$$ aabb, \quad abab, \quad abba, \quad baab, \quad baba, \quad bbaa. $$
There are 6, so the coefficient of $a^2 b^2$ in $(a + b)^4$ is 6, as we found when we multiplied.
:::

So the question "what is the coefficient of $a^{n-k} b^k$?" is a counting question. @thm:cmb-formula answered it: a string with $k$ letters b is fixed by the $k$ places of the letters b among the $n$ places, and there are $\binom{n}{k}$ ways to choose them. The next section states this as a theorem.

::: pitfall pit:bnt-freshman (The power of a sum is not the sum of the powers)
Many students write $(a + b)^2 = a^2 + b^2$, or $(a + b)^3 = a^3 + b^3$. Test with numbers: $(1 + 1)^3 = 8$, but $1^3 + 1^3 = 2$. The strings show what is lost. The terms $a^n$ and $b^n$ come from the two strings $aa \dots a$ and $bb \dots b$. The other $2^n - 2$ strings give the mixed terms, and they are most of the products.
:::

::: check chk:bnt-expand
1. Multiply $(a + b)^4$ by $a + b$ and find $(a + b)^5$.
2. List the strings of length 4 with exactly one letter b. What is the coefficient of $a^3 b$ in $(a + b)^4$?
3. How many products does $(a + b)^6$ have before we collect the terms? How many of them are $a^3 b^3$?
4. Is $(x + 2)^2 = x^2 + 4$ true for all $x$? Find all $x$ for which it is true.
:::
