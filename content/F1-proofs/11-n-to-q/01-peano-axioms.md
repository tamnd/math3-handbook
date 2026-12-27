---
title: The Peano axioms and the recursion theorem
---

Chapter 7 listed four properties of the natural numbers (@def:natural-numbers) and then used the arithmetic of school. This section keeps the four properties and drops the rest. We take a set with a first element and a step, and we ask what follows from these properties and nothing else. The answer is: all of arithmetic. The tool that turns the properties into arithmetic is the recursion theorem, and its proof is the main work of this section.

## Peano systems

::: definition def:peano-system (Peano system)
A **Peano system** is a set $P$ with an element $z \in P$ and a function $s \colon P \to P$ such that:

1. $s$ is injective;
2. $z$ is not a value of $s$: $s(n) \neq z$ for each $n \in P$;
3. if a set $S \subseteq P$ contains $z$, and contains $s(n)$ whenever it contains $n$, then $S = P$.

We call $z$ the start and $s$ the successor function of the system. Property 3 is the induction axiom.
:::

::: lean def:peano-system
:::

The set $\mathbb{N}$ with the start 0 and the function $n \mapsto n + 1$ is a Peano system: the three properties are the properties 3, 2 and 4 of @def:natural-numbers. Other sets with other names are Peano systems too. The even numbers $\{0, 2, 4, \dots\}$ with the start 0 and the step $n \mapsto n + 2$ form one, and so do the numbers $\{1, 2, 3, \dots\}$ with the start 1 and the step $n \mapsto n + 1$. In each case the picture is the chain of row (a) of @fig:peano-chain: a first dot, an arrow to the next dot, and so on without end.

::: figure fig:peano-chain {fig=f1-peano-chain width=1.0}
A Peano system and three systems that break one axiom each. (a) The chain $0 \to 1 \to 2 \to \cdots$. (b) The step sends 3 back to 1, so $s$ is not injective. (c) The step sends 2 back to 0, so the start is a successor. (d) A second chain of halves sits beside the first. No chain of steps from 0 reaches it, so the induction axiom fails.
:::

Each of the three axioms is needed. The rows (b), (c) and (d) of @fig:peano-chain each break one axiom and keep the other two.

::: example ex:nq-not-peano (Three systems that are not Peano systems)
1. Let $P = \{0, 1, 2, 3\}$ with $z = 0$ and $s(0) = 1$, $s(1) = 2$, $s(2) = 3$, $s(3) = 1$. The start 0 is not a value of $s$. The induction axiom holds: a set that contains 0 and is closed under $s$ contains 1, 2 and 3. But $s(0) = s(3)$, so $s$ is not injective.
2. Let $P = \{0, 1, 2\}$ with $z = 0$ and $s(0) = 1$, $s(1) = 2$, $s(2) = 0$. Here $s$ is a bijection and the induction axiom holds, but $0 = s(2)$.
3. Let $T$ be the set of @sec:natural-numbers: the numbers $0, 1, 2, \dots$ and the halves $\frac12, \frac32, \frac52, \dots$, with $z = 0$ and $s(x) = x + 1$. Then $s$ is injective and 0 is not a value of $s$. The set $\mathbb{N} \subseteq T$ contains 0 and is closed under $s$, but $\mathbb{N} \neq T$, so the induction axiom fails.
:::

Does a Peano system exist? We cannot prove it from the three axioms, since they describe a system and do not build one. In this book we take the natural numbers of Chapter 7 as given, so a Peano system exists. Set theory builds one from its axiom of infinity, with the empty set as the start and $s(n) = n \cup \{n\}$ as the step. The notes of the chapter say more.

From now on, $(\mathbb{N}, 0, s)$ is a Peano system, and we use nothing else about $\mathbb{N}$. We name the elements $1 = s(0)$, $2 = s(1)$, $3 = s(2)$, and so on. The principle of induction (@thm:induction) holds with $s(k)$ in place of $k + 1$, with the same proof. Here is a first use of it.

::: lemma lem:nq-zero-or-successor (Each number other than 0 is a successor)
For each $n \in \mathbb{N}$, either $n = 0$ or $n = s(m)$ for some $m \in \mathbb{N}$.
:::

::: proof
Let $S$ be the set of the numbers $n$ that are 0 or a value of $s$. Then $0 \in S$. For each $n \in S$, the number $s(n)$ is a value of $s$, so $s(n) \in S$. By the induction axiom, $S = \mathbb{N}$.
:::

::: lean lem:nq-zero-or-successor
:::

## The recursion theorem

Chapter 7 defined sequences by recursion and proved that each recursion has at most one solution (@prop:recursion-unique). It left open the question of existence. The answer "compute $f(0)$, then $f(1)$, and go on" is right, but it is not yet a proof. A function on $\mathbb{N}$ is a set of pairs (@def:function), and each step of the computation gives only finitely many pairs. We need one set that holds all the pairs at once, and we must prove that it is the graph of a function. The **recursion theorem** says that this set exists and that it is unique.

::: theorem thm:recursion-theorem (The recursion theorem)
Let $(\mathbb{N}, 0, s)$ be a Peano system. Let $X$ be a set, let $a \in X$, and let $g \colon X \to X$ be a function. Then there is exactly one function $f \colon \mathbb{N} \to X$ such that
$$ f(0) = a \quad \text{and} \quad f(s(n)) = g(f(n)) \text{ for each } n \in \mathbb{N} . $$ {#eq:nq-recursion}
:::

::: lean thm:recursion-theorem
:::

The idea of the proof is to describe the graph of $f$ by the two rules that it must obey, and to take the smallest set that obeys them. Call a set $R \subseteq \mathbb{N} \times X$ closed if

1. $(0, a) \in R$, and
2. if $(n, x) \in R$, then $(s(n), g(x)) \in R$.

The graph of a solution $f$ is closed, by @eq:nq-recursion. The whole product $\mathbb{N} \times X$ is closed too, so closed sets exist. The smallest closed set holds exactly the pairs that the two rules force.

::: proof
Let $F$ be the intersection of all closed sets. The pair $(0, a)$ is in each closed set, so it is in $F$. If $(n, x) \in F$, then $(n, x)$ is in each closed set $R$, so $(s(n), g(x))$ is in each closed set $R$, and so it is in $F$. So $F$ is closed, and $F \subseteq R$ for each closed set $R$.

We show that for each $n \in \mathbb{N}$ there is exactly one $x \in X$ with $(n, x) \in F$. Let $S$ be the set of the numbers $n$ for which this is true. We use the induction axiom.

First, $0 \in S$. We know $(0, a) \in F$. Suppose that $(0, b) \in F$ with $b \neq a$. Let $R = F \setminus \{(0, b)\}$. Then $(0, a) \in R$. If $(n, x) \in R$, then $(s(n), g(x)) \in F$, and this pair is not $(0, b)$, since $s(n) \neq 0$. So $(s(n), g(x)) \in R$. Then $R$ is closed, so $F \subseteq R$, which is false, since $(0, b) \in F$ and $(0, b) \notin R$. So $b = a$.

Next, let $n \in S$, and let $x$ be the one element with $(n, x) \in F$. Then $(s(n), g(x)) \in F$. Suppose that $(s(n), y) \in F$ with $y \neq g(x)$. Let $R = F \setminus \{(s(n), y)\}$. Then $(0, a) \in R$, since $s(n) \neq 0$. Let $(m, w) \in R$. Then $(s(m), g(w)) \in F$. If this pair were $(s(n), y)$, then $s(m) = s(n)$, so $m = n$ since $s$ is injective. Then $w = x$, since $x$ is the only element with $(n, x) \in F$, and so $g(w) = g(x) \neq y$, a contradiction. So $(s(m), g(w)) \in R$. Then $R$ is closed, and as before $F \subseteq R$ is false. So $y = g(x)$, and $s(n) \in S$.

By the induction axiom, $S = \mathbb{N}$. So $F$ is the graph of a function $f \colon \mathbb{N} \to X$. Since $(0, a) \in F$, we have $f(0) = a$. Since $(n, f(n)) \in F$ and $F$ is closed, $(s(n), g(f(n))) \in F$, which says $f(s(n)) = g(f(n))$. So $f$ satisfies @eq:nq-recursion.

If $f'$ is a second solution, then $f'(0) = f(0)$, and $f'(k) = f(k)$ gives $f'(s(k)) = g(f'(k)) = g(f(k)) = f(s(k))$. By induction, $f' = f$.
:::

The proof uses each axiom once. The induction axiom carries the claim to each $n$. The fact $s(n) \neq 0$ keeps the value at 0 single, and the injectivity of $s$ keeps the value at $s(n)$ single. Without them the theorem fails. In the system (2) of @ex:nq-not-peano, take $X = \mathbb{N}$ with its usual numbers, $a = 0$ and $g(x) = x + 1$. A solution would have $f(0) = 0$, $f(1) = 1$, $f(2) = 2$, and then $f(0) = f(s(2)) = g(f(2)) = 3$. So no solution exists.

::: example ex:nq-recursion-powers (Powers of 2)
Take $X = \mathbb{N}$, $a = 1$ and $g(x) = 2x$, using the usual numbers for now. The recursion theorem gives one function $f$ with $f(0) = 1$ and $f(s(n)) = 2 f(n)$. Its values are $1, 2, 4, 8, \dots$, so $f(n) = 2^n$. The next section defines addition in the same way, with $X = \mathbb{N}$ and $g = s$, and from then on the arithmetic comes from the axioms.
:::

The theorem covers rules of the form "the next value from the last value". Some recursions also use the place $n$, as $(n + 1)! = (n + 1) \cdot n!$ does, and some use two earlier values, as the Fibonacci numbers do. These follow from the theorem with a larger set $X$: for the factorial, take $X = \mathbb{N} \times \mathbb{N}$ and compute the pairs $(n, n!)$ together. @exr:nq-recursion-parameter asks for the details. So each recursive definition of Chapter 7 defines exactly one sequence.

::: check chk:nq-peano
1. Is $\mathbb{N}$ with the start 1 and the step $n \mapsto n + 1$ a Peano system? If not, which axioms fail?
2. In the proof of @thm:recursion-theorem, where does the injectivity of $s$ enter?
3. Take $X = \mathbb{N}$, $a = 5$ and $g(x) = x + 3$. Which function $f$ does the recursion theorem give?
:::
