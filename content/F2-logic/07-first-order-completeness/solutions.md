---
title: Solutions
---

## Check yourself

::: answer chk:henk-statement
1. In a model of $\forall x \, P(x)$ each element lies in $P$, so $\exists x \, \neg P(x)$ is false. The theory has no model, so by form (B) it is not consistent.
2. $T$ cannot derive $\forall x \, \forall y \, (x = y)$: by soundness it would be true in the model with two elements. Whether $T$ derives the negation depends on $T$. The theory $\{\exists x \, \exists y \, \neg (x = y)\}$ derives it, and a theory with a model of one element does not.
3. Step 4. A maximal consistent extension of the theory, built without witnesses, contains $\exists x \, P(x)$ and $\neg P(t)$ for each closed term $t$. Its term model makes $P$ empty, so $\exists x \, P(x)$ is false in it.
:::

::: answer chk:henk-witnesses
1. The sentence $\exists x \, (x = c_{\exists x \, P(x)})$ is in $\mathcal{L}_1$ and not in $\mathcal{L}_0$, so its witness is in $\mathcal{L}_2$. The sentence $\exists x \, \exists y \, \neg (x = y)$ is in $\mathcal{L}_0$, so its witness is in $\mathcal{L}_1$.
2. $S$ is consistent, since $\{0, 1\}$ with $c = 0$ and $P = \{1\}$ is a model. With the axiom $\exists x \, P(x) \to P(c)$, ${\to}\mathrm{E}$ gives $P(c)$, and with $\neg P(c)$ this gives $\bot$.
3. The proof replaces $c$ by $y$ and later uses ${\forall}\mathrm{E}$ with the term $x$ to return from $\varphi[y/x]$ to $\varphi$. If $y$ occurs bound in $\varphi$, as in $\exists y \, \neg (x = y)$, then $\varphi[y/x]$ captures $y$: it would be $\exists y \, \neg (y = y)$, and $y$ is not substitutable for $x$.
:::

::: answer chk:henk-maximal
1. Yes. $\neg (a = b) \in T^{*}$, and symmetry gives $T^{*} \vdash \neg (b = a)$, so ${\exists}\mathrm{I}$ gives $\exists x \, \neg (x = a)$, which lies in $T^{*}$ by part 1. The term $t = b$ has $\neg (b = a) \in T^{*}$.
2. By part 3, $\sigma \in T^{*}$ or $\neg \sigma \in T^{*}$. In both cases part 5 gives $\sigma \vee \neg \sigma \in T^{*}$.
3. The direction from right to left. It uses part 7 from left to right, which needs the witness.
:::

::: answer chk:henk-term-model
1. $10 - 1 = 9$ is divisible by $3$, so $f^{10}(c) \in [f(c)]$.
2. Infinitely many. The classes are $\{f^n(c), f^n(d)\}$ for $n \geq 0$. They are different, since $\mathbb{N}$ with $c = d = 0$ and $f$ the map $n \mapsto n + 1$ is a model of $T$ in which $f^n(c)$ has the value $n$.
3. $f^{\mathfrak{B}}$ must be defined on each class, also where no term of $S$ gives a value. For $S$ of depth $d$ in $\{c, f\}$, the term $v = f^d(c)$ is in $S$, and $f(v)$ is not, so $f^{\mathfrak{B}}([v])$ needs a value. With $\star$ we need not decide which class it is.
:::

::: answer chk:henk-completeness
1. Parts 1, 3 and 7, and part 1 of @prop:fnd-quantifier-negation.
2. From the witnesses of $\mathcal{L}^{+}$, for example the witness of $\exists x \, (x = x)$, which is a sentence of each language.
3. If $\sigma$ were not valid, $\neg \sigma$ would have a model, so $\{\neg \sigma\}$ would be consistent by @cor:fnd-consistent-if-model. By @cor:henk-countable-model it would have a countable model, in which $\sigma$ is false.
:::

::: answer chk:henk-consequences
1. Infinitely many strings start with $\forall$, so the program would never reach a string that starts with another symbol, such as most derivations. In the order by length, each string has finitely many strings before it.
2. It is valid: a universe is not empty, so $\exists x \, (x = x)$ is true in each structure, and so is the implication. By @prop:henk-listable the program prints it.
3. Run the program for the consequences of $T$ and wait until it prints $\sigma$ or $\neg \sigma$. One of them comes, since $T$ decides $\sigma$. Answer yes for $\sigma$ and no for $\neg \sigma$. The answer is right, since a consistent $T$ does not derive both.
:::

## Exercises

::: solution exr:henk-closed-terms
1. Depth at most $1$: $c$ and $f(c)$. Depth at most $2$: three terms.
2. Depth at most $1$: $a$, $b$, $g(a, a)$, $g(a, b)$, $g(b, a)$ and $g(b, b)$. Depth at most $2$: $2 + 6^2 = 38$ terms.
3. The language has no constant symbols, so it has no closed terms. The sentence $\exists x \, P(x)$ is in $\mathcal{L}_0$ and gets a witness $c$ in $\mathcal{L}_1$. The closed terms of $\mathcal{L}_1$ are $f^n(d)$ for $n \geq 0$ and each witness $d$ of $\mathcal{L}_1$, one for each $\exists$ sentence of $\mathcal{L}$.
:::

::: solution exr:henk-two-constants
By congruence, $T \vdash f^{n + 1}(a) = f^n(b)$ for each $n$. The classes are $\{a\}$ and $\{f^n(b), f^{n + 1}(a)\}$ for $n \geq 0$, and $f^{\mathfrak{A}_T}$ sends $[a]$ to $[b]$ and $[f^n(b)]$ to $[f^{n + 1}(b)]$. The classes are different: $\mathbb{N}$ with $a = 0$, $b = 1$ and $f$ the map $n \mapsto n + 1$ is a model of $T$ in which $a$ has the value $0$ and $f^n(b)$ the value $n + 1$. The same model shows $T \nvdash a = b$. $\mathfrak{A}_T$ is a model of $T$ by part 3 of @prop:henk-well-defined.
:::

::: solution exr:henk-two-derivations
First: assume $[\neg \alpha]^1$ and $[\alpha]^2$. ${\to}\mathrm{E}$ gives $\bot$, ${\bot}\mathrm{E}$ gives $\beta$, and ${\to}\mathrm{I}^2$ gives $\alpha \to \beta$. With $\neg (\alpha \to \beta)$, ${\to}\mathrm{E}$ gives $\bot$, and RAA$^1$ gives $\alpha$. Second: from $\beta$, ${\to}\mathrm{I}$ with no discharged leaf gives $\alpha \to \beta$, and ${\to}\mathrm{E}$ with $\neg (\alpha \to \beta)$ gives $\bot$. Only the first uses RAA.
:::

::: solution exr:henk-not-model
The only closed term is $c$, so the term model has one element $[c]$. $T \nvdash P(c)$, since $T$ contains $\neg P(c)$ and is consistent (a model: $\{0, 1\}$ with $c = 0$ and $P = \{1\}$). So $P^{\mathfrak{A}_T}$ is empty, and $\exists x \, P(x)$ is false. Steps 1 and 2 were skipped. Step 1 would add a witness $d$ with $P(d)$.
:::

::: solution exr:henk-witness-tree
Left part: from $\chi$, ${\forall}\mathrm{E}$ with the term $y$ gives $\neg (\exists x \, P(x) \to P(y))$, and the first derivation of @exr:henk-two-derivations gives $\exists x \, P(x)$. Right part: from $\chi$, ${\forall}\mathrm{E}$ with the term $x$ gives $\neg (\exists x \, P(x) \to P(x))$. From $[P(x)]^1$, ${\to}\mathrm{I}$ with no discharged leaf gives $\exists x \, P(x) \to P(x)$, and ${\to}\mathrm{E}$ gives $\bot$. The root is ${\exists}\mathrm{E}^1$ with the left part as major premise and the right part as minor premise, and it concludes $\bot$. The variable $x$ is not free in $\bot$, and the other open assumption of the minor premise is the sentence $\chi$.
:::

::: solution exr:henk-numerals
The closed terms are $S^n(0)$ for $n \geq 0$. If $m \neq n$, then $\nvdash S^m(0) = S^n(0)$, since the equation is false in $\mathbb{N}$. So each class has one term, and $[S^n(0)] \mapsto n$ is a bijection. It sends $0^{\mathfrak{A}}$ to $0$, and $S^{\mathfrak{A}}([S^n(0)]) = [S^{n + 1}(0)]$ to $n + 1$, so it is an isomorphism. The sentence $\forall x \, \neg (S(x) = 0)$ is true in $\mathbb{N}$. In the term model of $\{S(S(0)) = 0\}$, the element $[S(0)]$ has $S^{\mathfrak{A}}([S(0)]) = [S(S(0))] = [0]$, so the sentence is false.
:::

::: solution exr:henk-witness-semantic
Let $\mathfrak{B}_0 = \mathfrak{B}$. Given an expansion $\mathfrak{B}_n$ to $\mathcal{L}_n$, interpret each new witness $c_\sigma$ of a sentence $\sigma = \exists x \, \varphi$ of $\mathcal{L}_n$. If $\mathfrak{B}_n \models \sigma$, choose an element $a$ at which $\varphi$ holds, and let $c_\sigma$ name it. Otherwise let $c_\sigma$ name any element. By the substitution lemma, $\varphi[c_\sigma/x]$ holds in $\mathfrak{B}_{n + 1}$ exactly when $\varphi$ holds at the value of $c_\sigma$. So the witness axiom of $\sigma$ is true in $\mathfrak{B}_{n + 1}$. The union of the expansions is $\mathfrak{B}^{+}$, and the sentences of each $\mathcal{L}_n$ keep their truth values in it. The proof chooses an element for each witness, which needs the axiom of choice when the universe is not countable. It starts from a model of $T$, and the existence of a model is the claim that the completeness theorem must prove.
:::

::: solution exr:henk-no-witness
$T^{*}$ is consistent, since $\mathfrak{B}$ is a model (@cor:fnd-consistent-if-model). If $\sigma \notin T^{*}$, then $\neg \sigma$ is true in $\mathfrak{B}$, so $\neg \sigma \in T^{*}$ and $T^{*} \cup \{\sigma\}$ is inconsistent. $\exists x \, P(x)$ is true in $\mathfrak{B}$, since $1 \in P^{\mathfrak{B}}$. The only closed term is $c$, and $P(c)$ is false in $\mathfrak{B}$. The only possible witness is $c$, and $\exists x \, P(x) \to P(c)$ is false in $\mathfrak{B}$, so $T^{*}$ does not derive it.
:::

::: solution exr:henk-equational
For each equation $t = u$ of $E$, $E \vdash t = u$, so $\mathfrak{A}_E \models t = u$ by part 3 of @prop:henk-well-defined. So $\mathfrak{A}_E \models E$. If $E \models t = u$, then $\mathfrak{A}_E \models t = u$, and part 3 gives $E \vdash t = u$. For a sentence $\sigma$ that is not atomic, truth in $\mathfrak{A}_E$ need not give $E \vdash \sigma$. For $E = \varnothing$ in the language $\{c\}$, the term model has one element, so $\forall x \, \forall y \, (x = y)$ is true in it. But $\nvdash \forall x \, \forall y \, (x = y)$, by soundness and a model with two elements.
:::

::: solution exr:henk-compute
For the first set, depth $3$ is too small: $f^5(c)$ has depth $5$, and `Closure` returns an error. At depth $5$ there is one class: $f^5(c) = f^2(f^3(c))$ and $f^3(c) = c$ give $f^2(c) = c$, and with $f^3(c) = c$ this gives $f(c) = c$. For the second set at depth $1$ there are four classes: $\{a, g(a, b)\}$, $\{b, g(a, a)\}$, $\{g(b, a)\}$ and $\{g(b, b)\}$. At depth $3$ the $1446$ terms fall into $256$ classes. The decision function takes $d$ as the largest depth of $t$, $u$ and the terms of $E$, calls `Closure` and `Same`. For a negative answer it returns `Structure`, and `Value` gives equal values to the two sides of each equation of $E$ and different values to $t$ and $u$.
:::

::: solution exr:henk-truth-lemma-fails
The only closed term is $c$, so $\mathfrak{A}_{T^{*}}$ has one element $[c]$, and $P^{\mathfrak{A}}$ is empty, since $P(c) \notin T^{*}$. The case of $\exists$ fails, since part 7 of @prop:henk-maximal-properties fails from left to right. $\sigma = \exists x \, P(x)$ is in $T^{*}$ and false in the term model. $\tau = \forall x \, \forall y \, (x = y)$ is true in the term model and not in $T^{*}$, since $\mathfrak{B}$ has two elements.
:::

::: solution exr:henk-compactness
1. A derivation of $\bot$ from $T$ has finitely many open assumptions, and they form a finite subset of $T$ that derives $\bot$.
2. Each finite subset has a model, so it is consistent by @cor:fnd-consistent-if-model. By part 1, $T$ is consistent, and by @thm:henk-model-existence it has a model.
3. Let $T' = T \cup \{\lambda_n : n \geq 1\}$. A finite subset of $T'$ lies in $T \cup \{\lambda_1, \dots, \lambda_N\}$ for some $N$, and a model of $T$ with at least $N$ elements is a model of it, by @prop:fol-at-least-n. By part 2, $T'$ has a model, and it is infinite by part 3 of @prop:fol-at-least-n.
:::

::: solution exr:henk-no-equality
Let $T^{*}$ be a maximal consistent Henkin theory. The universe is the set of closed terms of $\mathcal{L}^{+}$, with $c^{\mathfrak{A}} = c$, $f^{\mathfrak{A}}(t_1, \dots, t_n) = f(t_1, \dots, t_n)$, and $R^{\mathfrak{A}}$ the set of tuples with $R(t_1, \dots, t_n) \in T^{*}$. Nothing needs to be well defined, so @prop:henk-congruence is not needed, $t^{\mathfrak{A}} = t$ is immediate, and the truth lemma loses the case of equations. The language $\mathcal{L}^{+}$ has infinitely many witnesses, for the sentences $\exists x \, P(x)$, $\exists x \, (P(x) \wedge P(x))$ and so on, and each witness is a different element. So the universe is infinite. Given a structure $\mathfrak{B}$, let $\mathfrak{B}'$ have two copies of each element, with each relation holding when it holds for the originals. By induction on formulas, $\mathfrak{B}$ and $\mathfrak{B}'$ satisfy the same formulas without equality, under assignments that match the copies to the originals. The structure $\mathfrak{B}'$ never has exactly one element, so no sentence without equality says "at most one element".
:::

::: solution exr:henk-free-variables
For each variable $x$ that is free in $\Gamma$ or $\varphi$, take a new constant $c_x$, and write $\psi'$ for $\psi$ with each free $x$ replaced by $c_x$. Then $\Gamma' \models \varphi'$. A structure for the larger language that satisfies $\Gamma'$ satisfies $\Gamma$ under the assignment $s(x) = c_x^{\mathfrak{A}}$, by the substitution lemma, so it satisfies $\varphi$ under $s$, and so $\varphi'$. The larger language is countable, so @thm:henk-completeness gives a derivation of $\varphi'$ from finitely many $\gamma'_1, \dots, \gamma'_k$ in $\Gamma'$. By ${\to}\mathrm{I}$, $\vdash \gamma'_1 \to (\cdots \to (\gamma'_k \to \varphi') \cdots)$. Replace each $c_x$ by a variable $z_x$ that occurs nowhere in the derivation, by @lem:henk-new-constant. Then ${\forall}\mathrm{I}$ on each $z_x$ and ${\forall}\mathrm{E}$ with the term $x$ return to $\vdash \gamma_1 \to (\cdots \to \varphi)$. The term $x$ is substitutable, since $z_x$ stands only where $x$ was free. Finally ${\to}\mathrm{E}$ with $\gamma_1, \dots, \gamma_k$ gives $\Gamma \vdash \varphi$.
:::

::: solution exr:henk-henkin
Each step adds at most two sentences, so $T_n$ uses finitely many of the $d_k$. The formula $\varphi$ is finite too, so an unused $d_k$ exists. If $T_n \cup \{\exists x \, \varphi\}$ is consistent, then by @lem:henk-one-witness so is $T_n \cup \{\exists x \, \varphi, \exists x \, \varphi \to \varphi[d_k/x]\}$, and this set derives $\varphi[d_k/x]$. So $T_{n + 1}$ is consistent. The union is consistent and maximal as in @thm:psc-lindenbaum. It is a Henkin theory: a sentence $\exists x \, \varphi$ is some $\sigma_n$. If it was added, $\varphi[d_k/x]$ was added with it for some $d_k$. If not, $\neg \exists x \, \varphi \in T^{*}$, and then $T^{*} \vdash \exists x \, \varphi \to \varphi[d_0/x]$. In this variant the witnesses are not tied to sentences in advance, and the language is fixed before the construction starts.
:::

::: solution exr:henk-godel
Let $A$ be the set of the sentences $\varphi(t_i, t_{i + 1})$ for $i \geq 0$, read as propositional formulas with the atomic sentences as variables. A finite subset of $A$ lies in the conjunction for some $n$, which is satisfiable, so by @thm:psc-compactness an assignment $v$ makes all of $A$ true. Let $\mathfrak{A}$ have the universe $\mathbb{N}$, with $t_i$ naming $i$ and $c = t_0$ naming $0$, and with $R^{\mathfrak{A}}$ the tuples $(i_1, \dots, i_m)$ for which $v$ makes $R(t_{i_1}, \dots, t_{i_m})$ true. Then each atomic sentence in the $t_i$ has the truth value that $v$ gives it, and by induction so does each sentence without quantifiers. For each $i$, $\varphi(t_i, t_{i + 1})$ is true, so $i$ has the element $i + 1$ as a witness for $\exists y$, and $\mathfrak{A} \models \sigma$.
:::

::: solution exr:henk-hintikka
Let the universe be the set of closed terms, with each term naming itself, and let $R^{\mathfrak{A}}$ be the set of tuples with $R(t_1, \dots, t_n) \in H$. Prove by induction on the number of connectives and quantifiers: if $\sigma \in H$, then $\mathfrak{A} \models \sigma$, and if $\neg \sigma \in H$, then $\mathfrak{A} \not\models \sigma$. Each case uses one condition of the definition. The truth lemma uses part 1 of @prop:henk-maximal-properties, closure under $\vdash$, and part 3, which says that $T^{*}$ decides each sentence. A Hintikka set has neither property. That is why its lemma has one direction for $\sigma$ and one for $\neg \sigma$, and no "if and only if".
:::
