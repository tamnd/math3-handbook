---
title: Solutions
---

## Check yourself

::: answer chk:mltt-opening

1. A matching sends the three elements to three different elements. The first has 3 choices, the second 2 and the third 1, so there are $3 \cdot 2 \cdot 1 = 6$ matchings.
2. The four functions are $(0_{\mathbf{2}}, 0_{\mathbf{2}})$, $(0_{\mathbf{2}}, 1_{\mathbf{2}})$, $(1_{\mathbf{2}}, 0_{\mathbf{2}})$ and $(1_{\mathbf{2}}, 1_{\mathbf{2}})$. The matchings are $(0_{\mathbf{2}}, 1_{\mathbf{2}})$, the identity, and $(1_{\mathbf{2}}, 0_{\mathbf{2}})$, the exchange. The other two send both elements to one element.
3. $\mathrm{exch}(\mathrm{exch}(1_{\mathbf{2}})) \equiv \mathrm{exch}(0_{\mathbf{2}})$ by the second equation of the definition, and $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$ by the first equation.
:::

::: answer chk:mltt-judgements

1. The judgement is $\vdash \mathrm{exch}(1_{\mathbf{2}}) \equiv 0_{\mathbf{2}} : \mathbf{2}$, in the empty context. It is the fourth form, $\Gamma \vdash a \equiv b : A$.
2. A context is a list of variables, each with its type. The equation $x \equiv 0_{\mathbf{2}}$ is a judgement, not a type, so no variable can have it as its type. The checker decides judgements by computation and cannot assume one. The identity type $x = 0_{\mathbf{2}}$ is a type, so a variable $p$ of it can be in a context.
3. The δ-rule unfolds $\mathrm{exch}$, and its first equation gives $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. So the types $\mathrm{exch}(0_{\mathbf{2}}) = 1_{\mathbf{2}}$ and $1_{\mathbf{2}} = 1_{\mathbf{2}}$ are judgmentally equal. The rule of $\mathrm{refl}$ gives $\mathrm{refl}_{1_{\mathbf{2}}} : 1_{\mathbf{2}} = 1_{\mathbf{2}}$, and the conversion rule moves it to the first type.
:::

::: answer chk:mltt-pi-sigma

1. The type is $A \to A \times A$. Then $\mathrm{pr}_2((\lambda x.\, (x, x))(a)) \equiv \mathrm{pr}_2((a, a))$ by β, and $\mathrm{pr}_2((a, a)) \equiv a$ by the rule of $\mathrm{pr}_2$.
2. It is the η-rule of Π in @eq:mltt-beta-eta. It is not a rule of the conversion of F7, which has β but no η (@def:dept-conversion). This volume takes η as a judgement, as the 2013 book does [@hottbook2013, Section 1.4].
3. Put $\mathrm{swap} := \mathrm{ind}_{\Sigma}(\lambda w.\, B \times A,\ \lambda x\, y.\, (y, x))$. By @eq:mltt-sigma-rule and β, $\mathrm{swap}((a, b)) \equiv (b, a)$.
:::

::: answer chk:mltt-data

1. The numeral gives $1 + 3 \equiv 1 + \mathrm{succ}(2)$, and the second equation of addition gives $\mathrm{succ}(1 + 2)$. The same two steps for $2$ and for $1$ give $\mathrm{succ}(\mathrm{succ}(1 + 1))$ and then $\mathrm{succ}(\mathrm{succ}(\mathrm{succ}(1 + 0)))$. The first equation gives $\mathrm{succ}(\mathrm{succ}(\mathrm{succ}(1)))$, and this is the numeral $4$.
2. In $\mathrm{Fin}(4)$ the element with $j$ letters $\mathrm{inl}$ has the name $3 - j$. So the element $1$ has $j = 2$: it is $\mathrm{inl}(\mathrm{inl}(\mathrm{inr}(\star)))$.
3. $\mathrm{pred}(\mathrm{pos}(0)) \equiv \mathrm{zero}$ and $\mathrm{pred}(\mathrm{zero}) \equiv \mathrm{neg}(0)$, by @eq:mltt-int-succ. The integer $\mathrm{neg}(0)$ is $-1$.
4. Put $\mathrm{double}(0) := 0$ and $\mathrm{double}(\mathrm{succ}(n)) := \mathrm{succ}(\mathrm{succ}(\mathrm{double}(n)))$. For a variable $n$, both $\mathrm{double}(n)$ and $n + n$ are normal forms, since each eliminator waits for $n$. They are different terms, so the checker refuses $\mathrm{double}(n) \equiv n + n$. A path $\mathrm{double}(n) = n + n$ exists, by induction and the lemma $\mathrm{succ}(m) + n = \mathrm{succ}(m + n)$ of @exr:mltt-add-laws.
:::

::: answer chk:mltt-universes

1. $\mathbb{N} \to \mathcal{U}_0$ is in $\mathcal{U}_1$: $\mathbb{N} : \mathcal{U}_1$ by cumulativity and $\mathcal{U}_0 : \mathcal{U}_1$. It is not in $\mathcal{U}_0$ by the rules, since that would need $\mathcal{U}_0 : \mathcal{U}_0$. The type $\mathbb{N} \to \mathbb{N}$ is in $\mathcal{U}_0$.
2. $\mathrm{Fin}(2) \equiv \mathrm{Fin}(\mathrm{succ}(1))$ by the numeral; $\equiv \mathrm{Fin}(1) + \mathbf{1}$ by the second rule of the eliminator and β; $\equiv (\mathrm{Fin}(0) + \mathbf{1}) + \mathbf{1}$ by the same two steps; $\equiv (\mathbf{0} + \mathbf{1}) + \mathbf{1}$ by the first rule.
3. Put $Q := \mathrm{ind}_{\mathbb{N}}(\lambda n.\, \mathcal{U}_0,\ \mathbf{1},\ \lambda n\, X.\, \mathbf{0})$. Transport in $Q$, defined by J as in the proof of @prop:mltt-true-false, gives $\lambda p.\, \mathrm{transport}^{Q}(p, \star) : (0 = \mathrm{succ}(n)) \to \mathbf{0}$, since $\star : Q(0)$ and $Q(\mathrm{succ}(n)) \equiv \mathbf{0}$.
:::

::: answer chk:mltt-identity

1. Fix $z$. The type of $r : y = z$ depends on the end $y$, so $r$ goes into the motive. Take the motive $C(x, y, p) := ((y = z) \to (x = z))$ and the case $\lambda x.\, \lambda r.\, r$, whose type $(x = z) \to (x = z)$ is $C(x, x, \mathrm{refl}_x)$. Then $\mathrm{J}_C(\lambda x.\, \lambda r.\, r, x, y, p)(r) : x = z$, and on $\mathrm{refl}_x$ it gives $r$.
2. $C'((a, \mathrm{refl}_a)) \equiv C(\mathrm{pr}_1((a, \mathrm{refl}_a)), \mathrm{pr}_2((a, \mathrm{refl}_a))) \equiv C(a, \mathrm{refl}_a)$ by the definition of $C'$ and the rules of the projections. The conversion rule then gives $c : C'((a, \mathrm{refl}_a))$.
3. Yes: $p$ and $p$ are both elements of $x = y$, so $p =_{x = y} p$ is a type. The case has the type $\Pi(x : A)\, (\mathrm{refl}_x = \mathrm{refl}_x)$, which is $\Pi(x : A)\, C(x, x, \mathrm{refl}_x)$. J gives an element of $p = p$ for each $p$. This says nothing new, since $\mathrm{refl}_p$ is already one.
:::

::: answer chk:mltt-axioms

1. A judgement, by the rule of $\mathrm{pr}_1$. Only a path, by @prop:mltt-sigma-eta. A judgement: $\mathrm{pred}(\mathrm{neg}(3)) \equiv \mathrm{neg}(4)$, and $\mathrm{succ}(\mathrm{neg}(4)) \equiv \mathrm{neg}(3)$, since $4 \equiv \mathrm{succ}(3)$. A judgement, by η for Π.
2. Function extensionality must be a named hypothesis of the statement, for example a hypothesis that gives $f = g$ from $\Pi(x : A)\, (f(x) = g(x))$ for the functions in question. Chapters 1 to 3 have no other way to use it.
3. Consistency says that $\mathbf{0}$ has no closed element. A closed term of $\mathbf{2}$ that does not compute is not an element of $\mathbf{0}$. It breaks canonicity, not consistency. In the model of Kan complexes the term has a meaning, and Chapter 4 proves that it is equal to $1_{\mathbf{2}}$ up to a path.
:::

::: answer chk:mltt-logic

1. The type is $\Pi(n : \mathbb{N})\, \Sigma(m : \mathbb{N})\, ((m + m = n) + (m + m + 1 = n))$. A proof gives, for each $n$, a number $m$ and the information which side holds. So it computes the half of $n$, rounded down, and the parity of $n$.
2. $\lambda a.\, \lambda u.\, u(a) : A \to ((A \to \mathbf{0}) \to \mathbf{0})$. For $a : A$ and $u : \neg A$, the term $u(a)$ is an element of $\mathbf{0}$.
3. The conversion rule with β: $f_g(x) \equiv \mathrm{pr}_1(g(x))$, so $\mathrm{pr}_2(g(x)) : R(x, f_g(x))$. The paths come from the η-rule of pairs: $\mathrm{ac}(\mathrm{back}(w)) = w$ and $\mathrm{back}(\mathrm{ac}(g))(x) = g(x)$ hold only up to a path.
:::

## Exercises

::: solution exr:mltt-unit-eliminator
For a family $C : \mathbf{1} \to \mathcal{U}$ and $c : C(\star)$, the eliminator gives $\mathrm{ind}_{\mathbf{1}}(C, c) : \Pi(x : \mathbf{1})\, C(x)$, with the rule $\mathrm{ind}_{\mathbf{1}}(C, c, \star) \equiv c$.

Take the motive $C(x) := (x = \star)$. Then $C(\star) \equiv (\star = \star)$, and $\mathrm{refl}_\star$ is an element of it. So

$$ \lambda x.\, \mathrm{ind}_{\mathbf{1}}(\lambda x.\, (x = \star),\ \mathrm{refl}_\star,\ x) : \Pi(x : \mathbf{1})\, (x = \star), $$

and its value at $\star$ is $\mathrm{refl}_\star$, by the rule.
:::

::: solution exr:mltt-double-pred
Put $\mathrm{double} := \mathrm{ind}_{\mathbb{N}}(\lambda k.\, \mathbb{N},\ 0,\ \lambda k\, r.\, \mathrm{succ}(\mathrm{succ}(r)))$, so $\mathrm{double}(0) \equiv 0$ and $\mathrm{double}(\mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(\mathrm{double}(n)))$. Put $\mathrm{pred}_{\mathbb{N}} := \mathrm{ind}_{\mathbb{N}}(\lambda k.\, \mathbb{N},\ 0,\ \lambda k\, r.\, k)$, so $\mathrm{pred}_{\mathbb{N}}(0) \equiv 0$ and $\mathrm{pred}_{\mathbb{N}}(\mathrm{succ}(n)) \equiv n$.

For $\mathrm{double}(3)$: the numeral gives $3 \equiv \mathrm{succ}(2)$. The second rule of @eq:mltt-nat-rules and β give $\mathrm{double}(3) \equiv \mathrm{succ}(\mathrm{succ}(\mathrm{double}(2)))$. The same two steps for $2$ and for $1$ give $\mathrm{succ}^6(\mathrm{double}(0))$, and the first rule gives $\mathrm{succ}^6(0)$, the numeral $6$.

For $\mathrm{pred}_{\mathbb{N}}(3)$: $3 \equiv \mathrm{succ}(2)$, and the second rule with β gives $(\lambda k\, r.\, k)(2, \mathrm{pred}_{\mathbb{N}}(2)) \equiv 2$. The value $\mathrm{pred}_{\mathbb{N}}(2)$ is never computed.
:::

::: solution exr:mltt-sum-maps
Put $\Phi(h) := (\lambda a.\, h(\mathrm{inl}(a)),\ \lambda b.\, h(\mathrm{inr}(b)))$ and

$$ \Psi(u) := \lambda x.\, \mathrm{ind}_{+}(\lambda x.\, C,\ \mathrm{pr}_1(u),\ \mathrm{pr}_2(u),\ x). $$

First composite. By the rules of $+$ and β, $\Phi(\Psi(u)) \equiv (\lambda a.\, \mathrm{pr}_1(u)(a),\ \lambda b.\, \mathrm{pr}_2(u)(b))$. By η for Π this is $(\mathrm{pr}_1(u), \mathrm{pr}_2(u))$, which is equal to $u$ by @prop:mltt-sigma-eta. On a pair $u \equiv (f, g)$ the projections compute, and $\Phi(\Psi((f, g))) \equiv (f, g)$ is a judgement.

Second composite. Use the eliminator of $+$ on $x$ with the motive $\Psi(\Phi(h))(x) = h(x)$. At $\mathrm{inl}(a)$: $\Psi(\Phi(h))(\mathrm{inl}(a)) \equiv \mathrm{pr}_1(\Phi(h))(a) \equiv h(\mathrm{inl}(a))$, so $\mathrm{refl}$ is the case. The case $\mathrm{inr}(b)$ is the same. This composite agrees with $h$ at each point, by a judgement at each constructor. For a variable $x$ it is a path, and $\Psi(\Phi(h)) = h$ as functions needs function extensionality.
:::

::: solution exr:mltt-swap-product
Put $\mathrm{swap}(w) := (\mathrm{pr}_2(w), \mathrm{pr}_1(w))$. Then $\mathrm{swap}((a, b)) \equiv (b, a)$ by the rules of the projections, and $\mathrm{swap}(\mathrm{swap}((a, b))) \equiv \mathrm{swap}((b, a)) \equiv (a, b)$.

For a variable $w$, $\mathrm{swap}(\mathrm{swap}(w)) \equiv (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, by the rules of the projections applied to the pair $\mathrm{swap}(w)$. This is not judgmentally equal to $w$, since η for pairs is not a judgement. @prop:mltt-sigma-eta gives a path $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, and its reverse is the path that we want.
:::

::: solution exr:mltt-smallest-universe
By the tower, $\mathcal{U}_0 : \mathcal{U}_1$. For $A : \mathcal{U}_0$, rule 2 of @sec:mltt-universes gives $A \to A : \mathcal{U}_0$, and cumulativity gives $A \to A : \mathcal{U}_1$. So $\lambda A.\, (A \to A) : \mathcal{U}_0 \to \mathcal{U}_1$, and rule 2 with $i = 1$ gives $\Pi(A : \mathcal{U}_0)\, (A \to A) : \mathcal{U}_1$.

Rule 2 is the only rule that puts a Π-type into $\mathcal{U}_0$, and it needs the domain $\mathcal{U}_0$ to be an element of $\mathcal{U}_0$. The rules give $\mathcal{U}_0 : \mathcal{U}_i$ only for $i \ge 1$, and Girard's paradox shows why: with $\mathcal{U}_0 : \mathcal{U}_0$, every type would have an element (@thm:univ-girard). Cumulativity only moves a type up. So the rules do not make the type an element of $\mathcal{U}_0$.

One element is $\lambda A.\, \lambda a.\, a$, the identity at each type.
:::

::: solution exr:mltt-sum-assoc
Define $f : (A + B) + C \to A + (B + C)$ by the eliminator of $+$, twice on the left:

$$ f(\mathrm{inl}(\mathrm{inl}(a))) := \mathrm{inl}(a), \quad f(\mathrm{inl}(\mathrm{inr}(b))) := \mathrm{inr}(\mathrm{inl}(b)), \quad f(\mathrm{inr}(c)) := \mathrm{inr}(\mathrm{inr}(c)). $$

Define $g$ in the other direction by the mirror cases: $g(\mathrm{inl}(a)) := \mathrm{inl}(\mathrm{inl}(a))$, $g(\mathrm{inr}(\mathrm{inl}(b))) := \mathrm{inl}(\mathrm{inr}(b))$ and $g(\mathrm{inr}(\mathrm{inr}(c))) := \mathrm{inr}(c)$.

To prove $g(f(x)) = x$, use the eliminator of $+$ on $x$, and on the left case again. In each of the three cases both sides compute to the same constructor term, by the rules of $+$. For example $g(f(\mathrm{inl}(\mathrm{inr}(b)))) \equiv g(\mathrm{inr}(\mathrm{inl}(b))) \equiv \mathrm{inl}(\mathrm{inr}(b))$. So $\mathrm{refl}$ is the case each time. The proof of $f(g(y)) = y$ is the same, with the eliminator on $y$ and on its right case.
:::

::: solution exr:mltt-two-sum
Put $f(0_{\mathbf{2}}) := \mathrm{inl}(\star)$ and $f(1_{\mathbf{2}}) := \mathrm{inr}(\star)$, by the eliminator of $\mathbf{2}$. Put $g(\mathrm{inl}(u)) := 0_{\mathbf{2}}$ and $g(\mathrm{inr}(u)) := 1_{\mathbf{2}}$ for $u : \mathbf{1}$, by the eliminator of $+$.

The composite $g(f(x)) = x$ is proved by the eliminator of $\mathbf{2}$: $g(f(0_{\mathbf{2}})) \equiv g(\mathrm{inl}(\star)) \equiv 0_{\mathbf{2}}$, and the same for $1_{\mathbf{2}}$. The cases are $\mathrm{refl}$.

The composite $f(g(y)) = y$ needs the eliminator of $\mathbf{1}$. With the eliminator of $+$, the case $y \equiv \mathrm{inl}(u)$ asks for $f(g(\mathrm{inl}(u))) = \mathrm{inl}(u)$, and the left side computes to $\mathrm{inl}(\star)$. For a variable $u$, the terms $\mathrm{inl}(\star)$ and $\mathrm{inl}(u)$ are different normal forms. So use the eliminator of $\mathbf{1}$ on $u$, with the motive $f(g(\mathrm{inl}(u))) = \mathrm{inl}(u)$. Its case at $\star$ is $\mathrm{refl}_{\mathrm{inl}(\star)}$. The case $\mathrm{inr}(u)$ is the same. The function $f$ forgets $u$, and the eliminator of $\mathbf{1}$ puts it back.
:::

::: solution exr:mltt-sigma-swap
Define $f$ by the eliminator of Σ twice: $f((x, (y, r))) := (y, (x, r))$. The pair is well typed, since $r : R(x, y)$, so $(x, r) : \Sigma(x : A)\, R(x, y)$. Define $g((y, (x, r))) := (x, (y, r))$ in the same way.

To prove $g(f(w)) = w$, use the eliminator of Σ on $w$ and then on its second component, with the motive $g(f(w)) = w$. For $w \equiv (x, (y, r))$, the rule @eq:mltt-sigma-rule gives $g(f(w)) \equiv g((y, (x, r))) \equiv (x, (y, r))$, so the case is $\mathrm{refl}$. The other composite is the same.
:::

::: solution exr:mltt-add-laws
Each proof is an induction on the last variable, with the eliminator of $\mathbb{N}$. A path $p : s = t$ gives a path $\mathrm{succ}(s) = \mathrm{succ}(t)$, since functions act on paths (@prop:idty-ap).

*Associativity.* Fix $l$ and $m$, and use induction on $n$ with the motive $(l + m) + n = l + (m + n)$. For $n \equiv 0$ both sides compute to $l + m$, by the first equation of addition, so the case is $\mathrm{refl}_{l + m}$. For the step, let $p$ be the path for $n$. By the second equation, $(l + m) + \mathrm{succ}(n) \equiv \mathrm{succ}((l + m) + n)$ and $l + (m + \mathrm{succ}(n)) \equiv l + \mathrm{succ}(m + n) \equiv \mathrm{succ}(l + (m + n))$. The image of $p$ under $\mathrm{succ}$ is the path for $\mathrm{succ}(n)$.

*The lemma.* Fix $m$, and use induction on $n$ with the motive $\mathrm{succ}(m) + n = \mathrm{succ}(m + n)$. For $n \equiv 0$ both sides compute to $\mathrm{succ}(m)$. For the step, $\mathrm{succ}(m) + \mathrm{succ}(n) \equiv \mathrm{succ}(\mathrm{succ}(m) + n)$ and $\mathrm{succ}(m + \mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(m + n))$. The image under $\mathrm{succ}$ of the path for $n$ is the path for $\mathrm{succ}(n)$.

*Commutativity.* Fix $m$, and use induction on $n$ with the motive $m + n = n + m$. For $n \equiv 0$, the left side is $m + 0 \equiv m$, and @ex:mltt-zero-plus gives a path $0 + m = m$. Its reverse, by symmetry (@prop:idty-symm), is a path $m = 0 + m$. For the step, let $p : m + n = n + m$. Then $m + \mathrm{succ}(n) \equiv \mathrm{succ}(m + n)$. The image of $p$ under $\mathrm{succ}$ is a path $\mathrm{succ}(m + n) = \mathrm{succ}(n + m)$. The lemma gives a path $\mathrm{succ}(n) + m = \mathrm{succ}(n + m)$, and its reverse is a path $\mathrm{succ}(n + m) = \mathrm{succ}(n) + m$. Transitivity (@prop:idty-trans) joins the two paths into a path $m + \mathrm{succ}(n) = \mathrm{succ}(n) + m$.
:::

::: solution exr:mltt-int-add
Define $z + w$ by the eliminator of $\mathbb{Z}$ on $w$, with an inner recursion on $n$:

$$ \begin{aligned} z + \mathrm{zero} &:= z, \\ z + \mathrm{pos}(0) &:= \mathrm{succ}(z), & z + \mathrm{pos}(\mathrm{succ}(n)) &:= \mathrm{succ}(z + \mathrm{pos}(n)), \\ z + \mathrm{neg}(0) &:= \mathrm{pred}(z), & z + \mathrm{neg}(\mathrm{succ}(n)) &:= \mathrm{pred}(z + \mathrm{neg}(n)). \end{aligned} $$

So $z + \mathrm{pos}(n)$ applies $\mathrm{succ}$ $n + 1$ times, and $z + \mathrm{neg}(n)$ applies $\mathrm{pred}$ $n + 1$ times.

*The first equation.* $z + 1 \equiv z + \mathrm{pos}(0) \equiv \mathrm{succ}(z)$ by the second line of the definition, for a variable $z$. So $\mathrm{refl}_{\mathrm{succ}(z)} : z + 1 = \mathrm{succ}(z)$.

*The second equation.* Use the eliminator of $\mathbb{Z}$ on $z$, with the motive $1 + z = \mathrm{succ}(z)$. Inside the case $\mathrm{pos}(n)$, use induction on $n$ with the motive $1 + \mathrm{pos}(n) = \mathrm{succ}(\mathrm{pos}(n))$, and the same inside the case $\mathrm{neg}(n)$. All steps use @eq:mltt-int-succ.

- $z \equiv \mathrm{zero}$: $1 + \mathrm{zero} \equiv \mathrm{pos}(0) \equiv \mathrm{succ}(\mathrm{zero})$. The case is $\mathrm{refl}$.
- $z \equiv \mathrm{pos}(0)$: $1 + \mathrm{pos}(0) \equiv \mathrm{succ}(\mathrm{pos}(0))$. The case is $\mathrm{refl}$.
- $z \equiv \mathrm{pos}(\mathrm{succ}(n))$: $1 + \mathrm{pos}(\mathrm{succ}(n)) \equiv \mathrm{succ}(1 + \mathrm{pos}(n))$. The image under $\mathrm{succ}$ of the path for $\mathrm{pos}(n)$ is a path to $\mathrm{succ}(\mathrm{succ}(\mathrm{pos}(n)))$. Since $\mathrm{succ}(\mathrm{pos}(n)) \equiv \mathrm{pos}(\mathrm{succ}(n))$, this term is $\mathrm{succ}(\mathrm{pos}(\mathrm{succ}(n)))$.
- $z \equiv \mathrm{neg}(0)$: $1 + \mathrm{neg}(0) \equiv \mathrm{pred}(\mathrm{pos}(0)) \equiv \mathrm{zero} \equiv \mathrm{succ}(\mathrm{neg}(0))$. The case is $\mathrm{refl}$.
- $z \equiv \mathrm{neg}(\mathrm{succ}(n))$: $1 + \mathrm{neg}(\mathrm{succ}(n)) \equiv \mathrm{pred}(1 + \mathrm{neg}(n))$. The image under $\mathrm{pred}$ of the path for $\mathrm{neg}(n)$ is a path to $\mathrm{pred}(\mathrm{succ}(\mathrm{neg}(n)))$. By @prop:mltt-int-successor, this is equal to $\mathrm{neg}(n)$, and $\mathrm{neg}(n) \equiv \mathrm{succ}(\mathrm{neg}(\mathrm{succ}(n)))$. Transitivity joins the two paths.
:::

::: solution exr:mltt-count-forms
By hand. A case table of $\Pi(x : \mathrm{Fin}(3))\, \mathrm{Fin}(2)$ has three entries, one for each element of $\mathrm{Fin}(3)$, and each entry is one of the two elements of $\mathrm{Fin}(2)$. So there are $2^3 = 8$ tables. A closed normal form of $\Sigma(x : \mathrm{Fin}(4))\, \mathrm{Fin}(x)$ is a pair $(k, j)$ with $k$ named $0$ to $3$ and $j$ in $\mathrm{Fin}(k)$. There are $0 + 1 + 2 + 3 = 6$ of them: $(1, 0)$, $(2, 0)$, $(2, 1)$, $(3, 0)$, $(3, 1)$ and $(3, 2)$, with the elements written by their names.

By program. The package `examples/F11/terms` lists the normal forms of a finite type. `Fin(n)` builds $\mathrm{Fin}(n)$ by the recursion of @def:mltt-finite-types, `NormalForms` lists the forms, and `Count` counts them by the rules of sum and product. The family $\mathrm{Fin}(x)$ over $\mathrm{Fin}(4)$ reads $x$ by its name. The test checks both numbers:

```go file=examples/F11/terms/terms_test.go region=counts
// finFamily reads an element x of Fin(4) by its name and returns Fin(name).
func finFamily(x Term) Type { return Fin(Name(4, x)) }

func TestCountsOfTheExercise(t *testing.T) {
    pi := Pi{Fin(3), func(Term) Type { return Fin(2) }}
    sigma := Sigma{Fin(4), finFamily}
    if n := len(NormalForms(pi)); n != 8 || Count(pi) != 8 {
        t.Fatalf("Π(x : Fin 3) Fin 2: %d forms, count %d, want 8", n, Count(pi))
    }
    if n := len(NormalForms(sigma)); n != 6 || Count(sigma) != 6 {
        t.Fatalf("Σ(x : Fin 4) Fin x: %d forms, count %d, want 6", n, Count(sigma))
    }
}
```

The test `TestApplyTable` checks that the 8 tables give 8 different functions.
:::

::: solution exr:mltt-j-from-based
Fix $x : A$. The family $C_x(y, p) := C(x, y, p)$, for $y : A$ and $p : x = y$, is a motive of based path induction at the point $a := x$, with values in $\mathcal{U}$. Its case is $c(x) : C(x, x, \mathrm{refl}_x) \equiv C_x(x, \mathrm{refl}_x)$. @thm:mltt-based-induction gives a function $f_x : \Pi(y : A)\, \Pi(p : x = y)\, C(x, y, p)$ with $f_x(x, \mathrm{refl}_x) \equiv c(x)$.

Put $g(x, y, p) := f_x(y, p)$. Then $g : \Pi(x, y : A)\, \Pi(p : x = y)\, C(x, y, p)$, and $g(x, x, \mathrm{refl}_x) \equiv f_x(x, \mathrm{refl}_x) \equiv c(x)$. This is J with its computation rule. Only the theorem was used, once for each $x$, inside a λ.
:::

::: solution exr:mltt-fin-sum
Fix $m$. Two judgements make the recursion work: $\mathrm{Fin}(\mathrm{succ}(k)) \equiv \mathrm{Fin}(k) + \mathbf{1}$ by @sec:mltt-universes, and $m + \mathrm{succ}(n) \equiv \mathrm{succ}(m + n)$. So $\mathrm{Fin}(m + \mathrm{succ}(n)) \equiv \mathrm{Fin}(m + n) + \mathbf{1}$ and $\mathrm{Fin}(\mathrm{succ}(n)) \equiv \mathrm{Fin}(n) + \mathbf{1}$.

*The maps.* Define $\varphi_n : \mathrm{Fin}(m) + \mathrm{Fin}(n) \to \mathrm{Fin}(m + n)$ and $\psi_n$ in the other direction by recursion on $n$. For $n \equiv 0$: $\varphi_0(\mathrm{inl}(k)) := k$, $\varphi_0(\mathrm{inr}(e)) := \mathrm{ind}_{\mathbf{0}}(e)$, and $\psi_0(k) := \mathrm{inl}(k)$. For the step, let $\sigma : \mathrm{Fin}(m) + \mathrm{Fin}(n) \to \mathrm{Fin}(m) + \mathrm{Fin}(\mathrm{succ}(n))$ send $\mathrm{inl}(k)$ to $\mathrm{inl}(k)$ and $\mathrm{inr}(j)$ to $\mathrm{inr}(\mathrm{inl}(j))$. Put

$$ \begin{aligned} \varphi_{n+1}(\mathrm{inl}(k)) &:= \mathrm{inl}(\varphi_n(\mathrm{inl}(k))), & \varphi_{n+1}(\mathrm{inr}(\mathrm{inl}(j))) &:= \mathrm{inl}(\varphi_n(\mathrm{inr}(j))), \\ \varphi_{n+1}(\mathrm{inr}(\mathrm{inr}(\star))) &:= \mathrm{inr}(\star), & \psi_{n+1}(\mathrm{inl}(t)) &:= \sigma(\psi_n(t)), \\ \psi_{n+1}(\mathrm{inr}(\star)) &:= \mathrm{inr}(\mathrm{inr}(\star)). \end{aligned} $$

The cases with $\star$ use the eliminator of $\mathbf{1}$.

*The names.* An element of $\mathrm{Fin}(k)$ of the form $\mathrm{inl}(s)$ has the name of $s$, and $\mathrm{inr}(\star)$ has the name $k - 1$. By induction on $n$, $\varphi_n$ sends the element $i$ of $\mathrm{Fin}(m)$ to the element $i$, since $\mathrm{inl}$ keeps the name. It sends the element $j$ of $\mathrm{Fin}(n)$ to $m + j$. For $j < n$ this holds by induction. The last element $n$ of $\mathrm{Fin}(n + 1)$ goes to $\mathrm{inr}(\star)$, the last element $m + n$ of $\mathrm{Fin}(m + n + 1)$.

*The composites.* We prove $\psi_n(\varphi_n(u)) = u$ and $\varphi_n(\psi_n(t)) = t$ for all $u$ and $t$, together, by induction on $n$. For $n \equiv 0$: $\psi_0(\varphi_0(\mathrm{inl}(k))) \equiv \mathrm{inl}(k)$; the case $\mathrm{inr}(e)$ follows from $\mathrm{ind}_{\mathbf{0}}(e)$, since $e : \mathbf{0}$; and $\varphi_0(\psi_0(k)) \equiv k$.

For the step, the cases of $u$ are three. For $u \equiv \mathrm{inl}(k)$: $\psi_{n+1}(\varphi_{n+1}(u)) \equiv \sigma(\psi_n(\varphi_n(\mathrm{inl}(k))))$. The image under $\sigma$ of the path of the induction is a path to $\sigma(\mathrm{inl}(k)) \equiv \mathrm{inl}(k)$. For $u \equiv \mathrm{inr}(\mathrm{inl}(j))$ the same argument ends at $\sigma(\mathrm{inr}(j)) \equiv \mathrm{inr}(\mathrm{inl}(j))$. For $u \equiv \mathrm{inr}(\mathrm{inr}(\star))$ both sides compute to $u$.

The cases of $t$ are two. For $t \equiv \mathrm{inr}(\star)$ both sides compute to $\mathrm{inr}(\star)$. For $t \equiv \mathrm{inl}(s)$, $\varphi_{n+1}(\psi_{n+1}(t)) \equiv \varphi_{n+1}(\sigma(\psi_n(s)))$. First, $\varphi_{n+1}(\sigma(v)) = \mathrm{inl}(\varphi_n(v))$ for each $v$, by the eliminator of $+$ on $v$: both sides compute to the same term at $\mathrm{inl}(k)$ and at $\mathrm{inr}(j)$. Second, the image under $\mathrm{inl}$ of the path $\varphi_n(\psi_n(s)) = s$ of the induction is a path $\mathrm{inl}(\varphi_n(\psi_n(s))) = \mathrm{inl}(s)$. Transitivity joins the first path at $v := \psi_n(s)$ with the second.
:::

::: solution exr:mltt-loop-fails
*The step that fails.* The proof needs a motive $C(x, y, p)$ for all $x, y : A$ and $p : x = y$ with $C(x, x, q)$ equal to the type $q = \mathrm{refl}_x$. The candidate $C(x, y, p) := (p = \mathrm{refl}_x)$ is not a type: the formation rule of the identity type asks for two elements of one type, and $p : x = y$ while $\mathrm{refl}_x : x = x$. For variables $x$ and $y$ these types are not judgmentally equal. So the proof fails when it forms the motive, before J is applied. This is the argument of @sec:mltt-identity.

*The first component of $r$.* For a path $s : w = w'$ in $\Sigma(z : A)\, (x = z)$, write $s_1 : \mathrm{pr}_1(w) = \mathrm{pr}_1(w')$ for its image under $\mathrm{pr}_1$ (@prop:idty-ap). We prove that the image of $h(x, y, p)$ under $\mathrm{pr}_1$ is equal to $p$, for all $x$, $y$ and $p$, by J with the motive

$$ D(x, y, p) := \big( h(x, y, p)_1 =_{x = y} p \big). $$

It is well typed: $h(x, y, p)$ goes from $(x, \mathrm{refl}_x)$ to $(y, p)$, so its image under $\mathrm{pr}_1$ is a path $x = y$, like $p$. At $\mathrm{refl}_x$, @eq:mltt-h gives $h(x, x, \mathrm{refl}_x) \equiv \mathrm{refl}_{(x, \mathrm{refl}_x)}$, whose image is $\mathrm{refl}_x$ by the rule of the action on paths. So $D(x, x, \mathrm{refl}_x) \equiv (\mathrm{refl}_x = \mathrm{refl}_x)$, with the case $\mathrm{refl}_{\mathrm{refl}_x}$. With $y := x$ and $p := q$ we get $r_1 = q$.

*Why $r$ does not give $q = \mathrm{refl}_x$.* The path $r$ moves the first component along $q$ itself, not along $\mathrm{refl}_x$. A path between two pairs relates the second components only after a transport along the path between the first components. Chapter 2 makes this precise. Here the transport goes along $q$, and it takes $\mathrm{refl}_x$ to $q$ itself, as Chapter 2 computes. So $r$ only relates $q$ to $q$. To get $q = \mathrm{refl}_x$ one needs a path from $(x, \mathrm{refl}_x)$ to $(x, q)$ whose first component is $\mathrm{refl}_x$, and this is the statement itself. No other proof can exist either: in the groupoid model some types have a loop that is not equal to $\mathrm{refl}$ (@thm:idty-hofmann-streicher).
:::

::: solution exr:mltt-lean-based
The motive of `Eq.rec` is a family over the end point and the proof, exactly as in based path induction:

```lean
universe u v

def basedInd {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v)
    (c : C a rfl) {x : α} (p : a = x) : C x p :=
  Eq.rec (motive := C) c p

example {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v) (c : C a rfl) :
    basedInd C c rfl = c := rfl
```

The computation rule holds by `rfl`, since the ι-rule of `Eq.rec` on `rfl` is a judgement of Lean. In Lean the based form is the primitive rule, and F7 derived the form with two free ends from it (@rem:idty-based). This solution was checked with Lean 4.36.0.
:::
