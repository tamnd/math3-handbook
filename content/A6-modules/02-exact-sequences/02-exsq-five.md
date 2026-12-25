---
title: The five lemma
---

## Chasing an element

A diagram chase proves a statement about the maps of a diagram by following one element. Each step uses one fact: a square commutes, a row is exact at one place, or a map is one to one or onto. The first result of this kind compares the middle terms of two short exact sequences.

::: proposition prop:exsq-short-five (The short five lemma)
In a map of short exact sequences @eq:exsq-ses-map, if $a$ and $c$ are isomorphisms, then so is $b$.
:::

::: proof
One to one: let $b(y) = 0$. Then $c(g(y)) = g'(b(y)) = 0$, so $g(y) = 0$, since $c$ is one to one. By exactness $y = f(x)$ for some $x \in A$. Then $f'(a(x)) = b(f(x)) = 0$, and $f'$ and $a$ are one to one, so $x = 0$ and $y = 0$.

Onto: let $y' \in B'$. Since $c$ and $g$ are onto, $g'(y') = c(g(y))$ for some $y \in B$. Then $g'(y' - b(y)) = g'(y') - c(g(y)) = 0$, so $y' - b(y) = f'(x')$ for some $x' \in A'$, and $x' = a(x)$ since $a$ is onto. So $y' = b(y) + f'(a(x)) = b(y + f(x))$.
:::

::: lean prop:exsq-short-five
:::

The lemma needs the map $b$. Two short exact sequences with the same ends can have middle terms that are not isomorphic: $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ and $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ (A4, @ex:modh-split). No $b$ makes a commutative diagram with the identity maps at the ends.

## The five lemma

The general form, the **five lemma**, has two rows of five modules.

::: theorem thm:exsq-five (The five lemma)
Let
$$ \begin{array}{ccccccccc} A_1 & \xrightarrow{f_1} & A_2 & \xrightarrow{f_2} & A_3 & \xrightarrow{f_3} & A_4 & \xrightarrow{f_4} & A_5 \\ \downarrow \alpha & & \downarrow \beta & & \downarrow \gamma & & \downarrow \delta & & \downarrow \varepsilon \\ B_1 & \xrightarrow{g_1} & B_2 & \xrightarrow{g_2} & B_3 & \xrightarrow{g_3} & B_4 & \xrightarrow{g_4} & B_5 \end{array} $$
be a commutative diagram of left $R$-modules with exact rows.

1. If $\beta$ and $\delta$ are one to one and $\alpha$ is onto, then $\gamma$ is one to one.
2. If $\beta$ and $\delta$ are onto and $\varepsilon$ is one to one, then $\gamma$ is onto.

So if $\alpha$, $\beta$, $\delta$ and $\varepsilon$ are isomorphisms, then $\gamma$ is an isomorphism.
:::

::: proof
Part 1 is the chase of @fig:exsq-five-chase. Let $x \in A_3$ with $\gamma(x) = 0$.

1. $\delta(f_3(x)) = g_3(\gamma(x)) = 0$, and $\delta$ is one to one, so $f_3(x) = 0$.
2. The top row is exact at $A_3$, so $x = f_2(y)$ for some $y \in A_2$.
3. $g_2(\beta(y)) = \gamma(f_2(y)) = 0$, and the bottom row is exact at $B_2$, so $\beta(y) = g_1(z)$ for some $z \in B_1$. Since $\alpha$ is onto, $z = \alpha(w)$ for some $w \in A_1$.
4. $\beta(f_1(w)) = g_1(\alpha(w)) = \beta(y)$, and $\beta$ is one to one, so $y = f_1(w)$. Then $x = f_2(f_1(w)) = 0$, since the top row is exact at $A_2$.

Part 2 is a chase of the same length in the other direction (@exr:exsq-five-onto).
:::

::: lean thm:exsq-five
:::

::: figure fig:exsq-five-chase {fig=a6-exsq-five-chase width=0.95}
The chase that shows that $\gamma$ is one to one in the five lemma. Take $x$ in $A_3$ with $\gamma x = 0$. Step 1: $\delta(f_3 x) = 0$, so $f_3 x = 0$. Step 2: $x = f_2 y$. Step 3: $\beta y = g_1 z$ with $z = \alpha w$. Step 4: $\beta(f_1 w) = \beta y$, so $y = f_1 w$ and $x = f_2 f_1 w = 0$.
:::

The short five lemma is the case $A_1 = A_5 = B_1 = B_5 = 0$, with $\beta = a$, $\gamma = b$ and $\delta = c$. Each part uses only half of the conditions, and the two halves are the two parts of the four lemma (@exr:exsq-four-lemma).

::: pitfall pit:exsq-five-hypotheses (Outer maps that are not isomorphisms)
The conditions on the outer maps cannot be dropped. Take the rows $0 \to \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0 \to 0$ and $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ with $a = 1$, $b = 2$ and $c = 0$. Both squares commute: $b \cdot 1 = 2 = 2 \cdot a$, and both paths to $\mathbb{Z}/2$ are zero. Here $a$ is an isomorphism and $c$ is one to one but not onto, and $b$ is not onto.
:::

::: check chk:exsq-five
1. In the short five lemma, which conditions on $a$ and $c$ does the proof that $b$ is onto use?
2. A map of short exact sequences has $a$ and $b$ isomorphisms. Must $c$ be an isomorphism?
3. In the pitfall, find the kernel and the cokernel of each of $a$, $b$ and $c$.
:::
