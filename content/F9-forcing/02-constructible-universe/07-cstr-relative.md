---
title: Adding a set
---

Let $x$ be a set of natural numbers that is not in $\mathbf{L}$. We want an inner model that contains $x$, and we want it as small as possible. So we do the construction of $\mathbf{L}$ again and let $x$ take part in it. There are two ways to do this. In the first one, $x$ is a question that each formula may ask: "is the number $n$ in $x$?" In the second one, $x$ is an object that is there from the start. For a set of numbers both ways give the same class. For other sets they do not.

For sets $A$ and $X$ let $\operatorname{Def}_A(X)$ be the set of the subsets of $X$ that are definable with parameters over the structure $(X, \in, A \cap X)$. The formulas have one more relation sign, and it is true for $b \in X$ if $b \in A$. For $A = \emptyset$ we get $\operatorname{Def}(X)$ again.

::: definition def:cstr-relative (Relative constructibility)
Let $A$ be a set. The classes $\mathbf{L}[A]$ and $\mathbf{L}(A)$ of **relative constructibility** are the unions of these stages, with unions at limit ordinals $\lambda$:
$$ \begin{aligned} L_0[A] &= \emptyset, & L_{\alpha + 1}[A] &= \operatorname{Def}_A(L_\alpha[A]), & L_\lambda[A] &= \bigcup_{\alpha < \lambda} L_\alpha[A] ; \\ L_0(A) &= \{A\} \cup \operatorname{TC}(A), & L_{\alpha + 1}(A) &= \operatorname{Def}(L_\alpha(A)), & L_\lambda(A) &= \bigcup_{\alpha < \lambda} L_\alpha(A) . \end{aligned} $$
:::

Square brackets mean that $A$ is a question, and round brackets mean that $A$ is an element. The start $L_0(A)$ is the least transitive set that contains $A$. If $A \in \mathbf{L}$, then nothing new comes, and both classes are $\mathbf{L}$.

::: theorem thm:cstr-l-of-a (What the two classes are the smallest one of)
Let $A$ be a set. ZF proves the following, as a schema.

1. $\mathbf{L}[A]$ is an inner model, $A \cap \mathbf{L}[A] \in \mathbf{L}[A]$, and the axiom of choice is true in $\mathbf{L}[A]$. If $N$ is an inner model with $A \cap N \in N$, then $\mathbf{L}[A] \subseteq N$.
2. $\mathbf{L}(A)$ is an inner model and $A \in \mathbf{L}(A)$. If $N$ is an inner model with $A \in N$, then $\mathbf{L}(A) \subseteq N$.
:::

::: proof
*Both classes are inner models.* The stages are transitive and they grow, as in @prop:cstr-levels. For $L_\alpha[A]$ we also get $L_\alpha[A] \cap \mathbf{Ord} = \alpha$ and $|L_\alpha[A]| = |\alpha|$ for infinite $\alpha$ by the same proof. In $L_\alpha(A)$ the ordinals form an ordinal $o_\alpha$, since the stage is transitive. It is definable over $L_\alpha(A)$, so $o_\alpha \in L_{\alpha + 1}(A)$, and $o_{\alpha + 1} > o_\alpha$. So $\mathbf{L}(A)$ contains all ordinals. The proofs of @lem:cstr-reflection for $\theta = \mathbf{Ord}$ and of @thm:cstr-zf use four facts only. A stage is a transitive set, the stages grow, limits are unions, and a new stage contains the definable subsets of the stage before. So these proofs give the axioms of ZF in both classes. For $\mathbf{L}[A]$ the lemma is used for formulas with the new relation sign too.

*The set $B = A \cap \mathbf{L}[A]$ is in $\mathbf{L}[A]$.* $B$ is a subset of the set $A$. By replacement there is $\alpha$ with $B \subseteq L_\alpha[A]$. Then $B = \{x \in L_\alpha[A] : x \in A\}$, and this set is in $\operatorname{Def}_A(L_\alpha[A])$.

*$\mathbf{L}[A] \subseteq N$ if $C = A \cap N \in N$.* For a parameter $C \in N$ the function $\alpha \mapsto L_\alpha[C]$ is absolute for $N$. The proof is the one of @prop:cstr-l-absolute, with one more atomic formula in the relation of truth. So $L_\alpha[C] \in N$ for each $\alpha$. Now $L_\alpha[A] = L_\alpha[C]$ by induction on $\alpha$: if $X = L_\alpha[A] = L_\alpha[C]$, then $X \subseteq N$, so $A \cap X = C \cap X$, and the next stages are equal. So $\mathbf{L}[A] \subseteq N$.

*Choice in $\mathbf{L}[A]$.* We use the last step for $N = \mathbf{L}[A]$ and $C = B$. It shows that $\mathbf{L}[A] = \mathbf{L}[B]$, and that the sentence "each set is in some $L_\alpha[B]$" is true in $\mathbf{L}[A]$. In $\mathbf{L}[A]$ we can now argue as in part 2 of @cor:cstr-v-equals-l. Each set is a subset of some $L_\alpha[B]$ with infinite $\alpha$, and this set has a bijection onto an ordinal. So each set has a well-order.

*$\mathbf{L}(A) \subseteq N$ if $A \in N$.* The set $L_0(A)$ is in $N$ by part 1 of @prop:absm-recursive-notions. The recursion from this start is absolute for $N$. So all stages are in $N$, and $N$ is transitive.
:::

The class $\mathbf{L}[A]$ need not contain $A$. It contains only the part $A \cap \mathbf{L}[A]$, which is all that its formulas can ask about. For a set $x \subseteq \omega$ this makes no difference: $\omega \subseteq \mathbf{L}[x]$, so $x \cap \mathbf{L}[x] = x$.

::: example ex:cstr-real (Adding one real)
Let $x \subseteq \omega$ with $x \notin \mathbf{L}$. The first stages of $\mathbf{L}[x]$ are $L_n[x] = V_n$ for $n \le \omega$. The set $x$ is in $L_{\omega + 1}[x]$, by the formula "$b \in x$". So $\mathbf{L}[x]$ is larger than $\mathbf{L}$ from the stage $\omega + 1$ on. It is a model of ZFC, and by the theorem it is the smallest inner model that contains $x$.

If we add an infinite set $x$ of even numbers and the set $y = \{n : 2n \in x\}$, then $\mathbf{L}[x] = \mathbf{L}[y]$. Each of the two sets is in the model of the other one, since it can be computed from it.
:::

## Where choice can be lost

Why does the proof of choice not work for $\mathbf{L}(A)$? In $\mathbf{L}[A]$ each stage has a list in the order type of an ordinal, and we get the next list from it. In $\mathbf{L}(A)$ we start with the set $\{A\} \cup \operatorname{TC}(A)$, and nobody gives us a list of this set. If it has a well-order in $\mathbf{L}(A)$, then we get lists for all stages, and choice is true in $\mathbf{L}(A)$. If it has none, then choice is false.

The most important case is $A = \mathbb{R}$. In this context we take $\mathbb{R} = \mathcal{P}(\omega)$. So $\mathbf{L}(\mathbb{R})$ is the smallest inner model that contains all the real numbers. Choice is true in $\mathbf{L}(\mathbb{R})$ exactly if $\mathbb{R}$ has a well-order in $\mathbf{L}(\mathbb{R})$. If $\mathbf{V} = \mathbf{L}$, this is the case, and then $\mathbf{L}(\mathbb{R}) = \mathbf{L}$. In general it may fail, and [@jech2003] treats such models. A weaker principle is safe: if the axiom of dependent choice holds in $\mathbf{V}$, then it holds in $\mathbf{L}(\mathbb{R})$ (@exr:cstr-dc). For this reason $\mathbf{L}(\mathbb{R})$ is a good place for analysis with a well-behaved theory of sets of reals. Chapter 11 looks there for a world in which each infinite game on the natural numbers has a winning strategy for one of the players.

::: check chk:cstr-relative
1. What is $\mathbf{L}[\omega]$? What is $\mathbf{L}(\{\omega, 5\})$?
2. Let $x, y \subseteq \omega$ and $y \in \mathbf{L}[x]$. Show that $\mathbf{L}[y] \subseteq \mathbf{L}[x]$.
3. Find a set $z \subseteq \omega$ such that $\mathbf{L}[z]$ contains two given sets $x, y \subseteq \omega$.
4. Which inner models contain all subsets of $\omega$? Name the smallest one.
:::
