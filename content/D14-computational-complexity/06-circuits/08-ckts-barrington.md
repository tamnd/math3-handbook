---
title: Five states are enough
---

A machine reads the letters of $x$ in a fixed order, some of them many times. Between two reads it keeps only a little information: one of $w$ states. How much can it compute for a constant $w$? With $w = 2$ it finds the parity. The majority seems to need a counter, and so about $\log n$ bits.

::: definition def:ckts-branching (Branching program) {lean="none: Mathlib has no branching programs"}
A [[branching-program|**branching program**]] with $n$ inputs, *width* $w$ and *length* $\ell$ is a list of $\ell$ *instructions* $(v_t, g_t, h_t)$ with a set $F \subseteq \{1, \dots, w\}$. Here $v_t$ is one of the inputs $x_1, \dots, x_n$ or a constant, and $g_t$ and $h_t$ are functions from $\{1, \dots, w\}$ to itself. The program starts in the state $1$. In step $t$ it changes the state $a$ to $g_t(a)$ if $v_t = 1$, and to $h_t(a)$ if $v_t = 0$. It *accepts* $x$ if the state is in $F$ after the last step.
:::

For the parity take $w = 2$, one instruction for each input, the exchange of $1$ and $2$ for $g_t$, the identity for $h_t$ and $F = \{2\}$.

## A product that remembers "and"

Now let all $g_t$ and $h_t$ be permutations of $\{1, 2, 3, 4, 5\}$. We write a product of permutations from left to right: $pq$ means first $p$ and then $q$. This is the order in which the program runs. For fixed $x$, the program is a product of permutations. We write $e$ for the identity, and $(1\,2\,3\,4\,5)$ for the *5-cycle* that maps $1 \to 2 \to 3 \to 4 \to 5 \to 1$.

::: definition def:ckts-computes (To compute with a cycle) {lean="none: Mathlib has no branching programs"}
Let $\sigma$ be a 5-cycle. A list of instructions with permutations *computes a Boolean function $f$ with $\sigma$* if its product is $\sigma$ for each $x$ with $f(x) = 1$, and $e$ for each $x$ with $f(x) = 0$.
:::

Let $P$ compute $f$ with $p$, and let $Q$ compute $g$ with $q$. Let $P'$ and $Q'$ compute the same functions with $p^{-1}$ and $q^{-1}$. Then the list $P \, Q \, P' \, Q'$ has the product
$$ p \, q \, p^{-1} q^{-1} \text{ if } f(x) = g(x) = 1 , \qquad \text{and } e \text{ otherwise} , $$ {#eq:ckts-and}
because $p p^{-1} = q q^{-1} = e$. So it computes $f \wedge g$, if the *commutator* $p \, q \, p^{-1} q^{-1}$ is again a 5-cycle.

::: lemma lem:ckts-commutator (Every 5-cycle is a commutator of 5-cycles) {lean="none: a finite check, done by the program"}
Let $\alpha = (1\,2\,3\,4\,5)$ and $\beta = (1\,3\,5\,4\,2)$. Then $\alpha \beta \alpha^{-1} \beta^{-1} = (1\,3\,2\,5\,4)$. For each 5-cycle $\sigma$ there are 5-cycles $p$ and $q$ with $p \, q \, p^{-1} q^{-1} = \sigma$.
:::

::: proof
We follow the points through $\alpha$, $\beta$, $\alpha^{-1}$ and $\beta^{-1}$:
$$ 1 \to 2 \to 1 \to 5 \to 3 , \qquad 3 \to 4 \to 2 \to 1 \to 2 , \qquad 2 \to 3 \to 5 \to 4 \to 5 , $$
$$ 5 \to 1 \to 3 \to 2 \to 4 , \qquad 4 \to 5 \to 4 \to 3 \to 1 . $$
So the product is $\gamma = (1\,3\,2\,5\,4)$. Let $\sigma = (s_1\,s_2\,s_3\,s_4\,s_5)$, and let $\theta$ be the permutation with $1 \to s_1$, $3 \to s_2$, $2 \to s_3$, $5 \to s_4$, $4 \to s_5$. Then $\theta^{-1} \gamma \theta = \sigma$. Put $p = \theta^{-1} \alpha \theta$ and $q = \theta^{-1} \beta \theta$. These are again 5-cycles, where each point is renamed by $\theta$. In $p \, q \, p^{-1} q^{-1}$ all inner factors $\theta \theta^{-1}$ cancel, and $\theta^{-1} \gamma \theta = \sigma$ remains.
:::

A 5-cycle is an even permutation. So $p$, $q$ and all products are in the *alternating group* $A_5$ of the $60$ even permutations. The permutation $\theta$ can be odd, but it does not occur in the program.

## Barrington's theorem

::: theorem thm:ckts-barrington (Barrington) {lean="none: Mathlib has no branching programs"}
Let $C$ be a circuit of depth $D$ in which no gate has the type $\oplus$ or $\leftrightarrow$. For each 5-cycle $\sigma$ there is a list of at most $4^D$ instructions with permutations in $A_5$ that computes $C$ with $\sigma$. In particular $C$ has a branching program of width $5$ and length at most $4^D$.
:::

This is [[barrington-theorem|**Barrington's theorem**]] [@barrington1989]. The width does not depend on the circuit.

::: proof
By induction on $D$ we prove the claim for all 5-cycles $\sigma$ at once, for a node of depth at most $D$.

*Depth $0$.* The node is an input or a constant $v$. The one instruction $(v, \sigma, e)$ computes it.

*Negation.* Let a list compute $f$ with $\sigma^{-1}$. In its last instruction $(v, g, h)$ replace $g$ by $g \sigma$ and $h$ by $h \sigma$. The product $\sigma^{-1}$ becomes $e$, and the product $e$ becomes $\sigma$. So the new list computes $\neg f$ with $\sigma$, and it has the same length.

*A gate of depth $D \geq 1$.* If the gate does not depend on both of its nodes, it is a constant, or the value or the negation of one node. Then the claim follows from the cases before. Otherwise its type is one of the $8$ functions $a' \wedge b'$ and $\neg (a' \wedge b')$, where $a'$ is $a$ or $\neg a$, and $b'$ is $b$ or $\neg b$. The other two functions that depend on both bits are $\oplus$ and $\leftrightarrow$, and we have excluded them. Take $p$ and $q$ from @lem:ckts-commutator. By the induction hypothesis and the step for negations, $a'$ and $b'$ are computed with $p$, $q$, $p^{-1}$ and $q^{-1}$ by lists of length at most $4^{D-1}$. By @eq:ckts-and the four lists together compute $a' \wedge b'$ with $\sigma$, with at most $4 \cdot 4^{D-1} = 4^D$ instructions. For $\neg (a' \wedge b')$ do this for $\sigma^{-1}$ and negate.

*The branching program.* It accepts if the state at the end is not $1$. This is right, since $\sigma$ moves the point $1$ and $e$ does not.
:::

A gate $\oplus$ or $\leftrightarrow$ is a circuit of depth $2$ with three other gates, for example $a \oplus b = (a \wedge \neg b) \vee (\neg a \wedge b)$. So a circuit of depth $D$ with all types of gates has a program of length at most $4^{2D} = 16^D$.

The function `Program` in the code follows the proof. A gate is given by the numbers of its nodes and its table, and `both` joins the four lists.

```go file=examples/D14/circuits/barrington.go region=program
// Program returns instructions whose product is s if the wire w is 1, and One if w is 0. Here s
// is a 5-cycle. No gate may be Xor or Iff.
func (c *Circuit) Program(w int, s Perm) []Step {
    if w < 2+c.N { // a constant or an input
        return []Step{{w, s, One}}
    }
    g := c.Gates[w-2-c.N]
    for i := range 4 {
        a, b := i >= 2, i%2 == 1 // the place i of the table of the gate
        switch g.Op {
        case 1 << i: // 1 only at (a, b)
            return c.both(g, a, b, s)
        case 15 ^ 1<<i: // 0 only at (a, b)
            return negate(c.both(g, a, b, s.Inverse()), s)
        }
    }
    switch g.Op { // the function depends on at most one of its bits
    case 0, 15:
        return c.Program(int(g.Op&1), s)
    case 0b1100, 0b0011:
        return c.literal(g.A, g.Op == 0b1100, s)
    case 0b1010, 0b0101:
        return c.literal(g.B, g.Op == 0b1010, s)
    }
    panic("circuits: replace the gates Xor and Iff first")
}

// both gives s if the wires of g have the values a and b, and One if not.
func (c *Circuit) both(g Gate, a, b bool, s Perm) []Step {
    t := Conjugator(Gamma, s)
    p, q := Alpha.Conjugate(t), Beta.Conjugate(t) // the commutator of p and q is s
    return slices.Concat(c.literal(g.A, a, p), c.literal(g.B, b, q),
        c.literal(g.A, a, p.Inverse()), c.literal(g.B, b, q.Inverse()))
}
```

::: example ex:ckts-barrington (Four instructions for "and")
With $\sigma = (1\,3\,2\,5\,4)$ the gate $x \wedge y$ gives the program
$$ (x, \alpha, e) , \quad (y, \beta, e) , \quad (x, \alpha^{-1}, e) , \quad (y, \beta^{-1}, e) . $$
@fig:ckts-barrington follows five tokens. For $x = y = 1$ the token $1$ ends at $3$. For $x = 1$ and $y = 0$ only $\alpha$ and $\alpha^{-1}$ act, and each token comes back.

A circuit of depth $6$ without gates $\oplus$ and $\leftrightarrow$ gives at most $4^6 = 4096$ instructions. For the complete tree of depth $6$ with gates $\wedge$ and $\vee$ the construction gives exactly this number. A program of width $2^{6}$ could store more, but here $5$ states are enough.
:::

::: figure fig:ckts-barrington {fig=d14-ckts-barrington width=0.95}
The program for $x \wedge y$. On the left $x = y = 1$, and the tokens end in the order of the cycle $(1\,3\,2\,5\,4)$. On the right $x = 1$ and $y = 0$, and all tokens return.
:::

::: corollary cor:ckts-width-five (Constant width and small depth) {lean="none: Mathlib has no branching programs"}
For a set $A \subseteq \{0, 1\}^*$ the following are equivalent.

1. $A$ is decided by a family of circuits with depth $O(\log n)$.
2. $A$ is decided by branching programs of width $5$ and polynomial length, one for each $n$.
3. For some $w$, $A$ is decided by branching programs of width $w$ and polynomial length, one for each $n$.
:::

::: proof
From 1 to 2: for depth $D \leq c \log n + c$ the length is at most $16^D \leq 16^c n^{4c}$ for $n \geq 1$. From 2 to 3 there is nothing to prove. From 3 to 1: code a function from $\{1, \dots, w\}$ to itself by $w^2$ bits. The function of one instruction depends on one bit. The composition of two functions is a circuit of constant size, and a balanced tree composes $\ell$ functions in depth $O(1 + \log \ell)$.
:::

So also the majority of $n$ bits has a program of width $5$ and polynomial length. To see that depth $O(\log n)$ is enough, count the ones. A block of constant depth turns three numbers into two with the same sum: the digits of $a \oplus b \oplus c$, and the carries. After $O(\log n)$ layers of such blocks two numbers with $O(\log n)$ digits remain. One can add them and compare the sum with $\frac n2$ in depth $O(\log n)$. The program needs no counter. The information is spread over a long product.

::: check chk:ckts-barrington
1. Which list computes $x \vee y$ with $\sigma = (1\,3\,2\,5\,4)$? How long is it?
2. Compute $\beta \alpha \beta^{-1} \alpha^{-1}$. How is it related to $\gamma$?
3. Where does the proof use that the claim is proved for all 5-cycles $\sigma$ at once?
:::
