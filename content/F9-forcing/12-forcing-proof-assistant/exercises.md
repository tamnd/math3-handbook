---
title: Exercises
---

Without another remark, $\mathbb{B}$ is a complete Boolean algebra with $0 \ne 1$, and $\sigma$, $\tau$ are the names of @ex:fpax-membership.

::: exercise exr:fpax-tree-three {level=1}
Draw the tree of the ordinal $3 = \{0, 1, 2\}$ in which each element of each set has exactly one branch. How many points does it have? Guess the number for the ordinal $n$, and prove it.
:::

::: exercise exr:fpax-tree-one {level=1}
Give two trees for the set $\{0\}$ with different index types at the root. Prove by the definition that they are equal as sets.
:::

::: exercise exr:fpax-reflexive {level=1}
Let $\rho = \{(\emptyset, a), (\check{1}, b)\}$ over the algebra $\{0, a, b, 1\}$. Compute $\lVert \emptyset \in \rho \rVert$ and $\lVert \check{1} \in \rho \rVert$. Then compute $\lVert \rho = \rho \rVert$ from the definition.
:::

::: exercise exr:fpax-pairing-data {level=1}
Write the axiom of pairing with numbers, counted from the inside. Then write it with $\forall$, $\neg$, $\leftrightarrow$ and $\vee$ only, so without $\exists$. How many quantifiers does it have?
:::

::: exercise exr:fpax-tree-ext {level=2}
Prove the axiom of extensionality for trees. If each tree $z$ is an element of $x$ exactly when it is an element of $y$, then $x$ and $y$ are equal as sets.
:::

::: exercise exr:fpax-three-atoms {level=2}
Let $\mathbb{B}$ be the algebra of all subsets of $\{1, 2, 3\}$. Let $\sigma = \{(\emptyset, \{1\})\}$ and $\tau = \{(\emptyset, \{1, 2\}), (\sigma, \{2, 3\})\}$. Compute $\lVert \sigma \in \tau \rVert$ and $\lVert \emptyset \in \tau \rVert$. Check the result in each of the three worlds.
:::

::: exercise exr:fpax-eight-names {level=2}
Take the eight names of Section 5.1 with elements of $\{0, a, b, 1\}$ in the place of the conditions: for $S \subseteq \{1, a, b\}$ let $\sigma_S = \{(\emptyset, s) : s \in S\}$, and let $\bar{S} = \bigvee S$. Show that $\lVert \sigma_S = \sigma_T \rVert$ is $(\bar{S} \Rightarrow \bar{T}) \wedge (\bar{T} \Rightarrow \bar{S})$. Check parts 1 to 3 of @prop:fpax-bvm-equality for these names. For how many of the $64$ pairs is the value $1$?
:::

::: exercise exr:fpax-bounded {level=2}
Prove the second formula of @lem:fpax-bounded. Then compute $\lVert \forall x \in \tau\ (x \in \sigma) \rVert$.
:::

::: exercise exr:fpax-supremum {level=2}
Prove @prop:fpax-forcing-values. Show first, for $S \subseteq \mathbb{B}$ and $v, w \in \mathbb{B}$:

1. $e(p) \le \bigvee S$ if and only if the set of all $q$ with $e(q) \le s$ for some $s \in S$ is dense below $p$;
2. $e(p) \le (v \Rightarrow w)$ if and only if each $q \le p$ with $e(q) \le v$ has $e(q) \le w$.
:::

::: exercise exr:fpax-union {level=2}
Prove that the name of the union in @thm:fpax-bvm-zfc is right. Which law of complete Boolean algebras do you use?
:::

::: exercise exr:fpax-maximum {level=2}
Prove the maximum principle, @lem:fpax-maximum. Write the values $\lVert \varphi(\tau) \rVert$ as a list $(v_\xi)_{\xi < \lambda}$, and look at $a_\xi = v_\xi \wedge \neg \bigvee_{\eta < \xi} v_\eta$.
:::

::: exercise exr:fpax-con {level=2}
Lean proves that ZFC is consistent, with the model `ZFSet.{0}`. In which universe is this model? Why does this not contradict @thm:inc-second? What does that theorem say about a proof of the consistency of Lean inside Lean?
:::

::: exercise exr:fpax-atomic {level=3}
Let $\mathbb{B}$ be the algebra of all subsets of a nonempty set $I$. For $i \in I$ and a name $\sigma$ let $\sigma_i = \{\pi_i : (\pi, A) \in \sigma,\ i \in A\}$. Show for each formula $\varphi$: $i \in \lVert \varphi(\sigma) \rVert$ if and only if $\varphi(\sigma_i)$ is true. What is the value of CH? Why does such an algebra not help for independence?
:::

::: exercise exr:fpax-foundation {level=3}
Prove that the axiom of foundation has the value $1$.
:::

::: exercise exr:fpax-ultrafilter {level=3}
Let $U$ be an ultrafilter on $\mathbb{B}$. For names let $\sigma \sim \tau$ if $\lVert \sigma = \tau \rVert \in U$, and $\sigma \mathrel{E} \tau$ if $\lVert \sigma \in \tau \rVert \in U$. Show that a sentence is true in the structure $(\mathbf{V}^{\mathbb{B}}, \sim, E)$ if and only if its value is in $U$. Where do you use the maximum principle? Must $E$ be well-founded?
:::

::: exercise exr:fpax-replacement {level=4 source=werner1997}
This exercise is a guided discussion. Let $f$ be a function from sets over $\mathcal{U}$ to sets over $\mathcal{U}$, and let $x$ be the set of the tree $(x_i)_{i : \alpha}$.

1. Suppose that $f$ comes from a function $F$ on trees that respects the equality. Prove without choice that the image of $x$ is a set over $\mathcal{U}$.
2. Suppose that the type theory has the axiom of choice for families with an index type in $\mathcal{U}$. Prove that the image of $x$ is a set for *each* $f$.
3. Where does the argument in 2 stop if there is no axiom of choice?
4. Look for a weaker axiom that is enough. What does it have to choose?
:::

::: exercise exr:fpax-table {level=2 compute=true}
Take the algebra $\{0, a, b, 1\}$. Let $N_1$ be the set of the names $\{(\emptyset, v)\}$ with $v \in \mathbb{B}$, and let $N_2$ be the set of the functions from $N_1$ to $\mathbb{B}$, read as names. So $N_2$ has $256$ names. Compute $\lVert \sigma = \tau \rVert$ for all pairs from $N_2$. How often does each value occur? In how many classes does the relation $\lVert \sigma = \tau \rVert = 1$ divide $N_2$? Explain the number.
:::

::: exercise exr:fpax-delta-pairs {level=2 lean=true}
Prove the Δ-system lemma for an uncountable family of sets with two elements, first on paper and then in Lean. Do not use `delta_system`.
:::

## Talk about it

- *Explain to a friend.* What does a computer check when it checks a proof, and what must a person still read?
- A referee gets a paper with a proof of 80 pages and a file in Lean that compiles. What should the referee do?
- *Teach it.* Take $\mathbb{B} = \{0, a, b, 1\}$ and a class with two groups. One group works in the world $a$ and the other in the world $b$. Give both the same names, and let them compare their sets.
- Which of the two roads would you take for a proof of Easton's theorem in a proof assistant, and why?
