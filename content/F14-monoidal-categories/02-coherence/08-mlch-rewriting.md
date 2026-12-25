---
title: Two other proofs
---

Our proof of the coherence theorem replaced the category by a strict one. The question of @sec:mlch-opening was about a graph with 14 points. Can we prove the theorem from the graph, face by face? And how does a proof assistant decide that two formal morphisms are equal? This section answers both questions.

## The graph of bracketings

Fix $n$ different letters. We consider the words that contain each letter once, in the given order, and no $I$. A *step* replaces a part $(x \otimes y) \otimes z$ of a word by $x \otimes (y \otimes z)$, where $x$, $y$ and $z$ are words. To find all steps from a word $w = v \otimes u$, look first at the outer brackets, then at the left factor and then at the right factor. In the package `coherence` of this chapter a word has the fields `Left` and `Right`, which are `nil` for a letter, and `Prod` builds a product. The body of the function `Steps` is:

```go file=examples/F14/coherence/coherence.go region=steps
if w.Left == nil {
    return nil
}
var out []*Word
if v := w.Left; v.Left != nil {
    out = append(out, Prod(v.Left, Prod(v.Right, w.Right)))
}
for _, v := range Steps(w.Left) {
    out = append(out, Prod(v, w.Right))
}
for _, v := range Steps(w.Right) {
    out = append(out, Prod(w.Left, v))
}
return out
```

The program starts at the word with all brackets on the left and collects all words that steps can reach. For five letters it finds the 14 points and 21 edges of @fig:mlch-associahedron. Two different steps from the same word are the start of one face, a square or a pentagon. The program counts 3 squares and 6 pentagons. In @exr:mlch-count you do the same for other numbers of factors. The polyhedron with these faces is the **associahedron** of dimension $3$. The numbers fit Euler's formula: $14 - 21 + 9 = 2$. Stasheff found these polyhedra, one for each number of factors, when he studied loops in topology [@stasheff1963]. For four factors one gets the pentagon, and for three factors one gets a segment.

How long is a route? In @sec:mlch-opening we saw one with three steps and one with six. No route is shorter or longer.

::: proposition prop:mlch-routes (Shortest and longest routes)
Let $n \ge 2$. Each route from the word with all brackets on the left to the word with all brackets on the right has at least $n - 2$ and at most $\frac{(n - 1)(n - 2)}{2}$ steps. Both numbers occur.
:::

::: proof
Let $L_n = L_{n - 1} \otimes x_n$ with $L_1 = x_1$ be the first word, and let $R_n = x_1 \otimes R'$ be the last word, where $R'$ is the product of $x_2, \dots, x_n$ with all brackets on the right.

*Lower bound.* The depth of a letter in a word is the number of products that contain it. A step $(x \otimes y) \otimes z \to x \otimes (y \otimes z)$ raises the depth of the letters of $z$ by $1$, lowers it by $1$ for the letters of $x$, and keeps all others. The last letter $x_n$ has the depth $1$ in $L_n$ and the depth $n - 1$ in $R_n$. So we need at least $n - 2$ steps.

*A shortest route.* Start with $L_{n - 1} \otimes x_n$ and always do the step of the outer brackets:
$$ (L_{k - 1} \otimes x_k) \otimes u \to L_{k - 1} \otimes (x_k \otimes u) \quad \text{for } k = n - 1, n - 2, \dots, 2 . $$
These are $n - 2$ steps, and the last word is $x_1 \otimes (x_2 \otimes \cdots)$ with all brackets on the right.

*Upper bound.* For a word $w$ let $m(w)$ be the sum, over all products $u \otimes v$ in $w$, of the number of letters of the left factor $u$. A step changes two of the products. Before it, their left factors are $x \otimes y$ and $x$. After it, they are $x$ and $y$. So the step lowers $m$ by the number of letters of $x$, which is at least $1$. In $L_n$ the left factors have $1, 2, \dots, n - 1$ letters. In $R_n$ each of the $n - 1$ left factors is one letter. So a route has at most
$$ m(L_n) - m(R_n) = \frac{n(n - 1)}{2} - (n - 1) = \frac{(n - 1)(n - 2)}{2} $$
steps.

*A longest route.* We use induction on $n$. For $n = 2$ there is no step to do. For $n \ge 3$ first go from $L_{n - 1}$ to $R_{n - 1}$ inside the left factor of $L_{n - 1} \otimes x_n$, with $\frac{(n - 2)(n - 3)}{2}$ steps. Then push $x_n$ to the right end:
$$ (x_1 \otimes (x_2 \otimes \cdots)) \otimes x_n \to x_1 \otimes ((x_2 \otimes \cdots) \otimes x_n) \to \cdots $$
One step for each of the letters $x_1, \dots, x_{n - 2}$ gives $R_n$. The sum is $\frac{(n - 2)(n - 3)}{2} + (n - 2) = \frac{(n - 1)(n - 2)}{2}$.
:::

For five factors the numbers are $3$ and $6$, the two routes of @sec:mlch-opening. @fig:mlch-routes draws them with the measure $m$ as the height. A step with a large block $x$ falls far, and a step with one letter $x$ falls by $1$.

::: figure fig:mlch-routes {fig=f14-mlch-routes width=0.95}
The shortest and the longest route for five factors. The height of a word is its measure $m$, which goes from $10$ to $4$. The short route falls by $3$, $2$ and $1$, the sizes of the blocks $x$ that it moves. Each step of the long route has one letter as the block $x$, so it falls by $1$ and there are six steps.
:::

## A proof by rewriting

Now we prove the coherence theorem for words without units from the graph. The measure $m$ gives the induction.

Each step lowers $m$, so there are no infinite routes. If no step starts at $w$, then all left factors in $w$ are letters, and $w$ is the normal form. So each route that we continue as long as possible ends at the normal form $r(\bar w)$. We claim that all routes from $w$ to $r(\bar w)$ give the same formal morphism $n_w$. We use induction on $m(w)$. Let two routes start with the steps $s \colon w \to w_1$ and $t \colon w \to w_2$. If $s = t$, the claim for $w_1$ finishes the proof. If $s \neq t$, there are two cases for the products at which $s$ and $t$ act:

- One is the left factor of the other. Then a part of $w$ is $((x \otimes y) \otimes z) \otimes u$, and $s$ and $t$ are the first steps of the two sides of the pentagon.
- In all other cases the two steps change separate parts, or one of them happens inside one of the blocks $x$, $y$, $z$ of the other. Then we can do them in either order. The square commutes, since $\otimes$ is a functor or since $\alpha$ is natural.

In both cases we get a word $w_3$ and routes $w_1 \to w_3$ and $w_2 \to w_3$ that close a commuting face. Go on from $w_3$ to the normal form. By the claim for $w_1$, the first route is equal to the one through $w_1$ and $w_3$. By the claim for $w_2$, the second is equal to the one through $w_2$ and $w_3$. Since the face commutes, they are equal.

It remains to go from routes to all formal morphisms. For each step $s \colon v \to w$ we have $n_w \circ s = n_v$, by the claim. This is an equation as in @eq:mlch-claim, and it passes to inverses and composites. So each formal morphism $v \to w$ that is built from associators is $n_w^{-1} \circ n_v$.

This proof shows what the pentagon is for: it is the only face that the rules for functors and natural maps do not give. With units there are more cases, since a step can remove an $I$ that another step moves. Then one needs the triangle and the two other triangles of @thm:mnct-kelly. Mac Lane's proof has this form [@maclane1963natural].

## A proof by normalization

The second proof computes. Put all brackets on the *left* and keep one unit at the start: for a sequence $p$ of letters let
$$ \hat{p} = ((I \otimes s_1) \otimes s_2) \otimes \cdots \otimes s_n , \qquad \widehat{()} = I . $$
Then $\widehat{p \, s} = \hat p \otimes s$ for each letter $s$. A word $v$ now acts on such objects from the right. For each $p$ and $v$ define a formal morphism $c_{p, v} \colon \hat p \otimes v \to \widehat{p \, \bar v}$ by recursion on $v$:
$$ c_{p, s} = 1 , \qquad c_{p, I} = \rho_{\hat p} , \qquad c_{p, v \otimes w} = c_{p \bar v, w} \circ (c_{p, v} \otimes 1_w) \circ \alpha^{-1}_{\hat p, v, w} . $$ {#eq:mlch-normalize}
In words: to add $v \otimes w$, first add $v$ and then add $w$. We claim that for each formal morphism $f \colon v \to w$ and all $p$
$$ c_{p, w} \circ (1_{\hat p} \otimes f) = c_{p, v} . $$ {#eq:mlch-normalize-claim}

- For $f = \alpha_{u, v, w}$, write out both sides with @eq:mlch-normalize. By the naturality of $\alpha$ they differ by the two sides of the pentagon for $\hat p$, $u$, $v$ and $w$.
- For $f = \lambda_v$ we have $c_{p, I \otimes v} = c_{p, v} \circ (\rho_{\hat p} \otimes 1_v) \circ \alpha^{-1}$. This is $c_{p, v} \circ (1 \otimes \lambda_v)$ by the triangle.
- For $f = \rho_v$ we have $c_{p, v \otimes I} = \rho \circ (c_{p, v} \otimes 1_I) \circ \alpha^{-1} = c_{p, v} \circ \rho_{\hat p \otimes v} \circ \alpha^{-1}$. This is $c_{p, v} \circ (1 \otimes \rho_v)$ by the second equation of @thm:mnct-kelly.
- The claim passes to inverses and composites. For $f \otimes f'$ we use the claim for $f$ with $p$ and the claim for $f'$ with $p \, \bar v = p \, \bar w$.

For $p = ()$ the claim says that $1_I \otimes f = c_{(), w}^{-1} \circ c_{(), v}$ depends only on $v$ and $w$. By the naturality of $\lambda$ we have $f = \lambda_w \circ (1_I \otimes f) \circ \lambda_v^{-1}$. So there is at most one $f \colon v \to w$. This is the coherence theorem again, for all words.

This proof needs no category of functors, but it hides one: the family $c_{p, v}$ says that the word $v$ is the same as the operation "add the letters of $v$ at the end". This is Cayley's idea once more. The proof in Mathlib is this one. The type `FreeMonoidalCategory C` is our $\mathcal{F}(S)$, and `normalizeObj` computes the sequence $p \, \bar v$ from $v$ and $p$.

## What a proof assistant does

In Lean the associators are written out, and an equation can contain many of them. The tactic `monoidal_coherence` proves an equation between two formal morphisms, by the normalization proof. The tactic `monoidal` handles more. It takes an equation $f = g$ in a monoidal category, where $f$ and $g$ also contain other morphisms $h_1, \dots, h_k$. It brings both sides into the form
$$ a_0 , \; h_1 , \; a_1 , \; h_2 , \; \dots , \; h_k , \; a_k , $$
where each $a_i$ is formal and each $h_i$ is a morphism of the category, multiplied by identities on both sides. Then it compares the two lists. The morphisms $h_i$ must be the same on both sides, and the formal parts are equal by coherence. An older tactic `coherence` does nearly the same, and Mathlib now tells its users to take `monoidal`.

This is the convention of @sec:mlch-coherence as a program: we look at the maps $h_i$ and not at the formal parts. It does not find an equation that needs a property of $h_i$. You must use an assumption such as "$h_1 \circ h_2 = 1$" yourself, by a rewriting step.

::: check chk:mlch-rewriting
1. How many steps does a route from $(ab)((cd)e)$ to $a(b(c(de)))$ have? Use the measure $m$ first.
2. From $(((ab)c)d)e$ three steps start. For each pair of them, say whether the face is a pentagon or a square.
3. Compute $c_{(), v}$ for $v = a \otimes b$. What is its target?
4. Can the tactic `monoidal` prove that $\alpha_{X, X, X} = 1$ if $X \otimes X = X$?
:::
