---
title: Exercises
---

::: exercise exr:cstr-one-element {level=1}
Find a formula without parameters that picks the subset $\{1, \{1\}\}$ of $V_3$. It is the row of @fig:cstr-opening without a formula. What do these two sets have in common?
:::

::: exercise exr:cstr-l-five {level=1}
Show that $L_5$ has 65536 elements. How many of them are not in $L_4$?
:::

::: exercise exr:cstr-omega-singleton {level=1}
Find the least $\beta$ with $\{\omega\} \in L_\beta$.
:::

::: exercise exr:cstr-finite-subsets {level=1}
Show that each finite subset of $L_\alpha$ is an element of $L_{\alpha + 1}$. Let $\lambda$ be a limit ordinal. Show that each finite subset of $L_\lambda$ is an element of $L_\lambda$.
:::

::: exercise exr:cstr-stage-element {level=2}
1. Show that $L_\alpha \in L_{\alpha + 1}$ and $L_\alpha \notin L_\alpha$, and that the rank of $L_\alpha$ is $\alpha$.
2. Let $\alpha$ be infinite and $b \in L_\alpha$. Show that $L_\alpha \setminus \{b\}$ is in $L_{\alpha + 1}$ and not in $L_\alpha$. How many new sets does the stage $\alpha + 1$ get?
:::

::: exercise exr:cstr-rank {level=2}
1. Show that the rank of a set $x \in \mathbf{L}$ is at most its order of construction.
2. Find a set for which the two numbers differ.
3. Suppose that $\mathbf{V} = \mathbf{L}$. Show that for each countable $\gamma$ there is a set of rank $\omega$ with an order of construction larger than $\gamma$.
:::

::: exercise exr:cstr-h-omega-one {level=2}
Prove: if $\mathbf{V} = \mathbf{L}$, then $L_{\omega_1} = H(\omega_1)$. For a set $x \in H(\omega_1)$ take a stage $L_\delta$ that contains $x$ and in which $\sigma$ is true, and a countable $X \preccurlyeq L_\delta$ that contains $x$ and all elements of $\operatorname{TC}(x)$. Then collapse $X$.
:::

::: exercise exr:cstr-l-of-a-cap {level=2}
Let $A$ be a set and $B = A \cap \mathbf{L}[A]$. Prove by induction that $L_\alpha[A] = L_\alpha[B]$ for each $\alpha$, without a use of @thm:cstr-l-of-a. Then find $\mathbf{L}[A]$ for $A = \{x\}$, where $x \notin \mathbf{L}$.
:::

::: exercise exr:cstr-l-singleton {level=2}
Let $x \subseteq \omega$. Show that $\mathbf{L}(\{x\}) = \mathbf{L}[x]$. Is the axiom of choice true in $\mathbf{L}(\{x\})$?
:::

::: exercise exr:cstr-v-l-hod {level=2}
Show that $\mathbf{V} = \mathbf{L}$ implies $\mathbf{HOD} = \mathbf{V}$. Give one proof with @thm:cstr-minimal. Give a second one that shows by induction on $\alpha$ that each element of $L_\alpha$ is ordinal definable.
:::

::: exercise exr:cstr-v-omega {level=2}
1. Show that $V_\omega = L_\omega$ and $V_{\omega + 1} \ne L_{\omega + 1}$. Can you name an element of the difference?
2. Suppose that $V_\alpha = L_\alpha$ for some $\alpha > \omega$. Show that $|\alpha| \ge 2^{\aleph_0}$.
3. Suppose that $\mathbf{V} = \mathbf{L}$. Show that for each $\gamma$ there is $\alpha > \gamma$ with $V_\alpha = L_\alpha$.
:::

::: exercise exr:cstr-new-reals {level=2}
We work in ZFC. Let $Z$ be the set of the countable ordinals $\alpha$ for which $L_{\alpha + 1} \setminus L_\alpha$ contains a subset of $\omega$.

1. Find two elements of $Z$.
2. Suppose that $\omega_1^{\mathbf{L}} = \omega_1$. Show that $Z$ is uncountable. Use @exr:cstr-h-omega-one in $\mathbf{L}$, and Cantor's theorem in $\mathbf{L}$.
:::

::: exercise exr:cstr-quantifiers {level=2 compute=true}
Find, for each of the 16 subsets of $V_3$, the smallest number of quantifiers in a formula without parameters that defines it. How many subsets need no quantifier, one, and two?
:::

::: exercise exr:cstr-lean {level=2 lean=true}
In Mathlib, `A.Definable₁ L s` says that the set `s` is definable in a structure for the language `L` with parameters from the set `A`. Prove in Lean that each subset of a finite structure is definable with parameters, as in @prop:cstr-def-finite.
:::

::: exercise exr:cstr-inner-model-test {level=3}
Call a class $N$ *almost universal* if each set $x \subseteq N$ is a subset of some $y \in N$. We work in ZF. Let $N$ be a transitive class that contains all ordinals.

1. Suppose that $N$ is almost universal, and that each axiom of separation is true in $N$. Show that $N$ is an inner model.
2. Show that each inner model is almost universal.
:::

::: exercise exr:cstr-dc {level=3}
Suppose that the axiom of dependent choice (@def:cho-dependent-choice) is true in $\mathbf{V}$. We show that it is true in $\mathbf{L}(\mathbb{R})$, where $\mathbb{R} = \mathcal{P}(\omega)$.

1. Find a class function $F$ from $\mathbf{Ord} \times \mathbb{R}$ onto $\mathbf{L}(\mathbb{R})$ that is definable in $\mathbf{L}(\mathbb{R})$. Give names to the elements of $\mathbf{L}(\mathbb{R})$ as in Section 2.8, but allow one real as a parameter.
2. Let $X \ne \emptyset$ and $R \subseteq X \times X$ be in $\mathbf{L}(\mathbb{R})$, and suppose that for each $x \in X$ there is $y \in X$ with $x \mathrel{R} y$. Use dependent choice in $\mathbf{V}$ to find a sequence of reals $r_0, r_1, \dots$ that leads to a sequence $x_0 \mathrel{R} x_1 \mathrel{R} x_2 \cdots$. Code the reals into one real.
:::

::: exercise exr:cstr-goedel-operations {level=3}
Gödel defined $\mathbf{L}$ also without codes of formulas. Let a tuple be $(x_1, \dots, x_n) = ((x_1, \dots, x_{n-1}), x_n)$, with $(x_1) = x_1$. We use the operations $\{X, Y\}$, $X \setminus Y$, $X \times Y$, $\operatorname{dom}(X) = \{u : \exists v\ (u, v) \in X\}$, and
$$ \begin{aligned} E(X) &= \{(u, v) \in X : u \in v\}, & X^{-1} &= \{(v, u) : (u, v) \in X\}, \\ Q(X) &= \{((u, v), w) : ((u, w), v) \in X\}, & R(X) &= \{((u, v), w) : (u, (v, w)) \in X\} . \end{aligned} $$

1. Find $E(A \times A)$ for $A = \{0, 1, 2\}$.
2. Let $i \ne j$ and $i, j \le n$. Show that $\{(x_1, \dots, x_n) \in A^n : x_i \in x_j\}$ comes from $A$ by finitely many of these operations.
3. Let $A$ be transitive. Show that $\{(x_1, \dots, x_n) \in A^n : (A, \in) \models \varphi[x_1, \dots, x_n]\}$ comes from $A$ by these operations, for each formula $\varphi$.
4. Conclude that each element of $\operatorname{Def}(A)$ comes from $A$ and finitely many elements of $A$ by these eight operations.
:::

::: exercise exr:cstr-hod-hod {level=4 source=mcaloon1974}
The sentence $\mathbf{V} = \mathbf{HOD}$ need not be true in the model $\mathbf{HOD}$. McAloon studied the sequence of models that we get if we form $\mathbf{HOD}$ again and again.

1. Follow the proof of part 1 of @thm:cstr-minimal with $\mathbf{HOD}$ in place of $\mathbf{L}$. At which step does it break?
2. Show in ZF that $\mathbf{L} \subseteq \mathbf{HOD}^{\mathbf{HOD}} \subseteq \mathbf{HOD}$, where $\mathbf{HOD}^{\mathbf{HOD}}$ is the class of the sets that $\mathbf{HOD}$ calls hereditarily ordinal definable.
3. Suppose that $\mathbf{HOD} = \mathbf{L}$. Is $\mathbf{V} = \mathbf{HOD}$ true in $\mathbf{HOD}$?
:::

## Talk about it

- Explain to a friend why a formula can name each subset of $V_4$, but not each subset of $V_\omega$.
- Gödel's $\mathbf{L}$ has only the sets that must exist. Is $\mathbf{V} = \mathbf{L}$ a good axiom for all of mathematics? Find one reason for it and one against it.
- *Teach it.* Take a person who lives in an inner model $N$ and who does the construction of $\mathbf{L}$ there. Explain why this person finds the same class $\mathbf{L}$ as we do.
- Project: Make a poster of the 16 subsets of $V_3$ with a formula for each. Ask your readers for shorter formulas, and check them by hand or with the program of Section 2.9.
