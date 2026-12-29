---
title: The fixed point theorem of Knaster and Tarski
---

@sec:ltc-opening asked whether each order-preserving map of a family closed under a rule has a fixed point. The integers showed that a lattice is not sufficient. This section proves that a complete lattice is sufficient, and it finds the least and the largest fixed point by a formula. The proof is the one of Tarski [@tarski1955, Theorem 1].

## The theorem

A [[fixed-point|fixed point]] of a map $f : L \to L$ is an element $x$ with $f(x) = x$. We write $\operatorname{Fix} f$ for the set of the fixed points of $f$, ordered as in $L$.

::: theorem thm:ltc-knaster-tarski (Knaster-Tarski theorem) {lean="none: Mathlib has OrderHom.lfp, OrderHom.isLeast_lfp and fixedPoints.completeLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $L$ be a complete lattice, and let $f : L \to L$ be an order-preserving map.

1. The element $a = \bigwedge \{x \in L : f(x) \le x\}$ is a fixed point of $f$, and $a \le z$ for each fixed point $z$.
2. The element $b = \bigvee \{x \in L : x \le f(x)\}$ is a fixed point of $f$, and $z \le b$ for each fixed point $z$.
3. The set $\operatorname{Fix} f$, with the order of $L$, is a complete lattice.
:::

We call this the **Knaster-Tarski theorem**. In part 3 the fixed points form a complete lattice, but the joins in $\operatorname{Fix} f$ need not be the joins in $L$. The proof finds the join of a set of fixed points in another way, and @ex:ltc-not-sublattice shows that the two joins can differ.

::: proof
*Part 1.* Let $A = \{x \in L : f(x) \le x\}$. For each $x \in A$ we have $a \le x$, so $f(a) \le f(x) \le x$. So $f(a)$ is a lower bound of $A$, and $f(a) \le a$, since $a$ is the greatest lower bound. So $a \in A$. Apply $f$ to $f(a) \le a$: then $f(f(a)) \le f(a)$, so $f(a) \in A$, and $a \le f(a)$. So $f(a) = a$. Each fixed point $z$ lies in $A$, since $f(z) = z \le z$. So $a \le z$.

*Part 2.* This is part 1 for the dual lattice. The map $f$ keeps the dual order too, and the greatest lower bound in the dual order is the least upper bound in $L$.

*Part 3.* By @prop:ltc-all-joins it is sufficient to show that each subset $Y \subseteq \operatorname{Fix} f$ has a least upper bound in $\operatorname{Fix} f$. Put $u = \bigvee Y$, the join in $L$, and let $1$ be the largest element of $L$. Consider the interval $[u, 1]$.

The map $f$ sends $[u, 1]$ into itself. Let $x \ge u$. For each $y \in Y$ we have $y \le u \le x$, so $y = f(y) \le f(x)$. So $f(x)$ is an upper bound of $Y$, and $u \le f(x)$.

The interval $[u, 1]$ is a complete lattice. A nonempty subset $S$ of it has its join $\bigvee S$ and its meet $\bigwedge S$ in $L$ between $u$ and $1$, and these are its join and meet in $[u, 1]$. The empty set has the join $u$ and the meet $1$ in $[u, 1]$.

So part 1 applies to $f$ on $[u, 1]$. It gives a fixed point $v \ge u$ of $f$ that is below each fixed point in $[u, 1]$. Then $v$ is an upper bound of $Y$ in $\operatorname{Fix} f$. Let $z$ be a fixed point that is an upper bound of $Y$. Then $u \le z$, so $z \in [u, 1]$, and $v \le z$. So $v$ is the least upper bound of $Y$ in $\operatorname{Fix} f$.
:::

The proof of part 1 uses only the order and the meet of one set. It does not iterate $f$, and it does not use the axiom of choice. Tarski proves part 3 in the same way, with the interval above the join [@tarski1955, pp. 286-288].

## A worked example on five elements

::: example ex:ltc-not-sublattice (Fixed points that are not a sublattice)
Let $L = \{0, a, b, d, 1\}$, with $0 < a < d < 1$ and $0 < b < d < 1$, and with $a$ and $b$ not comparable. This is a lattice: $a \vee b = d$, $a \wedge b = 0$, and the other pairs are comparable. Define $f$ by
$$ f(0) = 0, \quad f(a) = a, \quad f(b) = b, \quad f(d) = 1, \quad f(1) = 1 . $$ {#eq:ltc-five-map}
The map $f$ is order-preserving: it fixes each element except $d$, and it moves $d$ up to $1$, which is above all images of the elements below $d$. So $\operatorname{Fix} f = \{0, a, b, 1\}$, as @fig:ltc-fixed-points shows.

In $\operatorname{Fix} f$, the least upper bound of $a$ and $b$ is $1$, since $1$ is the only fixed point above both. The proof of part 3 finds it in this way: $u = a \vee b = d$, the interval $[d, 1]$ is $\{d, 1\}$, and the least fixed point in it is $1$. In $L$ the join of $a$ and $b$ is $d$. So $\operatorname{Fix} f$ is a lattice in the order of $L$, but it is not a sublattice of $L$.
:::

::: figure fig:ltc-fixed-points {fig=a14-ltc-fixed-points width=0.6}
The lattice $L = \{0, a, b, d, 1\}$ and the map $f$ of @eq:ltc-five-map. The arrow shows $f(d) = 1$; the map fixes the other four elements, which are marked. In $L$ the join of $a$ and $b$ is $d$; in $\operatorname{Fix} f$ it is $1$.
:::

The map $f$ also has $f(x) \ge x$ and $f(f(x)) = f(x)$ for each $x$. @sec:ltc-closure-operators studies such maps on power sets, the closure operators. Their fixed points form a complete lattice in which the meets are the intersections, and the joins need not be the unions.

## The least fixed point by iteration

There is a second way to find the least fixed point. Start at $0$ and apply $f$ again and again. Since $0 \le f(0)$ and $f$ keeps the order, induction gives the chain
$$ 0 \le f(0) \le f(f(0)) \le \dots \le f^n(0) \le \dots $$ {#eq:ltc-kleene}
Let $a$ be the least fixed point. Then $0 \le a$, and if $f^n(0) \le a$, then $f^{n+1}(0) \le f(a) = a$. So each $f^n(0)$ lies below $a$. If the chain stops, that is, if $f^{n+1}(0) = f^n(0)$ for some $n$, then $f^n(0)$ is a fixed point below $a$, so it is $a$. In a finite lattice the chain always stops. The program follows the chain.

```go file=examples/A14/lattices/fixpoint.go region=kleene
x, _ := p.Bottom()
chain := []int{x}
for f[x] != x {
    x = f[x]
    chain = append(chain, x)
}
return x, chain
```

::: example ex:ltc-even (The even numbers as a least fixed point)
Let $L = \mathcal{P}(\mathbb{N})$, and let
$$ f(X) = \{0\} \cup \{x + 2 : x \in X\} . $$ {#eq:ltc-even-map}
The map keeps inclusion. By the formula of part 1, the least fixed point is the intersection of all $X$ with $f(X) \subseteq X$. Such an $X$ contains $0$, and it contains $x + 2$ for each $x \in X$. By induction it contains each even number. The set $E$ of the even numbers has $f(E) = E$. So $E$ is the least $X$ with $f(X) \subseteq X$, and $E$ is the least fixed point.

The iteration from $\varnothing$ gives the same set. It gives $\varnothing$, $\{0\}$, $\{0, 2\}$, $\{0, 2, 4\}$, and so on, so $f^n(\varnothing) = \{0, 2, \dots, 2n - 2\}$. This chain does not stop, but its union is $E$, and $f(E) = E$.

Here $E$ is also the largest fixed point. Let $f(X) = X$. Then $1 \notin X$, since $1 \ne 0$ and $1$ is not of the form $x + 2$. If $2k - 1 \notin X$, then $2k + 1 \notin X$, since $2k + 1 \in f(X)$ would need $2k - 1 \in X$. So $X$ has no odd number, and $X \supseteq E$, so $X = E$. The map has one fixed point.
:::

In @ex:ltc-even the union of the chain @eq:ltc-kleene is a fixed point, because $f$ keeps unions of chains. In general the chain can need more steps than the natural numbers. On the chain $L = \{0, 1, 2, \dots\} \cup \{\omega, \omega + 1\}$, with $n < \omega < \omega + 1$ for each $n$, let $f(n) = n + 1$, $f(\omega) = \omega + 1$ and $f(\omega + 1) = \omega + 1$. The chain @eq:ltc-kleene runs through all of $\mathbb{N}$, and its join is $\omega$. But $f(\omega) \ne \omega$; the least fixed point is $\omega + 1$. @exr:ltc-transfinite continues the iteration through the ordinals and reaches the least fixed point in each complete lattice.

## The theorem of Schröder and Bernstein

Knaster and Tarski first proved the theorem for power sets, in 1927. Tarski says that the note of Knaster that published it gives an application to a generalization of the theorem of Cantor and Bernstein [@tarski1955, p. 286, footnote 2]. This is the theorem that F1 calls the theorem of Schröder and Bernstein, and F1 proves it by chains of images (@thm:schroeder-bernstein). Here is the proof by a fixed point.

::: proposition prop:ltc-schroder-bernstein (Schröder-Bernstein from a fixed point) {lean="none: Mathlib has Function.Embedding.schroeder_bernstein at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $A$ and $B$ be sets, and let $f : A \to B$ and $g : B \to A$ be injective maps. Then there is a bijection $h : A \to B$.
:::

::: proof
For $X \subseteq A$ put
$$ \Phi(X) = A \setminus g(B \setminus f(X)) . $$ {#eq:ltc-sb-map}
The map $\Phi$ of $\mathcal{P}(A)$ to itself keeps inclusion. If $X \subseteq Y$, then $f(X) \subseteq f(Y)$, so $B \setminus f(X) \supseteq B \setminus f(Y)$. Then $g(B \setminus f(X)) \supseteq g(B \setminus f(Y))$, and $\Phi(X) \subseteq \Phi(Y)$.

By @thm:ltc-knaster-tarski, $\Phi$ has a fixed point $X$. Then $A \setminus X = g(B \setminus f(X))$. Define $h(x) = f(x)$ for $x \in X$. For $x \in A \setminus X$, there is a unique $y \in B \setminus f(X)$ with $g(y) = x$, since $g$ is injective; define $h(x) = y$.

The map $h$ sends $X$ onto $f(X)$ and $A \setminus X$ onto $B \setminus f(X)$. It is injective on $X$, since $f$ is injective. It is injective on $A \setminus X$, since $h(x) = h(x')$ gives $x = g(h(x)) = g(h(x')) = x'$. The two images $f(X)$ and $B \setminus f(X)$ are disjoint, and their union is $B$. So $h$ is a bijection.
:::

@exr:ltc-schroder-bernstein finds the least fixed point of $\Phi$ and compares it with the chains of F1.

::: check chk:ltc-knaster-tarski

1. On the chain $3 = \{0, 1, 2\}$, find all order-preserving maps $f$ with $f(0) = 1$. Find the least fixed point of each by the formula of part 1 and by iteration.
2. Let $f(X) = X \cup \{1\}$ on $\mathcal{P}(\{1, 2, 3\})$. Find $\operatorname{Fix} f$. Is it a sublattice of $\mathcal{P}(\{1, 2, 3\})$?
3. Let $f(X) = \{1\} \cup \{2x : x \in X\}$ on $\mathcal{P}(\mathbb{N})$. Find the least and the largest fixed point.
:::
