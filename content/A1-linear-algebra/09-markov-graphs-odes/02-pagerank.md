---
title: Ranking web pages
---

A search engine finds thousands of pages for a query, and it must decide which ones to show first. In 1998 Sergey Brin and Lawrence Page proposed to rank the pages by the links between them [@brin1998]. A link from page $j$ to page $i$ is a vote of $j$ for $i$. But a vote from an important page should count more than a vote from an unknown one. So the rank of a page depends on the ranks of the pages that link to it, and the ranks are defined by a system of equations. This section shows that the system asks for the steady state of a Markov chain, and that the power method finds it.

## The link matrix

Number the pages $1, \dots, n$, and let page $j$ have $d_j$ links to other pages. Page $j$ shares its rank equally among the pages it links to. The ranks $r_1, \dots, r_n$ should then satisfy
$$ r_i = \sum_{j \text{ links to } i} \frac{r_j}{d_j} \qquad \text{for each } i . $$
In matrix form this is $\mathbf{r} = M\mathbf{r}$, where the [link matrix]{.idx} $M$ has the entry $m_{ij} = 1/d_j$ if page $j$ links to page $i$, and 0 if not. Column $j$ of $M$ has $d_j$ entries $1/d_j$, so it adds up to 1. If each page has at least one link, $M$ is a stochastic matrix, and a vector of ranks with sum 1 is a steady state of $M$.

The chain of $M$ has a picture. A [random surfer]{.idx} starts on some page and, at each step, follows one of the links of the page at random. Entry $i$ of $M^k\mathbf{x}_0$ is the probability that the surfer is on page $i$ after $k$ clicks. The steady state gives the share of time that a surfer who clicks for a long time spends on each page.

::: example ex:mk-four-pages (A web of four pages)
Page 1 links to the pages 2 and 3, page 2 links to page 3, page 3 links to page 1, and page 4 links to the pages 1 and 3. Then
$$ M = \begin{bmatrix} 0 & 0 & 1 & \tfrac12 \\ \tfrac12 & 0 & 0 & 0 \\ \tfrac12 & 1 & 0 & \tfrac12 \\ 0 & 0 & 0 & 0 \end{bmatrix} . $$
The equations $M\mathbf{r} = \mathbf{r}$ read $r_4 = 0$, $r_2 = r_1/2$, $r_1 = r_3 + r_4/2$ and $r_3 = r_1/2 + r_2 + r_4/2$. So $r_4 = 0$, $r_3 = r_1$, and $\mathbf{r} = (0.4, 0.2, 0.4, 0)$. Pages 1 and 3 tie for first place, and page 4, to which no page links, gets nothing.
:::

The link matrix of a real web has three faults. First, a page with no links gives a zero column, and $M$ is not stochastic. Second, a group of pages that link only among themselves traps the surfer, and the other pages get rank 0, as page 4 did. If the web has two such groups, the steady state is not unique, as for the identity in @ex:mk-non-convergent. Third, the surfer can run around a cycle, and then $M^k\mathbf{x}_0$ need not converge. Brin and Page cured all three faults with one change.

## Damping

At each step the surfer follows a random link with the probability $\alpha$, and jumps to a page chosen at random among all $n$ pages with the probability $1 - \alpha$. Brin and Page took $\alpha = 0.85$. On a page with no links the surfer always jumps, so we first replace each zero column of $M$ by the column $\mathbf{1}/n$. Then $M$ is stochastic, and the chain of the surfer has the matrix
$$ G = \alpha M + \frac{1 - \alpha}{n} J , $$ {#eq:mk-google}
where $J = \mathbf{1}\mathbf{1}^{\mathsf T}$ is the $n \times n$ matrix of 1s. The number $\alpha$ is the [damping factor]{.idx}. The **PageRank** of the web is the steady state of $G$.

Each column of $G$ is $\alpha$ times a probability vector plus $(1 - \alpha)$ times the probability vector $\mathbf{1}/n$, so $G$ is stochastic, and each entry of $G$ is at least $(1 - \alpha)/n > 0$. By @thm:perron-positive, $G$ has exactly one steady state $\mathbf{r}$, its entries are all positive, and the chain of $G$ converges to $\mathbf{r}$ from each start. The damping cures the three faults at once. It also controls the speed.

::: proposition prop:mk-pagerank-rate (The second eigenvalue of $G$)
Let $M$ be a stochastic matrix, $0 \le \alpha < 1$, and $G$ as in @eq:mk-google. Each eigenvalue $\lambda \ne 1$ of $G$ has $|\lambda| \le \alpha$.
:::

::: proof
Let $G\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \ne \mathbf{0}$ and $\lambda \ne 1$. Since $\mathbf{1}^{\mathsf T}G = \mathbf{1}^{\mathsf T}$, we get $\lambda\,\mathbf{1}^{\mathsf T}\mathbf{v} = \mathbf{1}^{\mathsf T}G\mathbf{v} = \mathbf{1}^{\mathsf T}\mathbf{v}$, and so $\mathbf{1}^{\mathsf T}\mathbf{v} = 0$. Then $J\mathbf{v} = \mathbf{1}(\mathbf{1}^{\mathsf T}\mathbf{v}) = \mathbf{0}$, and $\lambda\mathbf{v} = G\mathbf{v} = \alpha M\mathbf{v}$. If $\lambda = 0$ there is nothing to prove. If not, then $\alpha \ne 0$, and $\mathbf{v}$ is an eigenvector of $M$ for the eigenvalue $\lambda/\alpha$. By @thm:stochastic-eigenvalue, $|\lambda/\alpha| \le 1$.
:::

::: lean prop:mk-pagerank-rate
:::

By @eq:mk-expansion the power method on $G$ gains at least a factor $\alpha$ at each step, whatever the web is. With $\alpha = 0.85$, fifty steps reduce the error by $0.85^{50} \approx 3 \cdot 10^{-4}$, and 142 steps by $10^{-10}$. This holds for a web of eight pages and for a web of billions.

::: example ex:mk-four-damped (The four pages with damping)
For the web of @ex:mk-four-pages and $\alpha = 0.85$, each entry of $G$ is $0.85\,m_{ij} + 0.0375$. The power method from $\mathbf{1}/4$ gives
$$ \mathbf{r} = (0.3797,\ 0.1989,\ 0.3839,\ 0.0375) . $$
Page 4 now has the rank $0.0375 = 0.15/4$: no page links to it, so the surfer reaches it only by a jump. Page 3 now ranks a little above page 1, because it collects the links of three pages.
:::

## The algorithm

::: algorithm alg:pagerank (PageRank)
1. build $G$ from the links: each entry is $(1 - \alpha)/n$; add $\alpha/d_j$ in column $j$ for each link of page $j$, or $\alpha/n$ in each place of column $j$ if page $j$ has no links
2. start with $\mathbf{x} = \mathbf{1}/n$
3. iterate the chain $\mathbf{x} \gets G\mathbf{x}$ by @alg:markov-iterate until two steps agree
:::

```go file=examples/A1/markov/pagerank.go region=matrix
g := make(Matrix, n)
for i := range g {
    g[i] = make([]float64, n)
}
for j := range n {
    for i := range n {
        g[i][j] = (1 - alpha) / float64(n) // the jump to a random page
    }
    if len(links[j]) == 0 { // a page with no links: jump anywhere
        for i := range n {
            g[i][j] += alpha / float64(n)
        }
        continue
    }
    for _, i := range links[j] {
        g[i][j] += alpha / float64(len(links[j]))
    }
}
return g
```

```go file=examples/A1/markov/pagerank.go region=power
n := len(g)
x := make([]float64, n)
for i := range x {
    x[i] = 1 / float64(n) // start with the uniform vector
}
return Iterate(g, x, tol, max) // the entries stay positive and add up to 1
```

@fig:pagerank-web shows a web of eight pages and its ranks. @fig:pagerank-convergence measures the speed of the method for three damping factors. For this web the second eigenvalue of $G$ has the size $\alpha$ exactly, because the pages 5 to 8 link only among themselves and the surfer among them alternates between page 5 and the others. So the bound of @prop:mk-pagerank-rate is sharp.

::: figure fig:pagerank-web {fig=a1-pagerank-web width=0.75}
A web of eight pages. Each arrow is a link, and the area of each disc is proportional to the PageRank of its page for $\alpha = 0.85$. The pages 5 to 8 link only among themselves; page 5 collects the links of the pages 4, 6, 7 and 8 and has the largest rank, 0.31.
:::

::: figure fig:pagerank-convergence {fig=a1-pagerank-convergence width=0.7}
The error $\sum_i |x_i - r_i|$ of the power method on the matrix $G$ of the web of @fig:pagerank-web, on a scale of powers of 10, for the damping factors 0.85, 0.95 and 0.99. Each line falls with the slope $\log_{10} \alpha$: after 100 steps the error is below $10^{-7}$ for $\alpha = 0.85$, but still about $0.1$ for $\alpha = 0.99$.
:::

A real web has billions of pages, and $G$ has no zero entries, so no computer stores it. But the product $G\mathbf{x}$ does not need $G$. For a probability vector $\mathbf{x}$ we have $J\mathbf{x} = \mathbf{1}$, so
$$ G\mathbf{x} = \alpha M\mathbf{x} + \frac{1 - \alpha}{n}\mathbf{1} . $$
The matrix $M$ has one entry for each link, and the product $M\mathbf{x}$ costs one multiplication for each link. The pages with no links add the same amount to each entry, and a program adds it in one pass.

::: pitfall pit:mk-damping (A larger $\alpha$ is not better)
With $\alpha$ close to 1 the matrix $G$ is closer to the links of the web, but the method is slower, and the ranks change much when $\alpha$ changes. For the web of @fig:pagerank-web the rank of page 1 is $0.12$ for $\alpha = 0.85$ and $0.03$ for $\alpha = 0.99$. The group of the pages 5 to 8 traps nearly all the rank, as the undamped chain of @ex:mk-four-pages trapped it away from page 4.
:::

::: check chk:mk-pagerank
1. Write the link matrix $M$ of a web of three pages in which each page links to the two others. What is its PageRank, for each $\alpha$?
2. In @eq:mk-google, what is $G$ for $\alpha = 0$, and what is its steady state?
3. Why is @thm:perron-positive not enough to show that the method converges for $\alpha = 1$?
:::
