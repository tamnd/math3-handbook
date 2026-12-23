---
title: Exercises
---

::: exercise exr:gchl-order-v3 {level=1}
Order the four elements $0, 1, \{1\}, 2$ of $V_3 = L_3$ by $<_{\mathbf{L}}$. The first two are easy. For $\{1\}$ and $2$ you need the first codes. Use the coding of @sec:absm-recursion: $(0, i, j)$ for $x_i \in x_j$ and $(1, i, j)$ for $x_i = x_j$, with $(a, b, c) = ((a, b), c)$. Compute $\#(1, 1, 0)$ and $\#(1, 1, 1)$, and look at all codes with a smaller number.
:::

::: exercise exr:gchl-contains-omega-one {level=1}
Assume $\mathbf{V} = \mathbf{L}$. Let $X \preccurlyeq L_{\omega_2}$ with $\omega_1 \subseteq X$ and $|X| = \aleph_1$. What is the collapse of $X$? What does it do with $\omega_1$ and with a subset $A \in X$ of $\omega_1$? Show that $X$ is transitive.
:::

::: exercise exr:gchl-subsets-omega-one {level=1}
Show that in $\mathbf{L}$ there are exactly $\omega_2$ subsets of $\omega_1$. How many functions from $\omega_1$ to $\omega_1$ are there in $\mathbf{L}$? Here $\omega_1$ and $\omega_2$ have the meaning of $\mathbf{L}$.
:::

::: exercise exr:gchl-konig {level=1}
Let $T$ be a tree of height $\omega$ with finite nonempty levels. Prove that $T$ has a cofinal branch. At which point does your proof fail for a tree of height $\omega_1$ with countable levels?
:::

::: exercise exr:gchl-l-omega-one {level=2}
Assume $\mathbf{V} = \mathbf{L}$. Show that all axioms of ZFC except the power set axiom are true in $L_{\omega_1}$, and that the power set axiom is false there. Is "each set is countable" true in $L_{\omega_1}$?
:::

::: exercise exr:gchl-reals-order-type {level=2}
Assume $\mathbf{V} = \mathbf{L}$. Show that the order type of $<_{\mathbf{L}}$ on $\mathcal{P}(\omega)$ is $\omega_1$. What is the order type of $<_{\mathbf{L}}$ on $L_{\omega_1}$, and on $\mathcal{P}(\omega_1)$?
:::

::: exercise exr:gchl-diamond-functions {level=2}
Assume $\Diamond$. Show that there are functions $f_\alpha : \alpha \to \alpha$ for $\alpha < \omega_1$ such that for each function $f : \omega_1 \to \omega_1$ the set $\{\alpha : f \restriction \alpha = f_\alpha\}$ is stationary. Use a bijection from $\omega_1 \times \omega_1$ onto $\omega_1$ and the club of its closure points.
:::

::: exercise exr:gchl-diamond-injection {level=2}
Let $(A_\alpha : \alpha < \omega_1)$ be a diamond sequence. Define an injection from $\mathcal{P}(\omega)$ into $\omega_1$ with a formula that uses only this sequence. Then show: for each $x \subseteq \omega$ the set of the $\alpha$ with $A_\alpha = x$ is stationary. So a diamond sequence gives $\aleph_1$ pairwise disjoint stationary sets.
:::

::: exercise exr:gchl-suslin-is-aronszajn {level=2}
Prove that each Suslin tree is an Aronszajn tree. Then show that a tree of height $\omega_1$ with countable levels has an uncountable chain if and only if it has a cofinal branch.
:::

::: exercise exr:gchl-dense-orders {level=2}
Let $K$ be a nonempty dense linear order without end points that has a countable dense subset.

1. Show that $K$ is isomorphic to $\mathbb{Q}$ if $K$ is countable.
2. Show that $K$ is isomorphic to $\mathbb{R}$ if $K$ is complete, that is, each nonempty subset with an upper bound has a least upper bound.
3. Give an example of such an order $K$ that is isomorphic to neither of the two.
:::

::: exercise exr:gchl-special {level=2}
Let $T$ be the Aronszajn tree in the proof of @thm:gchl-aronszajn. Show that $T$ is the union of countably many antichains. Look at the number $\sup s$.
:::

::: exercise exr:gchl-union-antichains {level=2}
Let $T$ be a tree of height $\omega_1$ that is the union of countably many antichains. Show that $T$ has no uncountable chain, and that $T$ is not a Suslin tree.
:::

::: exercise exr:gchl-first-sixteen {level=2 compute=true}
Compute the first 16 sets in the order of @alg:gchl-order with the short list, by hand for the first eight and with the package `examples/F9/diamond` for all of them. Then put the formula $x_1 \in x_0$ in front of the short list. Which set is now the first new one in $L_3$, and which one in $L_4$?
:::

::: exercise exr:gchl-guesses-lean {level=2 lean=true}
Prove in Lean: if a list with $\aleph_1$ entries contains each set of natural numbers, then the cardinal of the continuum is $\aleph_1$. This is the last step of @prop:gchl-diamond-ch. State it with an index type `I` with `#I = ℵ₁` and a function `A : I → Set ℕ` such that each `x : Set ℕ` is some `A i`.
:::

::: exercise exr:gchl-omega-one-inaccessible {level=3}
Suppose that $\omega_1$ is not an inaccessible cardinal in $\mathbf{L}[a]$, for one real $a$. Prove that there is a real $b$ with $\omega_1^{\mathbf{L}[b]} = \omega_1$. First use GCH in $\mathbf{L}[a]$ to show that $\omega_1$ is the successor in $\mathbf{L}[a]$ of some cardinal $\mu$ of $\mathbf{L}[a]$. Then code a function from $\omega$ onto $\mu$ into $b$.
:::

::: exercise exr:gchl-diamond-stationary {level=3}
Let $S \subseteq \omega_1$ be stationary. The principle $\Diamond_S$ says that there are $A_\alpha \subseteq \alpha$ for $\alpha \in S$ such that $\{\alpha \in S : A \cap \alpha = A_\alpha\}$ is stationary for each $A \subseteq \omega_1$. Prove $\Diamond_S$ under $\mathbf{V} = \mathbf{L}$. One countable submodel $X$ is not enough, since we need $X \cap \omega_1 \in S$.
:::

::: exercise exr:gchl-rigid-suslin {level=3}
A tree is *rigid* if the identity is its only automorphism. Change the proof of @thm:gchl-suslin-tree and construct from $\Diamond$ a rigid Suslin tree. Let the sequence guess functions as well as antichains. At a limit step at which the guess is an automorphism $f$ of $T \restriction \alpha$ that is not the identity, choose the branches so that some branch $b$ gets a node and its image $f[b]$ gets none.
:::

::: exercise exr:gchl-kurepa {level=4 source=jech2003}
A *Kurepa tree* is a tree of height $\omega_1$ with countable levels and at least $\aleph_2$ cofinal branches. Assume $\mathbf{V} = \mathbf{L}$. This exercise proves the theorem of Solovay that a Kurepa tree exists.

1. For $\alpha < \omega_1$ let $f(\alpha)$ be the least $\gamma > \alpha$ with $L_\gamma \preccurlyeq L_{\omega_1}$. Show that $f(\alpha)$ exists.
2. Let $\mathcal{F}$ be the set of all $B \subseteq \omega_1$ with $B \cap \alpha \in L_{f(\alpha)}$ for each $\alpha < \omega_1$. Let $T$ be the set of all pairs $(\alpha, B \cap \alpha)$ with $B \in \mathcal{F}$ and $\alpha < \omega_1$, ordered by $(\alpha, y) \le (\alpha', y')$ if $\alpha \le \alpha'$ and $y = y' \cap \alpha$. Show that $T$ is a tree of height $\omega_1$ with countable levels, and that different $B \in \mathcal{F}$ give different cofinal branches.
3. Suppose that $|\mathcal{F}| \le \aleph_1$. Let $(B_\xi : \xi < \omega_1)$ be the first list of all elements of $\mathcal{F}$ in the order $<_{\mathbf{L}}$. Show that this list is an element of each $X \preccurlyeq L_{\omega_2}$.
4. Let $X_0$ be the smallest elementary submodel of $L_{\omega_2}$, and let $\alpha_\nu = X_\nu \cap \omega_1$. Let $X_{\nu + 1}$ be the smallest elementary submodel with $X_\nu \cup \{\alpha_\nu\} \subseteq X_{\nu + 1}$, and take unions at limits. Let $B = \{\alpha_\nu : \nu < \omega_1, \ \alpha_\nu \notin B_\nu\}$. Show that $B$ is not in the list.
5. Let $L_\beta$ be the collapse of $X_\nu$. Show that $\beta < f(\alpha_\nu)$: compare what $L_\beta$ and $L_{f(\alpha_\nu)}$ say about the size of $\alpha_\nu$. Then show that $B \cap \alpha_\nu \in L_{f(\alpha_\nu)}$.
6. Show that $B \in \mathcal{F}$, and finish the proof.
:::

## Talk about it

- *Explain to a friend.* A real may be defined with the help of $\omega_5$. Explain with @fig:gchl-real why it is still in a countable stage of $\mathbf{L}$. Do not use the word "elementary".
- Is the sentence $\mathbf{V} = \mathbf{L}$ true, false, or neither? What would count as a reason?
- *Teach it.* Two classmates play the guessing game of Section 3.9 with $n = 4$. One writes four guesses, and the other one finds a set that escapes. Then ask: what changes if the game goes on to the place $\omega$?
- Project: write a program that draws the first four levels of a tree of increasing sequences of rational numbers with denominators at most 6. How does it choose the nodes of the next level?
