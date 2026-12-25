---
title: How small L becomes
---

Scott's theorem says that $\mathbf{L}$ is not everything if there is a measurable cardinal. It does not say where the first missing set is. It could have a large rank. In this section we find it at the bottom: almost all real numbers are missing. As before, a *real* is a subset of $\omega$, or its characteristic function in $2^\omega$.

## Large submodels with small parts

The method is from model theory. Take a structure of size $\kappa$ with a small part $P$. By the downward Löwenheim-Skolem theorem we can find small elementary substructures. Here we want one that is *large*, with $\kappa$ elements, and that still contains only a few elements of $P$. For a measurable cardinal the partition theorem of Section 10.3 gives it.

::: lemma lem:msbl-rowbottom-model (A large submodel with a countable part)
Let $\kappa$ be a measurable cardinal. Let $\mathfrak{A}$ be a structure for a countable language with a universe $A$ of size $\kappa$, and let $P \subseteq A$ with $|P| < \kappa$. Then there is an elementary substructure $\mathfrak{B} \preccurlyeq \mathfrak{A}$ with a universe $B$ of size $\kappa$ such that $B \cap P$ is countable.
:::

::: proof
This is the hardest proof of the section. You can skip it on a first reading.

*Skolem functions.* For each formula $\varphi(y, x_1, \dots, x_n)$ of the language choose a function $h_\varphi : A^n \to A$ such that $h_\varphi(\bar{a})$ is some $b$ with $\mathfrak{A} \models \varphi[b, \bar{a}]$ if there is one. A formula without variables $x_i$ gets one that does not occur, so $n \ge 1$. Let $T$ be the smallest set of functions $t : A^n \to A$ with $n \ge 1$ that contains the projections $t(a_1, \dots, a_n) = a_i$ and all $h_\varphi$, and that is closed under composition. The set $T$ is countable. If $X \subseteq A$ is not empty, then the set of all values $t(\bar{a})$ with $t \in T$ and $\bar{a}$ from $X$ is the universe of an elementary substructure, by the Tarski-Vaught test (@thm:lsk-tarski-vaught).

*Colors.* Fix a bijection $e : \kappa \to A$ and a normal ultrafilter $U$ on $\kappa$. For each $t \in T$ with $n$ variables we color the sets in $[\kappa]^n$. For $\xi_1 < \dots < \xi_n$ let
$$ F_t(\{\xi_1, \dots, \xi_n\}) = \begin{cases} t(e(\xi_1), \dots, e(\xi_n)) & \text{if this element is in } P, \\ * & \text{if not,} \end{cases} $$ {#eq:msbl-term-color}
where $*$ is one more color. There are at most $|P| + 1 < \kappa$ colors. By @thm:msbl-rowbottom there is a set $H_t \in U$ that is homogeneous for $F_t$. Let $H = \bigcap_{t \in T} H_t$. Since $T$ is countable, $H \in U$, and so $|H| = \kappa$.

*The submodel.* Let $B$ be the set of all values $t(e(\xi_1), \dots, e(\xi_n))$ with $t \in T$ and $\xi_1, \dots, \xi_n \in H$. Then $B$ is the universe of an elementary substructure $\mathfrak{B}$, and $e(\xi) \in B$ for each $\xi \in H$. So $|B| = \kappa$.

*The countable part.* Let $b \in B \cap P$, so $b = t(e(\xi_1), \dots, e(\xi_n))$. The ordinals $\xi_1, \dots, \xi_n$ can be in any order, and some of them can be equal. Write the different ones in increasing order as $\eta_1 < \dots < \eta_m$. Then $b = t'(e(\eta_1), \dots, e(\eta_m))$, where $t'$ is $t$ with some projections put in. This $t'$ is in $T$. So $b = F_{t'}(\{\eta_1, \dots, \eta_m\})$, and this is the one color that $F_{t'}$ has on $[H]^m$. Hence $b$ is determined by $t'$, and $B \cap P$ has at most $|T| = \aleph_0$ elements.
:::

## The reals of L

Now we apply the lemma to the structure $(L_\kappa, \in)$ and to the part $P = \mathcal{P}(\omega) \cap \mathbf{L}$. The condensation lemma does the rest. It pulls the submodel together without moving the reals.

::: theorem thm:msbl-reals-of-l (Only countably many reals are constructible)
If there is a measurable cardinal, then the set of the reals in $\mathbf{L}$ is countable.
:::

::: proof
Let $\kappa$ be measurable and $P = \mathcal{P}(\omega) \cap \mathbf{L}$. By @lem:gchl-subsets, applied in $\mathbf{L}$, each element of $P$ is in $L_\delta$ for $\delta = \omega_1^{\mathbf{L}} \le \omega_1 < \kappa$. So $P \subseteq L_\kappa$. We have $|L_\kappa| = \kappa$ and $|P| \le 2^{\aleph_0} < \kappa$, since $\kappa$ is a strong limit. By @lem:msbl-rowbottom-model there is an $X$ with $(X, \in) \preccurlyeq (L_\kappa, \in)$ such that $|X| = \kappa$ and $X \cap P$ is countable.

By part 2 of @prop:cstr-l-kappa the sentence $\sigma$ of the condensation lemma is true in $L_\kappa$. So by @thm:gchl-condensation the collapse $\pi$ of $X$ is an isomorphism from $X$ to some $L_\beta$, where $\beta \le \kappa$. Since $|L_\beta| = |X| = \kappa$, we have $\beta = \kappa$. So $\pi$ is an isomorphism from $(X, \in)$ to all of $(L_\kappa, \in)$.

The numbers $0, 1, 2, \dots$ and the set $\omega$ are definable in $L_\kappa$. So they are in $X$, and $\omega \cup \{\omega\}$ is a transitive subset of $X$. By part 2 of the condensation lemma $\pi$ fixes each of its elements.

Now let $x \in P$. Then $x \in L_\kappa$, so $x = \pi(y)$ for some $y \in X$. Since $x \subseteq \omega = \pi(\omega)$ and $\pi$ is an isomorphism, "$y \subseteq \omega$" is true in $X$, and so in $L_\kappa$. So $y \subseteq \omega \subseteq X$, and $x = \pi(y) = \{\pi(n) : n \in y\} = y$. Hence $x \in X \cap P$. This shows $P \subseteq X \cap P$, and $P$ is countable.
:::

@fig:msbl-small-l shows the situation. Inside $\mathbf{L}$ the set $P$ is the whole real line, and it is uncountable there. In $\mathbf{V}$ it is a countable set of points. In particular it has Lebesgue measure $0$, and there is a real that is not in $\mathbf{L}$.

::: figure fig:msbl-small-l {fig=f9-msbl-small-l width=0.85}
The set of the reals of $\mathbf{L}$ as a countable set of points in the real line of $\mathbf{V}$. On the right the heights: $\omega_1^{\mathbf{L}}$ is a countable ordinal, and the true $\omega_1$ is an inaccessible cardinal of $\mathbf{L}$.
:::

The same proof gives more, and the names $\omega_1^{\mathbf{L}}, \omega_2^{\mathbf{L}}, \dots$ turn out to be names of countable ordinals.

::: corollary cor:msbl-omega-one ($\omega_1$ is inaccessible in L)
Let there be a measurable cardinal. Then $\mathcal{P}(\alpha) \cap \mathbf{L}$ is countable for each countable ordinal $\alpha$, and "$\omega_1^{\mathbf{V}}$ is an inaccessible cardinal" is true in $\mathbf{L}$.
:::

::: proof
For a finite $\alpha$ the set $\mathcal{P}(\alpha)$ is finite. Let $\omega \le \alpha < \omega_1$. We repeat the last proof with $P = \mathcal{P}(\alpha) \cap \mathbf{L}$, and we add a constant for each $\xi \le \alpha$ to the language. The language is still countable. The ordinal $\omega_1$ is a cardinal in $\mathbf{L}$ and $\alpha \subseteq \omega_1$. So by @lem:gchl-subsets in $\mathbf{L}$ we get $P \subseteq L_{\omega_2} \subseteq L_\kappa$. We have $|P| \le 2^{\aleph_0} < \kappa$. The set $X$ of the lemma contains $\alpha + 1$, because of the constants. So $\pi$ fixes each element of $\alpha \cup \{\alpha\}$, and as before each $x \in P$ is in $X$. So $P$ is countable.

Let $\theta = \omega_1^{\mathbf{V}}$. It is a regular uncountable cardinal in $\mathbf{V}$, and so in $\mathbf{L}$. Let $\mu < \theta$ be a cardinal of $\mathbf{L}$. In $\mathbf{L}$ there is a bijection from $\mathcal{P}(\mu) \cap \mathbf{L}$ to the ordinal $(2^\mu)^{\mathbf{L}}$. By the first part this ordinal is countable in $\mathbf{V}$, so $(2^\mu)^{\mathbf{L}} < \theta$. So $\theta$ is a strong limit in $\mathbf{L}$.
:::

Compare this with Chapter 6. By forcing we can add reals to $\mathbf{L}$, but $\omega_1^{\mathbf{L}}$ stays a cardinal if we use Cohen's poset. A measurable cardinal, far above the continuum, makes $\omega_1^{\mathbf{L}}$ countable. A statement about a set far above the reals decides something about the reals.

## Zero sharp

There is a sharper form of these results, and it needs only a set of natural numbers. We state it without proof; the full theory is in F16. Let $\lambda$ be a limit ordinal. A set $I \subseteq \lambda$ is a set of *indiscernibles* for $L_\lambda$ if for each formula $\varphi(x_1, \dots, x_n)$ and all $\xi_1 < \dots < \xi_n$ and $\eta_1 < \dots < \eta_n$ in $I$
$$ (L_\lambda, \in) \models \varphi[\xi_1, \dots, \xi_n] \iff (L_\lambda, \in) \models \varphi[\eta_1, \dots, \eta_n] . $$ {#eq:msbl-indiscernible}

::: definition def:msbl-zero-sharp (Zero sharp)
We say that $0^\#$ *exists* if there is a limit ordinal $\lambda$ such that $L_\lambda$ has an uncountable set of indiscernibles. In this case **zero sharp** is the set $0^\#$ of the numbers of all formulas $\varphi(x_1, \dots, x_n)$, for all $n$, that are true in $(L_{\omega_\omega}, \in)$ for $x_1 = \omega_1, \dots, x_n = \omega_n$.
:::

Here each formula has a number by a fixed coding, so $0^\#$ is a real. A measurable cardinal $\kappa$ gives such indiscernibles at once. Color each finite set $\{\xi_1 < \dots < \xi_n\} \subseteq \kappa$ with the set of the formulas that are true in $L_\kappa$ for $\xi_1, \dots, \xi_n$. There are at most $2^{\aleph_0} < \kappa$ colors. By part 2 of @thm:msbl-rowbottom there is a homogeneous $H$ of size $\kappa$, and $H$ is a set of indiscernibles.

::: theorem thm:msbl-silver (Silver)
Suppose that $0^\#$ exists. Then there is a closed unbounded class $I$ of ordinals with these properties. It contains each uncountable cardinal of $\mathbf{V}$, and for each uncountable cardinal $\kappa$ the set $I \cap \kappa$ is a set of indiscernibles for $L_\kappa$. For all uncountable cardinals $\kappa < \lambda$ we have $(L_\kappa, \in) \preccurlyeq (L_\lambda, \in)$, and $\kappa$ and $\lambda$ are inaccessible in $\mathbf{L}$.
:::

Jack Silver proved this in his thesis [@silver1971]. The books [@jech2003, Chapter 18] and [@kanamori2003, Section 9] have the proof, and also the converse direction. So if $0^\#$ exists, then $\mathbf{L}$ cannot tell the cardinals $\aleph_1, \aleph_2, \dots$ of $\mathbf{V}$ apart. The real $0^\#$ is not in $\mathbf{L}$. If it does not exist, then a theorem of Ronald Jensen says that $\mathbf{L}$ is close to $\mathbf{V}$ in a precise sense [@jech2003, Chapter 18]. No proof in this book uses it.

::: check chk:msbl-reals-of-l
1. In the proof of @thm:msbl-reals-of-l, why does the ordinary downward Löwenheim-Skolem theorem not help? It gives an $X$ such that $X \cap P$ is countable.
2. Let $\mathfrak{A} = (L_\kappa, \in)$, and let $P$ be the set of all ordinals below $\kappa$. Is there a $\mathfrak{B}$ as in the lemma for this $P$? Where does the proof fail?
3. Is $\aleph_\omega^{\mathbf{V}}$ a regular cardinal in $\mathbf{L}$ if $0^\#$ exists? How can this be, when it is singular in $\mathbf{V}$?
:::
