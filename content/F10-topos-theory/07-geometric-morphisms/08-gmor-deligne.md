---
title: Deligne's theorem
---

Section 7.7 gave a topos with no point. Its topology needs infinite joins. This section proves that a topos whose covers can be tested on finite families has enough points. The proof builds each point as a colimit of approximations, one cover at a time.

::: definition def:gmor-coherent-site (Coherent site) {lean="none: this chapter has no Lean ties"}
A small site $(\mathcal{C}, J)$ is a **coherent site** if $\mathcal{C}$ has finite limits and each covering sieve contains a finite family of arrows that generates a covering sieve.
:::

The empty family is finite, so an object can have the empty cover. A finite poset with any topology is a coherent site when it has finite meets and a top. The Zariski site of Chapter 2 is coherent. Finitely presented rings are closed under finite colimits, so $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ has finite limits. Its covers $R \to R[1/f_i]$ have finitely many members, and they form a basis (@prop:gtop-zariski-basis). The join topology on a nontrivial complete Boolean algebra without atoms is not coherent, by the next theorem and @prop:gmor-no-points.

We show that $\mathsf{Sh}(\mathcal{C}, J)$ has enough points for each coherent site. For the rest of the section, fix $c_0$ and a sieve $S_0 \notin J(c_0)$. By @prop:gmor-enough-points (part 2 implies part 1), it is enough to find one point $p$ with $(S_0)_p \neq A_p(c_0)$ for each such pair. The pairs form a set, so these points form a set.

A point is a continuous flat functor $A \colon \mathcal{C} \to \mathsf{Set}$ (@thm:gmor-continuous), and flat means lex here, that is, it preserves finite limits (@thm:gmor-lex-extension). We build $A$ as a colimit of lex functors that are not yet continuous.

## Good pairs

Call a pair $(A, x)$ *good* if $A \colon \mathcal{C} \to \mathsf{Set}$ is lex, $x \in A(c_0)$, and there is no $(e, a) \in \operatorname{el}(A)$ and $w \colon e \to c_0$ with $A(w) a = x$ and $w^\ast S_0 \in J(e)$.

A good pair has $x \notin (S_0)_A$. Indeed, if $x = A(f) b$ with $f \colon b' \to c_0$ in $S_0$ and $b \in A(b')$, then $(b', b)$ and $w = f$ give $w^\ast S_0 = \top$.

The pair $(\mathcal{C}(c_0, -), 1_{c_0})$ is good. An element $(e, a)$ is an arrow $a \colon c_0 \to e$, and $A(w) a = 1_{c_0}$ means $w a = 1_{c_0}$. If $w^\ast S_0$ covered $e$, then $a^\ast w^\ast S_0 = S_0$ would cover $c_0$.

Good pairs pass to colimits. Let $(A_i, x_i)$ be good pairs over a filtered category, with maps $A_i \to A_j$ that send $x_i$ to $x_j$, and let $A$ be the colimit with $x$ the image of the $x_i$. Then $A$ is lex (@thm:lim-filtered-commute). If $(e, a)$ and $w$ showed that $(A, x)$ is not good, then $a$ comes from some $a_i \in A_i(e)$. By @prop:lim-filtered-set, $A_j(w) a_j = x_j$ at a later index $j$, and $(A_j, x_j)$ is not good.

## One step

A *defect* of a lex $A$ is a finite family $(f_k \colon d_k \to d)_{1 \leq k \leq n}$ that generates a covering sieve, with an element $y \in A(d)$ that is in no image $A(f_k)(A(d_k))$.

::: lemma lem:gmor-deligne-step (Removing one defect) {lean="none: this chapter has no Lean ties"}
Let $(A, x)$ be good, and let $(f_k)_{1 \leq k \leq n}$ and $y \in A(d)$ be a defect. Then $n \geq 1$, and there are a good pair $(A', x')$ and a natural $\alpha \colon A \to A'$ with $\alpha(x) = x'$ and $\alpha(y)$ in the image of some $A'(f_k)$.
:::

::: proof
As $A$ is lex, it is flat, and $\operatorname{el}(A)$ is cofiltered (@thm:gmor-lex-extension, @thm:gmor-filtering). Choose $(e_0, a_0) \in \operatorname{el}(A)$ with arrows $g_0 \colon e_0 \to d$ and $h_0 \colon e_0 \to c_0$ such that $A(g_0) a_0 = y$ and $A(h_0) a_0 = x$. Let $I$ be the category of the $(e, a, u)$ with $u \colon (e, a) \to (e_0, a_0)$ in $\operatorname{el}(A)$. It is cofiltered: two objects have a common lower bound in $\operatorname{el}(A)$, and a further one makes the two composites to $(e_0, a_0)$ equal. By @eq:gmor-tensor-elements applied to $\mathsf{y}(c)$ and by @prop:lim-filtered-set,
$$ A(c) \cong \operatorname{colim}_{(e, a, u) \in I^{\mathrm{op}}} \mathcal{C}(e, c) . $$
The restriction to $I$ changes nothing, by @prop:lim-filtered-set. Each object of $\operatorname{el}(A)$ has an object of $I$ below it, and each object below an object $(e, a, u)$ of $I$ is in $I$, with the composite of $u$. If two elements of objects of $I$ become equal at an object $Y$ of $\operatorname{el}(A)$, the two composites $Y \to (e_0, a_0)$ become equal at some object below $Y$, since $\operatorname{el}(A)$ is cofiltered. So the two elements become equal in $I$.

For each $k$ and each object $(e, a, u)$ of $I$, let $e \times_d d_k$ be the pullback of $f_k$ along $g_0 u \colon e \to d$, with projections $\pi_1$ and $\pi_2$. Define
$$ A'_k(c) = \operatorname{colim}_{(e, a, u) \in I^{\mathrm{op}}} \mathcal{C}(e \times_d d_k, c) . $$
Representable functors preserve limits, so $A'_k$ is lex by @thm:lim-filtered-commute. Composition with $\pi_1$ gives $\alpha \colon A \to A'_k$. Let $x'_k = \alpha(x)$, the class of $h_0 \pi_1$. The class of $g_0 \pi_1 = f_k \pi_2$ is $\alpha(y)$, and it is $A'_k(f_k)$ of the class of $\pi_2$.

Suppose that no $(A'_k, x'_k)$ is good. For each $k$ there are $(b, z) \in \operatorname{el}(A'_k)$ and $w \colon b \to c_0$ with $A'_k(w) z = x'_k$ and $w^\ast S_0 \in J(b)$. Let $z$ be the class of $r \colon e \times_d d_k \to b$. By @prop:lim-filtered-set, at some later object $(e, a, u)$ of $I$ we get $w r = h_0 u \pi_1$, with $r$ pulled back. So $(h_0 u \pi_1)^\ast S_0 = r^\ast w^\ast S_0$ covers. Take one object $(e^\ast, a^\ast, u^\ast)$ below these finitely many objects. This is possible also for $n = 0$, since $I$ is not empty. Let $R = (h_0 u^\ast)^\ast S_0$, a sieve on $e^\ast$. Then $\pi_1^\ast R$ covers $e^\ast \times_d d_k$ for each $k$, by stability. The $\pi_1$ for $1 \leq k \leq n$ generate the pullback along $g_0 u^\ast$ of the sieve of the $f_k$, so they generate a covering sieve of $e^\ast$. For an arrow $\pi_1 s$ of this sieve, $(\pi_1 s)^\ast R = s^\ast \pi_1^\ast R$ covers. By transitivity (@def:gtop-topology), $R$ covers $e^\ast$. But $A(h_0 u^\ast) a^\ast = x$, so $(A, x)$ is not good.

So some $(A'_k, x'_k)$ is good, and we take the least such $k$. For $n = 0$ the argument shows that $(A, x)$ is not good. So a good pair has no defect with the empty family: $A(d) = \varnothing$ when $d$ has the empty cover.
:::

## The chain

::: theorem thm:gmor-deligne (Deligne's theorem on points) {lean="none: this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a coherent site. Then $\mathsf{Sh}(\mathcal{C}, J)$ has enough points. More precisely, there is a set of points that separates maps.
:::

::: proof
As explained above, it is enough to build one point for each pair $(c_0, S_0)$. Let $\Phi$ be the set of the finite families that generate covering sieves. A lex $A$ is continuous if it has no defect. Indeed, each covering sieve contains a family in $\Phi$, and a larger sieve has a larger union of images.

*One round.* Let $(A, x)$ be good. With the axiom of choice, well-order the set of the pairs $(\varphi, y)$ with $\varphi \in \Phi$ and $y \in A(\operatorname{cod} \varphi)$. Define good pairs $(B_\beta, x_\beta)$ along this order, by transfinite recursion. Start with $B_0 = A$. At the step of $(\varphi, y)$, keep $B_\beta$ if the image of $y$ is no defect for $\varphi$; otherwise apply @lem:gmor-deligne-step. At a limit stage take the colimit, which is good by the remark above. Natural maps keep images: if $y = A(f_k)(z)$, then $\alpha(y) = A'(f_k)(\alpha(z))$. So the pair $(A^+, x^+)$ at the end of the recursion has no defect with an element that comes from $A$.

*Countably many rounds.* Let $A_0 = \mathcal{C}(c_0, -)$ with $x_0 = 1_{c_0}$, and $A_{m+1} = A_m^+$. Let $A_\omega$ be the colimit, with $x_\omega$ the image of $x_0$. It is good. Each element of $A_\omega(d)$ comes from some $A_m(d)$, and its defects die in $A_{m+1}$. So $A_\omega$ has no defect, and it is lex and continuous. It gives a point $p$ with $A_p \cong A_\omega$ (@thm:gmor-continuous), and $x_\omega \notin (S_0)_p$, so $(S_0)_p \neq A_p(c_0)$.
:::

This theorem is **Deligne's theorem on points**. The proof uses the axiom of choice three times: to choose $(e_0, a_0)$ in each step, to well-order the pairs of each round, and to choose one point for each pair $(c_0, S_0)$ as in @cor:gmor-set-of-points.

New elements of $A^+$ can bring new defects, so one round is not enough. The countable chain repairs this: each element appears at a finite stage and its defects are removed at the next. @fig:gmor-deligne shows the bookkeeping.

::: figure fig:gmor-deligne {fig=f10-gmor-deligne width=0.9}
The construction of one point. Each row is a round: a transfinite chain of good pairs that removes the defects of the elements present at its start. The marked element $x$ is carried along, and at no stage does a covering sieve pulled back from $S_0$ reach it. The colimit $A_\omega$ of the rounds is a lex and continuous functor, a point that sees that $S_0$ does not cover. The program checks that each drawn map goes from an earlier stage to a later one and that $x$ is marked in each row.
:::

The proof gives more than points. Each point is a colimit of representable functors, built from finite data. For the Zariski site each local ring gives a point, and @exr:gmor-zariski-points shows by hand that these points are enough. Each point has this form [@maclanemoerdijk1992]; we do not prove this, and nothing below rests on it. Chapter 10 reads a point of a coherent topos as a model of a theory, and Deligne's theorem as the completeness theorem of logic.

::: check chk:gmor-deligne
Let $\mathcal{C}$ be the poset $\{0 < a < 1\}$, with the topology in which the empty sieve covers $0$ and only the maximal sieves cover $a$ and $1$. Is the site coherent? Find its points, and check part 2 of @prop:gmor-enough-points for the sieve $\{0\}$ on $a$.
:::
