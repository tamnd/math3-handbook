---
title: Dehn twists
---

::: definition def:mcgs-twist (Dehn twist)
Let $a$ be a curve in $S$. Choose a homeomorphism $\varphi$ from the annulus $A$ to a neighbourhood of $a$ that keeps the orientation and sends $S^1 \times \{ \frac12 \}$ to $a$. The **Dehn twist** $T_a$ is the class of the map that is $\varphi T \varphi^{-1}$ on this neighbourhood and the identity outside, with $T$ from @eq:mcgs-model-twist.
:::

You need no direction of $a$: whoever comes to $a$ turns left, goes once around, and goes on (@fig:mcgs-twist). In formulas, $(\theta, t) \mapsto (-\theta, 1 - t)$ keeps the orientation and commutes with $T$. Isotopic curves have the same twist. If $a$ bounds a disc with at most one marked point, then $T_a = 1$ by @lem:mcgs-alexander.

::: figure fig:mcgs-twist {fig=g17-mcgs-twist width=0.9}
(a) Two strands of a curve $c$ cross $a$. (b) The strands of $T_a(c)$. Both turn left at $a$ and run once around the annulus.
:::

For $f \in \operatorname{Mod}(S)$ the map $f\varphi$ describes a neighbourhood of $f(a)$, so $(f\varphi) T (f\varphi)^{-1} = f(\varphi T \varphi^{-1})f^{-1}$ gives
$$ T_{f(a)} = f\, T_a\, f^{-1} . $$ {#eq:mcgs-conjugation}

::: example ex:mcgs-torus-twists (The torus)
On $\mathbb{T}$ the curve $b$ goes to the right and meets $a$. It turns left, so it goes up along $a$, and $T_a(b) = a + b$. The curve $a$ goes up and turns left at $b$, against the direction of $b$, so $T_b(a) = a - b$. So by @thm:mcgs-torus
$$ T_a = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad T_b = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix} . $$ {#eq:mcgs-torus-twists}
:::

::: proposition prop:mcgs-twist-formula (Twists and crossings) {lean="none: not in Mathlib"}
Let $a, b, c$ be curves in $S$ and $k \in \mathbb{Z}$. Then
$$ i(T_a^k(c), b) \geq |k|\, i(a, b)\, i(a, c) - i(b, c), \qquad i(T_a^k(b), b) = |k|\, i(a, b)^2 . $$ {#eq:mcgs-twist-formula}
:::

::: proof
*Plan.* We draw $T_a^k(c)$ and show in the universal cover that its crossings with $b$ near $a$ cannot cancel each other.

*Reductions.* If we reverse the orientation of $S$, then $T_a$ becomes $T_a^{-1}$, so let $k \geq 1$ (the case $k = 0$ is clear). If $i(a, b) = 0$, move $b$ off the annulus of $a$. Then $T_a^k(b) = b$, and both claims hold. If $i(a, c) = 0$, the first claim holds. So let all three curves be nontrivial with $i(a, b), i(a, c) \geq 1$. By @lem:mcgs-tight-family we can assume that they are pairwise tight. If $c$ is isotopic to $b$, we take for $c$ a parallel copy of $b$.

*The picture.* Choose the annulus of $a$ so thin that $b$ and $c$ cross it in fibres $\{ \theta \} \times [0, 1]$, and that $b \cap c$ lies outside. Let $e = T_a^k(c)$. In the annulus each fibre of $c$ becomes a spiral, which meets each fibre of $b$ in $k$ points. So $e$ and $b$ have $N = k\, i(a, b)\, i(a, c)$ inner crossings, and the $i(b, c)$ crossings of $c$ and $b$ as outer crossings. Since $T_a^k(a) = a$, the curves $e$ and $a$ are tight.

*Lifts.* The preimage of the annulus in the universal cover of $S'$ consists of disjoint strips. By tightness a lift $\tilde e$ of $e$ and a lift $\tilde b$ of $b$ cross each strip and each of its two boundary lines at most once. Claim: if $x$ and $y$ are consecutive points of $\tilde e \cap \tilde b$ along $\tilde e$, they are not both inner crossings.

Suppose they are. A spiral meets a fibre at most once in a strip, so $x$ and $y$ lie in different strips. Let $D$ be the disc between the arc of $\tilde e$ and the arc of $\tilde b$ from $x$ to $y$. A boundary line of a strip that meets $D$ crosses each of the two arcs once. So these lines cut $D$ into a triangle at $x$, a triangle at $y$, and squares between them. The triangle at $x$ lies between a fibre and a spiral. Since $e$ turns left, a walker who leaves $x$ along $\tilde e$ has $D$ on the right. In the same way a walker who leaves $y$ towards $x$ has $D$ on the right. But this walker goes the other way, so $D$ is on the left, a contradiction.

*Counting.* Put two crossings of $e$ and $b$ in one class if they lift to crossings of the same pair $\tilde e, \tilde b$. By the claim, a class has at most one inner crossing more than it has outer ones. If a deck transformation $\neq 1$ keeps both $\tilde e$ and $\tilde b$, the crossings of the pair repeat with a period, and then the class has at most as many inner as outer crossings. Now push $e$ across bigons until $e$ and $b$ are tight. Each push removes two crossings of one class. At the end each class has at most one crossing, by the proof of @thm:mcgs-bigon, and a class with a period has none. The parity in a class does not change. So from a class with $m$ inner and $n$ outer crossings at least $m - n$ remain. The sum over all classes is $i(e, b) \geq N - i(b, c)$.

For $c$ parallel to $b$ this is $i(e, b) \geq k\, i(a, b)^2$. The picture has exactly that many crossings, so equality holds.
:::

::: corollary cor:mcgs-twist-facts (Equal and commuting twists) {lean="none: not in Mathlib"}
1. If $a$ is not trivial, then $T_a$ has infinite order.
2. For essential curves $a, b$ we have $T_a = T_b$ if and only if $a$ and $b$ are isotopic.
3. $T_aT_b = T_bT_a$ if and only if $i(a, b) = 0$.
:::

::: proof
1. If $a$ is essential, take $b$ with $i(a, b) \geq 1$ from @lem:mcgs-partner. For $k \neq 0$ we have $i(T_a^k(b), b) \neq 0 = i(b, b)$, so $T_a^k \neq 1$. If $a$ is peripheral, no curve crosses it. Then glue a torus with one hole to each boundary circle of $S$. Maps of $S$ extend by the identity to the larger surface, and there $a$ is essential.
2. Let $a, b$ be not isotopic. If $i(a, b) \geq 1$, then $T_a(b) \neq b = T_b(b)$. If $i(a, b) = 0$, take $c$ from part 2 of @lem:mcgs-partner. Then $T_a(c) \neq c = T_b(c)$.
3. If $i(a, b) = 0$, the twists live in disjoint annuli, so they commute. Conversely let them commute and $i(a, b) \geq 1$, so that both curves are essential. By @eq:mcgs-conjugation the twist about $T_a(b)$ is $T_aT_bT_a^{-1} = T_b$, so $T_a(b)$ is isotopic to $b$ by part 2. But $i(T_a(b), b) = i(a, b)^2 \neq 0$.
:::

::: proposition prop:mcgs-braid-relation (The braid relation) {lean="none: not in Mathlib"}
Let $i(a, b) = 1$. Then $T_aT_b(a) = b$ and
$$ T_aT_bT_a = T_bT_aT_b . $$ {#eq:mcgs-braid-relation}
:::

::: proof
Let $a$ and $b$ cross once, with $b \cdot a = 1$. A neighbourhood $N$ of $a \cup b$ is a torus with one hole, and its interior is $\mathbb{T} \setminus \{ 0 \}$. So by @prop:mcgs-torus-curves the class in $\mathbb{Z}^2$ determines a curve in $N$ up to isotopy. By @eq:mcgs-torus-twists $T_b(a) = a - b$ and $T_a(a - b) = a - (a + b) = -b$. So $T_aT_b(a) = b$ (@fig:mcgs-braid). By @eq:mcgs-conjugation $T_b = (T_aT_b)T_a(T_aT_b)^{-1}$, which is the claim.
:::

::: figure fig:mcgs-braid {fig=g17-mcgs-braid width=1.0}
A torus with one hole, drawn as a square with a hole at the corners. (a) The curves $a$ and $b$. (b) The image $T_b(a)$ of slope $-1$. (c) The curve $T_aT_b(a)$, which is $b$ with the other direction.
:::

On the torus both sides are the matrix $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ with the square $-1$. So on each surface $(T_aT_bT_a)^2$ maps $a$ to $a$ and reverses its direction. In $\operatorname{Mod}(\mathbb{T})$ we also get $(T_aT_b)^6 = (T_aT_bT_a)^4 = 1$.

The group $\pi_1(\mathbb{T} \setminus \{ 0 \})$ is free on $a$ and $b$. Up to conjugation a curve is a cyclic word, and the twists replace letters. In the program a capital letter means the inverse.

::: algorithm alg:mcgs-twist (Twists on words)
**Input:** the cyclic word $w$ of a curve in $\mathbb{T} \setminus \{ 0 \}$. **Output:** the words of $T_a(w)$ and $T_b(w)$.

1. For $T_a$ replace $b$ by $ba$, and for $T_b$ replace $a$ by $ab^{-1}$, with the inverse words for the inverse letters.
2. Cancel neighbours that are inverse to each other, also the last letter with the first one.
:::

```go file=examples/G17/mapping_class/twist.go region=twist
// The images of the letters under the twists. A capital letter is the inverse of the small one.
var (
    TwistA = map[byte]string{'a': "a", 'A': "A", 'b': "ba", 'B': "AB"}
    TwistB = map[byte]string{'b': "b", 'B': "B", 'a': "aB", 'A': "bA"}
)

// Apply replaces each letter of the cyclic word w by its image and cancels.
func Apply(image map[byte]string, w string) string {
    out := Substitute(image, w)
    for len(out) > 1 && out[0] == out[len(out)-1]^32 {
        out = out[1 : len(out)-1]
    }
    return out
}

// Substitute does the same for a word that is not cyclic.
func Substitute(image map[byte]string, w string) string {
    var out []byte
    for i := range len(w) {
        for _, c := range []byte(image[w[i]]) {
            if n := len(out); n > 0 && out[n-1] == c^32 {
                out = out[:n-1]
            } else {
                out = append(out, c)
            }
        }
    }
    return string(out)
}
```

For a curve the letters $b^{\pm1}$ of the reduced cyclic word count the crossings with $a$, and the letters $a^{\pm1}$ those with $b$. The word $a$ becomes $ab$ under $T_b^{-1}$ and $aba$ under $T_aT_b^{-1}$. The next step gives $ababaaba$ with the class $5a + 3b$.

::: check chk:mcgs-twists
1. Compute $T_a^3(b)$ and $T_a^{-1}(b)$ on the torus, and check @eq:mcgs-twist-formula.
2. Let $i(a, b) = 3$. How many crossings have $T_a^2(b)$ and $b$ at least?
:::
