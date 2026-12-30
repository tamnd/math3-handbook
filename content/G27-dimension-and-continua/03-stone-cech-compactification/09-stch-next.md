---
title: What comes next
---

The next chapter starts the theory of dimension, and its Section 4.4 uses this chapter.

The covering dimension of a normal space counts how many members of finite open covers must meet at a point, after a refinement. A finite open cover of $X$ is a matter of finitely many closed sets, the complements of its members. For a normal space $X$, @thm:stch-c-star says that disjoint closed sets of $X$ have disjoint closures in $\beta X$. So finite open covers of $X$ and of $\beta X$ correspond, and Chapter 4 proves that $\dim \beta X = \dim X$ for each normal space $X$ [@engelking1978, Theorem 3.1.25].

For example, $\beta \mathbb{N}$ has a base of clopen sets, the sets $\hat{A}$, so each finite open cover has a refinement by finitely many disjoint clopen sets. Thus $\beta \mathbb{N}$ has dimension $0$, as $\mathbb{N}$ has, although it has $2^{\mathfrak{c}}$ points and is not metrizable.

::: check chk:stch-next
1. Let $U$ and $V$ be open sets of a normal space $X$ with $U \cup V = X$. Why do the closures of $X \setminus U$ and of $X \setminus V$ in $\beta X$ not meet?
:::
