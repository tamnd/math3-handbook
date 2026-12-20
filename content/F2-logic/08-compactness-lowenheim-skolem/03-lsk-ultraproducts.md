---
title: Ultraproducts
---

The proof of @thm:lsk-compactness finds a model of $T$ through derivations, and it shows no model. This section builds the model from the models of the finite subsets of $T$. The tool is the ultraproduct: it takes many structures and forms one structure, in which a sentence holds when it holds in "most" of the given structures. An ultrafilter of Chapter 2 says what "most" means. The ultrafilter lemma that we use is a form of the axiom of choice, and in this section we use the axiom of choice freely.

We write $\varphi(x_1, \dots, x_n)$ for a formula whose free variables are among $x_1, \dots, x_n$. For elements $a_1, \dots, a_n$ of a structure $\mathfrak{A}$ we write $\mathfrak{A} \models \varphi[a_1, \dots, a_n]$ when $\mathfrak{A} \models \varphi[s]$ for an assignment $s$ with $s(x_k) = a_k$ for each $k$. By the coincidence lemma (@thm:fol-coincidence), the values of $s$ at other variables do not matter. The rest of the chapter uses this notation.

## Ultrafilters on a set

Let $I$ be a nonempty set. An *ultrafilter on $I$* is an ultrafilter of the Boolean algebra $\mathcal{P}(I)$ of all subsets of $I$ (@def:bool-ultrafilter). By @def:bool-filter and @prop:bool-ultrafilter-char, a set $U$ of subsets of $I$ is an ultrafilter on $I$ if and only if:

1. $I \in U$ and $\emptyset \notin U$;
2. if $X \in U$ and $Y \in U$, then $X \cap Y \in U$;
3. if $X \in U$ and $X \subseteq Y \subseteq I$, then $Y \in U$;
4. for each $X \subseteq I$, $X \in U$ or $I \setminus X \in U$.

Read $X \in U$ as "$X$ is large". By parts 1 and 2, $X$ and $I \setminus X$ are not both large. By part 3 of @prop:bool-ultrafilter-char, if $X \cup Y$ is large, then $X$ or $Y$ is large. For each $i_0 \in I$ the set $\{X \subseteq I : i_0 \in X\}$ is an ultrafilter, the *principal* ultrafilter of $i_0$. If $\{i_0\} \in U$, then $U$ is the principal ultrafilter of $i_0$. Indeed, a set $X \in U$ meets $\{i_0\}$, since $X \cap \{i_0\} \in U$ is not empty. A set that contains $i_0$ contains $\{i_0\}$, so it lies in $U$ by part 3. A finite set in $U$ is a union of finitely many sets $\{i\}$, so one of these lies in $U$. Hence an ultrafilter that is not principal contains no finite set, and by part 4 it contains each set with a finite complement. The end of Chapter 2 showed that such ultrafilters exist on each infinite set. The next lemma gives the ultrafilters that we need.

::: lemma lem:lsk-fip (Ultrafilters that contain a family)
Let $\mathcal{X}$ be a set of subsets of $I$ such that each intersection $X_1 \cap \dots \cap X_k$ of finitely many members of $\mathcal{X}$, with $k \geq 1$, is nonempty. Then there is an ultrafilter $U$ on $I$ with $\mathcal{X} \subseteq U$.
:::

::: proof
Let $G$ be the set of the subsets $Y$ of $I$ such that $Y = I$ or $Y \supseteq X_1 \cap \dots \cap X_k$ for some $k \geq 1$ and $X_1, \dots, X_k \in \mathcal{X}$. Then $G$ is a filter of $\mathcal{P}(I)$: it contains $I$, it is closed under supersets, and if $Y \supseteq X_1 \cap \dots \cap X_k$ and $Y' \supseteq X'_1 \cap \dots \cap X'_l$, then $Y \cap Y'$ contains the intersection of all the $X_j$ and $X'_j$. It is proper, since each such intersection is nonempty. By the ultrafilter lemma (@thm:bool-ultrafilter-lemma), $G$ is contained in an ultrafilter $U$, and $\mathcal{X} \subseteq G \subseteq U$.
:::

::: lean lem:lsk-fip
:::

## The ultraproduct of structures

Let $(\mathfrak{A}_i)_{i \in I}$ be a family of $\mathcal{L}$-structures with universes $A_i$. The *product* $\prod_{i \in I} A_i$ is the set of the functions $a$ on $I$ with $a(i) \in A_i$ for each $i$. Think of $I$ as a set of columns, with $\mathfrak{A}_i$ in column $i$; an element $a$ of the product picks one element $a(i)$ in each column. For a formula $\varphi(x_1, \dots, x_n)$ and $a_1, \dots, a_n$ in the product, let
$$ \| \varphi[a_1, \dots, a_n] \| = \{ i \in I : \mathfrak{A}_i \models \varphi[a_1(i), \dots, a_n(i)] \} $$
be the set of the columns in which $\varphi$ holds.

::: definition def:lsk-ultraproduct (Ultraproduct)
Let $U$ be an ultrafilter on $I$. For $a, b \in \prod_{i \in I} A_i$ let $a \sim_U b$ when $\{i \in I : a(i) = b(i)\} \in U$, and write $[a]$ for the class of $a$. The **ultraproduct** $\prod_{i \in I} \mathfrak{A}_i / U$ is the $\mathcal{L}$-structure $\mathfrak{A}$ with universe $A = \{[a] : a \in \prod_{i \in I} A_i\}$ and:

1. $c^{\mathfrak{A}} = [a]$, where $a(i) = c^{\mathfrak{A}_i}$ for each $i$;
2. $f^{\mathfrak{A}}([a_1], \dots, [a_n]) = [b]$, where $b(i) = f^{\mathfrak{A}_i}(a_1(i), \dots, a_n(i))$ for each $i$;
3. $([a_1], \dots, [a_n]) \in R^{\mathfrak{A}}$ when $\| R(x_1, \dots, x_n)[a_1, \dots, a_n] \| \in U$.

When all $\mathfrak{A}_i$ are one structure $\mathfrak{B}$, the ultraproduct is the *ultrapower* $\mathfrak{B}^I / U$.
:::

::: lean def:lsk-ultraproduct
:::

The relation $\sim_U$ is an equivalence relation. It is reflexive since $I \in U$, and symmetric by its form. It is transitive by parts 2 and 3, since $\{i : a(i) = b(i)\} \cap \{i : b(i) = c(i)\} \subseteq \{i : a(i) = c(i)\}$. The definition does not depend on the choice of the representatives. If $a_k \sim_U a'_k$ for $k = 1, \dots, n$, then the set of the columns where $a_k(i) = a'_k(i)$ for all $k$ is an intersection of $n$ large sets, so it is large. In these columns the two sides of part 2 agree, and so do the two sides of part 3. So the two values of part 2 are equivalent, and the two sets of part 3 are both large or both not large, by part 3 of the list.

If $U$ is the principal ultrafilter of $i_0$, then $a \sim_U b$ means $a(i_0) = b(i_0)$, and the ultraproduct is isomorphic to $\mathfrak{A}_{i_0}$. So only ultrafilters that are not principal give new structures. @fig:lsk-ultraproduct shows the columns.

::: figure fig:lsk-ultraproduct {fig=f2-lsk-ultraproduct width=0.95}
An ultraproduct. The structures $\mathfrak{A}_0, \mathfrak{A}_1, \mathfrak{A}_2, \dots$ stand in columns. An element $[a]$ of the ultraproduct picks one element in each column; two choices name the same element when they agree in a large set of columns. A sentence $\sigma$ is true in some columns and false in others. The columns where it is true form a set $\| \sigma \|$, and $\sigma$ holds in the ultraproduct exactly when this set lies in $U$.
:::

::: example ex:lsk-ultrapower-n (An ultrapower of the natural numbers)
Let $U$ be an ultrafilter on $\mathbb{N}$ that is not principal, and let $\mathfrak{M} = \mathfrak{N}^{\mathbb{N}} / U$ be the ultrapower of the structure $\mathfrak{N}$ of @sec:lsk-uses. An element of $\mathfrak{M}$ is the class of a sequence $(a(0), a(1), a(2), \dots)$ of natural numbers. The value of the numeral $\bar{n}$ in $\mathfrak{M}$ is the class of the constant sequence $(n, n, n, \dots)$, by part 1 and part 2 of @def:lsk-ultraproduct. Let $d = [(0, 1, 2, 3, \dots)]$. For each $n$, the set of the columns $i$ with $n < i$ has a finite complement, so it lies in $U$, and $\bar{n}^{\mathfrak{M}} <^{\mathfrak{M}} d$. So $d$ lies above all numerals, as the element $c$ of @prop:lsk-nonstandard-n does. The next theorem shows that $\mathfrak{M}$ is a model of $\operatorname{Th}(\mathfrak{N})$.
:::

## Łoś's theorem

The values of terms are computed column by column. Let $t(x_1, \dots, x_n)$ be a term and $\mathfrak{A} = \prod_{i \in I} \mathfrak{A}_i / U$. Then the value of $t$ in $\mathfrak{A}$ at $[a_1], \dots, [a_n]$ is $[b]$, where $b(i)$ is the value of $t$ in $\mathfrak{A}_i$ at $a_1(i), \dots, a_n(i)$. This follows by induction on $t$ from parts 1 and 2 of @def:lsk-ultraproduct. Formulas are decided by the ultrafilter, as the next theorem says.

::: theorem thm:lsk-los (Łoś)
Let $U$ be an ultrafilter on $I$, let $\mathfrak{A} = \prod_{i \in I} \mathfrak{A}_i / U$, and let $\varphi(x_1, \dots, x_n)$ be a formula. For all $a_1, \dots, a_n \in \prod_{i \in I} A_i$,
$$ \mathfrak{A} \models \varphi[[a_1], \dots, [a_n]] \quad \text{if and only if} \quad \| \varphi[a_1, \dots, a_n] \| \in U . $$
In particular, a sentence $\sigma$ is true in $\mathfrak{A}$ if and only if $\{i \in I : \mathfrak{A}_i \models \sigma\} \in U$.
:::

We call @thm:lsk-los **Łoś's theorem**. We write $\vec{a}$ for $a_1, \dots, a_n$ and $[\vec{a}]$ for $[a_1], \dots, [a_n]$.

::: proof
By induction on the number of connectives and quantifiers in $\varphi$.

1. Atomic formulas. $\| \bot \| = \emptyset \notin U$, and $\bot$ is false in $\mathfrak{A}$. For $t = u$, the values of $t$ and $u$ at $[\vec{a}]$ are $[b]$ and $[b']$, with $b(i)$ and $b'(i)$ the values in column $i$. So $\mathfrak{A} \models (t = u)[[\vec{a}]]$ if and only if $\{i : b(i) = b'(i)\} \in U$, and this set is $\| (t = u)[\vec{a}] \|$. For $R(t_1, \dots, t_m)$ the same argument uses part 3 of @def:lsk-ultraproduct.
2. $\neg \varphi$. $\mathfrak{A} \models \neg \varphi[[\vec{a}]]$ if and only if $\| \varphi[\vec{a}] \| \notin U$, by the hypothesis of the induction. By parts 1 and 4 of the list of properties, this holds if and only if its complement $\| \neg \varphi[\vec{a}] \|$ is in $U$.
3. $\varphi \wedge \psi$. $\| (\varphi \wedge \psi)[\vec{a}] \| = \| \varphi[\vec{a}] \| \cap \| \psi[\vec{a}] \|$. By parts 2 and 3, it lies in $U$ if and only if both sets lie in $U$. By the hypothesis of the induction, this holds if and only if $\mathfrak{A}$ satisfies both $\varphi$ and $\psi$.
4. $\varphi \vee \psi$. $\| (\varphi \vee \psi)[\vec{a}] \| = \| \varphi[\vec{a}] \| \cup \| \psi[\vec{a}] \|$. A union of two sets lies in $U$ if and only if one of them does, by part 3 of the list and part 3 of @prop:bool-ultrafilter-char.
5. $\exists y \, \varphi(\vec{x}, y)$. Suppose that $\mathfrak{A} \models \exists y \, \varphi[[\vec{a}]]$. Then $\mathfrak{A} \models \varphi[[\vec{a}], [b]]$ for some $b$, and by the hypothesis of the induction $\| \varphi[\vec{a}, b] \| \in U$. This set is contained in $\| \exists y \, \varphi[\vec{a}] \|$, which is therefore in $U$. Conversely, let $X = \| \exists y \, \varphi[\vec{a}] \| \in U$. For each $i \in X$ choose $b(i) \in A_i$ with $\mathfrak{A}_i \models \varphi[\vec{a}(i), b(i)]$, and for $i \notin X$ let $b(i)$ be any element of $A_i$. Then $X \subseteq \| \varphi[\vec{a}, b] \|$, so this set is in $U$, and by the hypothesis of the induction $\mathfrak{A} \models \varphi[[\vec{a}], [b]]$. So $\mathfrak{A} \models \exists y \, \varphi[[\vec{a}]]$.

The cases $\varphi \to \psi$, $\varphi \leftrightarrow \psi$ and $\forall y \, \varphi$ are similar, and @exr:lsk-los-forall asks for them. The last sentence of the theorem is the case $n = 0$.
:::

::: lean thm:lsk-los
:::

@fig:lsk-los-step shows case 5. It is the only place in the proof that makes choices: one witness in each column, which is a use of the axiom of choice.

::: figure fig:lsk-los-step {fig=f2-lsk-los-step width=0.9}
The step for $\exists y \, \varphi$ in Łoś's theorem. In each column $i$ of the large set $X = \| \exists y \, \varphi[\vec{a}] \|$, a witness $b(i)$ is chosen (filled dots). Outside $X$ the element $b(i)$ is arbitrary (hollow dots). The element $[b]$ of the ultraproduct satisfies $\varphi$ with $[\vec{a}]$, since $\varphi$ holds in all columns of $X$.
:::

For an ultrapower $\mathfrak{B}^I / U$, a sentence holds in all columns or in none. So the ultrapower satisfies exactly the sentences that $\mathfrak{B}$ satisfies. In @ex:lsk-ultrapower-n the ultrapower $\mathfrak{M}$ is a model of $\operatorname{Th}(\mathfrak{N})$ with an element above all numerals: a nonstandard model built with no derivation and no use of compactness.

## Compactness from ultraproducts

::: corollary cor:lsk-compactness-ultraproduct (Compactness by ultraproducts)
Let $T$ be a set of sentences, and let each finite subset of $T$ have a model. Then an ultraproduct of models of the finite subsets of $T$ is a model of $T$.
:::

::: proof
Let $I$ be the set of the finite subsets of $T$, and for each $\Delta \in I$ choose a model $\mathfrak{A}_\Delta$ of $\Delta$. For $\sigma \in T$ let $X_\sigma = \{\Delta \in I : \sigma \in \Delta\}$. Finitely many of these sets have a common member: $\{\sigma_1, \dots, \sigma_k\} \in X_{\sigma_1} \cap \dots \cap X_{\sigma_k}$. By @lem:lsk-fip there is an ultrafilter $U$ on $I$ that contains each $X_\sigma$. Let $\mathfrak{A} = \prod_{\Delta \in I} \mathfrak{A}_\Delta / U$. For $\sigma \in T$ and $\Delta \in X_\sigma$, $\mathfrak{A}_\Delta$ is a model of $\Delta$, so $\mathfrak{A}_\Delta \models \sigma$. So $\{\Delta : \mathfrak{A}_\Delta \models \sigma\}$ contains $X_\sigma$ and lies in $U$. By @thm:lsk-los, $\mathfrak{A} \models \sigma$.
:::

This proof uses no derivation, and it works for languages of any size. It is the proof of compactness in Mathlib. It uses the ultrafilter lemma where the first proof used the completeness theorem.

## Outlook: infinitely small numbers

Let $\mathfrak{R}$ be the ordered field of the real numbers in the language $\{0, 1, +, -, \cdot, <\}$, and let $U$ be an ultrafilter on $\mathbb{N}$ that is not principal. The ultrapower $\mathfrak{R}^{\mathbb{N}} / U$ satisfies each sentence that $\mathfrak{R}$ satisfies. So it is an ordered field, each of its positive elements has a square root, and each polynomial of odd degree has a root in it. The element $\varepsilon = [(1, \tfrac{1}{2}, \tfrac{1}{3}, \dots)]$ is positive. For each real $r > 0$, the set of the columns $i$ with $\tfrac{1}{i + 1} < r$ has a finite complement, so $\varepsilon$ lies below the class of the constant sequence $r$. So $\varepsilon$ is an infinitely small positive number. Calculus with such numbers, in place of limits, is the subject of nonstandard analysis. N3 Real Analysis gives an outlook on it.

::: check chk:lsk-ultraproducts
1. Let $I = \{0, 1, 2\}$. Show that each ultrafilter on $I$ is principal.
2. In @ex:lsk-ultrapower-n, is $[(0, 1, 0, 1, 0, 1, \dots)]$ equal to $\bar{0}^{\mathfrak{M}}$ or to $\bar{1}^{\mathfrak{M}}$? Which sentence true in $\mathfrak{N}$ forces one of the two?
3. In the proof of @cor:lsk-compactness-ultraproduct, why can we not take $U$ to be the principal ultrafilter of one finite subset $\Delta$?
:::
