---
title: The Schröder-Bernstein theorem
---

Is $[0, 1]$ equinumerous to $(0, 1)$? The closed interval has two more points, and a bijection is not easy to find (@exr:card-closed-open-interval asks for one). But injections in both directions are easy: the inclusion $(0, 1) \to [0, 1]$, and the function $x \mapsto \frac{x}{2} + \frac14$ from $[0, 1]$ into $[\frac14, \frac34] \subseteq (0, 1)$. For finite sets, injections both ways mean equal numbers of elements. The theorem of this section says that the same holds for all sets.

## The theorem

::: theorem thm:schroeder-bernstein (Schröder-Bernstein theorem)
Let $A$ and $B$ be sets. If there are injective functions $f \colon A \to B$ and $g \colon B \to A$, then $A \approx B$. In symbols: $A \preceq B$ and $B \preceq A$ imply $A \approx B$.
:::

::: lean thm:schroeder-bernstein
:::

The idea of the proof is to use $f$ on one part of $A$ and the inverse of $g$ on the rest. The inverse of $g$ is defined only on $g(B)$, so the elements of $A \setminus g(B)$ must use $f$. If $x$ uses $f$, then the element $g(f(x))$ must use $f$ too: otherwise it would go to $g^{-1}(g(f(x))) = f(x)$, the same place as $x$. This forces a whole chain of elements to use $f$, and the proof collects these chains.

::: proof
Define subsets $C_0, C_1, C_2, \dots$ of $A$ by recursion:
$$ C_0 = A \setminus g(B), \qquad C_{n + 1} = g(f(C_n)) , $$
and let $C = \bigcup_{n \in \mathbb{N}} C_n$. Define $h \colon A \to B$ by
$$ h(x) = \begin{cases} f(x) & \text{if } x \in C, \\ g^{-1}(x) & \text{if } x \notin C. \end{cases} $$
Here $g^{-1}(x)$ means the unique $b \in B$ with $g(b) = x$. It exists, since $x \notin C$ gives $x \notin C_0$, so $x \in g(B)$, and it is unique since $g$ is injective. So $h$ is a function. We prove that $h$ is a bijection.

Injective. Let $x, y \in A$ with $h(x) = h(y)$. If $x, y \in C$, then $f(x) = f(y)$, so $x = y$. If $x, y \notin C$, then $g^{-1}(x) = g^{-1}(y)$, and applying $g$ gives $x = y$. Suppose $x \in C$ and $y \notin C$. Then $f(x) = g^{-1}(y)$, so $y = g(f(x))$. Since $x \in C_n$ for some $n$, we get $y \in g(f(C_n)) = C_{n + 1} \subseteq C$, a contradiction. The case $x \notin C$, $y \in C$ is the same.

Surjective. Let $b \in B$, and look at the element $g(b)$ of $A$. If $g(b) \notin C$, then $h(g(b)) = g^{-1}(g(b)) = b$. If $g(b) \in C$, then $g(b) \in C_n$ for some $n$. Here $n \neq 0$, since $g(b) \in g(B)$ and $C_0 = A \setminus g(B)$. So $g(b) \in C_n = g(f(C_{n - 1}))$, that is $g(b) = g(f(x))$ for some $x \in C_{n - 1}$. Since $g$ is injective, $b = f(x)$, and since $x \in C$, $h(x) = f(x) = b$.
:::

The proof makes no choices: the set $C$ and the function $h$ are given by rules. So the theorem holds without the axiom of choice.

::: example ex:card-sb-shift (The proof for a shift)
Let $A = B = \mathbb{N}$ and $f(n) = g(n) = n + 1$. Both are injective, and the theorem gives a bijection, although the identity was already one. The proof builds a different one. Here $g(B) = \{1, 2, 3, \dots\}$, so $C_0 = \{0\}$. Then $C_1 = g(f(\{0\})) = \{2\}$, $C_2 = \{4\}$, and $C_n = \{2n\}$. So $C$ is the set of even numbers. The function $h$ is $f$ on the even numbers and $g^{-1}$ on the odd numbers:
$$ h(x) = \begin{cases} x + 1 & \text{if } x \text{ is even}, \\ x - 1 & \text{if } x \text{ is odd}. \end{cases} $$
It swaps 0 with 1, 2 with 3, 4 with 5, and so on. @fig:schroeder-bernstein-chains draws the two injections and the bijection $h$.
:::

::: figure fig:schroeder-bernstein-chains {fig=f1-schroeder-bernstein-chains width=1.0}
The proof for $f(n) = g(n) = n + 1$ on $\mathbb{N}$. (a) The arrows of $f$ go down from $A$ to $B$, and the arrows of $g$ go up from $B$ to $A$. The elements of $C$ in colour start at $C_0 = \{0\}$, the element not hit by $g$, and follow $g \circ f$. (b) The bijection $h$: on $C$ it follows $f$, and off $C$ it follows $g$ backwards.
:::

## Using the theorem

With the theorem, two injections are enough to prove that two sets have the same size, and an injection is often easier to find than a bijection.

::: example ex:card-closed-open (Closed and open intervals)
The two injections of the opening, $(0, 1) \to [0, 1]$ and $[0, 1] \to (0, 1)$, give $[0, 1] \approx (0, 1)$ by @thm:schroeder-bernstein. With @ex:card-interval-line, $[0, 1] \approx \mathbb{R}$. In the same way, any interval with more than one point is equinumerous to $\mathbb{R}$.
:::

::: example ex:card-reals-power-set (The line and the subsets of the natural numbers)
We show that $\mathbb{R} \approx \mathcal{P}(\mathbb{N})$. In one direction, @sec:diagonal-argument gives an injection from $\{0, 1\}^{\mathbb{N}}$ into $[0, 1)$, so $\mathcal{P}(\mathbb{N}) \preceq \mathbb{R}$ by @cor:card-power-nat-uncountable. In the other direction, send each real number $x$ to the set $\{q \in \mathbb{Q} \mid q < x\}$, a subset of $\mathbb{Q}$. If $x < y$, there is a rational number $q$ with $x < q < y$ (N1, Chapter 1 proves this), and $q$ is in the set of $y$ but not in the set of $x$. So the function is injective, and $\mathbb{R} \preceq \mathcal{P}(\mathbb{Q})$. Finally $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$, since $\mathbb{Q} \approx \mathbb{N}$ (@exr:card-equinumerous-power). By the theorem, $\mathbb{R} \approx \mathcal{P}(\mathbb{N})$.
:::

::: example ex:card-pairs-sb (Pairs without the pairing formula)
The function $n \mapsto (n, 0)$ is an injection $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$, and $(m, n) \mapsto 2^m 3^n$ is an injection $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$, by the uniqueness of factorization into primes. So $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ by the theorem, without the formula of @prop:card-pairing.
:::

::: pitfall pit:card-sb-two-directions
The theorem needs one injection in each direction. Two injections in the same direction prove nothing. The inclusion $\mathbb{N} \to \mathbb{R}$ and the function $n \mapsto -n$ are two injections from $\mathbb{N}$ to $\mathbb{R}$, but $\mathbb{N} \not\approx \mathbb{R}$. Before you apply the theorem, write down both injections with their domains and codomains.
:::

::: pitfall pit:card-sb-inverse-domain
In the proof, $g^{-1}(x)$ is not the inverse of a bijection, since $g$ need not be surjective. It is defined only for $x \in g(B)$. The proof must check that each $x \notin C$ lies in $g(B)$ before it uses $g^{-1}(x)$, and it does so with $C_0 \subseteq C$.
:::

::: check chk:card-sb
1. In @ex:card-sb-shift, compute $h(6)$ and $h(7)$.
2. Let $A = B = \mathbb{N}$, $f(n) = 2n$ and $g(n) = 2n$. Compute $C_0$, $C_1$ and $C_2$.
3. Give injections in both directions between $\mathbb{N}$ and $\mathbb{Z}$.
:::
