---
title: A strongly minimal formula
---

In an algebraically closed field the whole field is strongly minimal, and a transcendence basis decides it. In general we have to look for a strongly minimal set. This section finds one that is defined over the prime model. The main point is to pass from a minimal set in one model to a strongly minimal one, which stays minimal in all elementary extensions.

## "Infinitely many" becomes a formula

For each $k$ the statement "$\varphi(x, y)$ has at least $k$ solutions $x$" is a formula in $y$. The statement "infinitely many" is an infinite conjunction of these, and in general it is not a formula (@exr:mcat-finite-classes). Without Vaughtian pairs it is one.

::: proposition prop:mcat-infinity (Infinitely many is first-order)
Let $T$ be a complete theory with infinite models that has no Vaughtian pair, and let $\varphi(x, y)$ be an $\mathcal{L}$-formula. Then there is an $n \in \mathbb{N}$ with the following property. For each model $\mathfrak{M}$ of $T$ and each tuple $a$ in $M$, if $\varphi(\mathfrak{M}, a)$ has more than $n$ elements, then it is infinite.
:::

::: proof
Suppose that there is no such $n$. Then for each $n$ there are a model $\mathfrak{M}_n$ of $T$ and a tuple $a_n$ in it such that $\varphi(\mathfrak{M}_n, a_n)$ is finite and has more than $n$ elements. We build a Vaughtian pair with the compactness theorem.

*New symbols.* A unary predicate $P$ and a tuple $c$ of constants for $y$.

*The sentences.* As in step 1 of the proof of @thm:mcat-two-cardinal let $\Sigma$ contain $T$ and sentences for the following facts. The set $P$ is the universe of an elementary substructure and contains the entries of $c$. Some element is not in $P$. Each solution of $\varphi(x, c)$ has its entries in $P$. For each $k \in \mathbb{N}$ the formula $\varphi(x, c)$ has at least $k$ solutions.

*A finite part.* It speaks of at least $k$ solutions only for $k \leq n$, for some $n$. The model $\mathfrak{M}_n$ is infinite, since $T$ has no finite models. So it has an elementary extension $\mathfrak{N}_n$ with a new element. The set $\varphi(\mathfrak{M}_n, a_n)$ is finite, so $\varphi(\mathfrak{N}_n, a_n)$ has the same number of elements and is the same set. Hence $\mathfrak{N}_n$ with $P = M_n$ and $c = a_n$ satisfies the finite part.

*The conclusion.* By compactness $\Sigma$ has a model. It consists of models $\mathfrak{M} \preccurlyeq \mathfrak{N}$ of $T$ with $M \neq N$ and a tuple $c$ in $M$ such that $\varphi(\mathfrak{M}, c) = \varphi(\mathfrak{N}, c)$ is infinite. This is a Vaughtian pair.
:::

So under the hypothesis of the proposition "$\varphi(x, a)$ has infinitely many solutions" means "$\varphi(x, a)$ has at least $n + 1$ solutions", and this is one $\mathcal{L}$-formula about $a$, the same in all models of $T$.

::: proposition prop:mcat-minimal-formula (A strongly minimal formula over the prime model)
Let $T$ be an ω-stable theory in a countable language without Vaughtian pairs. Then $T$ has a prime model $\mathfrak{M}_0$, and there is a strongly minimal formula $\varphi(x, a)$ in one variable $x$ with parameters $a$ in $M_0$.
:::

::: proof
By @thm:mcat-prime-over with $A = \emptyset$ there is a prime model $\mathfrak{M}_0$. It is infinite.

*A minimal formula.* The $\mathcal{L}(M_0)$-formula $x = x$ has infinitely many solutions in $\mathfrak{M}_0$. Among all $\mathcal{L}(M_0)$-formulas in $x$ with infinitely many solutions in $\mathfrak{M}_0$ choose $\varphi(x, a)$ with the least rank $\alpha$, and among those of rank $\alpha$ with the least degree. Let $\psi(x)$ be an $\mathcal{L}(M_0)$-formula, and suppose that $\varphi \wedge \psi$ and $\varphi \wedge \neg \psi$ both have infinitely many solutions in $\mathfrak{M}_0$. By the choice of $\varphi$ both have rank $\alpha$, and the degree of each is at least the degree of $\varphi$. But the sum of these two degrees is at most the degree of $\varphi$. This is a contradiction. So $\varphi(\mathfrak{M}_0, a)$ is minimal in $\mathfrak{M}_0$.

*It is strongly minimal.* Suppose that in some $\mathfrak{N} \succcurlyeq \mathfrak{M}_0$ there are an $\mathcal{L}$-formula $\psi(x, z)$ and a tuple $b$ in $N$ such that $\varphi(x, a) \wedge \psi(x, b)$ and $\varphi(x, a) \wedge \neg \psi(x, b)$ both have infinitely many solutions in $\mathfrak{N}$. By @prop:mcat-infinity for the two formulas $\varphi(x, y) \wedge \psi(x, z)$ and $\varphi(x, y) \wedge \neg \psi(x, z)$ there is one $n$ such that more than $n$ solutions means infinitely many, in all models of $T$. The model $\mathfrak{N}$ satisfies
$$ \exists z \; \bigl( \text{each of } \varphi(x, a) \wedge \psi(x, z) \text{ and } \varphi(x, a) \wedge \neg \psi(x, z) \text{ has more than } n \text{ solutions } x \bigr) . $$
This is an $\mathcal{L}(M_0)$-sentence, so it is true in $\mathfrak{M}_0$, with some $b_0$ in $M_0$ for $z$. Then both formulas have infinitely many solutions in $\mathfrak{M}_0$. This contradicts that $\varphi(x, a)$ is minimal in $\mathfrak{M}_0$.
:::

Both hypotheses are used. The rank gives the minimal set, and the bound $n$ carries a splitting from $\mathfrak{N}$ down to $\mathfrak{M}_0$. In @ex:morr-minimal-not-strongly a minimal set of a model is not strongly minimal.

## Two models that are larger than their line

::: example ex:mcat-group-four (A group over its elements of order two)
Let $G = (\mathbb{Z}/4)^{(\omega)}$ and $T = \operatorname{Th}(G)$ in the language of groups. The first part of the argument in @ex:morr-components uses only that $4x = 0$ for all $x$ and that $2x = 0$ only for $x \in 2N$. So each model $\mathfrak{N}$ of $T$ has a basis as a module over $\mathbb{Z}/4$. The basis is infinite and has the size of $N$. Hence $T$ is $\kappa$-categorical for each infinite $\kappa$.

*The strongly minimal set.* By the same example $G_2 = \{x : 2x = 0\}$ is strongly minimal and defined over $\emptyset$, and the whole group has rank $2$. So $\mathfrak{N}$ is much larger than its strongly minimal set $N_2 = 2N$.

*Back from $N_2$ to $N$.* Let $x \in N \setminus N_2$ and $b = 2x \in N_2$. The formula $2x = b$ isolates the type of $x$ over $N_2$. To see this, let also $2x' = b$, so that $x' = x + g$ with $g \in 2N$. The element $x$ belongs to a basis of $N$. If we replace it by $x'$, we get a basis again. The linear map that sends $x$ to $x'$ and fixes the other basis elements is an automorphism, and it fixes each element of $2N$. So $x$ and $x'$ have the same type over $N_2$. For a basis $B$ of the vector space $N_2$ over $\mathbb{F}_2$ choose one $x_b$ with $2x_b = b$ for each $b \in B$. These elements are a basis of $N$, since doubling gives an isomorphism $N / 2N \cong 2N = N_2$. So the dimension of $N_2$ decides $N$. @fig:mcat-strongly-minimal shows this for two basis elements.
:::

::: figure fig:mcat-strongly-minimal {fig=f8-mcat-strongly-minimal width=0.95}
The sixteen elements of $(\mathbb{Z}/4)^2$ over the subgroup of the elements $b$ with $2b = 0$. The pair $(r, s)$ is written as $rs$. Above each $b$ stand the four solutions of $2x = b$. The solutions over $00$ are the subgroup itself. In the group of @ex:mcat-group-four the subgroup and each column are infinite, and the picture leaves out all other elements.
:::

::: example ex:mcat-projective-plane (The line decides the plane)
Let $K$ be an algebraically closed field. Let $\mathfrak{P}$ be the projective plane over $K$ as a structure. Its elements are the points and the lines. The relations are "is a point", "is a line" and "the point $p$ is on the line $h$". Fix a line $\ell$ and let $D$ be the set of its points.

*$D$ is strongly minimal.* A point or a line is given by a triple in $K^3$ up to a factor. We make the first nonzero coordinate equal to $1$, and add a fourth coordinate $0$ for points and $1$ for lines. So the points and the lines become definable subsets of $K^4$, and incidence is a definable relation. The points of $\ell$ become $K$ and one more point. So each set that is definable in $\mathfrak{P}$ is definable in $K$, and a definable subset of $D$ is finite or cofinite. Now fix a formula $\psi(x, y)$. By part 3 of @prop:morr-sm-tests for the field $K$ there is a $k$ such that, for each $b$, at most $k$ points of $D$ satisfy $\psi(x, b)$ or at most $k$ points satisfy $\neg \psi(x, b)$. This is a sentence with the parameter $\ell$ that is true in $\mathfrak{P}$. So it is true in each elementary extension, and $D$ is strongly minimal by the same test.

*Each point comes from $D$.* Let $q_1 \neq q_2$ be points that are not on $\ell$. Let $p$ be a point that is not on the line $q_1 q_2$. The lines $q_1 p$ and $q_2 p$ meet $\ell$ in points $u_1$ and $u_2$. Then $p$ is the only common point of the lines $q_1 u_1$ and $q_2 u_2$. So $p$ is definable over $\{q_1, q_2, \ell, u_1, u_2\}$. For the points on $q_1 q_2$ use a point $q_3$ outside this line and outside $\ell$ in the place of $q_1$ or $q_2$; the point $q_3$ itself is one of the points $p$ above. A line is definable from two of its points. So all of $\mathfrak{P}$ lies in $\operatorname{dcl}(D \cup \{\ell, q_1, q_2\})$. The plane has more than one dimension, but three parameters and the points of one line define all of it.
:::

In both examples the model is larger than its strongly minimal set, and each element of the model is tied to that set by a formula. The next section proves that this is so in general.

::: check chk:mcat-strongly-minimal

1. Let $T$ be the theory of infinite vector spaces over $\mathbb{Q}$ and let $\varphi(x, y)$ be $x = y \vee x = 2y$. Find the least $n$ in @prop:mcat-infinity.
2. Where does the proof of @prop:mcat-minimal-formula use that $T$ is ω-stable, and where that there is no Vaughtian pair?
3. In @fig:mcat-strongly-minimal, which elements $x$ satisfy $2x = 20$?
:::
