---
title: Predicates and their domains
---

Look at the sentence "$x > 3$". It is not a statement, because it is neither true nor false until you know $x$. Put $x = 5$, and you get "$5 > 3$", which is true. Put $x = 2$, and you get "$2 > 3$", which is false. So the sentence is a machine: give it a number, and it gives you a statement. Chapter 1 called such a sentence an open sentence. Now we give it a name and a precise meaning.

::: definition def:predicate (Predicate)
Let $D$ be a collection of objects. A **predicate** on $D$ is a sentence $P(x)$ with a letter $x$ such that $P(a)$ is a statement for each object $a$ of $D$. The collection $D$ is the domain of the predicate. The **truth set** of $P$ is the collection of the objects $a$ of $D$ for which $P(a)$ is true.
:::

::: lean def:predicate
:::

We write $P(a)$ for the statement that we get when we put $a$ in place of $x$. The letter in a predicate is a place holder. The predicate "$x > 3$" and the predicate "$t > 3$" are the same predicate with another name for the place.

::: example ex:quant-small-domain (A predicate on a small domain)
Let the domain $D$ be the whole numbers from 1 to 24, and let $P(x)$ be "$x$ is prime". Then $P(2)$, $P(3)$ and $P(23)$ are true, and $P(1)$, $P(9)$ and $P(24)$ are false. The truth set of $P$ is
$$ 2, 3, 5, 7, 11, 13, 17, 19, 23 , $$
the nine primes up to 24. @fig:quant-truth-set shades them.
:::

::: figure fig:quant-truth-set {fig=f1-truth-set width=0.8}
The domain of the whole numbers from 1 to 24, one dot for each number. The shaded dots form the truth set of the predicate "$x$ is prime": the nine numbers for which the predicate gives a true statement.
:::

Chapter 4 calls a collection of this kind a set, and it writes the truth set of $P$ on $D$ as $\{x \in D \mid P(x)\}$. In this chapter we need only the idea of a collection and the words "in $D$".

## The domain matters

The domain belongs to the predicate. The same sentence can have different truth sets on different domains.

::: example ex:quant-domain-matters (One sentence, three domains)
Let $P(x)$ be "$2x = 1$".

1. On the domain $\mathbb{N}$ the truth set is empty: $2x$ is even for each natural number $x$, and 1 is odd.
2. On the domain $\mathbb{Z}$ the truth set is empty for the same reason.
3. On the domain $\mathbb{Q}$ the truth set holds one number, $\tfrac12$.

Now let $Q(x)$ be "$x^2 = 4$". On $\mathbb{N}$ its truth set holds the number 2 and nothing else. On $\mathbb{Z}$ it is the two numbers $2$ and $-2$.
:::

So when you meet a sentence with a letter, ask first where the letter lives. In school algebra the domain was often unspoken: the numbers of the number line. In this book we say it.

Equations and inequalities are predicates. To solve an equation is to find the truth set of a predicate. When you solve $x^2 - 5x + 6 = 0$ on $\mathbb{R}$, you find that the truth set is the two numbers 2 and 3. When you solve $x^2 + 1 = 0$ on $\mathbb{R}$, you find that the truth set is empty.

## Predicates with two letters

A sentence can have more than one letter. The sentence "$x < y$" becomes a statement when you give values to both $x$ and $y$. We call it a predicate $P(x, y)$ of two letters. Its domain is the collection of the pairs $(a, b)$ with $a$ and $b$ in the domains of the letters. For instance "$x < y$" on pairs of natural numbers gives the true statement "$2 < 7$" for the pair $(2, 7)$, and the false statement "$7 < 2$" for the pair $(7, 2)$. The order in the pair matters.

When you give a value to one letter only, you get a predicate of the other letter. From "$x < y$" with $x = 2$ you get the predicate "$2 < y$" of the letter $y$. Its truth set on $\mathbb{N}$ is $3, 4, 5, \dots$. This step is the source of the nested quantifiers of @sec:nested-quantifiers.

Predicates combine with the connectives. If $P(x)$ and $Q(x)$ are predicates on $D$, then $P(x) \wedge Q(x)$, $P(x) \vee Q(x)$, $\neg P(x)$ and $P(x) \Rightarrow Q(x)$ are predicates on $D$ too. The truth set of $P(x) \wedge Q(x)$ is made of the objects in both truth sets. The truth set of $\neg P(x)$ is made of the objects of $D$ that are not in the truth set of $P$. These are the pictures of @fig:stmt-venn-connectives, with the discs now the truth sets of $P$ and $Q$.

::: check chk:quant-predicates
1. Let $P(x)$ be "$x^2 < 10$". Give its truth set on $\mathbb{N}$ and on $\mathbb{Z}$.
2. Let $P(x)$ be "$x$ is even" and $Q(x)$ be "$x > 4$", on the whole numbers from 1 to 10. Give the truth sets of $P(x) \wedge Q(x)$ and of $P(x) \Rightarrow Q(x)$.
3. Is "$x + y = y + x$" a predicate on pairs of real numbers? What is its truth set?
:::
