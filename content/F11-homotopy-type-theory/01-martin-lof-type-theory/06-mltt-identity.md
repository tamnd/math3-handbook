---
title: Identity types
---

@sec:mltt-judgements recalled the identity type with its formation rule and $\mathrm{refl}$. This section gives its eliminator, path induction, and proves the first facts with it. It also proves the second form of the rule, with one end point fixed, and it explains which statement both forms fail to prove.

## Formation, reflexivity and J

For $A : \mathcal{U}$ and $a, b : A$ there is a type $a =_A b : \mathcal{U}$, and for each $a : A$ there is $\mathrm{refl}_a : a =_A a$. These are the rules of F7 (@def:idty-identity), where $a =_A b$ is written $\mathrm{Id}_A(a, b)$ and $\mathcal{U}$ is written $\mathrm{Type}$. The eliminator is J (@def:idty-j). Its motive is a family

$$ C : \prod_{x, y : A} (x = y) \to \mathcal{U}, $$

and its case is $c : \Pi(x : A)\, C(x, x, \mathrm{refl}_x)$. It gives $\mathrm{J}_C(c, a, b, p) : C(a, b, p)$ for all $a, b : A$ and $p : a = b$, with the computation rule

$$ \mathrm{J}_C(c, a, a, \mathrm{refl}_a) \equiv c(a). $$ {#eq:mltt-j-rule}

As a rule of proof, J is [[path-induction|path induction]]. To prove $C(x, y, p)$ for all $x$, $y$ and all paths $p$ from $x$ to $y$, it is enough to prove $C(x, x, \mathrm{refl}_x)$ for each $x$. @fig:mltt-j shows why this is plausible. Both end points are free, so the path with its two ends can shrink to a point, and the point with its constant path is the case $c$.

::: figure fig:mltt-j {fig=f11-mltt-j width=1.0}
Path induction with two free ends. On the left, a path $p$ from $x$ to $y$. In the middle, both ends slide along $p$ towards one point $m$ of it, and the path between them shrinks. On the right, the ends meet at $m$, the path is the constant path $\mathrm{refl}_m$, and the case $c(m)$ is an element of $C(m, m, \mathrm{refl}_m)$.
:::

## Three first proofs

Each proof below names its motive and its case, and the case type checks by the conversion rule. In each one the motive is a family over all triples $(x, y, p)$.

*Symmetry.* Take $C(x, y, p) := (y = x)$. The case must have the type $C(x, x, \mathrm{refl}_x) \equiv (x = x)$, and $\mathrm{refl}_x$ has it. So J gives a path $y = x$ from each path $p : x = y$, with the value $\mathrm{refl}_x$ on $\mathrm{refl}_x$ by @eq:mltt-j-rule. This is @prop:idty-symm. As a tree, with $\Gamma := (x, y : A,\ p : x = y)$:

$$ \dfrac{\dfrac{x : A \vdash \mathrm{refl}_x : x = x}{x : A \vdash \mathrm{refl}_x : C(x, x, \mathrm{refl}_x)}\ \equiv \qquad \Gamma \vdash C(x, y, p) : \mathcal{U}}{\Gamma \vdash \mathrm{J}_C(\lambda x.\, \mathrm{refl}_x, x, y, p) : y = x}\ \mathrm{J} $$

The upper step is the conversion rule with $C(x, x, \mathrm{refl}_x) \equiv (x = x)$. The lower step is J, and its conclusion has the type $C(x, y, p) \equiv (y = x)$.

*Functions act on paths.* Let $f : A \to B$, and take $C(x, y, p) := (f(x) = f(y))$ with the case $\lambda x.\, \mathrm{refl}_{f(x)}$. Then J sends each path $p : x = y$ to a path $f(x) = f(y)$, the image of $p$ under $f$, with the value $\mathrm{refl}_{f(x)}$ on $\mathrm{refl}_x$. This is @prop:idty-ap. The proof of @ex:mltt-zero-plus used it with $f := \mathrm{succ}$.

*A path with a free end is a point.* For $x : A$, the type $\Sigma(z : A)\, (x = z)$ contains the paths that start at $x$, each with its end point. We show that each of them equals $(x, \mathrm{refl}_x)$. Take

$$ E(x, y, p) := \big( (x, \mathrm{refl}_x) =_{\Sigma(z : A)\, (x = z)} (y, p) \big). $$

Both sides are elements of $\Sigma(z : A)\, (x = z)$: the first since $\mathrm{refl}_x : x = x$, the second since $p : x = y$. So $E$ is a well typed motive. Its case is $\lambda x.\, \mathrm{refl}_{(x, \mathrm{refl}_x)}$, since $E(x, x, \mathrm{refl}_x)$ is the type $(x, \mathrm{refl}_x) = (x, \mathrm{refl}_x)$. J gives

$$ h(x, y, p) := \mathrm{J}_E(\lambda x.\, \mathrm{refl}_{(x, \mathrm{refl}_x)}, x, y, p), \qquad h(x, x, \mathrm{refl}_x) \equiv \mathrm{refl}_{(x, \mathrm{refl}_x)}. $$ {#eq:mltt-h}

Chapter 3 reads this as the statement that the type of paths from $x$ is contractible.

## Based path induction

In many proofs one end point is a fixed term, and the motive makes sense only for paths that start there. The sorted pairs of @sec:mltt-data are an example. The second form of the rule fits this case.

::: theorem thm:mltt-based-induction (Based path induction) {lean="none: a theorem about the eliminator J of the type theory of the volume; in Lean the based form is the primitive Eq.rec"}
Let $A : \mathcal{U}$ and $a : A$, let $C : \Pi(y : A)\, ((a = y) \to \mathcal{U})$, and let $c : C(a, \mathrm{refl}_a)$. Then there is a function $f : \Pi(y : A)\, \Pi(p : a = y)\, C(y, p)$ with $f(a, \mathrm{refl}_a) \equiv c$.
:::

The rule of the theorem is **based path induction**. @fig:mltt-based draws it. Only the end $y$ moves, back along $p$ to $a$, and the path becomes $\mathrm{refl}_a$.

::: figure fig:mltt-based {fig=f11-mltt-based width=1.0}
Based path induction. The start point $a$ stays fixed. On the left, a path $p$ from $a$ to a free end $y$, with the motive $C(y, p)$. In the middle, $y$ slides back along $p$. On the right, $y$ has reached $a$, the path is $\mathrm{refl}_a$, and the case $c$ is an element of $C(a, \mathrm{refl}_a)$.
:::

We cannot apply J to $C$ at once: the motive of J must be defined for all start points $x$, and $C$ is defined only for paths from $a$. The proof goes round this in two steps. First, the element $(y, p)$ of the type of paths from $a$ equals $(a, \mathrm{refl}_a)$, by the third proof above. Second, we move $c$ along this path, in the family that $C$ defines on pairs. The computation rule follows from the rule of J, used twice. The motive $E$ has its values in the universe of $A$, and the motive $D$ below has its values in the universe of $C$. Both are $\mathcal{U}$ here, so the proof needs no larger universe. F7 gave another proof that needs a larger universe (@rem:idty-based).

::: proof
Write $P_a := \Sigma(z : A)\, (a = z)$ for the type of paths from $a$, and define a family over it by

$$ C'(w) := C(\mathrm{pr}_1(w), \mathrm{pr}_2(w)), \qquad w : P_a. $$

It is well typed, since $\mathrm{pr}_2(w) : a = \mathrm{pr}_1(w)$. On a pair it computes: $C'((y, p)) \equiv C(y, p)$ by the rules of the projections (@sec:mltt-pi-sigma). In particular $c : C'((a, \mathrm{refl}_a))$.

Transport in the family $C'$ is defined by J as in the proof of @prop:mltt-true-false. Its motive is $D(w, w', q) := (C'(w) \to C'(w'))$ for $w, w' : P_a$ and $q : w = w'$, and its case is $\lambda w.\, \lambda u.\, u$. This motive has its values in $\mathcal{U}$, since $C'$ does. By @eq:mltt-j-rule, $\mathrm{transport}^{C'}(\mathrm{refl}_w, u) \equiv u$ for each $u : C'(w)$.

For $y : A$ and $p : a = y$, @eq:mltt-h gives a path $h(a, y, p) : (a, \mathrm{refl}_a) = (y, p)$ in $P_a$. Define

$$ f(y, p) := \mathrm{transport}^{C'}(h(a, y, p),\ c) : C'((y, p)) \equiv C(y, p). $$

For the computation rule, put $y := a$ and $p := \mathrm{refl}_a$. Then $h(a, a, \mathrm{refl}_a) \equiv \mathrm{refl}_{(a, \mathrm{refl}_a)}$ by @eq:mltt-h, which is the rule of J for $E$. So $f(a, \mathrm{refl}_a) \equiv \mathrm{transport}^{C'}(\mathrm{refl}_{(a, \mathrm{refl}_a)}, c) \equiv c$, by the rule of J for $D$.
:::

The converse is short. Given a motive $C(x, y, p)$ of J and a case $c$, fix $x$ and apply the theorem with $a := x$, the motive $C(x, -, -)$ and the case $c(x)$. So the two forms of path induction give the same theorems, with the same computation rules. @exr:mltt-j-from-based asks for the details. From now on we use whichever form fits, and we call both path induction.

## The η-rule of pairs, and sorted pairs again

The eliminator of Σ proves that each element of a Σ-type is a pair, up to a path. This is the η-rule that @sec:mltt-pi-sigma did not take as a judgement.

::: proposition prop:mltt-sigma-eta (Each element of a Σ-type is a pair) {lean="none: in Lean the η-rule of structures is a judgement, so the statement holds by rfl and says nothing new"}
For each $w : \Sigma(x : A)\, B(x)$ there is a path $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, which is $\mathrm{refl}_{(a, b)}$ when $w \equiv (a, b)$.
:::

::: proof
Use the eliminator of Σ with the family $C(w) := (w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$. For a pair, $C((x, y)) \equiv ((x, y) = (x, y))$, since $\mathrm{pr}_1((x, y)) \equiv x$ and $\mathrm{pr}_2((x, y)) \equiv y$. So the case $\lambda x\, y.\, \mathrm{refl}_{(x, y)}$ has the right type, and @eq:mltt-sigma-rule gives the value on a pair.
:::

Now we finish the sorted pairs $S$ of @sec:mltt-data. We need $F(G(w)) = w$ for each $w : S$. By the eliminator of Σ, three times, it is enough to treat $w \equiv (m, n, k, p)$ with $p : m + k = n$. Then $F(G(w)) \equiv (m, m + k, k, \mathrm{refl}_{m + k})$. Fix $m$ and $k$, and apply based path induction with $a := m + k$ and the motive

$$ D(n, p) := \big( (m, m + k, k, \mathrm{refl}_{m + k}) =_S (m, n, k, p) \big). $$

The motive is well typed: $(k, p) : m \le n$ because $p : m + k = n$, so $(m, n, k, p) : S$. The case is $D(m + k, \mathrm{refl}_{m + k})$, the type of paths from a term to itself, and $\mathrm{refl}$ is an element. So the two composites of $F$ and $G$ are equal to the identity at each point. Chapter 3 calls such a pair of maps an equivalence, here between $\mathbb{N} \times \mathbb{N}$ and $S$.

## A statement that path induction does not prove

Let $x : A$ and $q : x = x$, a *loop* at $x$. Is $q = \mathrm{refl}_x$? Here is the attempt by J, and the exact step where it fails.

J needs a motive $C(x, y, p)$ for all $x, y : A$ and all $p : x = y$, such that $C(x, x, q)$ is the type $q = \mathrm{refl}_x$. The natural choice is $C(x, y, p) := (p = \mathrm{refl}_x)$. To form an identity type, both sides must be elements of one type. Here $p : x = y$ and $\mathrm{refl}_x : x = x$. For variables $x$ and $y$, the types $x = y$ and $x = x$ are not judgmentally equal. So $p = \mathrm{refl}_x$ is not a type, and the motive is not well formed. The failure is in the formation rule of the identity type, before J is used.

Other choices do not help. A motive must be a type for all $x$, $y$ and $p : x = y$. With $y$ a variable, the only terms of the type $x = y$ at hand are $p$ and terms built from $p$. A motive that compares $p$ with itself, such as $p = p$, is well formed, but J then proves the trivial statement $q = q$. Based path induction fails in the same way: its motive $D(y, p) := (p = \mathrm{refl}_a)$ compares $p : a = y$ with $\mathrm{refl}_a : a = a$.

The picture says the same thing. In @fig:mltt-based only the end $y$ moves. A loop has both ends fixed at $a$, so there is nothing to slide. The third proof above does give $(x, \mathrm{refl}_x) = (x, q)$ in $\Sigma(z : A)\, (x = z)$, a path between two pairs. @exr:mltt-loop-fails asks why this path does not give $q = \mathrm{refl}_x$.

The rule that would prove $q = \mathrm{refl}_x$ is axiom K of Streicher (@def:idty-uip), an eliminator for motives over $x = x$. F7 proved that K is equivalent to the uniqueness of identity proofs (@thm:idty-k-uip). F7 also gave the groupoid model of Hofmann and Streicher, in which a type has loops other than $\mathrm{refl}$ (@thm:idty-hofmann-streicher). So K does not follow from the rules, and this volume does not assume it. With univalence, K is false for the universe: the exchange of the opening section is a loop at $\mathbf{2}$ that is not $\mathrm{refl}_{\mathbf{2}}$, as Chapter 4 shows.

::: check chk:mltt-identity

1. Give the motive and the case of J that prove transitivity: from $p : x = y$ and $r : y = z$, a path $x = z$. Fix $r$, or put it in the motive.
2. In the proof of @thm:mltt-based-induction, which judgement makes $c$ an element of $C'((a, \mathrm{refl}_a))$?
3. Is $C(x, y, p) := (p =_{x = y} p)$ a well formed motive? What does J prove with it and the case $\lambda x.\, \mathrm{refl}_{\mathrm{refl}_x}$?
:::
