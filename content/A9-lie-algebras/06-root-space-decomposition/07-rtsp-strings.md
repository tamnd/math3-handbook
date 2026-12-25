---
title: Root strings
---

The last proof used the multiples of one root $\alpha$. Now we take a second root $\beta$ and walk from it in steps of $\alpha$.

## The string through a root

::: definition def:rtsp-string (Root strings)
Let $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$. The **root string** of $\beta$ along $\alpha$ is the set of the roots of the form $\beta + i\alpha$ with $i \in \mathbb{Z}$.
:::

::: lean def:rtsp-string
:::

By @thm:rtsp-dim-one no $\beta + i\alpha$ is $0$, since $\beta$ is not a multiple of $\alpha$.

::: proposition prop:rtsp-string (Strings have no gaps)
Let $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$.

1. There are integers $r, q \geq 0$ such that $\beta + i\alpha$ is a root exactly for $-r \leq i \leq q$.
2. $\beta(h_\alpha) = r - q$. In particular $\beta(h_\alpha)$ is an integer.
3. $[L_\alpha, L_\beta] = L_{\alpha + \beta}$ when $\alpha + \beta$ is a root.
:::

::: proof
Let $K$ be the sum of the spaces $L_{\beta + i\alpha}$ with $i \in \mathbb{Z}$. By @prop:rtsp-additive it is a module of $S_\alpha$ under $\operatorname{ad}$. On $L_{\beta + i\alpha}$ the element $h_\alpha$ acts by $(\beta + i\alpha)(h_\alpha) = \beta(h_\alpha) + 2i$. None of the functions $\beta + i\alpha$ is $0$. So each nonzero summand is a root space, and has dimension $1$ (@thm:rtsp-dim-one). So the eigenvalues of $h_\alpha$ on $K$ have multiplicity $1$. They are integers of the same parity. So at most one of the numbers $0$ and $1$ is an eigenvalue. By @cor:sltw-count the sum of the multiplicities of $0$ and $1$ is the number of irreducible summands of $K$, so this number is at most $1$. Since $K \neq 0$, $K$ is irreducible, and $K \cong V(m)$ for some $m \geq 0$.

1. The eigenvalues of $h_\alpha$ on $V(m)$ are all the numbers $m, m - 2, \dots, -m$. So the $i$ for which $\beta + i\alpha$ is a root form an interval $-r \leq i \leq q$ without gaps. It contains $i = 0$, so $r, q \geq 0$.

2. The largest eigenvalue is $\beta(h_\alpha) + 2q = m$, and the smallest is $\beta(h_\alpha) - 2r = -m$. The sum of the two equations is $2\beta(h_\alpha) + 2q - 2r = 0$.

3. Take an eigenvalue of $h$ on $V(m)$ other than $m$. By @eq:sltw-action the element $e$ maps its eigenspace onto the eigenspace of the next larger eigenvalue, since the factor there is not $0$. If $\alpha + \beta$ is a root, then the eigenvalue of $L_\beta$ is not the largest. So $\operatorname{ad} e_\alpha$ maps $L_\beta$ onto $L_{\alpha + \beta}$.
:::

::: lean prop:rtsp-string
:::

The number of roots in the string is $r + q + 1 = m + 1$. For $\mathfrak{sl}_3$ with $\alpha = \varepsilon_1 - \varepsilon_2$ and $\beta = \varepsilon_2 - \varepsilon_3$, the string is $\beta, \alpha + \beta$. So $r = 0$, $q = 1$ and $\beta(h_\alpha) = -1$, which is the value of $h_2 - h_3$ at $\operatorname{diag}(1, -1, 0)$.

@fig:rtsp-string shows a longer string. It occurs in a Lie algebra of dimension $14$, called $G_2$. In its root picture there are two roots $\alpha_1$ and $\alpha_2$ such that the string of $\alpha_2$ along $\alpha_1$ has four roots.

::: figure fig:rtsp-string {fig=a9-rtsp-string width=0.85}
The string of $\alpha_2$ along $\alpha_1$ in $G_2$, as the module $V(3)$. Under each root stands its value at $h_{\alpha_1}$. The upper arrows are $\operatorname{ad} e_{\alpha_1}$ and the lower arrows are $\operatorname{ad} f_{\alpha_1}$.
:::

::: corollary cor:rtsp-reflection-closed (Integers and reflected roots)
Let $\alpha, \beta \in \Phi$. Then $\beta(h_\alpha) \in \mathbb{Z}$, and $\beta - \beta(h_\alpha)\alpha \in \Phi$.
:::

::: proof
For $\beta = \pm\alpha$ the number is $\pm2$, and $\beta - \beta(h_\alpha)\alpha = -\beta$ is a root. For $\beta \neq \pm\alpha$ the number is $r - q$, and $\beta - (r - q)\alpha$ is in the string, since $-r \leq q - r \leq q$.
:::

::: lean cor:rtsp-reflection-closed
:::

In the string the root $\beta + i\alpha$ goes to $\beta + (q - r - i)\alpha$. So the map $\gamma \mapsto \gamma - \gamma(h_\alpha)\alpha$ turns each string around. In $V(m)$ this is the symmetry between the eigenvalues $k$ and $-k$.

## The strings of a root in $G_2$

The roots of $G_2$ are the $12$ functions $\pm\alpha_1$, $\pm\alpha_2$, $\pm(\alpha_1 + \alpha_2)$, $\pm(2\alpha_1 + \alpha_2)$, $\pm(3\alpha_1 + \alpha_2)$, $\pm(3\alpha_1 + 2\alpha_2)$. Chapter 9 constructs the algebra. Here we use the list as data for a computation, and the program of this section computes the strings. The strings along $\alpha_1$ are the rows of @fig:rtsp-g2-strings. Their lengths are $1, 4, 4, 1$, and with the two roots $\pm\alpha_1$ this gives $10 + 2 = 12$.

::: figure fig:rtsp-g2-strings {fig=a9-rtsp-g2-strings width=0.7}
The $12$ roots of $G_2$ in rows parallel to $\alpha_1$. Four rows are strings along $\alpha_1$, with $1, 4, 4, 1$ roots. The row in the middle holds $-\alpha_1, 0, \alpha_1$. It is not a root string, since $0$ is not a root.
:::

The row in the middle is the reason for the condition $\beta \neq \pm\alpha$ in the definition. Its module is $H \oplus L_\alpha \oplus L_{-\alpha}$, where the weight $0$ has multiplicity $\dim H$. This module was the subject of the last section.

::: algorithm alg:rtsp-strings (Root strings)
Input: a finite set $\Phi$ of roots, and $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$. Output: $r$ and $q$.

1. Put $r = 0$. While $\beta - (r + 1)\alpha \in \Phi$, increase $r$ by $1$.
2. Put $q = 0$. While $\beta + (q + 1)\alpha \in \Phi$, increase $q$ by $1$.
3. Return $r$ and $q$.
:::

The loops stop since $\Phi$ is finite, and they find the whole string since it has no gaps. The output gives $\beta(h_\alpha) = r - q$ without any matrix. In the listing `phi` is the set of the roots, and `plus(alpha, s)` adds $s\alpha$.

```go file=examples/A9/roots/roots.go region=string
for phi[beta.plus(alpha, -(r+1)).key()] {
    r++
}
for phi[beta.plus(alpha, q+1).key()] {
    q++
}
return r, q
```

::: example ex:rtsp-string-matrix (Integers from strings)
In $\mathfrak{sl}_4$ let $\alpha = \varepsilon_2 - \varepsilon_3$. For $\beta = \varepsilon_1 - \varepsilon_2$, the function $\beta + \alpha = \varepsilon_1 - \varepsilon_3$ is a root, and $\beta + 2\alpha$ and $\beta - \alpha$ are not. So $r = 0$, $q = 1$ and $\beta(h_\alpha) = -1$. For $\beta = \varepsilon_1 - \varepsilon_4$, neither $\beta + \alpha$ nor $\beta - \alpha$ is a root, so $\beta(h_\alpha) = 0$. Both agree with $h_\alpha = \operatorname{diag}(0, 1, -1, 0)$.
:::

::: check chk:rtsp-strings
1. A string has the numbers $r = 2$ and $q = 1$. Which module $V(m)$ is it, and what are the values at $h_\alpha$ of its roots?
2. Let $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$ and $\beta(h_\alpha) < 0$. Show that $\alpha + \beta$ is a root.
3. In $G_2$, find the string of $\alpha_1$ along $\alpha_2$ from the list of roots, and the integer $\alpha_1(h_{\alpha_2})$.
:::
