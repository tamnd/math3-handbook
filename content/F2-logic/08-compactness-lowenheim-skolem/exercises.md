---
title: Exercises
---

::: exercise exr:lsk-small-claims {level=1}
Use @thm:lsk-compactness or @cor:lsk-compactness-consequence.

1. Let $T$ be a theory and $\sigma$ a sentence that is true in each infinite model of $T$. Show that there is a number $n$ such that $\sigma$ is true in each model of $T$ with at least $n$ elements.
2. Let $\mathcal{L} = \{ < \}$. Show that $\operatorname{Th}(\mathbb{N}, <)$ has a model with an element that has infinitely many elements below it.
3. Let $T$ have a model in which $P$ has exactly $n$ elements, for each $n \geq 1$. Show that $T$ has a model in which $P$ is infinite.
:::

::: exercise exr:lsk-q-substructures {level=1}
Which of these substructures of $(\mathbb{Q}, <)$ are elementary substructures: $(\mathbb{Z}, <)$; the positive rationals with the order; the rationals in the interval $(0, 1)$ with the order; the set $\{0\}$? Use the Tarski-Vaught test and the method of @ex:lsk-q-in-r.
:::

::: exercise exr:lsk-finite-filters {level=1}
Let $I$ be a finite set with $n$ elements. Show that each proper filter of $\mathcal{P}(I)$ is the principal filter $\{ Y : X \subseteq Y \}$ of a nonempty set $X \subseteq I$. Count the proper filters and the ultrafilters on $I$, and list them for $I = \{0, 1, 2\}$.
:::

::: exercise exr:lsk-finite-ultrapower {level=1}
Let $\mathfrak{A}$ be a finite structure and $U$ an ultrafilter on a set $I$. Show that the diagonal embedding of @prop:lsk-diagonal is a bijection from $A$ onto $A^I / U$. So $\mathfrak{A}^I / U \cong \mathfrak{A}$. Hint: a function $a \colon I \to A$ takes finitely many values.
:::

::: exercise exr:lsk-finite-variants {level=2}
Let $\mathcal{L}$ be a language.

1. Show that no set of sentences has as its models exactly the finite structures with an even number of elements.
2. Show that the infinite structures are the models of $\{ \lambda_n : n \geq 1 \}$, but not of a finite set of sentences.
:::

::: exercise exr:lsk-char-zero {level=2}
Show that there is no finite set of sentences of $\mathcal{L}_{\mathrm{ring}}$ whose models are exactly the fields of characteristic $0$. Hint: a finite set may be replaced by one sentence, and @prop:lsk-char-p applies to it.
:::

::: exercise exr:lsk-shifted-n {level=2}
Let $\mathfrak{B} = (\mathbb{N}, <)$ and let $\mathfrak{A}$ be its substructure on $\mathbb{N} \setminus \{0\}$. Show that $n \mapsto n - 1$ is an isomorphism from $\mathfrak{A}$ onto $\mathfrak{B}$, so $\mathfrak{A} \equiv \mathfrak{B}$. Then give a formula $\varphi(x)$ and an element $a \in A$ such that $\mathfrak{A} \models \varphi[a]$ and $\mathfrak{B} \models \varphi[a]$ fails. Which witness does the Tarski-Vaught test miss?
:::

::: exercise exr:lsk-char-p-converse {level=2}
Let $\sigma$ be a sentence of $\mathcal{L}_{\mathrm{ring}}$ that is true in each field of characteristic $p$, for infinitely many primes $p$. Show with @prop:lsk-char-p that $\sigma$ is true in some field of characteristic $0$. Give an example that shows that $\sigma$ need not be true in each field of characteristic $0$.
:::

::: exercise exr:lsk-compute {level=2 compute=true}
Write a program that evaluates sentences of the language $\{0, 1, +, \cdot\}$ in $\mathbb{F}_p$, for example with `Structure` and `True` of examples/F2/fol. For each prime $p < 200$ evaluate: $\neg (1 + 1 = 0)$; $\exists x \, (x \cdot x = 1 + 1)$; $\exists x \, (x \cdot x + 1 = 0)$; $\exists x \, (x \cdot x + 1 + 1 = 0)$; the disjunction of the last three; $\exists x \, \exists y \, (x \cdot x + y \cdot y + 1 = 0)$; $\forall x \, (x \cdot x \cdot x = x)$; $\forall x \, \exists y \, (y \cdot y \cdot y = x)$; $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$. Which sentences hold for all large $p$ in your data? Which of them hold in $\mathbb{Q}$? Compare with @prop:lsk-char-p and @exr:lsk-char-p-converse, and find a pattern for the primes at which the last but one sentence fails.
:::

::: exercise exr:lsk-ultrapower-order {level=2}
Let $\mathfrak{M} = \mathfrak{N}^{\mathbb{N}} / U$ be as in @ex:lsk-ultrapower-n, with $d = [(0, 1, 2, 3, \dots)]$ and $e = [(0, 2, 4, 6, \dots)]$. Show that $d + d = e$ and $d < e$ in $\mathfrak{M}$. The sentence $\forall x \, \exists y \, (y + y = x \vee S(y + y) = x)$ is true in $\mathfrak{N}$. Show that $d$ is even in $\mathfrak{M}$ if the set of even numbers lies in $U$, and odd otherwise.
:::

::: exercise exr:lsk-los-forall {level=3}
Complete the proof of @thm:lsk-los: prove the cases $\varphi = (\psi \to \chi)$, $\varphi = (\psi \leftrightarrow \chi)$ and $\varphi = \forall y \, \psi$. Use the properties of an ultrafilter in the list of @sec:lsk-ultraproducts. Which property does each case use, and which case would fail for a filter that is not an ultrafilter?
:::

::: exercise exr:lsk-automorphisms {level=3}
Let $\mathfrak{A} \subseteq \mathfrak{B}$. Suppose that for each finite set $F \subseteq A$ and each $b \in B$ there is an isomorphism $h$ from $\mathfrak{B}$ onto $\mathfrak{B}$ with $h(a) = a$ for each $a \in F$ and $h(b) \in A$. Show that $\mathfrak{A} \preccurlyeq \mathfrak{B}$. Explain how @ex:lsk-q-in-r and @exr:lsk-q-substructures use this.
:::

::: exercise exr:lsk-elementary-union {level=3}
Let $\mathfrak{A}_0 \preccurlyeq \mathfrak{A}_1 \preccurlyeq \mathfrak{A}_2 \preccurlyeq \dots$ be a chain of $\mathcal{L}$-structures, and let $\mathfrak{A}$ be the structure on $A = \bigcup_k A_k$ that agrees with each $\mathfrak{A}_k$ on $A_k$. Show that $\mathfrak{A}_k \preccurlyeq \mathfrak{A}$ for each $k$. Prove by induction on $\varphi$ that, for $\vec{a}$ in $A_k$, $\mathfrak{A}_k \models \varphi[\vec{a}]$ if and only if $\mathfrak{A} \models \varphi[\vec{a}]$.
:::

::: exercise exr:lsk-finite-below {level=3}
Let $\mathcal{L} = \{ < \}$. Show that there is no set of sentences whose models are exactly the linear orders in which each element has finitely many elements below it. Compare with @prop:lsk-well-order-not-axiomatizable: which of the two classes contains the other?
:::

::: exercise exr:lsk-connected {level=3}
Let $\mathcal{L} = \{ E \}$ with a binary relation symbol. A graph is a model of the sentences that say that $E$ is symmetric and irreflexive, and it is connected when each two vertices are joined by a finite path along $E$. Show that no set of sentences of $\mathcal{L}$ has the connected graphs as its models. Add constants $c$ and $d$ and, for each $n$, the sentence $\delta_n$ that says that there is no path of length $n$ from $c$ to $d$. Use a path of many vertices for the finite subsets.
:::

::: exercise exr:lsk-los {level=4 source=los1955}
Read the statement of the theorem on ultraproducts in [@los1955]. Write it in the notation of @def:lsk-ultraproduct, and compare its hypotheses with @thm:lsk-los. Then prove the following form of the theorem for the ultrapower. For each formula $\varphi(x_1, \dots, x_n)$ and $a_1, \dots, a_n \in B^I$, the set $\| \varphi[a_1, \dots, a_n] \|$ lies in $U$ if and only if $\mathfrak{B}^I / U \models \varphi[[a_1], \dots, [a_n]]$. Give a proof by induction that uses only the connectives $\neg$ and $\wedge$ and the quantifier $\exists$.
:::

::: exercise exr:lsk-skolem {level=4 source=skolem1934}
In [@skolem1934] a structure that satisfies the true sentences of arithmetic and is not isomorphic to $\mathfrak{N}$ is built from functions on $\mathbb{N}$, with no ultrafilter. Prove the step that replaces the ultrafilter. Let $S_0, S_1, S_2, \dots$ be a list of subsets of $\mathbb{N}$. Construct an infinite set $J \subseteq \mathbb{N}$ such that, for each $k$, $J \cap S_k$ is finite or $J \setminus S_k$ is finite. Hint: choose infinite sets $J_0 \supseteq J_1 \supseteq \dots$ with $J_{k + 1} \subseteq S_k$ or $J_{k + 1} \cap S_k = \emptyset$, and take one element from each. Then explain why, for the countably many sets $\| \varphi[f_1, \dots, f_n] \|$ with $f_i$ in a countable set of functions, such a $J$ can play the part of $U$ in @thm:lsk-los.
:::

::: exercise exr:lsk-lowenheim {level=4 source=lowenheim1915}
Read the statement of the main theorem of [@lowenheim1915], which is written in the calculus of relatives. Prove the following case of it in the language of this chapter. Let $\mathcal{L}$ have only relation symbols, and let $\sigma = \forall x \, \exists y \, \varphi(x, y)$ with $\varphi$ quantifier-free. Let $\mathfrak{B}$ be a model of $\sigma$, $b_0 \in B$ and $g \colon B \to B$ a function with $\mathfrak{B} \models \varphi[b, g(b)]$ for each $b$. Show that the substructure on $\{ b_0, g(b_0), g(g(b_0)), \dots \}$ is a countable model of $\sigma$. Which sentences of the form $\forall x \, \forall y \, \exists z \, \varphi$ can you treat in the same way?
:::
