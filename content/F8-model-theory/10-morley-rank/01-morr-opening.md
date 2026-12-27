---
title: How large is a definable set?
---

Let $\mathfrak{M}$ be a structure. Some infinite definable sets are larger than others, but size as a cardinal does not see this: a line and a plane over $\mathbb{C}$ both have $2^{\aleph_0}$ points. We look for a measure of size that uses the definable sets themselves.

Start with the empty language and an infinite set $M$. Its definable subsets are the finite sets and their complements, the cofinite sets (use @thm:dfn-automorphism with the permutations of $M$ that fix the parameters). So $M$ has infinitely many disjoint definable subsets that are not empty, for example its points. But two infinite definable subsets of $M$ always meet. In $M^2$ there is more space. The columns $\{a\} \times M$ with $a \in M$ are infinitely many disjoint infinite definable sets.

This suggests a rule. Call a nonempty set of size at least $0$. Say that $X$ has size at least $n + 1$ if $X$ contains infinitely many disjoint definable sets of size at least $n$. Then $M$ has size at least $1$ and not at least $2$, and $M^2$ has size at least $2$.

::: example ex:morr-opening-plane (Points, curves and the plane)
Work in the field $\mathbb{C}$. A point contains one nonempty set, so its size is $0$ by the rule. The line $\mathbb{C}$ is infinite, so its size is at least $1$. The definable subsets of $\mathbb{C}$ are finite or cofinite, as Chapter 5 proves. Two cofinite sets meet, so the size of $\mathbb{C}$ is not at least $2$.

The parabola $C_0 = \{(x, y) : y = x^2\}$ is the image of $\mathbb{C}$ under the definable injection $x \mapsto (x, x^2)$. This map carries definable subsets to definable subsets and disjoint sets to disjoint sets. So the parabola has the same size as the line. The curves
$$ C_c = \{(x, y) : y = x^2 + c\} \qquad (c \in \mathbb{C}) $$
are disjoint, since $c = y - x^2$ is fixed by the point. So the plane has size at least $2$. Section 10.2 shows that it does not have size at least $3$. This needs an argument, since the plane has many more definable subsets than these curves.
:::

Two things can go wrong with the rule, and both have a cure.

*The rule sees only the parameters in the model.* Let $E$ be an equivalence relation on $M$ with exactly one class of size $n$ for each $n \geq 1$ and no other class. Section 10.5 shows that each definable subset of $M$ is finite or cofinite, so the rule does not give $M$ size at least $2$. But some elementary extension of $M$ has an infinite class. This class and its complement are both infinite. So the count of disjoint parts depends on the model that we look at. The cure is to count in a model that has enough elements, an $\aleph_0$-saturated one.

*The rule may have no end.* In $(\mathbb{Q}, <)$ the interval $(0, 1)$ contains the disjoint intervals $(\frac{1}{n+1}, \frac{1}{n})$ for $n \geq 1$. Each of them contains infinitely many disjoint intervals again, and so on. So $(0, 1)$ has size at least $n$ for each $n$. There are also sets that have size at least $n$ for each $n$ and whose parts do come to an end, after more steps than there are natural numbers. The cure is to count with [[ordinal|ordinals]], and to say $\infty$ if no ordinal is enough.

::: check chk:morr-opening

1. Let $M$ be an infinite set in the empty language. Find infinitely many disjoint definable subsets of $M^3$ that each have size at least $2$ by the rule.
2. Show by the rule that the circle $x^2 + y^2 = 1$ in $\mathbb{C}^2$ has size at least $1$, and find a definable bijection from the circle to $\mathbb{C} \setminus \{0\}$.
3. Let $E$ be an equivalence relation on $M$ with infinitely many classes, all of them infinite. Show that $M$ has size at least $2$.
:::
