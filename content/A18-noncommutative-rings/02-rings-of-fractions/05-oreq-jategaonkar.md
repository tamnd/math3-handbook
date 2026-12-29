---
title: The dichotomy of Jategaonkar
---

The free algebra $k\langle a, b \rangle$ is the first example of a domain that is not Ore (@sec:oreq-opening). Jategaonkar showed in 1969 that over a field it is the only obstruction [@jategaonkar1969]: a domain that is not Ore contains a copy of the free algebra.

In this section $k$ is a field and $R$ is a $k$-algebra that is a domain. So $k$ lies in the center of $R$: $c r = r c$ for $c \in k$ and $r \in R$. For $a, b \in R$, the universal property of the free algebra (@thm:talg-universal) gives exactly one homomorphism of $k$-algebras $k\langle x, y \rangle \to R$ with $x \mapsto a$ and $y \mapsto b$. We write $f(a, b)$ for the image of $f$. It replaces each word in $x$ and $y$ by the same product of $a$ and $b$. We say that $a$ and $b$ generate a free algebra if this map is one to one. The degree of a nonzero $f$ is the greatest length of a word in $f$ with a nonzero coefficient.

::: theorem thm:oreq-jategaonkar (Jategaonkar's dichotomy) {lean="none: Mathlib has no statement on free subalgebras of a domain; the plan marks it new for math3-lean"}
Let $k$ be a field and $R$ a $k$-algebra that is a domain. Let $a, b \in R$ be nonzero.

1. If $R a \cap R b = 0$, then $a$ and $b$ generate a free algebra.
2. If $a R \cap b R = 0$, then $a$ and $b$ generate a free algebra.

Hence, if no two elements of $R$ generate a free algebra, then $R$ is a left and right Ore domain.
:::

::: proof
Plan: for part 1, take a nonzero $f$ of least degree with $f(a, b) = 0$, and split off its constant term, $f = c + g x + h y$. If $f$ is constant, it cannot vanish in $R$. If $c = 0$, the condition $R a \cap R b = 0$ splits $f(a, b)$ into two shorter relations. If $c \neq 0$, multiply by $b$ on the left and use that $c$ is central: then $b$ is a unit. Part 2 is part 1 in the opposite ring.

1. Suppose that $f(a, b) = 0$ for some nonzero $f$. Choose such an $f$ of least degree. Each word of positive length ends in $x$ or in $y$. So $f = c + g x + h y$ with $c \in k$ and $g, h \in k\langle x, y \rangle$, and $g$ and $h$ have smaller degree than $f$ when they are nonzero. Write $g = g(a, b)$ and $h = h(a, b)$ in $R$ from now on. Then
$$ c + g a + h b = 0 . $$ {#eq:oreq-relation-split}

Case 1: $f$ is constant, so $f = c \neq 0$. Then $c \cdot 1 = 0$ in $R$. Multiply by $c^{-1} \in k$: we get $1 = 0$ in $R$, which is false.

Case 2: $c = 0$. Then $g a = - h b$ lies in $R a \cap R b = 0$. Since $a \neq 0$, $b \neq 0$ and $R$ is a domain, $g(a, b) = 0$ and $h(a, b) = 0$. Since $f \neq 0$, one of the polynomials $g$ and $h$ is nonzero, and its degree is smaller than the degree of $f$. This contradicts the choice of $f$.

Case 3: $c \neq 0$ and $f$ is not constant. Multiply @eq:oreq-relation-split by $b$ on the left. Here we use that $c$ is central: $b c = c b$. We get
$$ (b g) a = - (c + b h) b \in R a \cap R b = 0 . $$
So $b g a = 0$, and $g = 0$ in $R$, since $R$ is a domain and $a, b \neq 0$. Now @eq:oreq-relation-split says $h b = - c$. So $(- c^{-1} h) b = 1$, and $R b$ contains $1$. Then $R b = R$, and $R a \cap R b = R a$ contains $a \neq 0$, which contradicts the assumption. This case does not need the choice of least degree.

So no nonzero $f$ has $f(a, b) = 0$, and $a$ and $b$ generate a free algebra.

2. Let $R^{\mathrm{op}}$ be the opposite ring, with the product $r * u = u r$ (@def:lmod-opposite-ring). It is again a $k$-algebra and a domain. In $R^{\mathrm{op}}$ the left multiples of $a$ are the elements $r * a = a r$, so $a R \cap b R = 0$ says $R^{\mathrm{op}} * a \cap R^{\mathrm{op}} * b = 0$. By part 1, $a$ and $b$ generate a free algebra in $R^{\mathrm{op}}$. A word $x_1 x_2 \cdots x_n$ in $x$ and $y$ goes to $a_1 * a_2 * \cdots * a_n = a_n \cdots a_2 a_1$, which is the image in $R$ of the reversed word. Reversal of words is a bijection on the basis of words, so it is a linear bijection $f \mapsto \bar{f}$ of $k\langle x, y \rangle$. If $f(a, b) = 0$ in $R$, then $\bar{f}$ maps to $0$ in $R^{\mathrm{op}}$, so $\bar{f} = 0$ and $f = 0$.

For the last sentence: if $R$ is not left Ore, then $R a \cap R b = 0$ for some nonzero $a, b$, and part 1 gives a free algebra. If $R$ is not right Ore, part 2 gives one.
:::

Mind the sides: part 1 starts from a failure of the left Ore condition, and part 2 from a failure of the right Ore condition. @sec:oreq-free-embeds needs part 2. @fig:oreq-dichotomy shows the two cases.

::: figure fig:oreq-dichotomy {fig=a18-oreq-dichotomy width=0.9}
The two cases for a domain $R$ over a field $k$. In the first case every two nonzero elements have a nonzero common left multiple, and $R$ has a division ring of left fractions. In the second case two elements $a, b$ have none, and then they generate a free algebra.
:::

The proof uses that $k$ is a field in Cases 1 and 3, where it divides by $c$, and that $k$ is central in Case 3. The converse of the theorem is false: a free algebra inside $R$ does not stop $R$ from being Ore. A division ring is Ore, and @thm:oreq-free-embeds puts a free algebra inside one.

::: example ex:oreq-free-inside-free (Free algebras inside the free algebra)
In $R = k\langle a, b \rangle$, every element of $R a^2$ is a combination of words that end in $a^2$, and every element of $R b$ is a combination of words that end in $b$. So $R a^2 \cap R b = 0$, and by part 1 the elements $a^2$ and $b$ generate a free algebra. Its image is the span of the words in which every run of the letter $a$ has even length.
:::

::: check chk:oreq-jategaonkar

1. Show that two elements of the commutative ring $k[x]$ never generate a free algebra.
2. In Case 3, which step fails if $c$ is not central?
3. Show that $R a b \cap R a b^2 = 0$ in $k\langle a, b \rangle$.
:::
