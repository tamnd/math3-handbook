---
title: π-systems and Dynkin systems
---

We often know a measure only on a few sets, such as the intervals, and want to show that two measures are equal on all of $\sigma(\mathcal{C})$. The family of the sets where two measures agree is closed under complements and disjoint unions, but not always under intersections. This section studies families with these closure rules, first on a set of four points, and proves the π-λ theorem, the main tool for such questions.

## A worked case

Let $X = \{1, 2, 3, 4\}$ and $\mu = \delta_1 + \delta_3$, $\nu = \delta_2 + \delta_4$. Each measure puts mass $1$ on each of the sets $\{1, 2\}$ and $\{2, 3\}$, and mass $2$ on $X$. What else follows? If two measures agree on a set $E$ and on $X$, with finite values, they agree on $E^c$, since $\mu(E^c) = \mu(X) - \mu(E)$. If they agree on disjoint sets $E$ and $F$, they agree on $E \cup F$. Starting from $\{1, 2\}$ and $\{2, 3\}$, these two rules give the family
$$ \mathcal{D}_0 = \{\emptyset, \ X, \ \{1, 2\}, \ \{3, 4\}, \ \{2, 3\}, \ \{1, 4\}\} . $$
The rules give nothing more: the only disjoint pairs in $\mathcal{D}_0$ are complements of each other, with union $X$, or contain $\emptyset$. And $\mu$ and $\nu$ do agree on all six sets. But $\mu(\{1\}) = 1$ and $\nu(\{1\}) = 0$, so they differ on $\sigma(\{1, 2\}, \{2, 3\})$, which is the whole power set, since the atoms are the four points. The family $\mathcal{D}_0$ misses the intersection $\{1, 2\} \cap \{2, 3\} = \{2\}$.

Add $\{2\}$ to the starting sets. Now the measures must also agree on $\{2\}$, and then on $\{1\} = \{1, 2\} \setminus \{2\}$, on $\{3\}$, and on $\{4\} = X \setminus \{1, 2, 3\}$, that is, on all sets. With a family closed under intersections, the two rules reach all of $\sigma$. The rest of this section proves that this always happens.

## The two kinds of families

::: definition def:salg-pi-system (π-system)
A family $\mathcal{P}$ of subsets of $X$ is a **π-system** if $A \cap B \in \mathcal{P}$ whenever $A, B \in \mathcal{P}$.
:::

::: definition def:salg-dynkin (Dynkin system)
A family $\mathcal{D}$ of subsets of $X$ is a **Dynkin system** on $X$, also called a λ-system, if

1. $X \in \mathcal{D}$;
2. $E^c \in \mathcal{D}$ whenever $E \in \mathcal{D}$;
3. $\bigcup_{n=1}^\infty E_n \in \mathcal{D}$ whenever $E_1, E_2, \dots \in \mathcal{D}$ are disjoint.
:::

The intervals $(a, b]$ of $\mathbb{R}$ with the empty set form a π-system, and so do the half-lines $(-\infty, x]$. The family $\mathcal{D}_0$ above is a Dynkin system but not a π-system. Every σ-algebra is both. A Dynkin system is closed under proper differences: if $A \subseteq B$ are in $\mathcal{D}$, then $B^c$ and $A$ are disjoint, so $B^c \cup A \in \mathcal{D}$, and $B \setminus A = (B^c \cup A)^c \in \mathcal{D}$.

::: lemma lem:salg-pi-dynkin (A Dynkin system that is a π-system)
A Dynkin system that is a π-system is a σ-algebra.
:::

::: proof
Let $\mathcal{D}$ be both, and let $E_1, E_2, \dots \in \mathcal{D}$. The sets $F_1 = E_1$ and $F_n = E_n \cap E_1^c \cap \dots \cap E_{n-1}^c$ lie in $\mathcal{D}$, by complements and intersections. They are disjoint with the same union as the $E_n$, as in the proof of @prop:salg-subadditive. So $\bigcup_n E_n = \bigcup_n F_n \in \mathcal{D}$.
:::

The intersection of Dynkin systems is a Dynkin system, by the proof of @lem:salg-intersection. So each family $\mathcal{C}$ lies in a smallest Dynkin system $d(\mathcal{C})$, the intersection of all Dynkin systems that contain it. In the worked case, $d(\{\{1, 2\}, \{2, 3\}\}) = \mathcal{D}_0$.

## The π-λ theorem

::: theorem thm:salg-pi-lambda (π-λ theorem)
Let $\mathcal{P}$ be a π-system and $\mathcal{D}$ a Dynkin system on $X$ with $\mathcal{P} \subseteq \mathcal{D}$. Then $\sigma(\mathcal{P}) \subseteq \mathcal{D}$. In particular $d(\mathcal{P}) = \sigma(\mathcal{P})$.
:::

The proof shows that $d(\mathcal{P})$ is a π-system, in two steps, as in @fig:salg-pi-lambda. Then $d(\mathcal{P})$ is a σ-algebra by @lem:salg-pi-dynkin.

::: figure fig:salg-pi-lambda {fig=n6-salg-pi-lambda width=0.95}
The families in the proof of the π-λ theorem. The π-system $\mathcal{P}$ lies in the smallest Dynkin system $d(\mathcal{P})$, which lies in every Dynkin system $\mathcal{D}$ that contains $\mathcal{P}$. Two steps show that $d(\mathcal{P})$ is closed under intersections, so it is a σ-algebra, and then it equals $\sigma(\mathcal{P})$.
:::

::: proof
Write $d = d(\mathcal{P})$.

Step 1. Fix $B \in \mathcal{P}$ and let $\mathcal{D}_B$ be the family of the sets $A$ with $A \cap B \in d$. It contains $\mathcal{P}$, since $\mathcal{P}$ is a π-system. It is a Dynkin system. First, $X \cap B = B \in d$. Next, if $A \in \mathcal{D}_B$, then $A^c \cap B = B \setminus (A \cap B)$ is a proper difference of two members of $d$, so it lies in $d$. Last, if the $A_n \in \mathcal{D}_B$ are disjoint, then $\left(\bigcup_n A_n\right) \cap B = \bigcup_n (A_n \cap B)$ is a disjoint union of members of $d$. Since $d$ is the smallest Dynkin system that contains $\mathcal{P}$, we get $d \subseteq \mathcal{D}_B$. So $A \cap B \in d$ for all $A \in d$ and $B \in \mathcal{P}$.

Step 2. Fix $A \in d$ and let $\mathcal{D}^A$ be the family of the sets $C$ with $C \cap A \in d$. By step 1 it contains $\mathcal{P}$. The argument of step 1, with $A$ in place of $B$, shows that it is a Dynkin system. So $d \subseteq \mathcal{D}^A$, that is, $C \cap A \in d$ for all $A, C \in d$.

So $d$ is a π-system, and a σ-algebra by @lem:salg-pi-dynkin. It contains $\mathcal{P}$, so $\sigma(\mathcal{P}) \subseteq d \subseteq \mathcal{D}$. Since $\sigma(\mathcal{P})$ is itself a Dynkin system that contains $\mathcal{P}$, also $d \subseteq \sigma(\mathcal{P})$.
:::

The **π-λ theorem** is used in one pattern. To show that all sets of $\sigma(\mathcal{P})$ have some property, show that the sets with the property form a Dynkin system and that the sets of a π-system $\mathcal{P}$ have it. The first part is usually easy, since complements and disjoint unions behave well under measures. The next section uses this pattern for the uniqueness of measures, and later chapters, such as Chapter 7 on products, use it again.

## Testing the rules on a finite set

On a finite set, countable disjoint unions are finite unions, and a finite union of disjoint sets can be built two sets at a time. So a family on a finite set that contains $X$ and is closed under complements is a Dynkin system when it is closed under unions of two disjoint members. It is an algebra, and so a σ-algebra, when it is closed under unions of any two members.

::: algorithm alg:salg-classify (Which closure rules a finite family obeys)
1. given a family $\mathcal{F}$ of subsets of a finite set $X$
2. for each pair $A, B$ in $\mathcal{F}$, test whether $A^c$, $A \cap B$ and $A \cup B$ are in $\mathcal{F}$
3. $\mathcal{F}$ is a π-system if all intersections pass
4. $\mathcal{F}$ is a Dynkin system if $X \in \mathcal{F}$ and all complements pass, and all unions with $A \cap B = \emptyset$ pass
5. $\mathcal{F}$ is a σ-algebra if $X \in \mathcal{F}$ and all complements and all unions pass
:::

```go file=examples/N6/sigma/sigma.go region=classify
pi, compl, disj, union := true, true, true, true
for a := range in {
    if !in[full&^a] {
        compl = false
    }
    for b := range in {
        if !in[a&b] {
            pi = false
        }
        if !in[a|b] {
            union = false
            if a&b == 0 {
                disj = false
            }
        }
    }
}
dynkin := in[full] && compl && disj
algebra := in[full] && compl && union
```

The test of the package checks that $\mathcal{D}_0$ is a Dynkin system and not a π-system, and that $\sigma(\{1, 2\}, \{2, 3\})$ has $16$ members. With $m$ members the test costs $m^2$ lookups.

::: check chk:salg-pi-lambda
1. Is the family of the intervals $[a, b]$ of $\mathbb{R}$ with $a \le b$ a π-system? Add one set to make it one.
2. Let $X = \{1, 2, 3, 4\}$. Find $d(\{\{1, 2\}, \{1, 3\}\})$, and check that it is not a σ-algebra.
3. Show that a Dynkin system that is closed under unions of two members is a σ-algebra.
:::
