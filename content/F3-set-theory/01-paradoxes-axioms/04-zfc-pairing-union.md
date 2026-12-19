---
title: Pairing, union and power set
---

Separation only makes smaller sets: each set that it gives is a subset of a set that you have. Applied to $\emptyset$, it gives nothing new, since each subset of $\emptyset$ is $\emptyset$. To build larger sets we need axioms that say that larger sets exist. This section gives three of them. With them, we can build from $\emptyset$ the sets $\{\emptyset\}$, $\{\emptyset, \{\emptyset\}\}$ and all the finite sets that you can write with braces.

## Pairing

::: definition def:zfc-pairing (Axiom of pairing)
The **axiom of pairing** states that for any sets $a$ and $b$ there is a set that contains both:
$$ \forall a \, \forall b \, \exists c \, (a \in c \wedge b \in c) . $$
:::

::: lean def:zfc-pairing
:::

The axiom gives some set $c$ with $a$ and $b$ in it, perhaps with other elements too. Separation then cuts out $\{x \in c : x = a \vee x = b\}$, which has exactly the elements $a$ and $b$. By extensionality it is unique, and we write it $\{a, b\}$, the *pair* of $a$ and $b$. For $a = b$ we get $\{a, a\} = \{a\}$, the *singleton* of $a$.

Many books state the axiom with "exactly": there is a set whose elements are exactly $a$ and $b$. The weak form of the axiom is easier to check in a model, and with separation it gives the strong form. We use the same pattern for union and power set.

::: example ex:zfc-first-sets (The first sets)
From $\emptyset$, pairing gives $\{\emptyset\}$, and then $\{\{\emptyset\}\}$ and $\{\emptyset, \{\emptyset\}\}$. These sets are all different. The set $\emptyset$ has no element, $\{\emptyset\}$ and $\{\{\emptyset\}\}$ have one element each, and they differ since $\emptyset \ne \{\emptyset\}$. The set $\{\emptyset, \{\emptyset\}\}$ has two elements. So pairing makes infinitely many sets, but each of them has at most two elements.
:::

## Union

::: definition def:zfc-union (Axiom of union)
The **axiom of union** states that for each set $A$ there is a set that contains each element of each element of $A$:
$$ \forall A \, \exists U \, \forall Y \, \forall x \, \bigl( (x \in Y \wedge Y \in A) \to x \in U \bigr) . $$
:::

::: lean def:zfc-union
:::

With separation we get the set $\bigcup A = \{x \in U : \exists Y \in A \; x \in Y\}$, the *union* of $A$. Its elements are the elements of the elements of $A$. For two sets, $A \cup B = \bigcup \{A, B\}$. This is the union of F1, and it needs two axioms: pairing to form $\{A, B\}$, and union to open it. @fig:zfc-pairing-union shows both axioms as operations on trees.

::: figure fig:zfc-pairing-union {fig=f3-zfc-pairing-union width=0.95}
Sets drawn as trees: the children of a node are its elements. Left: the pair $\{a, b\}$ is a new root over $a$ and $b$. Right: the union $\bigcup A$ removes the top level of $A$. Its elements are the grandchildren of the root of $A$, and an element that occurs under two children counts once.
:::

::: example ex:zfc-union-small (A union)
Let $A = \{\{1, 2\}, \{2, 3\}, \{4\}\}$. Then $\bigcup A = \{1, 2, 3, 4\}$. Let $B = \{\emptyset, \{\emptyset\}\}$. Its elements are $\emptyset$, which has no element, and $\{\emptyset\}$, whose element is $\emptyset$. So $\bigcup B = \{\emptyset\}$. Also $\bigcup \emptyset = \emptyset$ and $\bigcup \{a\} = a$ for each set $a$.
:::

With pairing and union we get each finite set that we can list. The set $\{a, b, c\}$ is $\{a, b\} \cup \{c\}$, and $\{a_1, \dots, a_n\}$ is $\{a_1, \dots, a_{n-1}\} \cup \{a_n\}$. This is a recursion in the metalanguage: for each list that you write down, the axioms give the set. Chapter 2 makes the natural numbers sets, and then "for each $n$" becomes a statement inside the theory.

## Power set

::: definition def:zfc-power-set (Axiom of power set)
The **axiom of power set** states that for each set $A$ there is a set that contains each subset of $A$:
$$ \forall A \, \exists P \, \forall x \, (x \subseteq A \to x \in P) . $$
:::

::: lean def:zfc-power-set
:::

With separation we get $\mathcal{P}(A) = \{x \in P : x \subseteq A\}$, the *power set* of $A$, whose elements are exactly the subsets of $A$. By @thm:cantor-power-set it is larger than $A$: there is no surjection from $A$ onto $\mathcal{P}(A)$. So the power set axiom is the first axiom that makes sets larger in size, and not only in number.

::: example ex:zfc-power-small (Power sets of small sets)
$\mathcal{P}(\emptyset) = \{\emptyset\}$, since the only subset of $\emptyset$ is $\emptyset$. Then $\mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$ and
$$ \mathcal{P}(\{\emptyset, \{\emptyset\}\}) = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\} . $$
Each step from $A$ to $\mathcal{P}(A)$ takes a set with $n$ elements to one with $2^n$ elements, so the sizes are $0, 1, 2, 4, 16, 65536$, and so on. Section 1.7 counts these sets with a program.
:::

The power set axiom is less innocent than it looks. It says that all the subsets of $A$ form a set, but it does not say which subsets there are. For a finite $A$ we can list them. For $A = \omega$, the set of natural numbers of Section 1.5, the subsets of $\omega$ include all the sets that we can define and many that we cannot. Questions about $\mathcal{P}(\omega)$, such as the continuum hypothesis of Chapter 8, are not decided by the axioms.

## Products need these axioms

The product $A \times B$ of F1 is a set of ordered pairs. Chapter 2 defines the pair $(a, b)$ as the set $\{\{a\}, \{a, b\}\}$. If $a \in A$ and $b \in B$, then $\{a\}$ and $\{a, b\}$ are subsets of $A \cup B$, so $(a, b)$ is a subset of $\mathcal{P}(A \cup B)$. So $A \times B$ is cut out by separation from $\mathcal{P}(\mathcal{P}(A \cup B))$. All four axioms of this section and Section 1.3 take part.

::: check chk:zfc-pairing-union
1. Compute $\bigcup \{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ and $\bigcup \bigcup \{\{\{\emptyset\}\}\}$.
2. Show that $\bigcup \mathcal{P}(A) = A$ for each set $A$.
3. Which axioms does the existence of $\{a, b, c\}$ use?
:::
