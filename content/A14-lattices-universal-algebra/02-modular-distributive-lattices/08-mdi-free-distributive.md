---
title: The free distributive lattice
---

Take $n$ letters and form all the expressions that joins and meets build from them. In a distributive lattice many of these expressions name the same element, and only finitely many elements remain. This section counts them, with the help of monotone Boolean functions.

::: definition def:mdi-free-distributive (Free distributive lattice) {lean="none: Mathlib at commit fc4f59e577f has no free distributive lattice; planned for Math3/A14/Ch02ModularDistributive.lean"}
Let $n \ge 1$. A **free distributive lattice** on $n$ generators is a distributive lattice $\operatorname{FD}(n)$ with elements $x_1, \dots, x_n$ that has the following property. Let $D$ be a distributive lattice, and let $d_1, \dots, d_n \in D$. Then there is exactly one homomorphism $h : \operatorname{FD}(n) \to D$ with $h(x_i) = d_i$ for each $i$.
:::

The homomorphisms of the definition are lattice homomorphisms (@def:ltc-homomorphism), and they need not keep a least or a largest element. This is why the model below leaves out the two constant functions. So $\operatorname{FD}(n)$ has $d(n) - 2$ elements and not $d(n)$, where $d(n)$ is the Dedekind number defined below.

Two free distributive lattices on $n$ generators are isomorphic. Let $E$ with $y_1, \dots, y_n$ be another one. Then there are homomorphisms $h : \operatorname{FD}(n) \to E$ and $k : E \to \operatorname{FD}(n)$ with $h(x_i) = y_i$ and $k(y_i) = x_i$. The maps $k \circ h$ and the identity both send each $x_i$ to $x_i$, so $k \circ h$ is the identity by uniqueness. In the same way $h \circ k$ is the identity. A model remains to be found.

::: definition def:mdi-monotone (Monotone Boolean function) {lean="none: Mathlib at commit fc4f59e577f has Monotone for functions on Fin n → Bool, not a named class of Boolean functions; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
A Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ (@def:bool-function) is a **monotone Boolean function** when $u \le v$ in each coordinate gives $f(u) \le f(v)$.
:::

The monotone functions of $n$ variables, with the order and the operations taken at each point, form a distributive lattice. Indeed $\{0, 1\}$ is one, and the laws hold point by point. A monotone function is constant unless $f(0, \dots, 0) = 0$ and $f(1, \dots, 1) = 1$. Let $A_n$ be the set of the monotone functions that are not constant. It is a sublattice, and it contains the projections $p_i(u) = u_i$. For a nonempty $S \subseteq \{1, \dots, n\}$ let $p_S$ be the meet of the $p_i$ with $i \in S$. So $p_S(u) = 1$ exactly when $u_i = 1$ for each $i \in S$. Let $1_S$ be the point with $1$ in the places of $S$ and $0$ elsewhere. For $f \in A_n$ put
$$ U(f) = \{S \ne \varnothing : f(1_S) = 1\} . $$
Since $f$ is monotone, $S \in U(f)$ and $S \subseteq T$ give $T \in U(f)$.

::: proposition prop:mdi-free-distributive (The free distributive lattice) {lean="none: Mathlib at commit fc4f59e577f has no free distributive lattice; planned for Math3/A14/Ch02ModularDistributive.lean"}
The lattice $A_n$ with the projections $p_1, \dots, p_n$ is a free distributive lattice on $n$ generators. So $\operatorname{FD}(n)$ has as many elements as there are monotone Boolean functions of $n$ variables other than the two constants.
:::

::: proof
First, each $f \in A_n$ is the join of the $p_S$ with $S \in U(f)$. The set $U(f)$ is nonempty, since it contains $\{1, \dots, n\}$. If $f(u) = 1$, let $S$ be the set of the places where $u_i = 1$. Then $S \ne \varnothing$, since $f(0, \dots, 0) = 0$, so $S \in U(f)$ and $p_S(u) = 1$. If $p_S(u) = 1$ for some $S \in U(f)$, then $1_S \le u$, so $f(u) \ge f(1_S) = 1$.

Now let $D$ be a distributive lattice with elements $d_1, \dots, d_n$. Let $d_S$ be the meet of the $d_i$ with $i \in S$, and define
$$ h(f) = \bigvee_{S \in U(f)} d_S . $$
Then $h(p_i) = d_i$, since $U(p_i)$ is the set of the $S$ with $i \in S$, and $d_S \le d_i$ for each such $S$. Since $U(f \vee g) = U(f) \cup U(g)$, we have $h(f \vee g) = h(f) \vee h(g)$. Since $U(f \wedge g) = U(f) \cap U(g)$, the distributive law, applied to finite joins, gives
$$ h(f) \wedge h(g) = \bigvee_{S \in U(f), \, T \in U(g)} d_S \wedge d_T = \bigvee_{S \in U(f), \, T \in U(g)} d_{S \cup T} . $$
Each $S \cup T$ lies in $U(f) \cap U(g)$, and each $R \in U(f) \cap U(g)$ appears as $R \cup R$. So the right side is $h(f \wedge g)$, and $h$ is a homomorphism. Let $k$ be any homomorphism with $k(p_i) = d_i$. Then $k(p_S) = d_S$, and by the first paragraph $k(f) = \bigvee_{S \in U(f)} k(p_S) = h(f)$. So $h$ is unique.
:::

So the free distributive lattice is finite. The *Dedekind number* $d(n)$ is the number of all monotone Boolean functions of $n$ variables, the two constants included. The first values are
$$ d(0), \dots, d(4) = 2, 3, 6, 20, 168 , $$
and $\operatorname{FD}(n)$, without the constants, has $d(n) - 2 = 1, 4, 18, 166$ elements for $n = 1, \dots, 4$. The package finds these numbers by a test of all $2^{2^n}$ Boolean functions.

```go file=examples/A14/lattices/monotone.go region=monotone
var out []uint64
for f := range uint64(1) << (1 << n) {
    if IsMonotoneBool(n, f) {
        out = append(out, f)
    }
}
return out
```

::: example ex:mdi-free-three (Three generators)
For $n = 3$ write $x$, $y$, $z$ for the projections and $xy$ for $x \wedge y$. Sort the $18$ elements of $\operatorname{FD}(3)$ by the number of points where they take the value $1$. There is $1$ element with one such point, $xyz$. There are $3$ with two, such as $xy$, and $3$ with three, such as $x(y \vee z)$. There are $4$ with four, namely $x$, $y$, $z$ and the median $m = xy \vee yz \vee zx = (x \vee y)(y \vee z)(z \vee x)$. Last come $3$ with five, such as $x \vee yz$, $3$ with six, such as $x \vee y$, and $1$ with seven, $x \vee y \vee z$. @fig:mdi-free3 shows the lattice.
:::

::: figure fig:mdi-free3 {fig=a14-mdi-free3 width=0.83}
The free distributive lattice on three generators $x$, $y$, $z$, with $18$ elements. Juxtaposition means meet, and $m$ is the median $xy \vee yz \vee zx$. The rows hold the elements with $1$ to $7$ points of value $1$.
:::

::: check chk:mdi-free-distributive

1. List the four elements of $\operatorname{FD}(2)$, and draw the lattice.
2. Write the median $m$ as $\bigvee_{S \in U(m)} p_S$, and list $U(m)$.
:::
