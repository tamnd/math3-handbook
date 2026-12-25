---
title: Tập tách và độ liên thông
source: content/D3-graph-theory/01-graph-connectivity/01-kcon-separators.md
source_hash: "5df78cf5"
translator: agent
reviewed_by: ""
---

Một đồ thị $G$ là [[connected-graph|liên thông]] khi mọi hai đỉnh được nối bởi một hành trình (@def:connected). Để đo nó liên thông tốt đến mức nào, ta đếm số đỉnh hay số cạnh phải bỏ đi thì nó mới rời ra. Với một tập $S$ các đỉnh, $G - S$ là đồ thị còn lại khi bỏ đi các đỉnh của $S$ cùng mọi cạnh tại chúng. Với một tập $F$ các cạnh, $G - F$ giữ mọi đỉnh và bỏ đi các cạnh của $F$.

## Độ liên thông

::: definition def:kcon-separating-set (Tập tách)
Một tập $S \subseteq V(G)$ là một **tập tách** của $G$ khi $G - S$ có nhiều hơn một [[connected-component|thành phần liên thông]]. Với hai đỉnh $x$ và $y$ nằm ngoài $S$, tập $S$ [tách]{.idx} $x$ khỏi $y$ khi $x$ và $y$ nằm trong hai thành phần liên thông khác nhau của $G - S$.
:::

::: lean def:kcon-separating-set
:::

Một tập tách $x$ khỏi $y$ gặp mọi đường đi từ $x$ đến $y$, và điều ngược lại cũng đúng. Nếu $x$ và $y$ kề nhau, không tập đỉnh nào khác tách được chúng. Trong @fig:kcon-opening tập $\{d\}$ tách $a$ khỏi $e$, và $\{a, c\}$ tách $b$ khỏi $d$.

::: definition def:kcon-connectivity (Độ liên thông)
**Độ liên thông** $\kappa(G)$ của một đồ thị $G$ là kích thước nhỏ nhất của một tập $S \subseteq V(G)$ sao cho $G - S$ không liên thông hoặc chỉ còn một đỉnh.
:::

::: lean def:kcon-connectivity
:::

Lựa chọn thứ hai có mặt là vì các đồ thị đầy đủ. Không tập đỉnh nào làm $K_n$ mất liên thông, vì $K_n - S$ lại là một đồ thị đầy đủ, và $K_n$ chỉ còn một đỉnh khi bỏ đi $n - 1$ đỉnh. Vậy $\kappa(K_n) = n - 1$. Mọi đồ thị $G$ khác có hai đỉnh $x, y$ không kề nhau, và $V(G) \setminus \{x, y\}$ tách chúng. Vậy $\kappa(G) \le n - 2$, và $\kappa(G)$ là kích thước nhỏ nhất của một tập tách.

::: definition def:kcon-k-connected (Đồ thị k-liên thông)
Một đồ thị $G$ là một **đồ thị k-liên thông** khi nó có nhiều hơn $k$ đỉnh và $G - S$ liên thông với mọi tập $S$ gồm ít hơn $k$ đỉnh.
:::

::: lean def:kcon-k-connected
:::

Vậy $G$ là $k$-liên thông đúng khi $\kappa(G) \ge k$, và $\kappa(G)$ là số $k$ lớn nhất mà $G$ là $k$-liên thông. Một đồ thị là 2-liên thông khi nó có ít nhất ba đỉnh và không có đỉnh nào mà bỏ đi thì nó mất liên thông.

## Độ liên thông cạnh

Đường có thể hỏng cũng như thị trấn. Với một tập $X$ các đỉnh mà $\varnothing \ne X \ne V(G)$, [lát cắt cạnh]{.idx} $[X, \overline{X}]$ là tập các cạnh có một đầu trong $X$ và đầu kia trong phần bù $\overline{X} = V(G) \setminus X$. Bỏ đi $[X, \overline{X}]$ thì không còn cạnh nào giữa $X$ và $\overline{X}$, nên việc đó làm $G$ mất liên thông.

::: definition def:kcon-edge-connectivity (Độ liên thông cạnh)
**Độ liên thông cạnh** $\kappa'(G)$ của một đồ thị $G$ có ít nhất hai đỉnh là kích thước nhỏ nhất của một tập $F$ các cạnh sao cho $G - F$ không liên thông. Một đồ thị là một **đồ thị k-liên thông cạnh** khi nó có ít nhất hai đỉnh và $G - F$ liên thông với mọi tập $F$ gồm ít hơn $k$ cạnh.
:::

::: lean def:kcon-edge-connectivity
:::

Một tập $F$ nhỏ nhất làm $G$ mất liên thông là một lát cắt cạnh: nếu $X$ là tập đỉnh của một thành phần liên thông của $G - F$, thì $[X, \overline{X}] \subseteq F$, và đẳng thức xảy ra do cách chọn $F$. Một [[bridge|cầu]] là một lát cắt cạnh có kích thước 1, nên một đồ thị liên thông có ít nhất hai đỉnh là 2-liên thông cạnh đúng khi nó không có cầu.

## Bất đẳng thức Whitney

Gọi $\delta(G)$ là bậc nhỏ nhất. Các cạnh tại một đỉnh có bậc $\delta(G)$ tạo thành một lát cắt cạnh, và bỏ chúng đi thì đỉnh đó bị cô lập. Vậy $\kappa'(G) \le \delta(G)$ khi $G$ có ít nhất hai đỉnh. Một lát cắt đỉnh không lớn hơn một lát cắt cạnh, theo định lý sau đây của Whitney [@whitney1932].

::: theorem thm:kcon-whitney-inequality (Bất đẳng thức Whitney) {lean="none: thư viện này chỉ có cận trên của tính liên thông cạnh bởi bậc nhỏ nhất, chưa có cận trên của tính liên thông bởi tính liên thông cạnh"}
Mọi đồ thị $G$ có ít nhất hai đỉnh đều thỏa
$$ \kappa(G) \le \kappa'(G) \le \delta(G) . $$ {#eq:kcon-whitney}
:::

::: proof
Bất đẳng thức thứ hai đã được chứng minh ở trên. Với bất đẳng thức thứ nhất, gọi $[X, \overline{X}]$ là một lát cắt cạnh có kích thước $k = \kappa'(G)$. Nếu mọi đỉnh của $X$ kề với mọi đỉnh của $\overline{X}$, thì $k = a(n - a)$ với $a = \lvert X \rvert$, và $a(n - a) - (n - 1) = (a - 1)(n - a - 1) \ge 0$. Vậy $k \ge n - 1 \ge \kappa(G)$.

Trong trường hợp còn lại có $x \in X$ và $y \in \overline{X}$ không kề nhau. Dựng một tập $S$ với một đỉnh cho mỗi cạnh của lát cắt. Với một cạnh tại $x$ ta lấy đầu của nó trong $\overline{X}$, và với mọi cạnh khác ta lấy đầu của nó trong $X$. Khi đó $\lvert S \rvert \le k$. Cả $x$ lẫn $y$ đều không thuộc $S$, vì $xy$ không phải là một cạnh. Một đường đi từ $x$ đến $y$ băng qua lát cắt bằng một cạnh $uv$ với $u \in X$, và $u \in S$ nếu $u \ne x$, còn $v \in S$ nếu $u = x$. Vậy $S$ tách $x$ khỏi $y$, và $\kappa(G) \le \lvert S \rvert \le k$.
:::

Cả hai bất đẳng thức đều có thể ngặt. Trong đồ thị của @fig:kcon-whitney-strict, riêng đỉnh $v$ đã là một tập tách, nên $\kappa = 1$. Mọi lát cắt cạnh có ít nhất hai cạnh, nên $\kappa' = 2$, và $\delta = 3$.

::: figure fig:kcon-whitney-strict {fig=d3-kcon-whitney-strict width=0.8}
Hai bản sao của $K_4$ và một đỉnh $v$ có hai láng giềng trong mỗi bản sao. Bỏ đi $v$ thì đồ thị mất liên thông, nên $\kappa = 1$. Các cạnh nét đứt tạo thành một lát cắt cạnh nhỏ nhất, nên $\kappa' = 2$. Mọi đỉnh có bậc ít nhất 3, nên $\delta = 3$.
:::

## Một vài giá trị

::: example
Chu trình $C_n$ vẫn liên thông khi bỏ đi một đỉnh, và hai đỉnh không là láng giềng trên nó thì tách nó. Vậy $\kappa(C_n) = 2$, kể cả với $C_3 = K_3$, và bất đẳng thức Whitney cho $\kappa'(C_n) = 2$. Đường đi $P_n$ với $n \ge 3$ có $\kappa(P_n) = \kappa'(P_n) = 1$.
:::

::: example
Cho $G = K_{m,n}$ với $1 \le m \le n$ và $n \ge 2$, có hai phía $A$ và $B$. Nếu $S$ không chứa $a \in A$ và $b \in B$, thì $G - S$ liên thông, vì mỗi đỉnh kề với $a$ hoặc với $b$. Vậy một tập tách chứa $A$ hoặc $B$, và $A$ tách các đỉnh của $B$. Do đó $\kappa(K_{m,n}) = m$, và $\kappa'(K_{m,n}) = m$ theo @eq:kcon-whitney, vì $\delta = m$.
:::

Với [[hypercube-graph|khối lập phương]] $Q_d$ và [[petersen-graph|đồ thị Petersen]], bất đẳng thức cho $\kappa(Q_d) \le d$ và $\kappa \le 3$. Cả hai đều là đẳng thức. Mục 5 chứng minh điều này cho đồ thị Petersen, và @exr:kcon-cube chứng minh cho $Q_d$. Một máy tính có thể thử mọi tập $S$ theo thứ tự kích thước, nhưng việc đó tốn khoảng $2^n$ phép thử.

::: check chk:kcon-separators
1. Tìm $\kappa$ và $\kappa'$ của đồ thị mà hai tam giác tạo thành khi chúng chung một đỉnh.
2. Tìm $\kappa(Q_3)$ bằng cách thử các tập gồm hai đỉnh: vì sao không tập nào như vậy làm $Q_3$ mất liên thông?
3. Vì sao một đồ thị $k$-liên thông có ít nhất $k + 1$ đỉnh và ít nhất $k(k + 1)/2$ cạnh?
:::
