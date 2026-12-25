---
title: Đa đồ thị
source: content/D3-graph-theory/06-edge-coloring/05-ecol-multigraphs.md
source_hash: "1f6a5607"
translator: agent
reviewed_by: ""
---

Trong một [[multigraph|đa đồ thị]], hai đỉnh có thể được nối bởi nhiều cạnh. Ta không cho phép khuyên, vì một khuyên không thể nhận một màu khác với màu của chính nó. Tô màu cạnh được định nghĩa như trước: các cạnh có chung một đầu nhận các màu khác nhau, và các cạnh song song có chung cả hai đầu. Cận dưới $\chi'(G) \ge \Delta(G)$ vẫn đúng, và định lý Kőnig cũng vậy, vì chứng minh của nó chỉ dùng các màu tại mỗi đỉnh. Định lý Vizing thì không còn đúng.

## Tam giác Shannon

@fig:ecol-shannon cho ba đỉnh, với hai cạnh song song giữa mỗi cặp. Mỗi đỉnh có bậc 4, và hai cạnh bất kỳ trong sáu cạnh đều có chung một đầu. Vậy cả sáu cạnh cần các màu khác nhau, và $\chi' = 6 = 3\Delta/2$.

::: figure fig:ecol-shannon {fig=d3-ecol-shannon width=0.36}
Tam giác Shannon với $\Delta = 4$. Hai cạnh bất kỳ trong sáu cạnh đều có chung một đầu, nên cách tô màu cần sáu màu, ở đây đánh số từ 1 đến 6.
:::

Tổng quát, tam giác Shannon với bậc lớn nhất $\Delta$ có $\lfloor \Delta/2 \rfloor$, $\lfloor \Delta/2 \rfloor$ và $\lceil \Delta/2 \rceil$ cạnh giữa ba cặp đỉnh. Các bậc của nó nhiều nhất là $\Delta$, và nó có $\lfloor 3\Delta/2 \rfloor$ cạnh, đôi một có chung một đầu. Năm 1949, C. E. Shannon chứng minh rằng không đa đồ thị nào cần nhiều màu hơn [@shannon1949]. Câu hỏi của ông đến từ việc tô màu các dây dẫn của một mạng điện.

::: theorem thm:ecol-shannon (Định lý Shannon) {lean="none: Mathlib has no edge colorings of multigraphs; the proof is long"}
Mọi đa đồ thị $G$ không có khuyên đều có $\chi'(G) \le \lfloor 3\Delta(G)/2 \rfloor$.
:::

::: proof
Cho $\Delta = \Delta(G)$ và $k = \lfloor 3\Delta/2 \rfloor$. Quy nạp theo số cạnh. Cho $e = uv$ là một cạnh. Theo giả thiết quy nạp, $G - e$ có một cách tô màu cạnh bằng $k$ màu; nó có bậc lớn nhất nhiều nhất là $\Delta$. Viết $F(x)$ cho tập các màu tự do tại $x$ trong cách tô này. Các đỉnh $u$ và $v$ có nhiều nhất $\Delta - 1$ cạnh đã tô, và mọi đỉnh khác có nhiều nhất $\Delta$. Vậy
$$ |F(u)| \ge k - \Delta + 1, \quad |F(v)| \ge k - \Delta + 1, \quad |F(x)| \ge k - \Delta \text{ for all } x . $$ {#eq:ecol-shannon-free}
Nếu một màu tự do tại $u$ và tại $v$, tô $e$ bằng màu đó. Vậy giả sử $F(u) \cap F(v) = \emptyset$. Chọn $\alpha \in F(u)$ và $\beta \in F(v)$. Màu $\beta$ không tự do tại $u$, nên $u$ có một cạnh $uw$ màu $\beta$. Khi đó $w \ne v$, vì $\beta$ tự do tại $v$.

Thứ nhất, $F(w) \cap F(u) = \emptyset$. Nếu không, tô $uw$ bằng một màu $\gamma$ tự do tại $u$ và tại $w$. Khi đó $\beta$ tự do tại $u$ và tại $v$, và $e$ nhận màu $\beta$.

Thứ hai, $F(w) \cap F(v) = \emptyset$. Giả sử $\gamma$ tự do tại $w$ và tại $v$. Màu $\alpha$ không tự do tại $w$ theo khẳng định thứ nhất, nên tồn tại đường đi $\alpha\gamma$ $P$ từ $w$. Hai đầu của nó là $w$ và một đỉnh khác. Nếu $u$ không phải một đầu của $P$, thì $u$ không nằm trên $P$, vì $\alpha$ tự do tại $u$. Đổi chỗ $\alpha$ và $\gamma$ trên $P$. Khi đó $\alpha$ tự do tại $w$ và vẫn tự do tại $u$. Tô $uw$ bằng màu $\alpha$. Bây giờ $\beta$ tự do tại $u$, và vẫn tự do tại $v$, vì $P$ không có cạnh màu $\beta$. Tô $e$ bằng màu $\beta$. Nếu $u$ là đầu kia của $P$, thì $v$ không nằm trên $P$, vì $v$ không phải một đầu và $\gamma$ tự do tại $v$. Vậy đường đi $\alpha\gamma$ từ $v$ là một đường đi khác, và nó không kết thúc tại $u$. Đổi chỗ $\alpha$ và $\gamma$ trên nó. Khi đó $\alpha$ tự do tại $u$ và tại $v$, và $e$ nhận màu $\alpha$.

Vậy $F(u)$, $F(v)$ và $F(w)$ là các tập con rời nhau của tập $k$ màu, và theo @eq:ecol-shannon-free
$$ 3k - 3\Delta + 2 \le |F(u)| + |F(v)| + |F(w)| \le k . $$
Điều này cho $2k \le 3\Delta - 2$. Nhưng $k = \lfloor 3\Delta/2 \rfloor \ge (3\Delta - 1)/2$, nên $2k \ge 3\Delta - 1$. Mâu thuẫn này cho thấy một trong các trường hợp trên xảy ra, và $e$ nhận được một màu.
:::

## Cận Vizing cho đa đồ thị

[Bội]{.idx} $\mu(G)$ của một đa đồ thị là số cạnh lớn nhất nối hai đỉnh. Vizing chứng minh một cận thứ hai trong cùng bài báo năm 1964 [@vizing1964]. Chứng minh của nó dùng quạt như trong @sec:ecol-vizing, có chú ý tới các cạnh song song.

::: theorem thm:ecol-vizing-multigraph (Định lý Vizing cho đa đồ thị) {lean="none: Mathlib has no edge colorings of multigraphs; the proof is long"}
Mọi đa đồ thị $G$ không có khuyên đều có $\chi'(G) \le \Delta(G) + \mu(G)$.
:::

Với một đồ thị đơn, $\mu = 1$ và cận này là @thm:ecol-vizing. Tam giác Shannon với $\Delta$ chẵn có $\mu = \Delta/2$, và cả hai cận đều cho $3\Delta/2$, là giá trị chính xác. Hai cận không so sánh được với nhau: cận Vizing tốt hơn khi $\mu$ nhỏ, và cận Shannon tốt hơn khi $\mu$ lớn. Cả hai đều tốt nhất có thể.

::: check chk:ecol-multigraphs
1. Vẽ tam giác Shannon với $\Delta = 5$ và tô màu các cạnh của nó bằng bảy màu.
2. Một đa đồ thị có $\Delta = 6$ và $\mu = 2$. Cận nào trong hai cận tốt hơn?
3. Vì sao chứng minh của Kőnig cho @thm:ecol-konig đúng với các đa đồ thị hai phía, trong khi quạt của @def:ecol-fan cần một đồ thị đơn?
:::
