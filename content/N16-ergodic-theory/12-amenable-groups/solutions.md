---
title: Solutions
---

## Check yourself

::: answer chk:flr-opening
1. The step $S$ changes $2k$ of the $nk$ points, the share $\frac2n$. The step $T$ changes the share $\frac2k$.
2. $B_1 = \{1, a, a^{-1}, b, b^{-1}\}$ and $aB_1 = \{a, a^2, 1, ab, ab^{-1}\}$. The words $1$ and $a$ are in both. So six words are in exactly one of the two sets, and the share is $\frac65$.
:::

::: answer chk:flr-actions
1. A set is invariant exactly if $T^{-1}A = A$, so the action is ergodic exactly if $T$ is. It is not mixing: $T_{(i,i)}$ is the identity for infinitely many $(i, i)$, and for these $\mu(A \cap A) - \mu(A)^2 > 0$.
2. We have $(S_g(S_hx))_k = (S_hx)_{gk} = x_{hgk}$, so $S_gS_h = S_{hg}$. The formula $(S_gx)_h = x_{g^{-1}h}$ gives an action.
:::

::: answer chk:flr-means
1. All single points have the same size $p$, and $kp \le m(\mathbb{Z}) = 1$ for each $k$. So $p = 0$ and $m(\{0, 5\}) = 0$. The sets $A$, $A + 1$, $A + 2$ have the same size and the union $\mathbb{Z}$, so $m(A) = \frac13$.
2. The construction in the proof of @thm:flr-folner gives the value $1$ for the intervals $[0, n)$ and the value $0$ for the intervals $[-n, 0)$.
:::

::: answer chk:flr-groups
1. Yes. It is the union of the finite groups of the permutations that move only numbers below $n$. Use part 4 of @prop:flr-closure.
2. Go to the place $2$, change the lamp $2$, go to the place $-1$, and change the lamp $-1$. The result is $(\{-1, 2\}, -1)$.
:::

::: answer chk:flr-invariant
1. It is amenable: the translations by integers are an abelian normal subgroup, and the quotient has two elements. There is no invariant probability measure, since all intervals $[k, k + 1)$ would have the same measure. The line is not compact.
2. Each limit of a subsequence is an invariant probability measure of $h$, so it is $\delta_0$.
:::

::: answer chk:flr-mean-ergodic
1. The average over all $g \in \Gamma$ is already equal to $\mathbb{E}[f \mid \mathcal{I}_\Gamma]$. It is the mean of $f$ over the orbit.
2. The average of $u \circ T_h \circ T_g^{-1}$ over $g \in F_n$ is a sum over the set $F_nh^{-1}$. So the proof needs small $F_nh \triangle F_n$, and this does not follow from @eq:flr-folner. For abelian groups there is no difference.
:::

::: answer chk:flr-pointwise
1. The interval $v + [0, n)$ must contain $0$, and we need $1 > \lambda n$, that is, $n \le k$ for small $\varepsilon$. So $E = \{-k + 1, \dots, 0\}$ has $k$ points. The right side is $\frac2\lambda$, a little more than $2k$.
2. The sum of $x_u - \frac12$ over an interval of $n$ points has the fourth moment $\frac{n}{16} + \frac{3n(n-1)}{16} \le \frac{3n^2}{16}$. By Markov's inequality $\lvert A_{F_n}f - \frac12 \rvert > \varepsilon$ has at most the probability $\frac{3}{16 n^2 \varepsilon^4}$. The sum over $n$ is finite, so by the first lemma of Borel and Cantelli almost every $x$ has this only finitely often. The sequence is not tempered: the union in @eq:flr-tempered contains all integers from $1$ to $c_n = \frac{n(n-1)}{2}$. So to be tempered is enough for the theorem, but it is not necessary for one function.
:::

::: answer chk:flr-beyond
1. Modulo $2$ we have $x_{i,1} = x_{i,0} + x_{i+1,0}$ and $x_{i,2} = x_{i,1} + x_{i+1,1} = x_{i,0} + x_{i+2,0}$. For $i = 0$ this is the triangle of $x_{0,0}$, $x_{2,0}$ and $x_{0,2}$.
2. No. We have $1 + a^3 + (1 + a)^3 = a + a^2 \ne 0$, and the sums of one or two of the three values are not $0$ either. So the three bits are independent, and the measure is $\frac18$.
:::

::: answer chk:flr-computing
1. The unit has the length $0$. For $n = 0$ the size is $1$, and $t, t^{-1}, a$ get the length $1$. For $n = 1$ the size is $4$. The products of $t, t^{-1}, a$ with these three elements are the unit (three times) and the six new elements $t^2$, $t^{-2}$, $at$, $at^{-1}$, $ta$, $t^{-1}a$. So the next size is $10$.
2. Without the inverses it counts only the products of the listed elements. For $\mathbb{Z}$ and the list with the one element $1$ it would give the sets $\{0, \dots, n\}$ and never reach the negative integers.
:::

## Exercises

::: solution exr:flr-intervals
The step $1$ takes one point out of an interval and brings one point in. So the shares are $\frac2n$ and $\frac{2}{n+1}$, and they tend to $0$. The number $1$ generates $\mathbb{Z}$, so @lem:flr-generators gives the claim. The start of the interval plays no part.
:::

::: solution exr:flr-finite
Let $m$ be an invariant mean, and let $\delta_g$ be the indicator function of $\{g\}$. By invariance $m(\delta_g)$ is the same number for all $g$, and the sum over $g$ is $m(1) = 1$. So $m(\delta_g) = \frac{1}{\lvert \Gamma \rvert}$, and $m(\varphi) = \sum_g \varphi(g) \, m(\delta_g)$ is the usual average. This average is invariant, so there is exactly one invariant mean.
:::

::: solution exr:flr-sphere
There are $4$ choices for the first letter. Each later letter can be any letter but the inverse of the one before, so there are $3$ choices. So for $n \ge 1$ there are $4 \cdot 3^{n-1}$ words. With the empty word
$$ \lvert B_n \rvert = 1 + 4 \sum_{k=1}^{n} 3^{k-1} = 1 + 4 \cdot \frac{3^n - 1}{2} = 2 \cdot 3^n - 1 . $$
:::

::: solution exr:flr-diagonal
The point $(i, j)$ stays in the square exactly if $i \le n - 2$ and $j \le n - 2$. So $n^2 - (n - 1)^2 = 2n - 1$ points leave, and as many come in. The share is $\frac{2(2n-1)}{n^2}$, a little less than twice the share $\frac2n$ of a step along one axis.
:::

::: solution exr:flr-not-tempered
For $k < n$ the differences $u - v$ with $u \in F_n$ and $v \in F_k$ fill the interval from $n^2 - k^2 - k$ to $n^2 + n - k^2$. The interval for $k$ begins at $n^2 - k(k+1)$, and the one for $k + 1$ ends at $n^2 + n - (k+1)^2 = n^2 - k(k+1) + (n - k - 1)$. So for $k + 1 < n$ the two intervals meet or touch. The union for $k = 1, \dots, n - 1$ is the interval from $n^2 - (n-1)n = n$ to $n^2 + n - 1$, with $n^2$ elements. But $\lvert F_n \rvert = n + 1$, and $\frac{n^2}{n+1}$ is not bounded.
:::

::: solution exr:flr-tempered-subsequence
We choose $n_1 = 1$ and then $n_2 < n_3 < \cdots$ one after the other. Suppose that $n_1, \dots, n_j$ are chosen. The set $U = \bigcup_{i \le j} F_{n_i}^{-1}$ is finite. For each $n$
$$ \Big\lvert \bigcup_{g \in U} gF_n \Big\rvert \le \lvert F_n \rvert + \sum_{g \in U} \lvert gF_n \setminus F_n \rvert . $$
The sum has finitely many terms, and each one divided by $\lvert F_n \rvert$ tends to $0$. So for some $n_{j+1} > n_j$ the sum is at most $\varepsilon\lvert F_{n_{j+1}} \rvert$. Hence the subsequence is tempered with $C = 1 + \varepsilon$, for any $\varepsilon > 0$ that we fix before. We cannot reach a $C < 1$, because each set $gF_n$ has $\lvert F_n \rvert$ elements.
:::

::: solution exr:flr-subexponential
We claim that $\liminf_n \lvert B_{n+1} \rvert / \lvert B_n \rvert = 1$. If not, there are $c > 1$ and $n_0$ with $\lvert B_{n+1} \rvert \ge c \lvert B_n \rvert$ for all $n \ge n_0$. Then $\lvert B_n \rvert \ge c^{n - n_0}$ for $n \ge n_0$. By hypothesis $\lvert B_n \rvert \le c^{n/2}$ for all large $n$, and this is a contradiction.

So along a subsequence $\lvert B_{n+1} \rvert / \lvert B_n \rvert \to 1$. For $s \in S$ we have $sB_n \subseteq B_{n+1}$, and $sB_n$ and $B_n$ have the same size. So
$$ \frac{\lvert sB_n \triangle B_n \rvert}{\lvert B_n \rvert} = \frac{2 \lvert sB_n \setminus B_n \rvert}{\lvert B_n \rvert} \le 2 \, \frac{\lvert B_{n+1} \rvert - \lvert B_n \rvert}{\lvert B_n \rvert} , $$
and this tends to $0$ along the subsequence. By @lem:flr-generators it is a Følner sequence.
:::

::: solution exr:flr-translates
The map $x \mapsto xg_n$ is a bijection of $\Gamma$, and it commutes with $x \mapsto gx$. It takes $F_n$ to $F_ng_n$ and $gF_n$ to $gF_ng_n$. So $\lvert gF_ng_n \triangle F_ng_n \rvert = \lvert gF_n \triangle F_n \rvert$, and $\lvert F_ng_n \rvert = \lvert F_n \rvert$.
:::

::: solution exr:flr-two-rotations
Let $\alpha$ be irrational. An invariant set of the action is invariant under the rotation by $\alpha$, and this is ergodic by @thm:mps-rotation. So the set has the measure $0$ or $1$. For irrational $\beta$ the proof is the same.

Now let $\alpha$ and $\beta$ be rational with the common denominator $q$. The set of the $x$ for which $qx$ modulo $1$ lies in $[0, \frac12)$ does not change when we add a multiple of $\frac1q$. It has the measure $\frac12$, so the action is not ergodic.
:::

::: solution exr:flr-lamplighter
*Exponential growth.* For bits $e_0, \dots, e_{n-1}$ look at the word $a^{e_0}ta^{e_1}t \cdots a^{e_{n-1}}t$. It has at most $2n$ letters. Its value is $(\{ k : e_k = 1 \}, n)$. So different bits give different elements, and $\lvert B_{2n} \rvert \ge 2^n$.

*No Følner sequence.* Let $S = \{t, t^{-1}, a\}$. We have $B_{n+1} = B_n \cup \bigcup_{s \in S} sB_n$. So
$$ \frac{\lvert B_{n+1} \rvert}{\lvert B_n \rvert} \le 1 + \sum_{s \in S} \frac{\lvert sB_n \setminus B_n \rvert}{\lvert B_n \rvert} . $$
If the balls were a Følner sequence, the right side would tend to $1$. Then for each $c > 1$ we would have $\lvert B_{n+1} \rvert \le c\lvert B_n \rvert$ for all large $n$, and so $\lvert B_n \rvert \le K c^n$ with some $K$. For $c < \sqrt2$ this contradicts $\lvert B_{2n} \rvert \ge 2^n$.

An amenable group has some Følner sequence. It need not consist of balls, so there is no contradiction to @ex:flr-lamplighter.
:::

::: solution exr:flr-sl2
Let $V$ be the set of the $(x, y) \in \mathbb{Z}^2$ with $\lvert x \rvert < \lvert y \rvert$, and $W$ the set with $\lvert x \rvert > \lvert y \rvert$. Both are nonempty, and they are disjoint. For $k \ne 0$ we have $A^k(x, y) = (x + 2ky, y)$. If $(x, y) \in V$, then $\lvert x + 2ky \rvert \ge 2\lvert y \rvert - \lvert x \rvert > \lvert y \rvert$. So $A^kV \subseteq W$, and in the same way $B^kW \subseteq V$.

Let $w$ be a reduced word in $A$ and $B$ that is not empty. We show that its matrix is not the identity.

*Case 1.* The word begins and ends with a power of $A$: $w = A^{k_1}B^{l_1}A^{k_2} \cdots A^{k_m}$ with nonzero exponents. Then the inclusions give $wV \subseteq W$, so $w$ is not the identity.

*Case 2.* All other words. We choose $j \ne 0$ such that the reduced form of $A^jwA^{-j}$ begins and ends with a power of $A$. If $w$ begins with $A^k$, we need $j \ne -k$. If $w$ ends with $A^k$, we need $j \ne k$. Such a $j$ exists. By case 1 $A^jwA^{-j}$ is not the identity, so $w$ is not.

So $a \mapsto A$, $b \mapsto B$ is an injective homomorphism of the free group to $\mathrm{SL}_2(\mathbb{Z})$. By @thm:flr-free the group is not amenable.
:::

::: solution exr:flr-heisenberg
The product of the matrices is $(x, y, z)(x', y', z') = (x + x', \, y + y', \, z + z' + xy')$. The elements $a = (1, 0, 0)$, $b = (0, 1, 0)$ and $c = (0, 0, 1)$ generate the group, since $(x, y, z) = b^ya^xc^z$. We take $h_n = n^2$, so $\lvert F_n \rvert = n^4$.

*Step $c$.* $c(x, y, z) = (x, y, z + 1)$. Only the points with $z = n^2 - 1$ leave, and these are $n^2$ points. The share is $\frac{2}{n^2}$.

*Step $b$.* $b(x, y, z) = (x, y + 1, z)$. The points with $y = n - 1$ leave, and these are $n^3$ points. The share is $\frac2n$.

*Step $a$.* $a(x, y, z) = (x + 1, y, z + y)$. The $n^3$ points with $x = n - 1$ leave. A point with $x < n - 1$ leaves if $z + y \ge n^2$, and for each $x$ and $y$ these are $y$ values of $z$. So in all fewer than $n^3 + n \cdot \frac{n(n-1)}{2} < \frac32 n^3$ points leave for $n \ge 2$. The share is less than $\frac3n$.

All three shares tend to $0$. The height must grow faster than $n$: for $h_n = n$ the step $a$ would change a share that does not tend to $0$.
:::

::: solution exr:flr-ledrappier-patterns
By the rule each row of the square follows from the row below and from its last bit (@alg:flr-ledrappier). So the $2n - 1$ bits of the bottom row and the right column determine the pattern, and there are at most $2^{2n-1}$ patterns. The places $(i, 0)$ with $0 \le i < n$ and $(n - 1, j)$ with $1 \le j < n$ have the values $a^i$ and $a^{n-1}(1 + a)^j$. Their degrees $0, 1, \dots, 2n - 2$ are different, so no sum of some of them is $0$. By the proof of @prop:flr-ledrappier the $2n - 1$ bits are independent and fair. So each choice occurs, with the probability $2^{-(2n-1)}$.

*Entropy.* Let $Q_n = [0, n)^2$. For $m \ge 0$ let $\xi_m$ be the partition by the bits on $[-m, m]^2$. Then $\xi_m^{Q_n}$ is the partition by the patterns on a square of side $n + 2m$. Since each shift keeps $\mu$, its entropy is $(2n + 4m - 1)\log 2$. By parts 2, 3, 4 and 6 of @thm:kse-entropy-rules
$$ H(\zeta^{Q_n}) \le H(\xi_m^{Q_n}) + \sum_{u \in Q_n} H(T_u^{-1}\zeta \mid T_u^{-1}\xi_m) = (2n + 4m - 1)\log 2 + n^2 H(\zeta \mid \xi_m) . $$
We divide by $n^2$ and let $n \to \infty$. So the upper limit of $\frac{1}{n^2}H(\zeta^{Q_n})$ is at most $H(\zeta \mid \xi_m)$ for each $m$. The partitions $\xi_m$ generate the σ-algebra of $X$, so by parts 5 and 7 of the same theorem $H(\zeta \mid \xi_m) \to 0$.
:::

::: solution exr:flr-uniform
Suppose that the convergence is not uniform for some $f \in C(X)$. Then there are $\varepsilon > 0$, $n_1 < n_2 < \cdots$ and points $x_k \in X$ with
$$ \Big\lvert A_{F_{n_k}}f(x_k) - \int f \, d\mu \Big\rvert \ge \varepsilon \qquad \text{for all } k . $$
As in the proof of @thm:flr-invariant-measure there is a subsequence along which $A_{F_{n_k}}u(x_k)$ has a limit $\int u \, d\nu$ for each $u \in C(X)$, with a probability measure $\nu$. The bound @eq:flr-almost-invariant holds at each point, so $\nu$ is invariant. Hence $\nu = \mu$. But for $u = f$ the limit differs from $\int f \, d\mu$ by at least $\varepsilon$. This is a contradiction.
:::

::: solution exr:flr-lindenstrauss
*1. On the group.* Let $a : \Gamma \to [0, \infty)$ be $0$ outside a finite set, $\lambda > 0$ and $R \ge 1$. Let $E$ be the set of the $v \in \Gamma$ for which some $n \le R$ satisfies $\sum_{u \in F_nv} a(u) > \lambda \lvert F_n \rvert$. For each $v \in E$ choose such an $n = n(v)$. The set $F_{n(v)}v$ meets the finite set where $a \ne 0$, so $E$ is finite. We choose sets $F_{n(v)}v$ one after the other, always one with the largest $n(v)$ among those that do not meet the sets chosen before. This gives disjoint sets $F_{n_1}v_1, \dots, F_{n_k}v_k$.

For $v \in E$ the set $F_{n(v)}v$ meets some $F_{n_i}v_i$ with $n_i \ge n(v)$. So $gv = g'v_i$ with $g \in F_{n(v)} \subseteq F_{n_i}$ and $g' \in F_{n_i}$, and $v \in F_{n_i}^{-1}F_{n_i}v_i$. Hence
$$ \lvert E \rvert \le \sum_{i=1}^{k} \lvert F_{n_i}^{-1}F_{n_i} \rvert \le C \sum_{i=1}^{k} \lvert F_{n_i} \rvert \le \frac C\lambda \sum_{i=1}^{k} \; \sum_{u \in F_{n_i}v_i} a(u) \le \frac C\lambda \sum_{u} a(u) . $$

*From the group to the system.* Let $f \ge 0$, and let $E_R$ be the set of the $x$ with $A_{F_n}f(x) > \lambda$ for some $n \le R$. For $N \ge 1$ let $D_N = F_N \cup F_RF_N$. Fix $x$, and let $a(u) = f(T_ux)$ for $u \in D_N$ and $a(u) = 0$ for all other $u$. Let $v \in F_N$ with $T_vx \in E_R$. Then for some $n \le R$ the sum of $f(T_{gv}x)$ over $g \in F_n$ is larger than $\lambda \lvert F_n \rvert$. This is the sum of $a$ over $F_nv \subseteq F_RF_N$, so $v \in E$. We integrate the bound for $\lvert E \rvert$ over $x$ and get
$$ \lvert F_N \rvert \, \mu(E_R) \le \frac C\lambda \lvert D_N \rvert \, \lVert f \rVert_1 . $$
Now $\lvert D_N \rvert \le \lvert F_N \rvert + \sum_{g \in F_R} \lvert gF_N \setminus F_N \rvert$, so $\lvert D_N \rvert / \lvert F_N \rvert \to 1$ for $N \to \infty$. Then let $R \to \infty$.

*2.* Let $P$ be the conditional expectation on $\mathcal{I}_\Gamma$, and let $D$ be the span of the invariant functions of $L^2$ and of the functions $V_hu - u$ with bounded $u$. As in the proof of @thm:flr-pointwise $D$ is dense in $L^1$. For $f = V_hu - u$ we have $\lvert A_{F_n}f \rvert \le \sup \lvert u \rvert \cdot \lvert hF_n \triangle F_n \rvert / \lvert F_n \rvert \to 0$ at each point, and $Pf = 0$. So $A_{F_n}g \to Pg$ almost everywhere for $g \in D$. For $f \in L^1$ and $\varepsilon > 0$ take $g \in D$ with $\lVert f - g \rVert_1 < \varepsilon$. Almost everywhere
$$ \limsup_{n \to \infty} \lvert A_{F_n}f - Pf \rvert \le \sup_n A_{F_n}\lvert f - g \rvert + \lvert P(f - g) \rvert . $$
By the weak bound the right side is larger than $2\lambda$ on a set of measure at most $(C + 1)\varepsilon / \lambda$. Here $\varepsilon$ is any positive number, so the left side is $0$ almost everywhere.
:::

::: solution exr:flr-intermediate
*1.* We use induction on the length of the words. For the empty word there is nothing to prove. We have $b^2(0w) = 0a^2(w)$ and $b^2(1w) = 1c^2(w)$, and in the same way for $c$ and $d$. So the four squares are the identity. Next, $bc(0w) = 0a^2(w) = 0w = d(0w)$ and $bc(1w) = 1cd(w) = 1b(w) = d(1w)$ by the hypothesis for shorter words. Also $cd(0w) = 0a(w) = b(0w)$, $cd(1w) = 1db(w) = 1c(w) = b(1w)$, and $db(0w) = 0a(w) = c(0w)$, $db(1w) = 1bc(w) = 1d(w) = c(1w)$. The inverses give $cb = d$, $dc = b$, $bd = c$.

An element is in $H$ exactly if its words have an even number of letters $a$. So $H$ is generated by $b, c, d$ and $aba, aca, ada$. We find
$$ b \mapsto (a, c) , \quad c \mapsto (a, d) , \quad d \mapsto (1, b) , \quad aba \mapsto (c, a) , \quad aca \mapsto (d, a) , \quad ada \mapsto (b, 1) . $$
So $g_0$ and $g_1$ are in $G$. The map is a homomorphism, since $gh(0w) = 0g_0(h_0(w))$. It is injective, since $g_0$ and $g_1$ determine $g$.

*2.* Write $\lvert a \rvert$ for the weight of $a$, and so on. From $\eta^3 + \eta^2 + \eta = 2$ we get
$$ \eta(\lvert a \rvert + \lvert b \rvert) = \lvert a \rvert + \lvert c \rvert , \qquad \eta(\lvert a \rvert + \lvert c \rvert) = \lvert a \rvert + \lvert d \rvert , \qquad \eta(\lvert a \rvert + \lvert d \rvert) = \lvert b \rvert . $$
For example $\lvert a \rvert + \lvert c \rvert = 2 - \eta^3 - \eta^2 = \eta$. All weights are positive, and $\lvert b \rvert = \lvert c \rvert + \lvert d \rvert$ is the largest of $\lvert b \rvert, \lvert c \rvert, \lvert d \rvert$. So each of the three is at most the sum of the other two.

Take a word of the least weight for $g$, and among these words one with the fewest letters. Two neighbors are never equal, since we could cancel them. They are never two different letters of $b, c, d$, since the third letter has no larger weight than the two together. So letters $a$ alternate with letters $x_1, \dots, x_m$ from $b, c, d$, and there are at least $m - 1$ letters $a$. Let $g \in H$. By the pairs of part 1 and the three equations for the weights, each $x_i$ gives to $g_0$ and $g_1$ together letters of the weight $\eta(\lvert a \rvert + \lvert x_i \rvert)$. So
$$ \lVert g_0 \rVert + \lVert g_1 \rVert \le \eta \sum_{i=1}^{m} (\lvert a \rvert + \lvert x_i \rvert) \le \eta(\lVert g \rVert + \lvert a \rvert) . $$

Let $V(n)$ be the number of the $g \in G$ with $\lVert g \rVert \le n$. All weights are at most $1$, so $\lvert B_n \rvert \le V(n)$. For each $g \in G$ one of $g$ and $ag$ is in $H$. If $\lVert g \rVert \le n$, this element has at most the weight $n + \lvert a \rvert$, so its pair satisfies $\lVert g_0 \rVert + \lVert g_1 \rVert \le \eta(n + 2\lvert a \rvert) \le \eta n + 1$. For the last step note $0.8 < \eta < 0.82$, so $2\eta\lvert a \rvert < 2 \cdot 0.82 \cdot 0.49 < 1$. The pair determines the element. We sort the pairs by the integer part $i$ of $\lVert g_0 \rVert$ and get
$$ V(n) \le 2 \sum_{0 \le i \le \eta n + 1} V(i + 1) \, V(\eta n + 1 - i) . $$
Let $\lambda = \limsup_n V(n)^{1/n}$. It is finite, since each letter has a positive weight, and $\lambda \ge 1$. For $c > \lambda$ there is a $K$ with $V(r) \le K c^r$ for all real $r \ge 0$. So $V(n) \le 2(\eta n + 2) K^2 c^{\eta n + 2}$, and therefore $\lambda \le c^\eta$. This holds for each $c > \lambda$, so $\lambda \le \lambda^\eta$. Since $\eta < 1$ and $\lambda \ge 1$, we get $\lambda = 1$. So $\lvert B_n \rvert$ grows more slowly than each exponential.

*3. The group is infinite.* The element $a$ is not in $H$, so $H$ is a proper subgroup. By the pairs of part 1 the values $g_1$ for $g = b, c, d, aba$ are $c, d, b, a$. So $g \mapsto g_1$ maps $H$ onto $G$. This is impossible for a finite $G$.

*The subgroup $N$.* In $G / N$ we have $b = 1$ and so $c = d$. The quotient is generated by $a$ and $d$ with $a^2 = d^2 = 1$. The element $(ad)^2 = (ada)d$ has the pair $(b, b)$, so $(ad)^4 = 1$. A group with two such generators has at most $8$ elements.

The element $d$ has the pair $(1, b)$. For $g \in G$ take $h \in H$ with $h_1 = g$. Then $hdh^{-1}$ has the pair $(1, gbg^{-1})$. The elements $gbg^{-1}$ generate $N$, so the image of $H$ contains $\{1\} \times N$. We conjugate by $a$, which exchanges the two coordinates. So the image contains $N \times \{1\}$, and hence $N \times N$.

*The growth.* Let $\gamma(n) = \lvert B_n \rvert$ and $\beta(n) = \lvert B_n \cap N \rvert$. Each coset of $N$ has an element of a length at most some $q$, so $\gamma(n) \le 8\beta(n + q)$. The subgroup $M = N \times N$ has a finite index in $G \times G$. Let $r_1, \dots, r_k$ be elements of the sets $Mg$, one from each, with $1$ for $M$. Write an element of $M$ as a product $s_1 \cdots s_l$ of generators $(s, 1)$ and $(1, s)$ of $G \times G$. Let $\rho_i$ be the chosen element in $Ms_1 \cdots s_i$. Then the product is $\prod_i \rho_{i-1}s_i\rho_i^{-1}$ with $\rho_0 = \rho_l = 1$, and each factor belongs to a finite subset of $M$. Each element of this subset is the pair of an element of $H$ of a length at most some $Q \ge 1$.

A pair in $M$ whose two parts have at most the length $n$ is such a product with $l \le 2n$. So it is the pair of an element of $H$ with a length of at most $2nQ$, and $\gamma(2nQ) \ge \beta(n)^2$. With $n = 2m$ and $m \ge q$ this gives
$$ \gamma(4Qm) \ge \beta(2m)^2 \ge \frac{\gamma(2m - q)^2}{64} \ge \frac{\gamma(m)^2}{64} . $$
Since $G$ is infinite, there is an $m_0 \ge q$ with $\gamma(m_0) \ge 128$. By induction $\gamma\big( (4Q)^k m_0 \big) \ge 64 \cdot 2^{2^k}$ for all $k \ge 0$. The radius $(4Q)^k m_0$ grows only like a power of $2^k$. So $\gamma(n) \ge 2^{c n^\alpha}$ for all large $n$, with some $c > 0$ and $\alpha = \log 2 / \log(4Q)$. This is larger than each power of $n$.
:::

::: solution exr:flr-shares
The program for @alg:flr-ball-growth gives these numbers. In each ball the three elements $t$, $t^{-1}$ and $a$ give the same share.

| $n$ | $\lvert B_n \rvert$ | share | | $n$ | $\lvert B_n \rvert$ | share | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $2$ | | $7$ | $278$ | $\frac{78}{139}$ | $0.5612$ |
| $1$ | $4$ | $1$ | | $8$ | $490$ | $\frac{134}{245}$ | $0.5469$ |
| $2$ | $10$ | $\frac45$ | $0.8000$ | $9$ | $850$ | $\frac{226}{425}$ | $0.5318$ |
| $3$ | $22$ | $\frac{8}{11}$ | $0.7273$ | $10$ | $1457$ | $\frac{762}{1457}$ | $0.5230$ |
| $4$ | $44$ | $\frac{7}{11}$ | $0.6364$ | $11$ | $2474$ | $\frac{636}{1237}$ | $0.5141$ |
| $5$ | $84$ | $\frac{13}{21}$ | $0.6190$ | $12$ | $4167$ | $\frac{2114}{4167}$ | $0.5073$ |
| $6$ | $155$ | $\frac{18}{31}$ | $0.5806$ | | | | |

The share goes down slowly. By @exr:flr-lamplighter not all three shares can tend to $0$, and since they agree here, we expect a positive limit. The table does not prove this.
:::

::: solution exr:flr-lean
```lean
import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Tactic

open scoped symmDiff

theorem share_interval (n : ℕ) (hn : 1 ≤ n) :
    ((((Finset.Ico (0 : ℤ) n).image (· + 1)) ∆ Finset.Ico (0 : ℤ) n).card : ℚ)
      / (Finset.Ico (0 : ℤ) n).card = 2 / n := by
  have h : ((Finset.Ico (0 : ℤ) n).image (· + 1)) ∆ Finset.Ico (0 : ℤ) n
      = {0, (n : ℤ)} := by
    ext x
    simp only [Finset.mem_symmDiff, Finset.mem_image, Finset.mem_Ico,
      Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro (⟨⟨y, hy, rfl⟩, h⟩ | ⟨h, h'⟩)
      · omega
      · by_contra hx
        exact h' ⟨x - 1, by omega, by omega⟩
    · rintro (rfl | rfl)
      · exact Or.inr ⟨by omega, by rintro ⟨y, hy, h⟩; omega⟩
      · exact Or.inl ⟨⟨n - 1, by omega, by omega⟩, by omega⟩
  have h0 : (0 : ℤ) ≠ n := by omega
  rw [h, Finset.card_pair h0, Int.card_Ico]
  simp
```
The set $(F + 1) \triangle F$ is $\{0, n\}$: the point $0$ leaves and the point $n$ comes in. The code was checked with Lean 4.36.0 and Mathlib.
:::
