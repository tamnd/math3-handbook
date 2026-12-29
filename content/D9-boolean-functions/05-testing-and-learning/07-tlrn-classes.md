---
title: Three classes
---

The low-degree algorithm works for every class whose members are concentrated on low degrees. @sec:tlrn-concentration gave three ways to prove concentration: small total influence, small noise sensitivity and small decision trees. In this section we apply the first two to three classes of functions: increasing functions, halfspaces and formulas in disjunctive normal form. At the end we state, without proof, a result on circuits of small depth.

In each corollary, "learnable" refers to @def:tlrn-learning, with the low-degree algorithm of @thm:tlrn-low-degree for the family of the sets of size at most $d$, run with $\frac{\varepsilon}{2}$ in the place of $\varepsilon$. So it uses

$$ m = \Big\lceil \frac{4N}{\varepsilon} \ln \frac{2N}{\eta} \Big\rceil $$

examples and $O(mNn)$ steps, where $N = \sum_{j \le d} \binom{n}{j} \le (n + 1)^d$.

## Increasing functions

::: corollary cor:tlrn-monotone (Increasing functions) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $n \ge 1$ and $0 < \varepsilon < 1$. Every increasing $f \colon \{-1, 1\}^n \to \{-1, 1\}$ has $\mathbf{I}[f] \le \sqrt{n}$, and it is $\varepsilon$-concentrated up to degree $\sqrt{n}/\varepsilon$. So the increasing functions on $n$ bits are learnable with error $\varepsilon$ and failure probability $\eta$, with $d = \lfloor 2\sqrt{n}/\varepsilon \rfloor$, in time $n^{O(\sqrt{n}/\varepsilon)} \log(1/\eta)$.
:::

::: proof
For an increasing $f$, @prop:infl-monotone gives $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$ for each $i$. So $\mathbf{I}[f] = \sum_i \hat{f}(\{i\})$. Part 1 of @thm:infl-majority holds for every $n \ge 1$ and gives $\sum_i \hat{f}(\{i\}) \le \mathbb{E}\lvert x_1 + \dots + x_n \rvert$. The inequality of Jensen (@thm:jensen) for the square gives

$$ \mathbb{E}\lvert x_1 + \dots + x_n \rvert \le \sqrt{\mathbb{E}[(x_1 + \dots + x_n)^2]} = \sqrt{n} , $$

since $\mathbb{E}[x_i x_j] = 0$ for $i \ne j$ and $x_i^2 = 1$. @prop:tlrn-influence gives the concentration. With $\frac{\varepsilon}{2}$ in the place of $\varepsilon$, the degree is $2\sqrt{n}/\varepsilon$, and @thm:tlrn-low-degree applies. Then $N \le (n + 1)^d$, and $m N n$ is $n^{O(\sqrt{n}/\varepsilon)} \log(1/\eta)$.
:::

The time is not polynomial, but it is much smaller than $2^n$ for fixed $\varepsilon$ and large $n$. The bound is of use only when $2\sqrt{n}/\varepsilon < n$, that is, $n > 4/\varepsilon^2$. For $n = 100$ and $\varepsilon = 0.1$ it gives $d = 200 > n$, which is no better than all $2^{100}$ sets. O'Donnell proves it as [@odonnell2014, Corollary 3.33] and credits it to Bshouty and Tamon [@bshoutytamon1996], [@odonnell2014, Section 3.6].

## Halfspaces

::: corollary cor:tlrn-halfspaces (Halfspaces) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $0 < \varepsilon < 1$. Every linear threshold function $f$ (@def:nstb-halfspace) is $\varepsilon$-concentrated up to degree $27/(2\varepsilon^2)$. So the linear threshold functions on $n$ bits are learnable with error $\varepsilon$ and failure probability $\eta$, with $d = \lfloor 54/\varepsilon^2 \rfloor$, in time $n^{O(1/\varepsilon^2)} \log(1/\eta)$.
:::

::: proof
Let $\delta = 2\varepsilon^2/27$, so $0 < \delta \le \frac{2}{27} < \frac{1}{2}$. Peres's theorem (@thm:nstb-peres) gives $\operatorname{NS}_\delta[f] \le \sqrt{3\delta/2} = \frac{\varepsilon}{3}$. By @prop:tlrn-noise, $f$ is $\varepsilon'$-concentrated up to degree $1/\delta = 27/(2\varepsilon^2)$, with

$$ \varepsilon' = \frac{2}{1 - e^{-2}} \cdot \frac{\varepsilon}{3} \le 2.32 \cdot \frac{\varepsilon}{3} < \varepsilon . $$

For learning, replace $\varepsilon$ by $\frac{\varepsilon}{2}$: the degree becomes $27 \cdot 4/(2\varepsilon^2) = 54/\varepsilon^2$, and @thm:tlrn-low-degree applies.
:::

For $\varepsilon = 0.1$ the corollary uses $\delta = 0.000741$ and gives concentration up to degree $1350$. Here too the numbers are large, but the exponent of $n$ does not depend on $n$. The approach through noise sensitivity is due to Klivans, O'Donnell and Servedio [@klivansodonnellservedio2004], as O'Donnell notes [@odonnell2014, Section 3.6]. The same proof works for a function of several halfspaces, since its noise sensitivity is at most the sum of theirs (@exr:tlrn-halfspaces).

## Formulas in disjunctive normal form

As in @def:infl-tribes, the value $-1$ means true and $1$ means false. A *literal* is $x_i$, which is true when $x_i = -1$, or its negation $\neg x_i$, which is true when $x_i = 1$.

::: definition def:tlrn-dnf (DNF formula, width and size) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
A *term* is an AND of literals on distinct coordinates; it is true when all its literals are true. A *DNF formula* is an OR of terms; it is true when at least one term is true. The largest number of literals in a term is the **width of the DNF formula**, and the number of terms is its *size*. The formula with no term is always false, and its width is $0$. A function $f \colon \{-1, 1\}^n \to \{-1, 1\}$ has a DNF of width $w$ if some DNF formula of width at most $w$ computes it.
:::

The function $\mathrm{Tribes}_{w, s}$ is a DNF of width $w$ and size $s$. Every $f$ has a DNF of width $n$, with one term for each point where $f$ is true.

::: proposition prop:tlrn-dnf-influence (Total influence of a DNF) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
If $f$ has a DNF of width $w$, then $\mathbf{I}[f] \le 2w \Pr[f = -1] \le 2w$. So $f$ is $\varepsilon$-concentrated up to degree $2w/\varepsilon$ for each $\varepsilon > 0$.
:::

::: proof
Let $\operatorname{piv}(x)$ be the number of pivotal coordinates of $f$ at $x$ (@def:infl-influence). By the definition of the influence, $\mathbf{I}[f] = \sum_i \Pr_x[f(x) \ne f(x^{\oplus i})] = \mathbb{E}[\operatorname{piv}(x)]$. Call a pair $\{x, x^{\oplus i}\}$ with $f(x) \ne f(x^{\oplus i})$ a sensitive edge. The sum $\sum_x \operatorname{piv}(x)$ counts each sensitive edge twice, once at each end. Exactly one end of a sensitive edge is a point where $f$ is true. So the sum over the true points counts each sensitive edge once, and

$$ \mathbf{I}[f] = \mathbb{E}[\operatorname{piv}(x)] = 2 \, \mathbb{E}\big[ \mathbf{1}[f(x) = -1] \operatorname{piv}(x) \big] . $$

Now let $f(x) = -1$, and take a term $T$ that is true at $x$. If $i$ is a pivotal coordinate at $x$, then $f(x^{\oplus i})$ is false, so $T$ is false at $x^{\oplus i}$. Then the change of $x_i$ changes a literal of $T$, so $T$ contains $x_i$ or $\neg x_i$. So $\operatorname{piv}(x) \le w$ at each true point, and $\mathbf{I}[f] \le 2w \Pr[f = -1]$. @prop:tlrn-influence gives the concentration.
:::

The proof does not bound the number of pivots at a false point. There a pivot can lie in any term that has exactly one false literal. For $\mathrm{Tribes}_{2,2}$ each coordinate has influence $\frac{3}{8}$, so $\mathbf{I}[f] = \frac{3}{2}$, and $\Pr[f = -1] = \frac{7}{16}$. The bound is $2 \cdot 2 \cdot \frac{7}{16} = \frac{7}{4}$. @fig:tlrn-dnf shows the step "a pivot lies in a true term".

::: figure fig:tlrn-dnf {fig=d9-tlrn-dnf width=0.75}
The DNF $(x_1 \wedge x_2 \wedge x_3) \vee (\neg x_1 \wedge x_2 \wedge x_4) \vee (x_4 \wedge x_5 \wedge \neg x_6)$ at the point where $x_5$ is false and every other $x_i$ is true. The first term is true, so the formula is true. Flipping $x_2$ or $x_3$ makes it false, so these two are pivotal coordinates. Flipping $x_1$ makes the second term true, so $x_1$ is not a pivotal coordinate, though it is in the true term.
:::

A DNF of size $s$ can have wide terms. But a term of width more than $\log_2(s/\varepsilon)$ is true with probability less than $\frac{\varepsilon}{s}$. So we can remove all such terms and change $f$ at no more than an $\varepsilon$ fraction of the points. Then the proposition applies to the narrow formula (@exr:tlrn-dnf-size). This gives concentration up to degree $O(\log(2s/\varepsilon)/\varepsilon)$, and learning of DNFs of size $s$ in time $n^{O(\log(2s/\varepsilon)/\varepsilon)} \log(1/\eta)$.

## Circuits of small depth

A DNF is an OR of ANDs. A *circuit of depth $d$* has $d$ layers of AND and OR gates that alternate, with unbounded fan-in, on top of a layer of literals. Its *size* is the number of gates below the output gate. We state the main result of Linial, Mansour and Nisan [@linialmansournisan1993] in the form of O'Donnell [@odonnell2014, Section 4.5]. We do not prove it here; its proof uses the switching lemma of Håstad.

::: theorem thm:tlrn-lmn (Linial, Mansour and Nisan) {lean="none: stated only; Mathlib has no Boolean circuits"}
There is a constant $C$ with this property. Let $d \ge 2$, and let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be computed by a circuit of depth $d$ and size $s > 1$. Let $0 < \varepsilon \le \frac{1}{2}$. Then $f$ is $\varepsilon$-concentrated up to degree $(C \log(s/\varepsilon))^{d-1} \log(1/\varepsilon)$.
:::

Here is one consequence. Let $0 < \varepsilon_0 \le \frac{1}{2}$, and let $f$ agree with the parity $\chi_{[n]}$ at a fraction $\frac{1}{2} + \varepsilon_0$ of the points. By @prop:tlrn-distance, $\hat{f}([n]) = 1 - 2(\frac{1}{2} - \varepsilon_0) = 2\varepsilon_0$, so the weight at degree $n$ is $4\varepsilon_0^2$. Take $\varepsilon = 2\varepsilon_0^2 \le \frac{1}{2}$. If the degree $D$ of the theorem were less than $n$, the weight above $D$ would be at least $4\varepsilon_0^2 > \varepsilon$, which is false. So

$$ n \le \Big( C \log \frac{s}{2\varepsilon_0^2} \Big)^{d-1} \log \frac{1}{2\varepsilon_0^2} . $$

So for fixed $d$ and $\varepsilon_0$, there is a $c > 0$ such that $s \ge 2^{c \, n^{1/(d-1)}}$ for all large $n$. O'Donnell also derives a bound $\mathbf{I}[f] \le O(\log s)^{d-1}$ for $s \ge 2$, and the learning of such circuits of size polynomial in $n$ in time $n^{O(\log^d n)}$ [@odonnell2014, Section 4.5]. We do not prove these results either.

::: check chk:tlrn-classes

1. Give a bound on $\mathbf{I}[f]$ for an increasing $f$ on $49$ bits.
2. A DNF has width $3$ and is true at $\frac{1}{4}$ of the points. Bound its total influence.
3. In @fig:tlrn-dnf, is $x_4$ a pivotal coordinate?
:::
