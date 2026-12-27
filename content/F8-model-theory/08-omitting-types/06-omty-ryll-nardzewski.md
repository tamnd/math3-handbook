---
title: The theorem of Ryll-Nardzewski
---

Cantor proved that $(\mathbb{Q}, <)$ is the only countable dense order without endpoints, up to isomorphism. The **Ryll-Nardzewski theorem** finds the reason in the types: a complete theory in a countable language has one countable model exactly when it has finitely many types in each number of variables. Then we count the types of some theories with a program.

## The theorem

A theory is $\aleph_0$-categorical if it has exactly one countable infinite model up to isomorphism (a [[categorical-theory|categorical theory]] in the size $\aleph_0$). For $\mathfrak{M}$ a structure, $\operatorname{Aut}(\mathfrak{M})$ acts on $M^n$, and the *orbit* of $a$ is the set of the tuples $\sigma(a)$ with $\sigma \in \operatorname{Aut}(\mathfrak{M})$.

::: theorem thm:omty-ryll-nardzewski (Ryll-Nardzewski)
Let $\mathcal{L}$ be a countable language and let $T$ be a complete $\mathcal{L}$-theory with infinite models. These statements are equivalent.

1. $T$ is $\aleph_0$-categorical.
2. $S_n(T)$ is finite for each $n \geq 1$.
3. Each type in each $S_n(T)$ is isolated.
4. For each $n \geq 1$ there are finitely many $\mathcal{L}$-formulas in $x_1, \dots, x_n$ up to equivalence modulo $T$.
5. Some countable model $\mathfrak{M}$ of $T$ has finitely many orbits of $\operatorname{Aut}(\mathfrak{M})$ on $M^n$ for each $n \geq 1$.
:::

::: proof
All models of $T$ are infinite, since $T$ is complete and has an infinite model.

*1 implies 3.* Let $p \in S_n(T)$. Some model of $T$ realizes $p$ by a tuple $a$, and by @thm:mstr-downward it has a countable elementary substructure that contains $a$. If $p$ were not isolated, then by @thm:omty-omitting-types some countable model would omit $p$. These two countable models are not isomorphic.

*3 implies 2.* Suppose that $S_n(T)$ is infinite, and let $\theta_p$ isolate $p$ for each $p \in S_n(T)$. Let $\Sigma = \{\neg \theta_p : p \in S_n(T)\}$. A finite part of $\Sigma$ mentions finitely many types $p$, and a realization of another type $q$ satisfies it, since a solution of $\theta_p$ realizes $p$. So $\Sigma$ is a partial type of $T$, and by compactness a tuple $a$ of some model realizes it. Then $a$ fails $\theta_{\operatorname{tp}(a)}$, but $\theta_{\operatorname{tp}(a)} \in \operatorname{tp}(a)$, a contradiction.

*2 implies 4.* If $[\varphi] = [\psi]$, then $T \models \forall x \, (\varphi \leftrightarrow \psi)$. Otherwise some tuple satisfies one of them and not the other, and its type lies in one of the sets and not in the other. A finite set has finitely many subsets.

*4 implies 3.* Let $p \in S_n(T)$, let $\varphi_1, \dots, \varphi_k \in p$ contain a formula of each class of formulas that meets $p$, and let $\theta = \varphi_1 \wedge \dots \wedge \varphi_k$. Then $\theta \in p$, so $T \cup \{\exists x \, \theta\}$ has a model. Each $\psi \in p$ is equivalent modulo $T$ to some $\varphi_i$, so $T \models \forall x \, (\theta \to \psi)$. Hence $\theta$ isolates $p$.

*3 implies 1 and 5.* By statement 3 each model of $T$ is atomic. Two countable models are then isomorphic by part 3 of @thm:omty-prime-atomic, so $T$ is $\aleph_0$-categorical. Let $\mathfrak{M}$ be a countable model, and let $a, b \in M^n$ have the same type. The map $a \mapsto b$ is partial elementary, and by the same part it extends to an automorphism of $\mathfrak{M}$. So the orbits on $M^n$ are the sets of the realizations of the types, and there are at most $\lvert S_n(T) \rvert$ of them. Statement 2 is already proved from 3, so this number is finite.

*5 implies 2.* Let $O_1, \dots, O_k$ be the orbits on $M^n$. An automorphism keeps all formulas, so each orbit lies inside the realizations of one type. Let $p \in S_n(T)$, and suppose that $\mathfrak{M}$ omits $p$. Choose $a_i \in O_i$ and $\theta_i \in p$ with $\mathfrak{M} \models \neg \theta_i(a_i)$. Then $\neg \theta_i$ holds on all of $O_i$. With $\theta = \theta_1 \wedge \dots \wedge \theta_k \in p$ we get $\mathfrak{M} \models \neg \exists x \, \theta$. But $\exists x \, \theta \in T$, since $p$ is realized in some model and $T$ is complete. So $\mathfrak{M}$ realizes each type, and $\lvert S_n(T) \rvert \leq k$.
:::

The proof gives more. If $T$ is $\aleph_0$-categorical, then its countable model $\mathfrak{M}$ is prime and saturated, and $\lvert S_n(T) \rvert$ is the number of orbits of $\operatorname{Aut}(\mathfrak{M})$ on $M^n$. For a small theory, Section 8.5 put each countable model between the prime model and the saturated one. These two models are isomorphic exactly when $T$ is $\aleph_0$-categorical. Indeed, suppose that they are isomorphic. The saturated model realizes each type in each $S_n(T)$, and the prime model is atomic. So each type is isolated, and $T$ is $\aleph_0$-categorical by the theorem.

::: example ex:omty-not-categorical (Theories that are not $\aleph_0$-categorical)
The theory of $(\mathbb{Z}, S)$ has infinitely many $2$-types: the formulas $y = S^k(x)$ for $k \in \mathbb{Z}$ lie in different types. So it is not $\aleph_0$-categorical, and indeed $\mathbb{Z}$ and $\mathbb{Z} + \mathbb{Z}$ are two countable models. The theory $\operatorname{ACF}_0$ has infinitely many $1$-types, one for each irreducible polynomial over $\mathbb{Q}$ up to a factor, and the generic type. True arithmetic has the types of $0, 1, 2, \dots$.
:::

## Counting types

For many $\aleph_0$-categorical theories the types can be counted. Let $a = (a_1, \dots, a_n)$ be a tuple in a model. Its *pattern* is the partition of $\{1, \dots, n\}$ into the classes of the relation $a_i = a_j$. If the pattern has $k$ classes, let $b \in M^k$ list the distinct elements of $a$ in the order of their first places in $a$. The pattern and $\operatorname{tp}(b)$ fix $\operatorname{tp}(a)$, since a formula about $a$ is a formula about $b$ with some variables made equal. Conversely $\operatorname{tp}(a)$ fixes the pattern and $\operatorname{tp}(b)$. The number of partitions of $\{1, \dots, n\}$ into $k$ classes is the Stirling number $S(n, k)$ of the second kind. So
$$ \lvert S_n(T) \rvert = \sum_{k=1}^{n} S(n, k) \cdot P(k) , $$
where $P(k)$ is the number of the types of $k$ distinct elements. We call these types the *pieces*.

::: algorithm alg:omty-count-types (Count the types)
Input: $n \geq 1$ and the numbers $P(1), \dots, P(n)$ of pieces. Output: $\lvert S_n(T) \rvert$.

1. Compute $S(n, k)$ for $k \leq n$ by $S(0, 0) = 1$, $S(m, 0) = 0$ for $m \geq 1$, and $S(m, j) = j \, S(m-1, j) + S(m-1, j-1)$.
2. Return the sum of the products $S(n, k) \, P(k)$ for $k = 1, \dots, n$.
:::

The recursion holds since the point $m$ forms a class of its own, or it joins one of the $j$ classes of a partition of the other $m - 1$ points. The package `types` computes the sum with exact integers.

```go file=examples/F8/types/omty_count.go region=count
total := new(big.Int)
for k := 1; k <= n; k++ {
    term := new(big.Int).Mul(Stirling(n, k), pieces(k))
    total.Add(total, term)
}
return total
```

The count is right when two things hold: the piece fixes the type, which follows from quantifier elimination, and each piece occurs in some model. We check both for four theories.

1. *Dense orders.* By @thm:dfn-dlo-qe a type of $k$ distinct elements is fixed by their order, and each of the $k!$ orders occurs in $\mathbb{Q}$. The counts are $1, 3, 13, 75, 541, 4683$ for $n = 1, \dots, 6$. @fig:omty-counts shows the $13$ types for $n = 3$.
2. *Infinite sets.* By @thm:qelm-examples there is one piece for each $k$. The counts are the numbers of partitions, $1, 2, 5, 15, 52$.
3. *The random graph.* Chapter 9 proves that it eliminates quantifiers and that each finite graph occurs in it. So the pieces are the $2^{k(k-1)/2}$ graphs on $\{1, \dots, k\}$, and the counts are $1, 3, 15, 127, 1895$.
4. *Vector spaces over $\mathbb{F}_q$.* Let $T$ be the theory of infinite vector spaces over $\mathbb{F}_q$ in the language $\mathcal{L}_{\mathbb{F}_q}$ of Chapter 4. Here the language has function symbols, and the pattern is not enough. By @thm:qelm-examples the type of $a$ is fixed by its space of relations $W_a = \{\lambda \in \mathbb{F}_q^n : \lambda_1 a_1 + \dots + \lambda_n a_n = 0\}$. Each subspace $W$ of $\mathbb{F}_q^n$ occurs: take the images of the unit vectors in $\mathbb{F}_q^n / W$, inside an infinite space. So $\lvert S_n(T) \rvert$ is the number of subspaces of $\mathbb{F}_q^n$. For $q = 2$ this gives $2, 5, 16, 67, 374$, and for $q = 3$ it gives $2, 6, 28, 212, 2664$. The program finds the same numbers in two ways: by the sum above, with the subspaces of $\mathbb{F}_q^k$ that contain no $e_i - e_j$ as pieces, and by the sum of the Gaussian binomial coefficients.

::: figure fig:omty-counts {fig=f8-omty-counts width=0.9}
The $13$ types of three elements of a dense order. Points on one level are equal, and higher levels are larger. Six types have three distinct elements, six have two, and one has a single element. This is the sum $S(3, 1) \cdot 1 + S(3, 2) \cdot 2 + S(3, 3) \cdot 6 = 1 + 6 + 6$.
:::

::: check chk:omty-ryll-nardzewski

1. Use the theorem to show that the theory of an equivalence relation with two classes, both infinite, is $\aleph_0$-categorical. How many $2$-types does it have?
2. Why is the theory of $(\mathbb{Q}, <)$ with a constant for each integer not $\aleph_0$-categorical? Count its $1$-types.
3. Compute $\lvert S_4(T) \rvert$ for dense orders from $S(4, k) = 1, 7, 6, 1$.
:::
