---
title: Baire category
---

The Baire category theorem says that in a complete metric space the intersection of countably many dense open sets is dense. The lemma of Rasiowa and Sikorski says that one filter meets countably many dense sets. The two sound alike, and for one poset they are the same theorem. You can leave out this section on a first reading. Later sections that use it say so.

## Nodes and branches

Let $D$ be the set of all sequences in $2^{<\omega}$ that contain a 0 with a 1 directly after it. This is the dense set on the left of @fig:fpos-dense. Which infinite sequences $x \in 2^\omega$ pass through a node of $D$? All except those in which no 1 comes after a 0. These are $000\dots$, $1000\dots$, $11000\dots$ and so on, together with $1111\dots$. So the dense set of nodes gives a large set of branches, and only countably many branches avoid it.

::: figure fig:fpos-baire {fig=f9-fpos-baire width=0.95}
A dense set of nodes in the tree $2^{<\omega}$, in colour, and the set of the branches through these nodes. At the bottom the branches are points of a line, and the coloured intervals are the sets $N_s$ for the first nodes of the set. The intervals of all nodes together form a dense open set.
:::

The space $2^\omega$ is the set of all functions $x: \omega \to 2$. It carries the topology of the [[cantor-cube]] (@def:tych-cantor-cube). For $p \in \operatorname{Fn}(\omega, 2)$ let
$$ N_p = \{x \in 2^\omega : p \subseteq x\} . $$
The sets $N_p$ form a basis of the topology. Two facts are used all the time. First, $q \le p$ gives $N_q \subseteq N_p$. Second, $N_p \cap N_q \ne \emptyset$ if and only if $p$ and $q$ are compatible, and then $N_p \cap N_q = N_{p \cup q}$.

## The dictionary

::: theorem thm:fpos-baire (Dense sets and dense open sets)
Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. For $D \subseteq \mathbb{P}$ let $U_D = \bigcup_{p \in D} N_p$. For $U \subseteq 2^\omega$ let $D_U = \{p \in \mathbb{P} : N_p \subseteq U\}$. For $x \in 2^\omega$ let $G_x = \{p \in \mathbb{P} : p \subseteq x\}$.

1. The set $U_D$ is open. It is dense in $2^\omega$ if and only if $D$ is predense. In particular, $U_D$ is dense and open for each dense set $D$.
2. Let $U$ be open. Then $U = U_{D_U}$, and $D_U$ is an open set of conditions. $U$ is dense in $2^\omega$ if and only if $D_U$ is dense in $\mathbb{P}$.
3. $G_x$ is a filter that meets all sets $\{p : n \in \operatorname{dom}(p)\}$, and $G_x \cap D \ne \emptyset$ if and only if $x \in U_D$.
:::

::: proof
*Part 1.* $U_D$ is a union of open sets. It is dense if and only if it meets each basic set $N_q$. This says that for each $q$ there is a $p \in D$ with $N_p \cap N_q \ne \emptyset$, that is, with $p$ and $q$ compatible. So it says that $D$ is predense.

*Part 2.* If $q \le p$ and $N_p \subseteq U$, then $N_q \subseteq U$. So $D_U$ is open. An open set is the union of the basic sets that it contains, so $U = U_{D_U}$. If $D_U$ is dense, then $U$ is dense by part 1. Now let $U$ be dense, and let $p \in \mathbb{P}$. The open set $N_p \cap U$ is not empty. So it contains a point $x$ and a basic set $N_q$ with $x \in N_q$. The conditions $p$ and $q$ are both parts of $x$, so $p \cup q$ is a condition. It extends $p$, and $N_{p \cup q} \subseteq N_q \subseteq U$, so $p \cup q \in D_U$.

*Part 3.* The three properties of a filter hold as in Section 4.3. A condition $p$ is in $G_x \cap D$ if and only if $p \in D$ and $x \in N_p$.
:::

Now we can compare the two theorems. The space $2^\omega$ has a complete metric: $d(x, y) = 2^{-n}$ if $n$ is the first place with $x(n) \ne y(n)$. So @thm:baire-category applies to it. Let $U_0, U_1, \dots$ be dense open sets, and let $N_p$ be a basic set. By part 2 the sets $D_{U_n}$ are dense. We add the dense sets $\{p : n \in \operatorname{dom}(p)\}$ to the list. By @lem:fpos-rasiowa-sikorski some filter $G$ with $p \in G$ meets them all. Then $x = \bigcup G$ is a function from $\omega$ to $2$ with $x \in N_p$ and $x \in U_n$ for each $n$. This proves the Baire category theorem for $2^\omega$. In the other direction, part 1 turns dense sets $D_n$ into dense open sets, and a point $x$ in the intersection of the sets $U_{D_n}$ and $N_p$ gives the filter $G_x$ that the lemma asks for.

For a countable model we get more than the existence of a generic filter.

::: corollary cor:fpos-generic-residual (Most reals are generic)
Let $M$ be a countable transitive model of ZFC. The set of all $x \in 2^\omega$ such that $G_x$ is generic on $\operatorname{Fn}(\omega, 2)$ over $M$ is a [[residual-set]] in $2^\omega$.
:::

::: proof
By part 3 this set is the intersection of the sets $U_D$ for all dense $D \in M$. They are countable in number, and each of them is dense and open. So the intersection is residual (@prop:baire-residual-dense-open).
:::

"Most" has the sense of category here. In Section 4.1 we saw that a generic real is not like the result of coin tosses. In the sense of probability almost no real is generic. Chapter 8 treats the poset for the other sense.

## Cantor's theorem with a poset

Other constructions in steps can be read in the same way. We take one that you may know. A [[dense-linear-order]] has a third element between any two, and it has no end points if there is no first and no last element. Cantor proved that two such orders are isomorphic if they are countable. In F3 this is @exr:wo-embed-in-q.

The orders $\mathbb{Q}$ and $\mathbb{Q} \setminus \{0\}$ are an example. Suppose that we have sent $1$ to $5$ and $2$ to $6$. Where can $3/2$ go? Any number between 5 and 6 is possible. And which number can go to $-7$? Any number below 1. Each finite piece can be extended, and this is all that we need.

::: theorem thm:fpos-back-and-forth (Finite pieces of an isomorphism)
Let $A$ and $B$ be nonempty countable dense linear orders without end points. Let $\mathbb{P}$ be the set of all finite functions $p$ with $\operatorname{dom}(p) \subseteq A$ and values in $B$ such that $a < a'$ gives $p(a) < p(a')$. The order is $p \le q \iff p \supseteq q$.

1. For each $a \in A$ the set $D_a = \{p : a \in \operatorname{dom}(p)\}$ is dense. For each $b \in B$ the set $E_b = \{p : b \in \operatorname{ran}(p)\}$ is dense.
2. If a filter $G$ on $\mathbb{P}$ meets each $D_a$ and each $E_b$, then $\bigcup G$ is an isomorphism from $A$ to $B$.
3. For each $p \in \mathbb{P}$ there is an isomorphism $f: A \to B$ with $p \subseteq f$.
:::

::: proof
*Part 1.* Let $p = \{(a_1, b_1), \dots, (a_n, b_n)\}$ with $a_1 < \dots < a_n$, so $b_1 < \dots < b_n$. Let $a \notin \operatorname{dom}(p)$. If $a_i < a < a_{i + 1}$, then choose $b$ with $b_i < b < b_{i + 1}$. If $a < a_1$ or $a_n < a$, then choose $b < b_1$ or $b > b_n$. If $n = 0$, take any $b \in B$. These elements exist, since $B$ is dense, has no end points and is not empty. Then $p \cup \{(a, b)\} \in D_a$. The same argument with $A$ and $B$ exchanged shows that $E_b$ is dense.

*Part 2.* Let $f = \bigcup G$. Two pairs $(a, b), (a', b') \in f$ lie in two members of $G$, and so they lie in one common extension $r \in G$. Since $r$ is a strictly increasing function, $a = a'$ gives $b = b'$, and $a < a'$ gives $b < b'$. So $f$ is a strictly increasing function. Its domain is $A$, since $G$ meets each $D_a$, and its range is $B$, since $G$ meets each $E_b$.

*Part 3.* There are countably many sets $D_a$ and $E_b$. By @lem:fpos-rasiowa-sikorski a filter $G$ with $p \in G$ meets them all.
:::

What is new, compared with the proof in F3? There the elements of $A$ and $B$ take turns in a fixed order. Now we see that the order of the steps does not matter, and that "back" and "forth" are two families of demands. Part 3 gives more than one isomorphism: each finite piece can be continued. And we can add more demands without a new proof, as long as they are dense and countable in number. @exr:fpos-two-colors does this.

The word "countable" cannot be dropped. Let $A = \mathbb{R}$ and $B = \mathbb{R} \setminus \{0\}$. Part 1 and its proof stay true, so all sets $D_a$ and $E_b$ are dense. But no filter meets them all. Such a filter would give an isomorphism, and in $\mathbb{R}$ each nonempty bounded set has a least upper bound, while in $\mathbb{R} \setminus \{0\}$ the negative numbers have none. Which posets allow more than countably many dense sets? This is the question of Section 9.2.

::: pitfall
A generic filter on this poset $\mathbb{P}$ over $M$ gives an isomorphism that is not in $M$, since $\mathbb{P}$ is atomless. But $M$ knows already that $A$ and $B$ are isomorphic, if they are countable in $M$. Forcing can add a new object of a kind that $M$ has.
:::

::: check chk:fpos-baire
1. Let $D = \{p \in \operatorname{Fn}(\omega, 2) : p(k) = 1 \text{ for some } k\}$. What is $U_D$? Is it dense?
2. Let $a \in 2^\omega$. Which set $D$ of conditions gives $U_D = 2^\omega \setminus \{a\}$?
3. Is there an isomorphism of the order $\mathbb{Q}$ with itself that sends 0 to 1, 1 to 5 and 2 to 6? Is there one that sends 0 to 1 and 1 to 0?
:::
