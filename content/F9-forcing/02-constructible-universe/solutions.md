---
title: Solutions
---

## Check yourself

::: answer chk:cstr-opening
1. "$x$ is transitive": $\neg \exists y\, \exists z\ (z \in y \wedge y \in x \wedge z \notin x)$. It is false for $\{1\}$ only.
2. The formula says that $x$ contains the empty set. It picks $\{1, 2\}$.
3. No. All formulas $y \in z$ with $y, z \in A$ are false. If we exchange $0$ and $\{1\}$, no truth value changes. So a formula is true for both elements or for none.
:::

::: answer chk:cstr-definable
1. $\operatorname{Def}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\} = 2$, and $\operatorname{Def}(2) = \{0, 1, \{1\}, 2\} = V_3$.
2. $\forall u\ \bigl(u \in v \leftrightarrow \forall w\ (w \in u \leftrightarrow \forall z\ z \notin w)\bigr)$. It has three quantifiers.
3. Yes. A finite subset of $A$ is in $\operatorname{Def}(A)$ by part 3 of @prop:cstr-def-basic, and its complement is there by part 2.
4. At the end. Separation gives each single set $D(A, \varphi, a)$. Replacement collects these sets, one for each pair $(\varphi, a)$, in one set.
:::

::: answer chk:cstr-levels
1. $\omega + 1$ is in $L_{\omega + 2}$ and not in $L_{\omega + 1}$. So $\{\omega + 1\}$ is a subset of $L_{\omega + 2}$ and not of $L_{\omega + 1}$. It appears in $L_{\omega + 3}$. In the same way $\omega \in L_{\omega + 1}$ gives $\{\omega\} \in L_{\omega + 2}$, and $\{\{\omega\}\}$ appears in $L_{\omega + 3}$.
2. $|L_{\omega + 1}| = |\omega + 1| = \aleph_0$ by part 4 of @prop:cstr-levels. The set of all primes is arithmetical, so it is in $L_{\omega + 1}$ by @prop:cstr-arithmetical.
3. No. Each subset of $V_\omega$ is the union of the sets $\{x\}$ of its elements $x$, and these are in $\operatorname{Def}(V_\omega)$.
4. It fixes a bijection from $\kappa$ onto $\alpha$, a bijection from $\kappa \times \kappa$ onto $\kappa$, and a map from $\omega$ onto the codes. For finitely many nonempty sets we may choose one element of each, by the rules of logic. After that each $f_\beta$ is computed from the earlier maps by a rule.
:::

::: answer chk:cstr-zf
1. $\{a\}$ and $\{a, b\}$ are finite subsets of $L_\alpha$, so they are in $L_{\alpha + 1}$. The pair $(a, b) = \{\{a\}, \{a, b\}\}$ is a finite subset of $L_{\alpha + 1}$, so it is in $L_{\alpha + 2}$.
2. It is $\{x \in \mathcal{P}(A) : x \in \mathbf{L}\}$, so it exists by separation in $\mathbf{V}$. It is equal to $\mathcal{P}(A)$ exactly if each subset of $A$ is constructible. For finite $A$ this is true. For infinite $A$ it can fail.
3. The step to $\beta_1$ gives witnesses for the elements of $L_{\beta_0}$. But $L_{\beta_1}$ has new elements, and their witnesses may be outside $L_{\beta_1}$. After infinitely many steps each element of the union was there at some step $n$, and its witness came at step $n + 1$.
4. Pairing, union and infinity are true. For $a, b \in L_{\omega + n}$ the pair is in $L_{\omega + n + 1}$, and so is $\bigcup a$. Replacement is false: "$y = \omega + n$" can be expressed in $L_{\omega + \omega}$ with a finite function that counts from $\omega$ to $y$. The values for $n \in \omega$ are not in one set of $L_{\omega + \omega}$, since each element of $L_{\omega + \omega}$ is a subset of some $L_{\omega + n}$. Power set is false too. The recipe in part 4 of @prop:cstr-levels gives for each $n \ge 1$ a map $f_n$ from $\omega$ onto $L_{\omega + n}$. The truth over $L_{\omega + n}$ is found a few stages later, as for $\mathrm{Tr}$ in @prop:cstr-arithmetical. So $f_n \in L_{\omega + \omega}$. The set $d_n = \{k \in \omega : k \notin f_n(k)\}$ is then in $L_{\omega + \omega}$, and it is not in $L_{\omega + n}$. So no element of $L_{\omega + \omega}$ contains all subsets of $\omega$ that are in $L_{\omega + \omega}$.
:::

::: answer chk:cstr-minimal
1. By @thm:cstr-minimal, $\mathbf{L}$ is a subset of $N_1$ and of $N_2$.
2. $\mathbf{L}^M = L_\delta$. It is a model of ZF: the proof of @thm:cstr-zf derives $\varphi^{\mathbf{L}}$ from axioms of ZF, and these are true in $M$. So $\varphi^{\mathbf{L}}$ is true in $M$, and this says that $\varphi$ is true in $L_\delta$.
3. To have $L_\alpha \in N$ we need $\alpha \in N$. If $N$ has only the ordinals below $\delta$, we get only $L_\delta \subseteq N$.
4. In $\mathbf{L}$ the sentence speaks about the stages that one gets when one does the construction inside $\mathbf{L}$. We must prove that these are the same stages. For $\mathbf{HOD}$ the sentence of this kind can be false (@exr:cstr-hod-hod).
:::

::: answer chk:cstr-recognition
1. No, both times. If $\sigma$ is true in a transitive set $M$, then $M \cap \mathbf{Ord}$ is a limit ordinal. Here it is $\omega + 1$ and $\omega_1 + 1$.
2. $\delta$ is a limit ordinal and $L_\delta \subseteq M$. Some $x \in M$ is in no $L_\alpha$ with $\alpha \in M$, so $L_\delta \ne M$.
3. In @lem:cstr-reflection we need that the supremum of the countably many ordinals $\beta_n < \kappa$ is below $\kappa$. For $\kappa = \omega$ this is false. The axiom of infinity needs $\kappa > \omega$ too.
4. All axioms of ZF except perhaps the power set axiom are true in $L_\kappa$. For $\kappa = \omega_1$ and $\mathbf{V} = \mathbf{L}$ the power set axiom is false there (@ex:cstr-omega-one).
:::

::: answer chk:cstr-relative
1. Both are $\mathbf{L}$. The sets $\omega$ and $\{\omega, 5\}$ are in $\mathbf{L}$, and $\mathbf{L}$ is an inner model. So it contains $\mathbf{L}[\omega]$ and $\mathbf{L}(\{\omega, 5\})$, and it is contained in each inner model.
2. $\mathbf{L}[x]$ is an inner model, and $y \cap \mathbf{L}[x] = y \in \mathbf{L}[x]$. Now use part 1 of @thm:cstr-l-of-a for $A = y$.
3. $z = \{2n : n \in x\} \cup \{2n + 1 : n \in y\}$. Both sets can be computed from $z$ in $\mathbf{L}[z]$.
4. Let $N$ be an inner model that contains all subsets of $\omega$. Then the power set of $\omega$ in $N$ is $\mathbb{R}$, so $\mathbb{R} \in N$, and $\mathbf{L}(\mathbb{R}) \subseteq N$. In the other direction, each inner model that contains $\mathbb{R}$ contains its elements. The smallest one is $\mathbf{L}(\mathbb{R})$.
:::

::: answer chk:cstr-hod
1. The set of the primes is the only set $x$ with "$x$ is the set of all prime numbers". So it is in $\mathrm{OD}$, by @lem:cstr-od-meaning without parameters. Its elements are natural numbers, so they are in $\mathbf{HOD}$.
2. Let $x = E(\xi)$ and $y = E(\eta)$. Then $\{x, y\}$ is the only set $z$ with $z = \{E(\xi), E(\eta)\}$, and the same works for the union. The elements of $x$ need not be in $\mathrm{OD}$. The set $\mathbb{R}$ is in $\mathrm{OD}$, and a real number may have no name.
3. The maxima are 2, 2, 1, 2 and 1. So the order is $(1, 1) < (0, 0, 1) < (2) < (0, 2) < (2, 0)$.
4. It uses the reflection principle, which is a schema. One theorem for all formulas would have to say "$\varphi$ is true in $\mathbf{V}$" for a variable $\varphi$, and this cannot be expressed.
:::

::: answer chk:cstr-computing
1. The atomic formulas give the cells $\{00, 11\}$ and $\{01, 10\}$, where 0 and 1 stand for the two elements. From each pair, a change of one entry reaches both cells. So no cell is cut, and there are two cells at the end. The pairs $00$ and $11$ are in one cell, so there is one block, and only $\emptyset$ and $A$ are definable without parameters.
2. Two: the pairs of equal elements, and the pairs of different elements.
3. For $k = 1$ the atomic formulas $x = x$ and $x \in x$ do not cut the two elements, and "there is $x$" reaches the only cell. So the algorithm finds only $\emptyset$ and $A$. One variable is not enough.
4. The negation of the formula for $\{1\}$: $\neg (\exists y\ y \in x \wedge \exists y\ x \in y)$.
:::

## Exercises

::: solution exr:cstr-one-element
Both sets have exactly one element. So $\exists y\, \forall z\ (z \in x \leftrightarrow z = y)$ is such a formula. The set $0$ has no element, and $2$ has two.
:::

::: solution exr:cstr-l-five
We have $L_3 = V_3$ with 4 elements. $L_3$ is finite, so by @prop:cstr-def-finite $L_4 = \mathcal{P}(L_3)$ has $2^4 = 16$ elements, and $L_5 = \mathcal{P}(L_4)$ has $2^{16} = 65536$. As $L_4 \subseteq L_5$, there are $65536 - 16 = 65520$ new sets.
:::

::: solution exr:cstr-omega-singleton
$\beta = \omega + 2$. By part 2 of @prop:cstr-levels, $\omega \in L_{\omega + 1}$ and $\omega \notin L_\omega$. So $\{\omega\}$ is a finite subset of $L_{\omega + 1}$, and it is in $L_{\omega + 2}$. An element of $L_{\omega + 1}$ is a subset of $L_\omega$, and $\{\omega\}$ is not one.
:::

::: solution exr:cstr-finite-subsets
The first claim is part 3 of @prop:cstr-def-basic for $A = L_\alpha$: the formula $x_0 = x_1 \vee \dots \vee x_0 = x_n$ with the elements as parameters defines the set. For a limit $\lambda$ let $F \subseteq L_\lambda$ be finite. Each element is in some $L_\alpha$ with $\alpha < \lambda$. Let $\alpha$ be the largest of these finitely many ordinals. Then $F \subseteq L_\alpha$, so $F \in L_{\alpha + 1} \subseteq L_\lambda$.
:::

::: solution exr:cstr-stage-element
1. The formula $x_0 = x_0$ defines $L_\alpha$ over $L_\alpha$, so $L_\alpha \in L_{\alpha + 1}$. No set is an element of itself. By part 3 of @prop:cstr-levels, $L_\alpha \subseteq V_\alpha$, so its rank is at most $\alpha$. As $\alpha \subseteq L_\alpha$, its rank is at least $\alpha$.
2. With the parameter $b$ the formula $x_0 \ne x_1$ defines the set, so it is in $L_{\alpha + 1}$. We show that its rank is still $\alpha$. If $\alpha$ is a limit, the ordinals in $L_\alpha \setminus \{b\}$ are unbounded in $\alpha$. If $\alpha = \gamma + 1$, then $\gamma$ and $L_\gamma$ are in $L_\alpha$, and both have rank $\gamma$. They are different, since $\gamma$ is infinite and $\{1\} \in L_\gamma$ is not an ordinal. One of them is not $b$. So the rank is $\alpha$. All elements of $L_\alpha \subseteq V_\alpha$ have a rank below $\alpha$, so the set is new. Different $b$ give different sets. So there are at least $|L_\alpha| = |\alpha|$ new sets, and at most $|L_{\alpha + 1}| = |\alpha|$. The number is $|\alpha|$.
:::

::: solution exr:cstr-rank
1. Let $\alpha$ be the order of construction of $x$. Then $x \subseteq L_\alpha \subseteq V_\alpha$, so the rank of $x$ is at most $\alpha$.
2. The set $\mathrm{Tr}$ of @prop:cstr-arithmetical is an infinite subset of $\omega$, so its rank is $\omega$. It is in $L_{\omega + 2}$ and not in $L_{\omega + 1}$, so its order is $\omega + 1$.
3. The set $L_{\gamma + 1}$ is countable. There are uncountably many infinite subsets of $\omega$, each of rank $\omega$, and by $\mathbf{V} = \mathbf{L}$ they all are constructible. So one of them is not in $L_{\gamma + 1}$, and its order of construction is larger than $\gamma$.
:::

::: solution exr:cstr-h-omega-one
As $\mathbf{V} = \mathbf{L}$, the axiom of choice is true (@cor:cstr-v-equals-l), and $\omega_1$ is regular.

*$L_{\omega_1} \subseteq H(\omega_1)$.* Let $x \in L_\alpha$ with a countable infinite $\alpha$. The set $L_\alpha$ is transitive and countable, and $\operatorname{TC}(x) \subseteq L_\alpha$. So $\operatorname{TC}(x)$ is countable.

*$H(\omega_1) \subseteq L_{\omega_1}$.* Let $x \in H(\omega_1)$, and let $T = \{x\} \cup \operatorname{TC}(x)$. This is a countable transitive set. By $\mathbf{V} = \mathbf{L}$ and part 1 of @prop:cstr-l-kappa there is a limit $\delta$ with $x \in L_\delta$ such that $\sigma$ is true in $L_\delta$. Then $T \subseteq L_\delta$. By @thm:lsk-downward there is a countable $X$ with $T \subseteq X$ and $(X, \in) \preccurlyeq (L_\delta, \in)$. Let $\pi$ be the collapse of $X$ and $M$ its image. The sentence $\sigma$ is true in $X$, so it is true in $M$, and $M$ is transitive. By @thm:cstr-recognition, $M = L_\gamma$ for a limit ordinal $\gamma$. As $M$ is countable, $\gamma$ is countable. The set $T$ is a transitive subset of $X$, so $\pi$ does not move its elements (@lem:absm-collapse). So $x = \pi(x) \in L_\gamma \subseteq L_{\omega_1}$.
:::

::: solution exr:cstr-l-of-a-cap
Both hierarchies start with $\emptyset$, and at limits both take unions. Let $X = L_\alpha[A] = L_\alpha[B]$. As $X \subseteq \mathbf{L}[A]$, we have $A \cap X = A \cap \mathbf{L}[A] \cap X = B \cap X$. So the structures $(X, \in, A \cap X)$ and $(X, \in, B \cap X)$ are the same, and $L_{\alpha + 1}[A] = \operatorname{Def}_A(X) = \operatorname{Def}_B(X) = L_{\alpha + 1}[B]$.

Let $A = \{x\}$ with $x \notin \mathbf{L}$. We show $L_\alpha[A] = L_\alpha$ by induction. If this holds for $\alpha$, then $A \cap L_\alpha = \emptyset$, since $x$ is not in $\mathbf{L}$. So the new relation sign is false everywhere, and it adds no definable set. This gives $L_{\alpha + 1}[A] = L_{\alpha + 1}$. So $\mathbf{L}[\{x\}] = \mathbf{L}$. The set $x$ is not an element of a stage, and so the formulas never notice it.
:::

::: solution exr:cstr-l-singleton
$\mathbf{L}(\{x\})$ is an inner model that contains $\{x\}$, and it is transitive. So it contains $x$, and $x \cap \mathbf{L}(\{x\}) = x$. By part 1 of @thm:cstr-l-of-a, $\mathbf{L}[x] \subseteq \mathbf{L}(\{x\})$. In the other direction, $\mathbf{L}[x]$ is an inner model that contains $x$, so it contains $\{x\}$. By part 2 of the theorem, $\mathbf{L}(\{x\}) \subseteq \mathbf{L}[x]$. The two classes are equal, and choice is true in $\mathbf{L}[x]$, so it is true in $\mathbf{L}(\{x\})$.
:::

::: solution exr:cstr-v-l-hod
*First proof.* By @thm:cstr-hod, $\mathbf{HOD}$ is an inner model. So $\mathbf{V} = \mathbf{L} \subseteq \mathbf{HOD}$.

*Second proof.* We show by induction on $\alpha$ that $L_\alpha \subseteq \mathrm{OD}$. For $0$ and for limits this is clear. Let $x \in L_{\alpha + 1}$, so $x = D(L_\alpha, \varphi, a)$ for a code $\varphi = d(n)$ and an assignment $a$ with the values $a_1, \dots, a_k \in L_\alpha$. By induction $a_i = E(\xi_i)$ for some ordinal $\xi_i$. So $x$ is the only set $z$ with $z = D(L_\alpha, d(n), (E(\xi_1), \dots, E(\xi_k)))$. This names $x$ with the ordinals $\alpha, n, \xi_1, \dots, \xi_k$, so $x \in \mathrm{OD}$ by @lem:cstr-od-meaning. So $\mathbf{L} \subseteq \mathrm{OD}$. If $\mathbf{V} = \mathbf{L}$, then each set and each element of its transitive closure is in $\mathrm{OD}$, and $\mathbf{HOD} = \mathbf{V}$.
:::

::: solution exr:cstr-v-omega
1. $V_\omega = L_\omega$ is part 3 of @prop:cstr-levels. $V_{\omega + 1}$ contains all subsets of $\omega$, so it is uncountable, and $L_{\omega + 1}$ is countable. The set $\mathrm{Tr}$ is in $V_{\omega + 1}$ and not in $L_{\omega + 1}$.
2. As $\alpha > \omega$, we have $\mathcal{P}(\omega) \subseteq V_{\omega + 1} \subseteq V_\alpha = L_\alpha$. So $2^{\aleph_0} \le |L_\alpha| = |\alpha|$.
3. Let $\alpha_0 = \gamma + 1$. By $\mathbf{V} = \mathbf{L}$ each element of the set $V_{\alpha_n}$ is in some stage, and by replacement there is an ordinal $\alpha_{n + 1} > \alpha_n$ with $V_{\alpha_n} \subseteq L_{\alpha_{n + 1}}$. Take the least one. Let $\alpha = \sup_n \alpha_n$. Then $V_\alpha = \bigcup_n V_{\alpha_n} \subseteq \bigcup_n L_{\alpha_{n + 1}} = L_\alpha \subseteq V_\alpha$.
:::

::: solution exr:cstr-new-reals
1. The set of the even numbers is in $L_{\omega + 1}$ and not in $L_\omega$, so $\omega \in Z$. The set $\mathrm{Tr}$ is in $L_{\omega + 2}$ and not in $L_{\omega + 1}$, so $\omega + 1 \in Z$.
2. In $\mathbf{L}$ the sentence $\mathbf{V} = \mathbf{L}$ is true. So @exr:cstr-h-omega-one, read in $\mathbf{L}$, says that each subset of $\omega$ in $\mathbf{L}$ is in $L_\beta$ for $\beta = \omega_1^{\mathbf{L}} = \omega_1$. Suppose that $Z$ is countable. As $\omega_1$ is regular, there is $\gamma < \omega_1$ with $\gamma > \omega$ and $Z \subseteq \gamma$. Then no stage from $\gamma + 1$ to $\omega_1$ gets a new subset of $\omega$, so $\mathcal{P}(\omega) \cap \mathbf{L} \subseteq L_\gamma$. Now $\gamma < \omega_1^{\mathbf{L}}$, so $\gamma$ is countable in $\mathbf{L}$. By part 4 of @prop:cstr-levels in $\mathbf{L}$, also $L_\gamma$ is countable in $\mathbf{L}$. So in $\mathbf{L}$ the power set of $\omega$ is countable. This contradicts Cantor's theorem in $\mathbf{L}$.
:::

::: solution exr:cstr-quantifiers
| quantifiers | subsets of $V_3$ | how many |
|---|---|---|
| 0 | $\emptyset$, $V_3$ | 2 |
| 1 | $\{0\}$, $\{1\}$, $\{0, 1\}$, $\{\{1\}, 2\}$, $\{1, \{1\}, 2\}$, $\{0, \{1\}, 2\}$ | 6 |
| 2 | $\{\{1\}\}$, $\{2\}$, $\{0, \{1\}\}$, $\{0, 2\}$, $\{1, \{1\}\}$, $\{1, 2\}$, $\{0, 1, \{1\}\}$, $\{0, 1, 2\}$ | 8 |

A set and its complement are in the same row. By hand we get the first two rows from the cells of pairs: $\exists y\ x \in y$ gives $\{0, 1\}$, and $\exists y\ y \in x$ gives $\{1, \{1\}, 2\}$. The third set is $\{x : x \text{ is not related to some } y \ne x\} = \{0, \{1\}, 2\}$. The unions of these three sets and of $V_3$, with the complements, are the eight sets of the first two rows. The formulas of Section 2.1 have at most two quantifiers for each of the others. The functions `TestCensus` and `TestShortFormulas` in the package `examples/F9/constructible` check the table.
:::

::: solution exr:cstr-lean
```lean
import Mathlib.ModelTheory.Definability

open FirstOrder

example {L : Language} {M : Type*} [L.Structure M] [Finite M] (s : Set M) :
    (Set.univ : Set M).Definable₁ L s := by
  have single (a : M) : (Set.univ : Set M).Definable₁ L {a} :=
    ⟨(Language.Term.var 0).equal (Language.Constants.term (L.con ⟨a, trivial⟩)), by
      ext v; simp⟩
  induction s, Set.toFinite s using Set.Finite.induction_on with
  | empty => exact Set.definable_empty
  | insert _ _ ih => exact (single _).union ih
```

The first step shows that a set with one element $a$ is definable, by the formula $x_0 = a$ with the parameter $a$. Then we use induction on the finite set $s$. The empty set is definable, and the union of two definable sets is definable. This is the proof of part 3 of @prop:cstr-def-basic.
:::

::: solution exr:cstr-inner-model-test
1. We use @prop:absm-axiom-tests. Extensionality and foundation are true in the transitive class $N$, and separation is true by hypothesis. $N$ contains $\omega$, so infinity is true. For each other axiom we need one element $y$ of $N$ that contains certain elements of $N$. It is enough that these form a set $x$ in $\mathbf{V}$. Then $x \subseteq N$, and $x \subseteq y$ for some $y \in N$.
   - *Pairing:* $x = \{a, b\}$ with $a, b \in N$.
   - *Union:* $x = \bigcup A$ with $A \in N$. As $N$ is transitive, $x \subseteq N$.
   - *Power set:* $x = \mathcal{P}(A) \cap N$.
   - *Replacement:* $x$ is the set of the values $z \in N$ that the formula gives for the elements of $A$. It exists by replacement in $\mathbf{V}$.

   So $N$ is a transitive class that contains all ordinals and satisfies ZF.
2. Let $N$ be an inner model and $x \subseteq N$ a set. Let $\beta$ be an ordinal above the ranks of all elements of $x$. The rank is absolute for $N$, by @prop:absm-recursive-notions. So $N$ contains the set that $N$ calls $V_\beta$, and this is $V_\beta \cap N$. It is an element of $N$, and $x$ is a subset of it.
:::

::: solution exr:cstr-dc
1. Write $N = \mathbf{L}(\mathbb{R})$. The set $\mathbb{R}$ is the power set of $\omega$ in $N$, so it has a definition in $N$ without parameters. Let $s_\xi$ be the $\xi$-th finite sequence of ordinals, as in Section 2.8. For $r \in \mathbb{R}$ let $F(\xi, r) = x$ if $s_\xi = (\beta, n, \gamma_1, \dots, \gamma_k)$ and $x$ is the only element of $V_\beta \cap N$ with
$$ (V_\beta \cap N, \in) \models d(n)[x, r, \gamma_1, \dots, \gamma_k] . $$
   In all other cases let $F(\xi, r) = \emptyset$. As in @lem:cstr-od-meaning, reflection in $N$ shows: if $x$ is the only element of $N$ that satisfies in $N$ a formula with ordinals and one real as parameters, then $x$ is a value of $F$.

   We show by induction on $\alpha$ that each $x \in L_\alpha(\mathbb{R})$ is a value of $F$. For $\alpha = 0$ the set $x$ is $\mathbb{R}$, a real, or a natural number. Limits are clear. Let $x = D(L_\alpha(\mathbb{R}), d(n), a)$ with the values $a_1, \dots, a_k$. By induction $a_i = F(\xi_i, r_i)$. Let $p$ be a bijection from $\omega \times \omega$ onto $\omega$ that is definable, and let $r = \{p(i, m) : 1 \le i \le k,\ m \in r_i\}$. This one real gives back all $r_i$. So $x$ can be named in $N$ by the ordinals $\alpha, n, \xi_1, \dots, \xi_k$ and the real $r$, since the stages $L_\alpha(\mathbb{R})$ are absolute for $N$.
2. Let $x \in X$ and $r \in \mathbb{R}$. If there is $\xi$ with $F(\xi, r) \in X$ and $x \mathrel{R} F(\xi, r)$, take the least one, and let $g(x, r) = F(\xi, r)$. If not, $g(x, r)$ is not defined. The function $g$ is in $N$. For each $x \in X$ there is $y \in X$ with $x \mathrel{R} y$, and $y = F(\xi, r)$ for some $\xi$ and $r$. So for each $x$ there is $r$ such that $g(x, r)$ is defined.

   Let $P$ be the set of the pairs $(x, r)$ for which $g(x, r)$ is defined. For each $(x, r) \in P$ there is a pair $(x', r') \in P$ with $x' = g(x, r)$. By dependent choice in $\mathbf{V}$ there are pairs $(x_n, r_n) \in P$ with $x_{n + 1} = g(x_n, r_n)$ for each $n$. The set $r = \{p(n, m) : m \in r_n\}$ is a real, so $r \in N$. In $N$ we do a recursion from $x_0$, $r$ and $g$: we read $r_n$ from $r$, and let $x_{n + 1} = g(x_n, r_n)$. So the sequence $(x_n)$ is in $N$, and $x_n \mathrel{R} x_{n + 1}$ for each $n$. The choices are made in $\mathbf{V}$, and one real carries all of them into $N$.
:::

::: solution exr:cstr-goedel-operations
1. $\{(0, 1), (0, 2), (1, 2)\}$.
2. Let $E_2 = E(A \times A)$. Its inverse is $\{(v, u) \in A \times A : u \in v\}$. We take $i < j$ first. If $i > 1$, then $A^{i-1} \times E_2$ consists of the pairs $(p, (x_i, x_j))$ with $x_i \in x_j$, and $R$ turns it into the set of the pairs $((p, x_i), x_j)$. If $i = 1$, we keep $E_2$. Now we have a set $X$ of pairs $(q, x_j)$ with $q = (x_1, \dots, x_i)$. The set $Q(X \times A)$ consists of the pairs $((q, y), x_j)$ with $(q, x_j) \in X$ and $y \in A$. So it puts a new entry before the last one. We do this $j - i - 1$ times. Then we multiply by $A$ from the right $n - j$ times. For $i > j$ we begin with the inverse of $E_2$ and exchange the roles of $i$ and $j$.
3. We may write $\varphi$ with $\neg$, $\wedge$ and $\exists$. As $A$ is transitive, $x_i = x_j$ can be replaced by $\neg \exists z\, \neg (z \in x_i \leftrightarrow z \in x_j)$. By a change of the bound variables we may suppose that each quantifier inside a formula about $(x_1, \dots, x_n)$ binds the variable $x_{n + 1}$. Let $[\varphi]_n \subseteq A^n$ be the set of the tuples at which $\varphi$ is true. Then $[x_i \in x_i]_n = \emptyset = A \setminus A$, and the other atomic formulas are part 2. Also $[\neg \varphi]_n = A^n \setminus [\varphi]_n$, and $[\varphi \wedge \psi]_n = [\varphi]_n \cap [\psi]_n$, where $X \cap Y = X \setminus (X \setminus Y)$. At last, $[\exists x_{n + 1}\, \psi]_n = \operatorname{dom}([\psi]_{n + 1})$, since a tuple in $A^{n + 1}$ is a pair of a tuple in $A^n$ and an element of $A$.
4. Let $\varphi$ define a set $D \subseteq A$ with the parameters $p_1, \dots, p_k$. We write it so that the parameters are the values of $x_1, \dots, x_k$, and the element is the value of $x_{k + 1}$. If $k = 0$, then $D = [\varphi]_1$. If $k \ge 1$, then the tuple $\bar{p} = (p_1, \dots, p_k)$ comes from its entries by pairs $\{X, Y\}$, and so does $P = \{\bar{p}\} = \{\bar{p}, \bar{p}\}$. The set $S = [\varphi]_{k + 1} \cap (P \times A)$ consists of the pairs $(\bar{p}, b)$ with $b \in D$. So $D = \operatorname{dom}(S^{-1})$.

Eight operations are enough for all formulas, since a formula is built with finitely many kinds of steps. Each operation is given by one $\Delta_0$ formula. So this way leads to $\mathbf{L}$ without a relation of truth.
:::

::: solution exr:cstr-hod-hod
1. For $\mathbf{L}$ we take $x \in \mathbf{L}$ with $x \in L_\alpha$, and we use $L_\alpha^{\mathbf{L}} = L_\alpha$. So the reason for $x \in \mathbf{L}$ is a fact that $\mathbf{L}$ sees too. For $x \in \mathbf{HOD}$ the reason is a name: $x$ is the only element of $V_\beta$ with $(V_\beta, \in) \models \varphi[x, \bar{\gamma}]$. The set $V_\beta$ need not be in $\mathbf{HOD}$. What $\mathbf{HOD}$ calls $V_\beta$ is the smaller set $V_\beta \cap \mathbf{HOD}$. There $\varphi$ may be true for another element, for several ones, or for none. So the step "the stages are absolute" breaks, since a stage $V_\beta$ depends on the power set. The set $x$ is in $\mathbf{HOD}$, but its name may work only in $\mathbf{V}$.
2. $\mathbf{HOD}$ satisfies ZF by @thm:cstr-hod. ZF proves $\mathbf{L} \subseteq \mathbf{HOD}$. We read this theorem in $\mathbf{HOD}$ and get $\mathbf{L}^{\mathbf{HOD}} \subseteq \mathbf{HOD}^{\mathbf{HOD}}$. By @thm:cstr-minimal, $\mathbf{L}^{\mathbf{HOD}} = \mathbf{L}$. The second inclusion is clear, since $\mathbf{HOD}^{\mathbf{HOD}}$ consists of elements of $\mathbf{HOD}$.
3. Yes. In $\mathbf{L}$ the sentence $\mathbf{V} = \mathbf{L}$ is true, and by @exr:cstr-v-l-hod it implies $\mathbf{V} = \mathbf{HOD}$.

By [@mcaloon1974] the sequence $\mathbf{HOD}$, $\mathbf{HOD}^{\mathbf{HOD}}, \dots$ need not stop at its first term. The proof uses forcing, and we do not give it here.
:::
