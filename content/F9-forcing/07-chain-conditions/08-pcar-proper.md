---
title: Proper forcing
---

Posets with the ccc preserve $\omega_1$, and so do $\sigma$-closed posets. The two proofs look different: one counts antichains, the other takes lower bounds. Shelah found one property that contains both, and it explains why $\omega_1$ survives. It looks at the poset through a countable elementary submodel.

In this section we work in ZFC, and we read the definitions inside $M$ when we take a generic filter over $M$. Recall from @sec:absm-axioms that $H(\theta)$ is the set of all sets of hereditary size less than $\theta$. For a countable $X \preccurlyeq H(\theta)$ we use @prop:absm-submodels: $\omega \subseteq X$, a countable element of $X$ is a subset of $X$, and $\delta_X = X \cap \omega_1$ is a countable limit ordinal. Each set that can be defined in $H(\theta)$ from elements of $X$ is in $X$.

## Master conditions

Let $\mathbb{P} \in X$. A generic filter $G$ over $M$ meets each dense set $D \in X$. But does it meet $D$ *inside* $X$? If yes, then the questions in $X$ have their answers in $X$.

::: definition def:pcar-proper (Proper forcing)
Let $\mathbb{P}$ be a forcing poset, let $\theta$ be a regular uncountable cardinal with $\mathcal{P}(\mathbb{P}) \in H(\theta)$, and let $X \preccurlyeq H(\theta)$ be countable with $\mathbb{P} \in X$.

1. A condition $q \in \mathbb{P}$ is a *master condition* for $X$ if for each dense set $D \in X$ of $\mathbb{P}$ and each $r \le q$ there is a $d \in D \cap X$ that is compatible with $r$. We say that $D \cap X$ is *predense below* $q$.
2. $\mathbb{P}$ is *proper* if for all such $\theta$ and $X$, each $p \in \mathbb{P} \cap X$ has an extension $q \le p$ that is a master condition for $X$. To force with such a poset is called **proper forcing**.
:::

The condition $q$ does not have to be in $X$. Let $q$ be a master condition for $X$, let $D \in X$ be dense, and let $G$ be generic with $q \in G$. The set of the conditions below some element of $D \cap X$ is dense below $q$. So $G$ meets it, and since $G$ is closed upwards, $G$ meets $D \cap X$. @fig:pcar-master shows this.

::: figure fig:pcar-master {fig=f9-pcar-master width=0.9}
A countable submodel $X$ and a poset $\mathbb{P} \in X$. The bands are dense sets $D_0, D_1, D_2 \in X$, and the dots in them are the elements of $D_n \cap X$. The master condition $q$ is below $p \in X$ and outside $X$. Each extension $r$ of $q$ is compatible with a dot in each band.
:::

::: lemma lem:pcar-theta (The choice of θ)
Let $\theta_0$ be the least regular uncountable cardinal with $\mathcal{P}(\mathbb{P}) \in H(\theta_0)$. If the condition in part 2 of @def:pcar-proper is true for $\theta_0$ and all $X \preccurlyeq H(\theta_0)$, then $\mathbb{P}$ is proper.
:::

::: proof
Let $\theta > \theta_0$, and let $X \preccurlyeq H(\theta)$ be countable with $\mathbb{P} \in X$. The cardinal $\theta_0$ can be defined in $H(\theta)$ from $\mathbb{P}$, since $H(\theta)$ contains all functions between ordinals below $\theta$. So $H(\theta_0)$ is a subset of $H(\theta)$ that is defined there with the parameter $\mathbb{P}$. Let $X_0 = X \cap H(\theta_0)$. We show $X_0 \preccurlyeq H(\theta_0)$ with @thm:lsk-tarski-vaught. If $\exists x\, \varphi(x, \bar{a})$ is true in $H(\theta_0)$ with $\bar{a}$ in $X_0$, then $H(\theta)$ satisfies "there is an $x \in H(\theta_0)$ such that $\varphi(x, \bar{a})$ is true in $H(\theta_0)$". Since $X \preccurlyeq H(\theta)$, such an $x$ is in $X$, and so in $X_0$.

Each subset of $\mathbb{P}$ is in $H(\theta_0)$. So $X$ and $X_0$ contain the same dense sets and the same conditions of $\mathbb{P}$. Hence they have the same master conditions.
:::

The definition speaks about all $\theta$. So a proof that uses a proper poset may take a $\theta$ such that $H(\theta)$ contains all sets that it needs. The lemma helps in the other direction: to prove that a poset is proper, it is enough to look at $\theta_0$.

## The theorem

::: theorem thm:pcar-proper (Proper posets)
1. Each poset with the ccc is proper, and each $\sigma$-closed poset is proper.
2. Let $\mathbb{P} \in M$ be proper in $M$, let $G$ be generic on $\mathbb{P}$ over $M$, let $A \in M$, and let $f \in M[G]$ be a function from $\omega$ to $A$. Then there is a set $Y \in M$, countable in $M$, that contains all values of $f$. In particular $\omega_1^{M[G]} = \omega_1^M$.
3. Let $\mathbb{P} \in M$ be proper in $M$, let $G$ be generic on $\mathbb{P}$ over $M$, and let $S \in M$ be a stationary subset of $\omega_1$ in $M$. Then $S$ is stationary in $\omega_1$ in $M[G]$.
:::

::: proof
In parts 2 and 3 a master condition for a countable $X$ forces that $G$ meets the needed dense sets inside $X$.

*Part 1, the ccc.* Let $X \preccurlyeq H(\theta)$ be as in the definition, and let $D \in X$ be dense. By @lem:fpos-maximal-antichain there is a maximal antichain $A \subseteq D$ of $\mathbb{P}$. The set $A$ is in $H(\theta)$, and "$A \subseteq D$ is a maximal antichain of $\mathbb{P}$" means the same in $H(\theta)$. Since $X \preccurlyeq H(\theta)$, there is such an $A$ in $X$. It is countable, so $A \subseteq X$. Each condition is compatible with an element of $A \subseteq D \cap X$. So *each* condition is a master condition for $X$.

*Part 1, closed posets.* Let $\mathbb{P}$ be $\sigma$-closed, and let $p \in \mathbb{P} \cap X$. The set $X$ is countable. Let $D_0, D_1, \dots$ be a list of all dense sets of $\mathbb{P}$ in $X$. Let $p_0 = p$. If $p_n \in X$ is given, then there is a $d \in D_n$ with $d \le p_n$. Since $X \preccurlyeq H(\theta)$, there is one in $X$, and we call it $p_{n + 1}$. Let $q$ be a lower bound of the sequence $(p_n)$. Then $q \le p$. If $r \le q$, then $r \le p_{n + 1} \in D_n \cap X$ for each $n$. So $q$ is a master condition.

*Part 2.* Let $\dot{f}$ be a name for $f$, and let $p_0 \in G$ force that $\dot{f}$ is a function from $\check{\omega}$ to $\check{A}$. We show that the set of the conditions $q$ with the following property is dense below $p_0$: there is a set $Y \in M$, countable in $M$, with $q \Vdash \dot{f}(\check{n}) \in \check{Y}$ for all $n$. Then $G$ contains such a $q$, and we are done.

Let $p \le p_0$. We work in $M$. Let
$$ E = \{(r, n, a) : r \le p, \ n \in \omega, \ a \in A, \ r \Vdash \dot{f}(\check{n}) = \check{a}\} . $$
By @thm:fnam-definability this is a set in $M$. Take $\theta$ so large that $\mathcal{P}(\mathbb{P})$ and $E$ are in $H(\theta)$, and take a countable $X \preccurlyeq H(\theta)$ with $\mathbb{P}, p, E \in X$ (@thm:lsk-downward). Let $q \le p$ be a master condition for $X$, and let $Y = X \cap A$.

Let $G'$ be generic over $M$ with $q \in G'$, and let $n \in \omega$. The set
$$ D_n = \{r \in \mathbb{P} : r \perp p, \text{ or } (r, n, a) \in E \text{ for some } a\} $$
is dense by @lem:fnam-decide. It is defined from $\mathbb{P}$, $p$, $E$ and $n$, so it is in $X$. Since $q$ is a master condition, there is an $r \in G' \cap D_n \cap X$. Also $p \in G'$, so $r$ is compatible with $p$, and $(r, n, a) \in E$ for some $a$. This $a$ is unique, so it is defined in $H(\theta)$ from $E$, $r$ and $n$, and it is in $X$. So $\dot{f}_{G'}(n) = a \in Y$. This proves the claim.

For the last sentence take $A = \omega_1^M$. The values of $f$ are in a set that is countable in $M$. So $f$ is not onto $\omega_1^M$, and $\omega_1^M$ is uncountable in $M[G]$.

*Part 3.* Let $\dot{C}$ be a name, and let $p_0 \in G$ force that $\dot{C}$ is a club in $\check{\omega}_1$. We show that the set of the conditions that force $\dot{C} \cap \check{S} \ne \emptyset$ is dense below $p_0$. Let $p \le p_0$. In $M$ let
$$ E = \{(r, \beta, \gamma) : r \le p, \ \beta < \gamma < \omega_1, \ r \Vdash \check{\gamma} \in \dot{C}\} . $$
Take $\theta$ large. By part 3 of @prop:absm-submodels, the set of the $\delta_X$ for countable $X \preccurlyeq H(\theta)$ with $\mathbb{P}, p, E \in X$ contains a club. $S$ is stationary in $M$, so there is such an $X$ with $\delta = \delta_X \in S$. Let $q \le p$ be a master condition for $X$. We claim that $q \Vdash \check{\delta} \in \dot{C}$.

Let $G'$ be generic with $q \in G'$, and let $\beta < \delta$, so $\beta \in X$. The set of the $r$ with $r \perp p$ or $(r, \beta, \gamma) \in E$ for some $\gamma$ is dense, since $p$ forces that $\dot{C}$ is unbounded. It is in $X$. So as before there are $r \in G' \cap X$ and $\gamma$ with $(r, \beta, \gamma) \in E$. Since $X \preccurlyeq H(\theta)$ and $r, \beta, E \in X$, we can take $\gamma \in X$. Then $\beta < \gamma < \delta$, and $\gamma \in \dot{C}_{G'}$. So $\dot{C}_{G'} \cap \delta$ is unbounded in the limit ordinal $\delta$. Since $\dot{C}_{G'}$ is closed, $\delta \in \dot{C}_{G'}$.
:::

The proof of part 3 shows the use of $X$ well. The Mostowski collapse of $X$ has $\delta$ as its $\omega_1$. The master condition makes $X$ see enough of $\dot{C}$, so that $\delta$ is a limit of it.

::: remark rem:pcar-beyond-omega-one (Beyond ω₁)
A proper poset can collapse $\omega_2$, as @ex:pcar-lost shows for a $\sigma$-closed poset. So properness is about $\omega_1$ only. Its main use is in long constructions, where one forces many times in a row. Shelah proved that such iterations with countable supports preserve properness [@shelah1998]. Chapter 9 comes back to this with the proper forcing axiom.
:::

## A club inside a stationary set

The part on stationary sets has a price: a proper poset cannot make a stationary set of $M$ nonstationary. Some useful posets do this. They are not proper, and they can still preserve $\omega_1$.

Let $S \subseteq \omega_1$ be stationary. Can we add a club $C \subseteq S$? If $S$ contains a club in $M$, there is nothing to do. By the text after @thm:club-ulam there are $\aleph_1$ pairwise disjoint stationary subsets of $\omega_1$. The complement of each one contains another one, so it is stationary too. Hence there are stationary sets $S$ that contain no club. We force with small pieces of $C$. Let $\mathbb{C}_S$ be the set of all countable closed sets $c \subseteq S$ that have a largest element, together with $\emptyset$. Here closed means that each limit point of $c$ is in $c$. The order is *end extension*: $d \le c$ if $c$ is an initial part of $d$, that is, $c \subseteq d$ and all elements of $d \setminus c$ are larger than all elements of $c$.

::: theorem thm:pcar-club-shooting (Baumgartner, Harrington and Kleinberg)
Let $S \in M$ be a stationary subset of $\omega_1$ in $M$, and let $G$ be generic on $\mathbb{C}_S^M$ over $M$. Let $C = \bigcup G$.

1. Each function from $\omega$ to a set of $M$ in $M[G]$ is in $M$. So $\omega_1^{M[G]} = \omega_1^M$, and there are no new reals.
2. $C$ is a club in $\omega_1$, and $C \subseteq S$.
3. If $\omega_1 \setminus S$ is stationary in $M$, then it is not stationary in $M[G]$, and $\mathbb{C}_S$ is not proper in $M$.
:::

::: proof
For part 1 we build a sequence inside a countable $X$ whose $\delta_X$ is in $S$, and we close it with $\delta_X$.

For $\beta < \omega_1$ let $E_\beta = \{c \in \mathbb{C}_S : \max c > \beta\}$. It is open. The condition $\emptyset$ has no maximum, and it is not in $E_\beta$. It is dense, since $S$ is unbounded: for given $c$, take an $s \in S$ with $s > \beta$ and $s > \max c$. Then $c \cup \{s\}$ is a condition in $E_\beta$, and it is an end extension of $c$.

*Part 1.* We show in $M$ that $\mathbb{C}_S$ is $\omega_1$-distributive, and use @prop:pcar-distributive. Let $D_0, D_1, \dots$ be open dense sets, and let $p$ be a condition. By @prop:absm-submodels and since $S$ is stationary, there is a countable $X \preccurlyeq H(\theta)$, for a large $\theta$, with $S, \mathbb{C}_S, p, (D_n)_{n \in \omega} \in X$ and $\delta = \delta_X \in S$. Choose ordinals $\beta_0 < \beta_1 < \dots$ with the supremum $\delta$. They are in $X$.

Let $p_0 = p$. Given $p_n \in X$, there is a $p_{n + 1} \le p_n$ in $D_n \cap E_{\beta_n}$, since both sets are open and dense. By $X \preccurlyeq H(\theta)$ we can take it in $X$. Then $\max p_{n + 1} \in X \cap \omega_1 = \delta$, so $\beta_n < \max p_{n + 1} < \delta$. Let
$$ q = \bigcup_{n \in \omega} p_n \cup \{\delta\} . $$
This is a countable subset of $S$, since $\delta \in S$. Its largest element is $\delta$. It is closed: let $\gamma < \delta$ be a limit point of $q$. There is an $n$ with $\max p_n > \gamma$. All elements of $q$ below $\gamma$ are in $p_n$, since the later sets are end extensions of $p_n$. So $\gamma \in p_n$. Thus $q$ is a condition, and $q \le p_n$ for each $n$. So $q \in D_n$ for each $n$, and $q \le p$.

*Part 2.* Each $c \in G$ is a subset of $S$, so $C \subseteq S$. By the density of the $E_\beta$, the set $C$ is unbounded in $\omega_1$. Any two elements of $G$ have a common end extension, so one is an initial part of the other. Hence $C \cap (\max c + 1) = c$ for each nonempty $c \in G$. Let $\gamma < \omega_1$ be a limit point of $C$. Take $c \in G$ with $\max c > \gamma$. Then $\gamma$ is a limit point of $c$, so $\gamma \in c \subseteq C$.

*Part 3.* In $M[G]$ the set $\omega_1 \setminus S$ does not meet the club $C$. So it is not stationary. If $\mathbb{C}_S$ were proper in $M$, this would contradict part 3 of @thm:pcar-proper.
:::

@fig:pcar-club shows the sequence of part 1.

::: figure fig:pcar-club {fig=f9-pcar-club width=0.92}
Conditions of $\mathbb{C}_S$ on the line $\omega_1$. The marks on the top line show $S$. Each condition is a closed countable set of points of $S$, and the next one adds points at its end only. The union of the sequence has the supremum $\delta$. It can be closed by adding $\delta$, because $\delta$ is in $S$.
:::

The poset $\mathbb{C}_S$ is not $\sigma$-closed if $\omega_1 \setminus S$ is stationary. A sequence whose maxima converge to a point $\delta \notin S$ has no lower bound. The proof chooses the sequence with care, so that this does not happen. So $\mathbb{C}_S$ is an example of a poset that is distributive and not closed.

::: check chk:pcar-proper
1. Let $\mathbb{P}$ be countable, and let $X$ be as in @def:pcar-proper. Why is $\mathbb{P} \subseteq X$? Which conditions are master conditions?
2. Let $p$ be an element of $X$, let $\mathbb{P}$ be atomless and $\sigma$-closed. Is $p$ a master condition for $X$?
3. Where does the proof of @thm:pcar-club-shooting use that $S$ is stationary, and not only unbounded?
4. Let $S$ be the set of the limit ordinals below $\omega_1$. Is $\mathbb{C}_S$ proper?
:::
