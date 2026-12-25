---
title: Countable ordinals
---

The ordinals in @fig:wo-opening are all countable: each is the type of a well-order on a countable set. They are also all drawn inside the interval $[0, 1]$ of rationals. This is no accident. This section shows that each countable ordinal is the type of a well-ordered set of rational numbers, gives such sets for some large countable ordinals, and names the first ordinal that is not countable.

An ordinal is *countable* if it is a countable set in the sense of F1 (F1, Section 10.3): finite or equinumerous to $\mathbb{N}$. The ordinals $n$, $\omega$, $\omega + 1$, $\omega \cdot 2$ and $\omega^2$ are countable. The last one is the type of $\mathbb{N} \times \mathbb{N}$, which is countable by F1 (@prop:card-product-countable).

## Countable orders inside the rationals

::: theorem thm:wo-countable-in-q (Countable orders embed in ℚ)
Let $(A, <)$ be a countable linear order. Then there is an increasing map $f : A \to \mathbb{Q}$. Its image is a subset of $\mathbb{Q}$ isomorphic to $A$. In particular, each countable ordinal is the order type of a well-ordered subset of $\mathbb{Q}$, and even of $\mathbb{Q} \cap (0, 1)$.
:::

::: proof
List the elements of $A$ as $a_0, a_1, a_2, \dots$, with no repeats (a finite list if $A$ is finite). We define $f(a_n)$ by recursion on $n$, so that $f$ is increasing on $\{a_0, \dots, a_n\}$ at each step. Put $f(a_0) = 0$. Suppose $f(a_0), \dots, f(a_{n-1})$ are defined. Let $L$ be the set of the $f(a_i)$ with $i < n$ and $a_i < a_n$, and $U$ the set of the $f(a_i)$ with $i < n$ and $a_i > a_n$. Each element of $L$ is below each element of $U$, since $f$ is increasing so far. Put
$$ f(a_n) = \begin{cases} (\max L + \min U)/2 & \text{if } L \text{ and } U \text{ are nonempty,} \\ \max L + 1 & \text{if only } L \text{ is nonempty,} \\ \min U - 1 & \text{if only } U \text{ is nonempty,} \\ 0 & \text{if } n = 0 . \end{cases} $$
Then $f(a_n)$ is above each element of $L$ and below each element of $U$, so $f$ is increasing on $\{a_0, \dots, a_n\}$. So $f$ is increasing on $A$. To land in $(0, 1)$, follow $f$ by the increasing map $x \mapsto \tfrac{1}{2} + \tfrac{x}{2(1 + |x|)}$, which takes $\mathbb{Q}$ into $\mathbb{Q} \cap (0, 1)$.
:::

::: lean thm:wo-countable-in-q
:::

The proof uses only one property of $\mathbb{Q}$: between two rationals there is a third, and there is no least or greatest rational. It makes no choices beyond the list of $A$, since each value is given by a formula. It is half of Cantor's back-and-forth argument, which shows that each nonempty countable dense linear order with no end points is isomorphic to $\mathbb{Q}$ (@exr:wo-embed-in-q).

The converse is free: a subset of $\mathbb{Q}$ is countable, as $\mathbb{Q}$ is. So the countable ordinals are exactly the types of the well-ordered subsets of $\mathbb{Q}$. The same holds with $\mathbb{R}$ in place of $\mathbb{Q}$: a well-ordered subset of $\mathbb{R}$ is countable, although $\mathbb{R}$ is not (@exr:wo-real-countable).

## Large countable ordinals, drawn

The proof of @thm:wo-countable-in-q gives a set of rationals, but not a picture. For the ordinals of @fig:wo-opening we can do better, and place the points by a rule.

*The ordinal $\omega$.* Put $n$ at $1 - 2^{-n}$. The points $0, \tfrac{1}{2}, \tfrac{3}{4}, \tfrac{7}{8}, \dots$ climb toward 1 and never reach it.

*The ordinal $\omega^2$.* Cut $[0, 1)$ into the pieces $I_j = [1 - 2^{-j}, 1 - 2^{-(j+1)})$ for $j = 0, 1, 2, \dots$ Each piece is a half-open interval of length $2^{-(j+1)}$. Put a copy of $\omega$ into $I_j$, scaled down, as above. The copy in $I_j$ comes before the copy in $I_{j+1}$, so the order is the lexicographic order on $\mathbb{N} \times \mathbb{N}$, of type $\omega^2$. @fig:wo-omega-squared-q shows the first copies.

::: figure fig:wo-omega-squared-q {fig=f3-wo-omega-squared-q width=0.95}
The ordinal $\omega^2$ as a set of rationals. A scaled copy of $\omega$ fills the piece $[0, \tfrac{1}{2})$ and crowds toward $\tfrac{1}{2}$, the next copy fills $[\tfrac{1}{2}, \tfrac{3}{4})$, and so on. The copies crowd toward 1, which is not in the set.
:::

*The ordinals $\omega^n$.* The same step, done again, gives $\omega^3$: put a copy of the set for $\omega^2$ into each piece $I_j$. By induction on $n$ there is a set $Q_n \subseteq [0, 1)$ of rationals of type $\omega^n$, where $\omega^n$ names the type of $\mathbb{N}^n$ in the lexicographic order.

*The ordinal $\omega^\omega$.* Put a scaled copy of $Q_j$ into the piece $I_j$, for each $j$. The result has a copy of $\omega^0 = 1$, then a copy of $\omega^1$, then a copy of $\omega^2$, and so on, one after the other. Its type is called $\omega^\omega$. It is the least ordinal above all the $\omega^n$, as Chapter 5 shows.

*The ordinal $\varepsilon_0$.* Chapter 5 defines $\omega^\alpha$ for each ordinal $\alpha$. The type of $\omega$ copies of $\omega^\alpha$ in a row is $\omega^{\alpha + 1}$, as above, and a limit step stacks blocks one after another, as for $\omega^\omega$. This gives the ordinals $\omega^{\omega^\omega}$, then $\omega^{\omega^{\omega^\omega}}$, and so on. The least ordinal above all of them is called $\varepsilon_0$. Chapter 5 shows that it is the least ordinal $\varepsilon$ with $\omega^\varepsilon = \varepsilon$, and that it is countable. So by @thm:wo-countable-in-q it too is the type of a set of rationals. It is the ordinal behind Goodstein's theorem in Chapter 5.

Each of these sets is a set of rationals with a simple rule, and each is well-ordered. The order types grow fast, but all of them are countable, and all of them fit in $[0, 1)$.

## The first uncountable ordinal

Are all ordinals countable? No. A countable ordinal is the type of a well-order on a subset of $\mathbb{N}$, and the well-orders on subsets of $\mathbb{N}$ form a set $\mathcal{W}$, a subset of $\mathcal{P}(\mathbb{N} \times \mathbb{N})$. By replacement the order types of the elements of $\mathcal{W}$ form a set
$$ \omega_1 = \{\operatorname{type}(R) : R \in \mathcal{W}\} , $$
the set of all countable ordinals. It is transitive, since an element of a countable ordinal is a subset of it and so countable. By @prop:wo-sup it is an ordinal. If $\omega_1$ were countable, then $\omega_1 \in \omega_1$, which is false. So $\omega_1$ is the least ordinal that is not countable: each smaller ordinal is an element of it, and so countable.

The argument uses no choice. Chapter 6 runs it for any set in place of $\mathbb{N}$, as Hartogs' theorem, and uses the ordinal $\omega_1$ there as the first uncountable cardinal.

::: pitfall
The ordinal $\omega_1$ is not the type of any subset of $\mathbb{Q}$ or of $\mathbb{R}$, by @exr:wo-real-countable. So the method of this section, which draws ordinals as rows of points in $[0, 1)$, stops at $\omega_1$. A picture of $\omega_1$ as a line must have an uncountable set of points, each with only countably many points to its left.
:::

::: check chk:wo-countable
1. Give the first five values $f(a_0), \dots, f(a_4)$ of the proof of @thm:wo-countable-in-q for the order $\mathbb{N}$ listed as $3, 0, 1, 4, 2$.
2. In the set for $\omega^2$, which rational stands for the point $(2, 1)$?
3. Is $\omega + 5$ an element of $\omega_1$? Is $\omega_1$ an element of $\omega_1 + 1$?
:::
