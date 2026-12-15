---
title: "Strings and subsets"
---

A password, a car plate and a code for a door are all lists of symbols in which the order matters and a symbol may repeat. A list of this kind is the most common object of counting, so we give it a name.

## Strings

::: definition def:mpr-string (String)
Let $S$ be a finite set of symbols. A **string** of length $n$ from $S$ is a list $s_1 s_2 \dots s_n$ of $n$ symbols of $S$, in order. A symbol may appear more than once. Two strings are equal when they have the same symbol in each place.
:::

So ABA and AAB are two different strings of length 3 from $\{\text{A}, \text{B}\}$. The set $S$ is often called the alphabet, even when its symbols are digits.

For a finite set $A$, we write $|A|$ for the number of its elements. For example, $|\{\text{H}, \text{T}\}| = 2$ and $|\{0, 1, \dots, 9\}| = 10$.

::: theorem thm:mpr-strings (The number of strings)
Let $S$ be a set with $|S| = k$, and let $n \ge 1$. There are $k^n$ strings of length $n$ from $S$.
:::

::: proof
Choose the symbols of the string one place after the other. Each of the $n$ places can take any of the $k$ symbols, whatever the earlier places are. By @cor:mpr-steps there are $k \cdot k \cdots k = k^n$ strings.
:::

::: example ex:mpr-passwords (Passwords of 8 characters)
A website accepts a password of 8 characters. Each character is a small letter, a capital letter or a digit, so the alphabet has $26 + 26 + 10 = 62$ symbols. By @thm:mpr-strings there are
$$ 62^8 = 218\,340\,105\,584\,896 $$
passwords, more than 200 million million. With small letters only, there are $26^8 = 208\,827\,064\,576$, about a thousand times fewer.

A computer that tests one thousand million passwords each second needs about $62^8 / 10^9 \approx 218\,000$ seconds to test all of them, about two and a half days. With small letters only, it needs less than four minutes.
:::

## Subsets

::: definition def:mpr-subset (Subset)
Let $A$ be a set. A set $B$ is a **subset** of $A$ when each element of $B$ is an element of $A$. The empty set $\{\ \}$ and the set $A$ itself are subsets of $A$.
:::

A pizza shop has 3 toppings: ham, olives and mushrooms. A pizza can have any choice of toppings, from none to all three. Each choice is a subset of $\{h, o, m\}$. How many are there?

Go through the toppings one by one and answer the question "is it on the pizza?" with Y for yes or N for no. Each pizza gives a string of length 3 from $\{\text{Y}, \text{N}\}$: ham and mushrooms give YNY, and the plain pizza gives NNN. @fig:mpr-subsets shows all of them.

::: figure fig:mpr-subsets {fig=s21-mpr-subsets width=1}
The 8 subsets of $\{h, o, m\}$, each above its string of Y and N. The first letter of the string answers "is $h$ in the subset?", the second asks about $o$, and the third about $m$.
:::

Each subset gives exactly one string. Each string gives back exactly one subset: take the toppings with a Y. So the subsets and the strings are matched one to one, and there are as many subsets as strings, $2^3 = 8$.

::: theorem thm:mpr-subsets (The number of subsets)
A set with $n$ elements has $2^n$ subsets.
:::

::: proof
Write the elements in a fixed order $a_1, a_2, \dots, a_n$. To each subset $B$ give the string of length $n$ from $\{\text{Y}, \text{N}\}$ that has Y in place $j$ when $a_j$ is in $B$, and N when it is not. Different subsets differ in some element $a_j$, so their strings differ in place $j$. Each string comes from a subset: the set of the $a_j$ with Y in place $j$. So this rule matches the subsets one to one with the strings, and by @thm:mpr-strings there are $2^n$ strings.
:::

This proof does not count the subsets directly. It matches them with strings, which are easy to count. Most of the counts in this book work this way: find a set of the same size that is easier to count.

::: example ex:mpr-toppings (A pizza with 8 toppings)
A shop offers 8 toppings. A pizza can have any subset of them, so there are $2^8 = 256$ pizzas. If each pizza must have at least one topping, we leave out the empty set, and there are 255.
:::

::: example ex:mpr-divisors (The divisors of 72)
How many positive divisors has $72 = 2^3 \cdot 3^2$? A divisor is $2^a \cdot 3^b$ with $a$ from 0 to 3 and $b$ from 0 to 2, and different pairs give different divisors, by the uniqueness of the prime factorization of S10. So there are $4 \cdot 3 = 12$ divisors.
:::

::: pitfall pit:mpr-power-order (Which number is the power?)
"There are $8^2 = 64$ pizzas with 8 toppings." This mixes up the two numbers. Each of the 8 toppings has 2 options, in or out, so the count is $2 \cdot 2 \cdots 2 = 2^8$. In $k^n$, the number $n$ of places is the exponent, and the number $k$ of options in each place is the base.
:::

::: check chk:mpr-words
1. How many strings of length 5 can you make from the letters A, B and C?
2. How many passwords of 6 characters from the 10 digits are there? How many from the 26 small letters?
3. List the subsets of $\{1, 2\}$, and give the string of each one.
4. A set has 1024 subsets. How many elements has it?
:::
