---
title: Myhill's isomorphism theorem
---

Two sets that are $1$-equivalent differ only by a renaming of the numbers, and the renaming is computable. The proof is the back and forth of F2 (@thm:dfn-cantor), with reductions in place of the order.

A *computable isomorphism* from $A$ to $B$ is a computable bijection $h \colon \mathbb{N} \to \mathbb{N}$ with $x \in A \iff h(x) \in B$ for all $x$. Its inverse is computable too: to find $h^{-1}(y)$, search for the $x$ with $h(x) = y$.

::: theorem thm:tdeg-myhill-isomorphism (Myhill's isomorphism theorem) {lean="none: the proof builds the isomorphism by a back and forth construction, and it is long"}
If $A \le_1 B$ and $B \le_1 A$, then there is a computable isomorphism from $A$ to $B$.
:::

::: proof
Let $f$ be a one-one reduction of $A$ to $B$, and $g$ one of $B$ to $A$. We build finite injective maps $h_0 \subseteq h_1 \subseteq \cdots$ with $x \in A \iff h_k(x) \in B$ for each $x$ in the domain. Let $h_0 = \emptyset$.

*Forth.* At step $2n + 1$, let $x$ be the least number outside the domain of $h = h_{2n}$. Set $x_0 = x$ and $y_0 = f(x_0)$. While $y_j$ is in the range of $h$, let $x_{j + 1} = h^{-1}(y_j)$ and $y_{j + 1} = f(x_{j + 1})$. For each $j$, $x \in A \iff y_j \in B$: this holds for $j = 0$ since $f$ is a reduction, and $y_j \in B \iff x_{j + 1} \in A \iff y_{j + 1} \in B$ by the property of $h$ and of $f$. The numbers $x_0, x_1, \dots$ are distinct. Otherwise take the least $j$ with $x_j = x_i$ for some $i < j$. Then $i \ge 1$, since $x_0$ is outside the domain and $x_j$ is in it. So $y_{i - 1} = h(x_i) = h(x_j) = y_{j - 1}$, and $x_{i - 1} = x_{j - 1}$ since $f$ is injective, against the choice of $j$. The domain of $h$ is finite, so some $y_m$ is outside the range. Let $h_{2n + 1} = h \cup \{ (x, y_m) \}$.

*Back.* At step $2n + 2$, do the same with $B$, $A$, $g$ and $h^{-1}$ for the least number outside the range of $h_{2n + 1}$.

Let $h$ be the union of the $h_k$. As in @thm:dfn-cantor, step $2n + 1$ puts $0, \dots, n$ into the domain and step $2n + 2$ puts $0, \dots, n$ into the range. So $h$ is a bijection with $x \in A \iff h(x) \in B$. It is computable: to find $h(x)$, run the steps up to step $2x + 1$.
:::

The forth step follows a chain. In Go it reads as follows, with `inv` the inverse of $h$:

```go file=examples/F5/priority/simple.go region=forth
y := f(x)
chain := []int{y}
for {
    x1, used := inv[y]
    if !used {
        break
    }
    y = f(x1) // h(x1) was the old y; now y = f(x1), and x1 ∈ A ⟺ y ∈ B ⟺ x ∈ A
    chain = append(chain, y)
}
```

Let $A$ be the even numbers and $B$ the multiples of $3$. The maps `F`, $f(x) = x + \lfloor x / 2 \rfloor$, and `G`, $g(y) = 2y$ if $3 \mid y$ and $g(y) = 2y + 1$ otherwise, are one-one reductions. @fig:tdeg-back-and-forth shows the first $10$ steps of `BackForth`. At step $3$ the value $f(1) = 1$ is taken, since step $2$ matched $h(3) = 1$. So the chain goes on to $f(3) = 4$, and $h(1) = 4$.

::: figure fig:tdeg-back-and-forth {fig=f5-tdeg-back-and-forth width=1.0}
The first $10$ steps of `BackForth` for the even numbers (top, shaded) and the multiples of $3$ (bottom, shaded). Solid lines are forth steps, dashed lines back steps, and each line carries its step number. Step $3$ follows the chain $f(1) = 1 = h(3)$, $f(3) = 4$.
:::

::: proposition prop:tdeg-creative-iso (All creative sets are copies of $K$) {lean="none: the proof needs Myhill's theorems, which this library has not stated yet"}
Every creative set is computably isomorphic to $K$. In particular this holds for $K_0$ and for $\mathrm{Thm}_T$ of @prop:tdeg-theory-creative.
:::

::: proof
Let $C$ be creative. Then $K \le_1 C$ by @thm:tdeg-myhill-creative, and $C \le_1 K$, since $C$ is c.e. (@exr:rice-k-complete). Apply @thm:tdeg-myhill-isomorphism.
:::

::: check chk:tdeg-myhill
1. Find a computable isomorphism from the even numbers to the odd numbers.
2. Why does the forth step need $f$ to be injective?
3. Are $\{ 0 \}$ and $\{ 0, 1 \}$ computably isomorphic?
:::
