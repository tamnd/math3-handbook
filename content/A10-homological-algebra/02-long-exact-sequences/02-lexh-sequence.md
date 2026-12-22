---
title: The long exact sequence
---

## The theorem

In this section $\mathcal{A}$ is an abelian category. A short exact sequence of complexes is exact in each degree, by @prop:chcx-abelian.

::: theorem thm:lexh-long-exact (Long exact sequence)
Let $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ be a short exact sequence of complexes in $\mathcal{A}$. There are morphisms $\delta\colon H^i(C) \to H^{i+1}(A)$ such that the sequence
$$ \cdots \to H^i(A) \xrightarrow{H^i(f)} H^i(B) \xrightarrow{H^i(g)} H^i(C) \xrightarrow{\ \delta\ } H^{i+1}(A) \xrightarrow{H^{i+1}(f)} H^{i+1}(B) \to \cdots $$ {#eq:lexh-long-exact}
is exact. It is the **long exact cohomology sequence**, and $\delta$ is its *connecting morphism*.
:::

::: proof
For a complex $X$ the differential $d^i$ induces a morphism $\bar d_X\colon X^i/B^i(X) \to Z^{i+1}(X)$. By @eq:chcx-four-term its kernel is $H^i(X)$ and its cokernel is $H^{i+1}(X)$. Consider the diagram
$$ \begin{array}{ccccccccc} & & A^i/B^i(A) & \to & B^i/B^i(B) & \to & C^i/B^i(C) & \to & 0 \\ & & \downarrow \bar d_A & & \downarrow \bar d_B & & \downarrow \bar d_C & & \\ 0 & \to & Z^{i+1}(A) & \to & Z^{i+1}(B) & \to & Z^{i+1}(C) & & \end{array} $$ {#eq:lexh-diagram}
It commutes, since $f$ and $g$ are morphisms of complexes. The upper row consists of the cokernels of the three morphisms $d^{i-1}$, and the lower row of the kernels of the three morphisms $d^{i+1}$. So the rows are exact, by the two ends of @eq:chcx-snake for the differentials $d^{i-1}$ and $d^{i+1}$ of the given sequence. Here the upper row ends in $0$ because $g$ is epi in degree $i$, and the lower row begins with $0$ because $f$ is mono in degree $i + 1$. Now @thm:chcx-snake for @eq:lexh-diagram gives an exact sequence
$$ H^i(A) \to H^i(B) \to H^i(C) \xrightarrow{\ \delta\ } H^{i+1}(A) \to H^{i+1}(B) \to H^{i+1}(C) . $$
The sequences for $i$ and for $i + 1$ overlap in three terms, with the same morphisms between them. Every term of @eq:lexh-long-exact is an inner term of one of these sequences. So the long sequence is exact.
:::

## The formula for the connecting morphism

To compute, we need $\delta$ in terms of cocycles. A morphism $c\colon X \to C^i$ with $dc = 0$ has a class $[c]\colon X \to H^i(C)$. After a cover every morphism $X \to H^i(C)$ is of this form, since $Z^i(C) \to H^i(C)$ is epi.

::: proposition prop:lexh-delta-formula (The connecting morphism on cocycles)
Let $c\colon X \to C^i$ satisfy $dc = 0$. Let $p\colon Y \to X$ be a cover, and let $b\colon Y \to B^i$ and $a\colon Y \to A^{i+1}$ satisfy
$$ gb = cp, \qquad fa = db . $$ {#eq:lexh-chase}
Then $da = 0$ and $\delta[c]p = [a]$. For every $c$ there are such $p$, $b$ and $a$, and these equations determine $\delta$.
:::

::: proof
First, $fda = dfa = d^2b = 0$ and $f$ is mono, so $da = 0$. The class of $b$ in $B^i/B^i(B)$ goes to the class of $cp$ in $C^i/B^i(C)$, and $\bar d_B$ sends it to $db = fa$. So the class of $b$ and the morphism $a\colon Y \to Z^{i+1}(A)$ satisfy the hypothesis of @eq:chcx-snake-rule for @eq:lexh-diagram, and the rule says $\delta[c]p = [a]$.

Since $g$ is epi, $p$ and $b$ exist by @prop:chcx-covers. Then $gdb = dcp = 0$, so $db = fa$ for a unique $a$. Finally, let $\delta'$ satisfy the same equations. Then $\delta'$ and $\delta$ agree on $[c]$ after a cover, for every $c$. Take for $c$ the inclusion of $Z^i(C)$. Its class is epi, so $\delta' = \delta$.
:::

In a category of modules $X$ is $R$ and no cover is needed. A cocycle $c \in C^i$ lifts to some $b \in B^i$, its differential $db$ comes from a unique $a \in A^{i+1}$, and $\delta[c] = [a]$. @fig:lexh-zigzag shows this path. There is no sign in it.

::: figure fig:lexh-zigzag {fig=a10-lexh-zigzag width=0.95}
The path of the connecting morphism. Start with a cocycle $c$ in $C^i$, go back to $b$, down to $db$, and back to $a$ in $A^{i+1}$. The class of $a$ is $\delta[c]$.
:::

::: example ex:lexh-chase (A full chase)
Tensor the exact sequence $0 \to \mathbb{Z}/2 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ with the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $0$ and $1$. The three complexes are
$$ A\colon \mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2, \qquad B\colon \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4, \qquad C\colon \mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 , $$
with $f(1) = 2$ and $g(1) = 1$ in both degrees. We have $H^0(B) = \{0, 2\}$ and $H^1(B) = (\mathbb{Z}/4)/\{0, 2\}$, and the other four groups are $\mathbb{Z}/2$. So all six groups have order $2$.

For $\delta$, take $c = 1$ in $C^0$. It lifts to $b = 1$ in $\mathbb{Z}/4$, then $db = 2$, and $2 = f(1)$. So $a = 1$ and $\delta$ is an isomorphism. With the lift $b = 3$ we find $db = 6 = 2$, and the same class. The other maps are now forced. $H^0(f)$ sends $1$ to $2$, so it is an isomorphism. $H^0(g)$ sends $2$ to $0$, so it is $0$. $H^1(f)$ sends $1$ to the class of $2$, which is $0$, and $H^1(g)$ is an isomorphism. The kernel of each map is the image of the one before.
:::

## Naturality

::: proposition prop:lexh-natural (Naturality)
Let $(\alpha, \beta, \gamma)$ be a morphism from a short exact sequence $0 \to A \to B \to C \to 0$ of complexes to a second one, $0 \to A' \to B' \to C' \to 0$. Then
$$ \delta' H^i(\gamma) = H^{i+1}(\alpha)\, \delta , $$
so the two long exact sequences and the three families $H(\alpha)$, $H(\beta)$, $H(\gamma)$ form a commutative diagram.
:::

@exr:lexh-natural asks for the proof. With the five lemma (@thm:chcx-five) it gives a rule that we use often: if two of $\alpha$, $\beta$ and $\gamma$ are quasi-isomorphisms, so is the third (@exr:lexh-two-of-three).

## The matrix of the connecting morphism

For complexes of finite dimensional vector spaces the chase is linear algebra. The short exact sequence consists of matrices $f$ and $g$ in each degree.

::: algorithm alg:lexh-delta (The matrix of the connecting morphism)
Input: a short exact sequence of bounded complexes of finite dimensional vector spaces over a field, by matrices, and a degree $i$. Output: the matrix of $\delta\colon H^i(C) \to H^{i+1}(A)$.

1. Find cocycles $c_1, \dots, c_m$ of $C$ whose classes form a basis of $H^i(C)$, and cocycles $a_1, \dots, a_n$ of $A$ whose classes form a basis of $H^{i+1}(A)$.
2. For each $j$ solve $gb = c_j$, and then $fa = db$.
3. Write $a$ as a combination of $a_1, \dots, a_n$ and columns of $d_A^i$. The coefficients of $a_1, \dots, a_n$ are the column $j$ of the result.
:::

```go file=examples/A10/lexh/lexh.go region=delta
for j, c := range basisC {
    b, _ := Solve(s.G[i], c, p)
    a, _ := Solve(s.F[i+1], Apply(s.B.D(i), b, p), p)
    x, _ := Solve(columns(basisA, s.A.D(i), s.A.Dim(i+1)), a, p)
    for r := range basisA {
        delta[r][j] = x[r]
    }
}
```

The package `lexh` works over $\mathbb{F}_p$. Its tests build $500$ random short exact sequences and check that @eq:lexh-long-exact is exact at every term.

::: check chk:lexh-sequence
1. In @prop:lexh-delta-formula, let $c = gb$ with $db = 0$. What is $\delta[c]$?
2. Suppose that $H^i(B) = 0$ for all $i$. What does the long exact sequence say about $H^i(C)$ and $H^{i+1}(A)$?
3. In @ex:lexh-chase, replace the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ by $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$. What is $\delta$?
:::
