---
title: Two theories at one time
---

A structure $\mathfrak{A}$ has two elementary extensions, and each one adds something that we want. Can one elementary extension contain both? And if two theories in different languages have models, when do they have a common model? Both questions ask for one structure that looks right from two sides.

## Elementary amalgamation

::: theorem thm:cpct-amalgamation (Elementary amalgamation)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be $\mathcal{L}$-structures and $A$ a subset of $M$ and of $N$, such that
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N} \models \varphi(a) $$
for each $\mathcal{L}$-formula $\varphi(x)$ and each finite tuple $a$ in $A$. Then there are an elementary extension $\mathfrak{K}$ of $\mathfrak{N}$ and an elementary embedding $g \colon \mathfrak{M} \to \mathfrak{K}$ with $g(a) = a$ for all $a \in A$. In particular, this holds if $A$ is the universe of a common elementary substructure of $\mathfrak{M}$ and $\mathfrak{N}$.
:::

::: proof
The assumption says that the inclusion of $A$ in $N$ is a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$ (@def:mstr-partial-elementary). So @thm:mstr-extend-map gives $\mathfrak{K}$ and $g$. The four steps of the method are in the proof of that theorem. If $\mathfrak{A} \preccurlyeq \mathfrak{M}$ and $\mathfrak{A} \preccurlyeq \mathfrak{N}$, then both sides of the equivalence say $\mathfrak{A} \models \varphi(a)$.
:::

::: figure fig:cpct-amalgam {fig=f8-cpct-amalgam width=0.6}
The square for a common elementary substructure $\mathfrak{A}$. All four arrows are elementary embeddings, and the two ways from $\mathfrak{A}$ to $\mathfrak{K}$ are the same map. The picture does not say which elements of $\mathfrak{M}$ and $\mathfrak{N}$ outside $\mathfrak{A}$ get the same image.
:::

@fig:cpct-amalgam shows the form in which we use the theorem most. If elementary embeddings $f_1 \colon \mathfrak{A} \to \mathfrak{M}$ and $f_2 \colon \mathfrak{A} \to \mathfrak{N}$ are given in place of inclusions, rename the elements such that both become inclusions.

::: example ex:cpct-amalgams (One gap, three amalgams)
Let $\mathfrak{A} = (\mathbb{Q}, <)$. Let $\mathfrak{M}$ be the order on $\mathbb{Q} \cup \{s\}$ and $\mathfrak{N}$ the order on $\mathbb{Q} \cup \{t\}$, where both $s$ and $t$ lie above the rational numbers $q$ with $q \leq 0$ or $q^2 < 2$, and below all others. All three are models of $\operatorname{DLO}$, and by @thm:dfn-dlo-qe they are elementary extensions of $\mathfrak{A}$. In an amalgam $\mathfrak{K}$ we can have $g(s) = t$. But $g(s) < t$ and $t < g(s)$ are possible too, for example in $\mathbb{Q} \cup \{s\} \cup \{t\}$ with more points between $s$ and $t$. So $\mathfrak{K}$ is not unique.
:::

## Two languages

Now let $\mathcal{L}_1$ and $\mathcal{L}_2$ be two languages with the common part $\mathcal{L}_0 = \mathcal{L}_1 \cap \mathcal{L}_2$. An embedding between an $\mathcal{L}_1$-structure and an $\mathcal{L}_2$-structure can respect only the common symbols. We say that a map is *$\mathcal{L}_0$-elementary* if it is elementary between the reducts to $\mathcal{L}_0$.

::: lemma lem:cpct-two-languages (One step between two languages)
Let $\mathfrak{M}$ be an $\mathcal{L}_1$-structure and $\mathfrak{N}$ an $\mathcal{L}_2$-structure. Let $A \subseteq M$, and let $f \colon A \to N$ be a partial elementary map between the reducts to $\mathcal{L}_0$. Then there are an elementary extension $\mathfrak{N}'$ of $\mathfrak{N}$, in the language $\mathcal{L}_2$, and an $\mathcal{L}_0$-elementary map $g \colon M \to N'$ that extends $f$.
:::

::: proof
We repeat the proof of @thm:mstr-extend-map and look at the languages.

*Step 1.* Take the constants $c_b$ for $b \in N$. For $m \in M \setminus A$ take a new constant $d_m$, and for $m \in A$ let $d_m$ be $c_{f(m)}$.

*Step 2.* Let $\Sigma$ contain the elementary diagram of $\mathfrak{N}$ in $\mathcal{L}_2$, and all sentences $\varphi(d_m)$ with an $\mathcal{L}_0$-formula $\varphi(x)$ and a tuple $m$ in $M$ with $\mathfrak{M} \models \varphi(m)$.

*Step 3.* The sentences of the second kind in a finite part have a conjunction $\psi(d_a, d_e)$, where $a$ is in $A$, the entries of $e$ are different elements outside $A$, and $\psi$ is an $\mathcal{L}_0$-formula.

*Step 4.* We have $\mathfrak{M} \models \exists y \, \psi(a, y)$. This is a formula of $\mathcal{L}_0$, so $\mathfrak{N} \models \exists y \, \psi(f(a), y)$. A witness in $N$ gives the values for the constants $d_e$, and $\mathfrak{N}_N$ with these values satisfies the finite part.

By compactness $\Sigma$ has a model. We can take its reduct to $\mathcal{L}_2$ as an elementary extension $\mathfrak{N}'$ of $\mathfrak{N}$, and $g(m)$ is the value of $d_m$. Since $\Sigma$ contains $\varphi(d_m)$ or $\neg \varphi(d_m)$ for each $\mathcal{L}_0$-formula, $g$ is $\mathcal{L}_0$-elementary.
:::

::: theorem thm:cpct-robinson (Robinson's joint consistency theorem)
Let $T_1$ be an $\mathcal{L}_1$-theory and $T_2$ an $\mathcal{L}_2$-theory, and let each of them have a model. Let $T_0$ be a complete theory in $\mathcal{L}_0 = \mathcal{L}_1 \cap \mathcal{L}_2$ with $T_1 \models T_0$ and $T_2 \models T_0$. Then $T_1 \cup T_2$ has a model.
:::

::: proof
Let $\mathfrak{M}_0$ be a model of $T_1$ and $\mathfrak{N}_0$ a model of $T_2$. Their reducts to $\mathcal{L}_0$ are models of the complete theory $T_0$. So they satisfy the same sentences, and the empty map between them is partial elementary. We use @lem:cpct-two-languages in both directions, in turn.

It gives an $\mathcal{L}_2$-elementary extension $\mathfrak{N}_1 \succcurlyeq \mathfrak{N}_0$ and an $\mathcal{L}_0$-elementary map $g_0 \colon M_0 \to N_1$. The inverse of $g_0$ is a partial elementary map for $\mathcal{L}_0$, from the subset $g_0(M_0)$ of $N_1$ to $M_0$. So there are an $\mathcal{L}_1$-elementary extension $\mathfrak{M}_1 \succcurlyeq \mathfrak{M}_0$ and an $\mathcal{L}_0$-elementary map $h_0 \colon N_1 \to M_1$ with $h_0(g_0(m)) = m$ for $m \in M_0$. Then we extend the inverse of $h_0$ to a map $g_1 \colon M_1 \to N_2$, and so on:
$$ M_0 \xrightarrow{g_0} N_1 \xrightarrow{h_0} M_1 \xrightarrow{g_1} N_2 \xrightarrow{h_1} M_2 \to \cdots , \qquad h_i(g_i(m)) = m , \quad g_{i + 1}(h_i(n)) = n . $$

The $\mathfrak{M}_i$ form an elementary chain in the language $\mathcal{L}_1$, and the $\mathfrak{N}_i$ one in $\mathcal{L}_2$. Let $\mathfrak{M}$ and $\mathfrak{N}$ be the unions. By @thm:mstr-elementary-chain, $\mathfrak{M}$ is a model of $T_1$ and $\mathfrak{N}$ is a model of $T_2$. For $m \in M_i$ we have $g_{i + 1}(m) = g_{i + 1}(h_i(g_i(m))) = g_i(m)$. So the $g_i$ together are one map $g \colon M \to N$. It is onto, since $n \in N_{i + 1}$ is the value of $g_{i + 1}$ at $h_i(n)$. Each $g_i$ is injective and keeps the symbols of $\mathcal{L}_0$. So $g$ is an isomorphism between the reducts to $\mathcal{L}_0$.

Now give each symbol of $\mathcal{L}_2$ that is not in $\mathcal{L}_1$ the meaning on $M$ that it has on $N$, moved by $g^{-1}$. The result is a structure for $\mathcal{L}_1 \cup \mathcal{L}_2$. Its reduct to $\mathcal{L}_1$ is $\mathfrak{M}$, and its reduct to $\mathcal{L}_2$ is isomorphic to $\mathfrak{N}$ by $g$. So it is a model of $T_1 \cup T_2$.
:::

The single maps $g_i$ are not onto. Only the back and forth between the two chains makes the union onto.

::: example ex:cpct-not-complete (The common theory must be complete)
Let $T_1$ say in the language $\{P\}$ that $P$ has exactly one element and that exactly one element is outside $P$. Let $T_2$ say in the language $\{Q\}$ that $Q$ has exactly one element and that exactly two are outside. The common language has only equality. Both theories have models, and $T_0 = \emptyset$ follows from both. But a model of both would have two and three elements. The theory $T_0$ is not complete: it does not decide the number of elements.
:::

::: check chk:cpct-joint

1. In which language is $\mathfrak{N}_0 \preccurlyeq \mathfrak{N}_1$ in the proof of @thm:cpct-robinson? Why is $\mathcal{L}_0$ not enough?
2. Let $\mathcal{L}_1 = \mathcal{L}_2$. What does @thm:cpct-robinson say?
3. Let $T_1$ and $T_2$ be theories with infinite models in the languages $\{P\}$ and $\{Q\}$, with different symbols $P$ and $Q$. Do they have a common model?
:::
