---
title: Terms and coefficients
---

Leo covers a floor with 5 square boards, each with side $x$ decimetres. He cuts 3 strips off the boards, each $x$ long and $1$ wide, and he adds a small piece of 7 square decimetres. The area that he covers is $5x^2 - 3x + 7$ square decimetres. The expression has three parts, and @fig:lik-terms marks them.

::: figure fig:lik-terms {fig=s11-lik-terms width=0.6}
The expression $5x^2 - 3x + 7$ has three terms. The sign in front of a term belongs to it: the second term is $-3x$, with the coefficient $-3$. The last term has no letter.
:::

We can read every minus sign as "add the opposite": $5x^2 - 3x + 7 = 5x^2 + (-3x) + 7$. Then the expression is a sum of three parts, and each part has its own name.

::: definition def:lik-term (Term, coefficient, constant term) {lean="none: words for the parts of an expression, not a statement"}
When an expression is written as a sum, each part that is added is a **term**. In a term that is a number times letters, the number is the **coefficient** of the term. A term with no letter is a **constant term**.
:::

::: example ex:lik-terms (Terms and coefficients)
Name the terms, the coefficients and the constant term.

- $4a + b - 9$ has the terms $4a$, $b$ and $-9$. The coefficient of $4a$ is $4$. The coefficient of $b$ is $1$, because $b = 1 \cdot b$. The constant term is $-9$.
- $7 - x$ has the terms $7$ and $-x$. The coefficient of $-x$ is $-1$, because $-x = (-1) \cdot x$.
- $\frac{x}{2} + 3xy$ has the terms $\frac{x}{2}$ and $3xy$. The coefficient of $\frac{x}{2}$ is $\frac{1}{2}$, because $\frac{x}{2} = \frac{1}{2} \cdot x$. The coefficient of $3xy$ is $3$. There is no constant term, so we can say that it is $0$.
:::

The word "term" is for the parts of a sum. In a product the parts are factors. The expression $2 \cdot x \cdot y$ is one term with the factors $2$, $x$ and $y$; it has no other terms. The expression $3(x + 2)$ is one term too: it is $3$ times a bracket. Inside the bracket there are two terms, $x$ and $2$. In @sec:distributive-law you learn to write $3(x + 2)$ as a sum of two terms.

::: pitfall pit:lik-sign-belongs (The sign belongs to the term after it)
In $7 - 3x$ the coefficient of $x$ is $-3$, not $3$. If you lose the sign, you lose the meaning: for $x = 2$ the expression $7 - 3x$ is $1$, but $7 + 3x$ is $13$. When you move a term or copy it, take its sign with it.
:::

::: check chk:lik-terms
1. Write the terms of $6m - 2n + 1$.
2. What is the coefficient of $y$ in $8 - y$?
3. What is the constant term of $3x^2 + x$?
4. How many terms has $5(a - b)$?
:::
