---
title: The language of set theory
---

The rule of separation in Section 1.1 cuts $\{x \in A : P(x)\}$ out of a set $A$. Which properties $P$ may it use? The property "$x$ is a set that some person in this room can describe in ten words" is not a good one, since its meaning is not fixed. Zermelo asked for "definite" properties and did not say exactly what they are. The answer that set theory now uses is precise: a property is a formula of a small language. This section gives the language.

## Formulas

The language has variables $x$, $y$, $z$, $a$, $b$, $A$, $B$, and so on, which stand for sets. It has two signs between variables, $\in$ and $=$, and the logical signs of F1.

::: definition def:zfc-formula (Formula of set theory)
The *formulas of set theory* are built by these rules.

1. For variables $x$ and $y$, the strings $x \in y$ and $x = y$ are formulas. They are the atomic formulas.
2. If $\varphi$ and $\psi$ are formulas, then so are $\neg \varphi$, $(\varphi \wedge \psi)$, $(\varphi \vee \psi)$, $(\varphi \to \psi)$ and $(\varphi \leftrightarrow \psi)$.
3. If $\varphi$ is a formula and $x$ is a variable, then $\forall x \, \varphi$ and $\exists x \, \varphi$ are formulas.
:::

::: lean def:zfc-formula
:::

A variable is *free* in a formula when it has an occurrence that no quantifier binds, as in F1, Section 2.2. We write $\varphi(x)$ for a formula in which $x$ may be free, and $\varphi(x, p_1, \dots, p_k)$ when we want to name the other free variables, the *parameters*. F2 studies such formulas as objects. Here we use them as a precise form of "property", and we read them with the logic of F1.

All the other signs of this book are abbreviations. Each one stands for a formula in $\in$ and $=$.

::: example ex:zfc-abbreviations (Abbreviations)
1. $x \subseteq y$ stands for $\forall z \, (z \in x \to z \in y)$.
2. $x = \emptyset$ stands for $\forall z \, \neg (z \in x)$, that is, $x$ has no element.
3. $z = \{x, y\}$ stands for $\forall w \, (w \in z \leftrightarrow (w = x \vee w = y))$.
4. $z = \bigcup x$ stands for $\forall w \, (w \in z \leftrightarrow \exists y \, (y \in x \wedge w \in y))$.
5. $z = \mathcal{P}(x)$ stands for $\forall w \, (w \in z \leftrightarrow w \subseteq x)$, where $w \subseteq x$ is unfolded by item 1.
6. $\forall y \in x \; \varphi$ stands for $\forall y \, (y \in x \to \varphi)$, and $\exists y \in x \; \varphi$ for $\exists y \, (y \in x \wedge \varphi)$.
:::

The formula of item 3 does not say that $\{x, y\}$ exists. It says what it means for a set $z$ to be $\{x, y\}$. The axiom of pairing then says that such a $z$ exists. In the same way, each sign such as $\bigcup$ or $\mathcal{P}$ gets its meaning in two steps. A formula says when $z$ is the set, and an axiom or a theorem says that exactly one such $z$ exists.

The language is small, but it is enough for all of the mathematics of F1. The rest of this chapter and Chapter 2 show how to say "$f$ is a function from $A$ to $B$" and "$n$ is a natural number" in it. Each new word is an abbreviation of a formula, and the formula is long, but you never need to write it out.

## Classes

A formula $\varphi(x)$ with one free variable picks out the sets $x$ for which it is true. Sometimes these sets form a set, and sometimes they do not.

::: definition def:zfc-class (Class)
A **class** is a collection of the form $\{x : \varphi(x, p_1, \dots, p_k)\}$, where $\varphi$ is a formula and $p_1, \dots, p_k$ are fixed sets. The statement $a \in \{x : \varphi(x)\}$ is an abbreviation of $\varphi(a)$. A class $C$ *is a set* when there is a set $c$ with $\forall x \, (x \in c \leftrightarrow x \in C)$. A class that is not a set is a **proper class**.
:::

::: lean def:zfc-class
:::

A class is a manner of speaking. When we say "$a$ is in the class $C$", we mean that $a$ satisfies the formula of $C$. Classes are not objects of the theory, and no variable ranges over them. Each set $c$ is a class, given by the formula $x \in c$.

::: example ex:zfc-classes (Classes)
1. The class $\mathbf{V} = \{x : x = x\}$ of all sets.
2. The Russell class $\{x : x \notin x\}$.
3. The class $\{x : x = \{y, z\}$ for some $y$ and $z\}$ of all sets with at most two elements.
4. For a set $A$, the class $\{x : x \in A \wedge x \notin x\}$. It is a set, by the axiom of separation of Section 1.3.
:::

The first two classes are proper. For the Russell class, this is Russell's paradox. For $\mathbf{V}$, it is @thm:zfc-no-universal-set below. The third class is proper too (@exr:zfc-singletons-proper). So a class is a set only when the axioms give a set with the same elements.

We write classes in bold, as $\mathbf{V}$. The operations of F1 extend to classes. For classes $C$ and $D$, $C \subseteq D$ means that each set in $C$ is in $D$, and $C \cap D$ is the class given by the formula "$\varphi_C(x) \wedge \varphi_D(x)$". A function on a class, such as $x \mapsto \{x\}$ on $\mathbf{V}$, is a *class function*. It is given by a formula $\psi(x, y)$ such that for each $x$ in the class there is exactly one $y$ with $\psi(x, y)$. The axiom of replacement in Section 1.5 uses class functions.

::: pitfall
Do not quantify over classes. "For each class $C$" is not a statement of the language, since a variable stands only for a set. When a theorem is about all classes, it is a list of theorems, one for each formula, called a *schema*. The axioms of separation and replacement are schemas in this sense.
:::

## The axioms

The theory ZFC is a list of statements in this language. Each statement is called an axiom, and the theorems of set theory are the statements that follow from the axioms by the logic of F1. The next four sections give the axioms in this order:

1. extensionality and separation (Section 1.3);
2. pairing, union and power set (Section 1.4);
3. infinity and replacement (Section 1.5);
4. foundation and choice (Section 1.6).

The objects of the theory are sets and nothing else. There are no numbers, points or functions that are not sets. Chapter 2 builds all of them as sets. This makes the theory small, and it makes each object of F1 a set whose elements are sets, whose elements are sets, and so on down to $\emptyset$.

::: check chk:zfc-language
1. Write $x \cap y = \emptyset$ as a formula in $\in$ and $=$.
2. Write "$x$ has exactly one element" as a formula.
3. Is $\{x : x \in x\}$ a class? Is it a set? Give a reason for each answer, with the axiom of foundation of Section 1.6 for the second.
:::
