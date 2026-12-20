---
title: Compactness
---

Chapter 1 asked whether an infinite set of formulas can be unsatisfiable while each of its finite subsets is satisfiable (@sec:plf-consequence). The answer is no, and it follows from the two theorems of this chapter and one property of derivations: a derivation is finite, so it uses finitely many assumptions.

## The compactness theorem

::: definition def:psc-finitely-satisfiable (Finitely satisfiable)
A set $\Gamma$ of formulas is **finitely satisfiable** if each finite subset of $\Gamma$ is satisfiable.
:::

::: lean def:psc-finitely-satisfiable
:::

A satisfiable set is finitely satisfiable, since an assignment that satisfies $\Gamma$ satisfies each subset of $\Gamma$. The converse is the content of the theorem.

::: theorem thm:psc-compactness (Compactness)
1. A set of formulas is satisfiable if and only if it is finitely satisfiable.
2. For each set $\Gamma$ of formulas and each formula $\varphi$: $\Gamma \models \varphi$ if and only if $\Gamma_0 \models \varphi$ for some finite subset $\Gamma_0$ of $\Gamma$.
:::

::: proof
1. Let $\Gamma$ be finitely satisfiable. Each finite subset of $\Gamma$ is satisfiable, so it is consistent by @cor:psc-satisfiable-consistent. By part 4 of @prop:psc-consistent-iff, $\Gamma$ is consistent, and by @thm:psc-completeness it is satisfiable.
2. If $\Gamma_0 \models \varphi$ for a finite $\Gamma_0 \subseteq \Gamma$, then $\Gamma \models \varphi$, since each $v$ that satisfies $\Gamma$ satisfies $\Gamma_0$. Conversely, let $\Gamma \models \varphi$. By completeness $\Gamma \vdash \varphi$, by @prop:pnd-finite-assumptions $\Gamma_0 \vdash \varphi$ for a finite $\Gamma_0 \subseteq \Gamma$, and by soundness $\Gamma_0 \models \varphi$.
:::

::: lean thm:psc-compactness
:::

The **compactness theorem** is a statement about truth. It does not mention derivations, but our proof passes through them, and the finite size of a derivation is what makes it work. @sec:psc-konig gives a second proof that uses no derivations. Part 2 says that a consequence of an infinite set always has a finite reason. Part 1 says the same about unsatisfiability: an unsatisfiable set has a finite unsatisfiable subset.

::: example ex:psc-chain (A finite reason)
Let $\Gamma = \{p_0\} \cup \{p_n \to p_{n + 1} : n \in \mathbb{N}\}$. Then $\Gamma \models p_5$, and the finite subset $\{p_0, p_0 \to p_1, \dots, p_4 \to p_5\}$ already gives $p_5$. Add the formulas $\neg p_n \vee \neg p_{n + 1}$ for all $n$. The new set is unsatisfiable, and the finite subset $\{p_0, p_0 \to p_1, \neg p_0 \vee \neg p_1\}$ is unsatisfiable.
:::

The theorem has the name of a property of spaces. Give the set of all assignments, the functions from the variables to $\{0, 1\}$, a topology: the open sets are the unions of the sets of assignments that satisfy one formula. With this topology, part 1 says that the space is compact in the sense of N3. Chapter 8 proves the compactness theorem for first-order logic, where it has strong consequences for the size of models.

## Using compactness

Compactness lets us pass from finite objects to infinite ones. The method has three steps.

1. Write the infinite problem as a set $\Gamma$ of formulas, with one variable for each basic yes-or-no question about the object.
2. Show that each finite subset of $\Gamma$ is satisfiable. A finite subset mentions finitely many variables, and so it describes a finite part of the problem, which we solve by the finite case.
3. Compactness gives an assignment that satisfies $\Gamma$, and we read the infinite solution off it.

The variables of Chapter 1 are $p_0, p_1, \dots$. A problem often has variables with two or more indices, such as $p_{i, c}$ for a country $i$ and a color $c$. A bijection from the set of index pairs to $\mathbb{N}$, as in F1, Chapter 10, renames them to $p_0, p_1, \dots$, so we use the double indices freely.

::: example ex:psc-order (Extending an order)
Let $\leq$ be a [[partial-order|partial order]] (@def:partial-order) on a countable set $X$. We show that some [[total-order|total order]] on $X$ contains it. Take a variable $p_{x, y}$ for each pair of elements of $X$, read "$x$ comes before or equals $y$". Let $\Gamma$ contain, for all $x$, $y$, $z$ in $X$:
$$ p_{x, x}, \qquad p_{x, y} \wedge p_{y, x} \to \bot \ (x \neq y), \qquad p_{x, y} \wedge p_{y, z} \to p_{x, z}, \qquad p_{x, y} \vee p_{y, x}, $$
and $p_{x, y}$ for each pair with $x \leq y$. An assignment that satisfies $\Gamma$ defines a total order that contains $\leq$. A finite subset of $\Gamma$ mentions a finite set $Y \subseteq X$. The order $\leq$ restricted to $Y$ extends to a total order on $Y$, by putting a minimal element of $Y$ first and repeating. This total order on $Y$ satisfies the subset. By compactness $\Gamma$ is satisfiable. @exr:psc-order-extension asks for the details.
:::

::: check chk:psc-compactness
1. Is the set $\{p_0 \vee p_1, \neg p_0\} \cup \{p_n \to \neg p_{n + 1} : n \geq 1\}$ satisfiable? Is it finitely satisfiable?
2. Let $\Gamma$ be unsatisfiable. Must $\Gamma$ contain a single unsatisfiable formula?
3. Where did the proof of @thm:psc-compactness use that a derivation is finite?
:::
