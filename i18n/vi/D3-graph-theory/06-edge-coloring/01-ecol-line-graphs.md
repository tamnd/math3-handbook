---
title: Tô màu cạnh và đồ thị đường
source: content/D3-graph-theory/06-edge-coloring/01-ecol-line-graphs.md
source_hash: "c89f124f"
translator: agent
reviewed_by: ""
---

D1 đã định nghĩa một cách tô màu cạnh của $G$ bằng $k$ màu là một hàm từ tập cạnh vào $\{1, \dots, k\}$ trong đó hai cạnh có chung một đầu nhận hai màu khác nhau (@def:edge-coloring). Mỗi lớp màu là một cặp ghép. Chỉ số sắc $\chi'(G)$ là số $k$ nhỏ nhất để có một cách tô như vậy. Trong chương này các đồ thị là đơn, trừ @sec:ecol-multigraphs, mục cho phép cạnh bội.

## Đồ thị đường

Một cách tô màu cạnh của $G$ là một cách tô màu đỉnh của một đồ thị khác.

::: definition def:ecol-line-graph (Đồ thị đường)
Cho $G$ là một đồ thị có ít nhất một cạnh. **Đồ thị đường** $L(G)$ là đồ thị có các đỉnh là các cạnh của $G$, trong đó hai đỉnh kề nhau khi hai cạnh tương ứng có chung một đầu.
:::

::: lean def:ecol-line-graph
:::

@fig:ecol-line-graph cho đồ thị con bò và đồ thị đường của nó. Đồ thị con bò có một tam giác, và đồ thị đường của nó cũng có một tam giác. Mỗi đỉnh $v$ của $G$ cho một clique trong $L(G)$, tạo bởi $d(v)$ cạnh tại $v$. Một cạnh $uv$ của $G$ có $d(u) + d(v) - 2$ đỉnh kề trong $L(G)$, vì mỗi cạnh khác tại $u$ hoặc tại $v$ có chung một đầu với nó, và không cạnh nào có chung cả hai đầu với nó.

::: figure fig:ecol-line-graph {fig=d3-ecol-line-graph width=0.8}
Đồ thị con bò $G$ và đồ thị đường $L(G)$ của nó. Các đỉnh của $L(G)$ mang màu của các cạnh của $G$, và cách tô màu $L(G)$ là đúng vì cách tô màu cạnh của $G$ là đúng.
:::

::: theorem thm:ecol-line-chromatic (Tô màu cạnh là tô màu đồ thị đường)
Cho $G$ là một đồ thị có ít nhất một cạnh. Một hàm trên tập cạnh của $G$ là một cách tô màu cạnh của $G$ khi và chỉ khi nó là một cách tô màu đỉnh đúng của $L(G)$. Vậy $\chi'(G) = \chi(L(G))$.
:::

::: proof
Cả hai điều kiện đều nói rằng hai cạnh có chung một đầu nhận hai màu khác nhau.
:::

::: lean thm:ecol-line-chromatic
:::

Vậy các kết quả của D1 và Chương 5 về tô màu đỉnh áp dụng được cho các đồ thị đường. Kết quả đầu tiên là cận tham lam.

::: proposition prop:ecol-greedy-bound (Cận tham lam cho cạnh) {lean="none: thư viện này chỉ có cận dưới, chưa có cận trên tham lam"}
Mọi đồ thị $G$ có ít nhất một cạnh đều có $\Delta(G) \le \chi'(G) \le 2\Delta(G) - 1$.
:::

::: proof
$\Delta(G)$ cạnh tại một đỉnh có bậc lớn nhất tạo thành một clique trong $L(G)$, nên chúng cần các màu khác nhau. Với cận trên, mỗi đỉnh $uv$ của $L(G)$ có bậc $d(u) + d(v) - 2 \le 2\Delta(G) - 2$. Theo @thm:greedy-bound, tô màu tham lam $L(G)$ dùng nhiều nhất $\Delta(L(G)) + 1 \le 2\Delta(G) - 1$ màu.
:::

Cận trên này còn xa sự thật. Một clique của $L(G)$ là một tập cạnh đôi một có chung một đầu. Một tập như vậy nằm tại một đỉnh hoặc tạo thành một tam giác, như bạn chỉ ra trong @exr:ecol-line-k4. Vậy $\omega(L(G)) = \Delta(G)$ khi $\Delta(G) \ge 3$. Khi đó định lý Vizing nói rằng một đồ thị đường $H$ có $\chi(H) \le \omega(H) + 1$. Với đồ thị tổng quát, Chương 5 đã chỉ ra rằng $\chi$ có thể lớn hơn $\omega$ rất nhiều.

Đồ thị đường có $m$ đỉnh và có tới $\sum_v \binom{d(v)}{2}$ cạnh. Vậy trong chương trình ta tô màu trực tiếp các cạnh của $G$, như trong `examples/D3/edgecolor`, và chỉ dùng `LineGraph` cho các phép thử.

## Định lý Menger cho cạnh

Chương 1 đã chứng minh định lý Menger cho cạnh (@thm:kcon-menger-edge), và @exr:kcon-line-graph đã yêu cầu một chứng minh thứ hai từ dạng cho đỉnh. Đây là chứng minh đó.

::: proposition prop:ecol-menger-edge (Định lý Menger cho cạnh từ định lý Menger cho đỉnh) {lean="none: needs the line graph and Menger's theorem, and Menger's theorem is not in Mathlib"}
Cho $x$ và $y$ là hai đỉnh khác nhau của $G$. Cho $G'$ là $G$ thêm hai đỉnh mới $x'$ và $y'$ và hai cạnh mới $a = x'x$ và $b = yy'$. Khi đó:

1. một tập $F$ gồm các cạnh của $G$ gặp mọi đường đi từ $x$ đến $y$ trong $G$ khi và chỉ khi $F$ tách $a$ khỏi $b$ trong $L(G')$;
2. có $k$ đường đi rời cạnh từ $x$ đến $y$ trong $G$ khi và chỉ khi có $k$ đường đi rời trong từ $a$ đến $b$ trong $L(G')$.

Vậy @thm:kcon-menger, áp dụng cho $a$ và $b$ trong $L(G')$, cho @thm:kcon-menger-edge.
:::

::: proof
Các đỉnh $a$ và $b$ không kề nhau trong $L(G')$, vì $x \ne y$. Một đường đi $x = w_0, w_1, \dots, w_r = y$ trong $G$ với các cạnh $e_i = w_{i-1} w_i$ cho đường đi $a, e_1, \dots, e_r, b$ trong $L(G')$, vì hai cạnh liên tiếp có chung một đầu. Ngược lại, cho $a, f_1, \dots, f_s, b$ là một đường đi trong $L(G')$. Khi đó $f_1$ chứa $x$, $f_s$ chứa $y$, và hai cạnh liên tiếp có chung một đầu. Vậy các cạnh $f_1, \dots, f_s$ tạo thành một đồ thị con liên thông của $G$ chứa $x$ và $y$, và đồ thị con này chứa một đường đi từ $x$ đến $y$.

Phần 1 suy ra từ đó: một đường đi từ $x$ đến $y$ tránh $F$ cho một đường đi từ $a$ đến $b$ tránh $F$, và ngược lại. Với phần 2, các đường đi rời cạnh trong $G$ cho các đường đi trong $L(G')$ với các tập đỉnh trong rời nhau. Ngược lại, các đường đi rời trong trong $L(G')$ dùng các tập cạnh rời nhau của $G$, và các đường đi trong $G$ mà chúng chứa là rời cạnh. Một tập tách của $L(G')$ không chứa $a$ hay $b$, nên nó là một tập cạnh của $G$. Theo phần 1, kích thước nhỏ nhất của một tập như vậy là số cạnh ít nhất tách $x$ khỏi $y$. Theo phần 2 của @thm:kcon-menger nó bằng số lớn nhất các đường đi rời cạnh từ $x$ đến $y$.
:::

::: check chk:ecol-line-graphs
1. Vẽ $L(K_{1,4})$ và $L(P_5)$, trong đó $P_5$ là đường đi có năm đỉnh.
2. Một đồ thị có các bậc $3, 3, 2, 2, 2$ và sáu cạnh. Đồ thị đường của nó có bao nhiêu cạnh?
3. Vì sao $L(G')$ trong @prop:ecol-menger-edge cần các cạnh mới $a$ và $b$, thay vì các cạnh tại $x$ và $y$?
:::
