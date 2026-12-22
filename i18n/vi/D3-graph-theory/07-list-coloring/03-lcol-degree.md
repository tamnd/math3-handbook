---
title: "Danh sách dài bằng bậc"
source: content/D3-graph-theory/07-list-coloring/03-lcol-degree.md
source_hash: "405553c8"
translator: agent
reviewed_by: ""
---


Tô màu tham lam cần một danh sách kích thước $d(v) + 1$ tại mỗi đỉnh $v$. Khi nào một danh sách kích thước $d(v)$ là đủ? Định lý Brooks trả lời câu hỏi này cho các danh sách bằng nhau. Trong mục này, câu trả lời cho danh sách cũng giống như vậy, và chứng minh ngắn hơn chứng minh định lý Brooks ở Chương 5, mà nó sử dụng.

## Một đỉnh còn dư chỗ

Một đồ thị $G$ là [chọn được theo bậc]{.idx} nếu $G$ là $L$-tô màu được với mọi phép gán danh sách $L$ có $|L(v)| \ge d(v)$ với mọi $v$. Kết quả đầu tiên nói rằng chỉ cần một đỉnh có danh sách dài hơn là đủ.

::: lemma lem:lcol-slack (Một danh sách dài là đủ) {lean="none: Mathlib has no list coloring; the induction is long"}
Cho $G$ là một đồ thị liên thông, và cho $L$ là một phép gán danh sách với $|L(v)| \ge d(v)$ với mọi $v$ và $|L(r)| > d(r)$ với một đỉnh $r$ nào đó. Khi đó $G$ là $L$-tô màu được.
:::

::: proof
Sắp xếp các đỉnh theo khoảng cách tới $r$ giảm dần, sao cho $r$ đứng cuối cùng, và tô màu chúng một cách tham lam theo thứ tự này. Cho $v \ne r$. Một đường đi ngắn nhất từ $v$ tới $r$ bắt đầu bằng một láng giềng của $v$ gần $r$ hơn, và láng giềng này đứng sau $v$. Vì vậy có nhiều nhất $d(v) - 1$ láng giềng của $v$ đã có màu khi $v$ được tô, và danh sách của $v$ có một màu còn trống. Đỉnh $r$ có $d(r)$ láng giềng đã tô màu và nhiều hơn $d(r)$ màu trong danh sách của nó.
:::

Đây là chứng minh của @prop:col-brooks-nonregular trong D1, với các danh sách thay cho các màu. Trường hợp khó của định lý Brooks là một đồ thị chính quy, nơi không đỉnh nào còn dư chỗ.

## Các đồ thị chọn được theo bậc

Có hai loại đồ thị không chọn được theo bậc. Trong đồ thị đầy đủ $K_n$, các danh sách $\{1, \dots, n - 1\}$ có kích thước $d(v) = n - 1$, và $K_n$ không có cách tô màu nào bằng $n - 1$ màu. Trong một chu trình lẻ, các danh sách $\{1, 2\}$ có kích thước $d(v) = 2$, và một chu trình lẻ không 2-tô màu được. Nhắc lại từ Chương 5 rằng một cây Gallai là một đồ thị liên thông trong đó mọi khối là đồ thị đầy đủ hoặc một chu trình lẻ.

::: theorem thm:lcol-degree-choosable (Các đồ thị chọn được theo bậc) {lean="none: needs Gallai trees and list coloring; the proof is long"}
Một đồ thị liên thông là chọn được theo bậc khi và chỉ khi nó không phải là một cây Gallai. Đặc biệt, một đồ thị 2-liên thông không đầy đủ và không phải là chu trình lẻ thì chọn được theo bậc.
:::

Erdős, Rubin và Taylor đã chứng minh điều này [@erdos1979], và O. V. Borodin đã tìm ra nó một cách độc lập. Ta chứng minh câu thứ hai, cho các đồ thị 2-liên thông. Trường hợp tổng quát dán các khối lại với nhau bằng một cách chọn màu cẩn thận tại các đỉnh cắt, và các danh sách xấu trên một cây Gallai được dán từ các danh sách xấu của các khối của nó.

::: proof
Cho $G$ là đồ thị 2-liên thông, không đầy đủ và không phải là chu trình lẻ, và cho $|L(v)| \ge d(v)$ với mọi $v$. Ta có thể rút ngắn các danh sách, nên cho $|L(v)| = d(v)$ với mọi $v$.

Trước hết giả sử có một cạnh $uv$ với $L(u) \ne L(v)$. Khi đó một trong hai danh sách có một màu mà danh sách kia không có. Đặt tên hai đầu mút sao cho $\alpha \in L(u) \setminus L(v)$. Cho $u$ màu $\alpha$, và loại bỏ $\alpha$ khỏi danh sách của các láng giềng của $u$. Trong $G - u$, mỗi láng giềng $w$ của $u$ đã mất nhiều nhất một màu và đúng một cạnh, nên $|L(w) \setminus \{\alpha\}| \ge d_{G-u}(w)$. Các đỉnh khác giữ nguyên danh sách và bậc của chúng. Đỉnh $v$ không mất màu nào, vì $\alpha \notin L(v)$, nhưng nó mất cạnh $uv$. Vậy $v$ có một danh sách dài hơn bậc của nó trong $G - u$. Đồ thị $G - u$ liên thông, vì $G$ là 2-liên thông. Theo @lem:lcol-slack với $r = v$, đồ thị $G - u$ có một cách tô màu từ các danh sách mới, và cùng với $c(u) = \alpha$, đây là một $L$-tô màu của $G$.

Tiếp theo giả sử $L(u) = L(v)$ với mọi cạnh $uv$. Vì $G$ liên thông, mọi danh sách đều là một tập $S$. Khi đó $d(v) = |S|$ với mọi $v$, nên $G$ là $k$-chính quy với $k = |S|$, và một $L$-tô màu là một cách tô màu đúng bằng $k$ màu của $S$. Theo định lý Brooks (@thm:vcol-brooks), một cách tô màu như vậy tồn tại, vì $G$ liên thông, không đầy đủ và không phải là chu trình lẻ.
:::

Chứng minh tách theo các danh sách. Các danh sách khác nhau dọc theo một cạnh nào đó cho một đỉnh còn dư chỗ. Các danh sách trùng nhau ở mọi nơi là một bảng màu duy nhất, và định lý Brooks đảm nhận phần còn lại. Dạng danh sách của định lý Brooks suy ra từ định lý này.

::: corollary cor:lcol-list-brooks (Định lý Brooks cho danh sách) {lean="none: rests on thm:lcol-degree-choosable"}
Cho $G$ là một đồ thị liên thông không đầy đủ và không phải là chu trình lẻ. Khi đó $\operatorname{ch}(G) \le \Delta(G)$.
:::

::: proof
Cho mọi danh sách có kích thước $\Delta = \Delta(G) \ge d(v)$. Nếu có một đỉnh với $d(v) < \Delta$, thì @lem:lcol-slack cho một cách tô màu. Vậy cho $G$ là $\Delta$-chính quy. Theo @thm:lcol-degree-choosable, chỉ cần chỉ ra rằng $G$ không phải là một cây Gallai. Giả sử nó là một cây Gallai, có ít nhất hai khối. Một khối lá $B$ chứa một đỉnh cắt $z$. Các đỉnh khác của $B$ có mọi láng giềng nằm trong $B$, còn $z$ có cả láng giềng bên ngoài $B$. Nếu $B$ là một đồ thị đầy đủ $K_t$, các đỉnh của $B$ khác $z$ có bậc $t - 1$ và $z$ có bậc lớn hơn. Nếu $B$ là một chu trình lẻ, điều tương tự đúng với bậc 2. Cả hai trường hợp đều mâu thuẫn với tính chính quy. Vậy một cây Gallai chính quy có một khối, và khối đó là đồ thị đầy đủ hoặc một chu trình lẻ. Đồ thị $G$ không phải là cả hai.
:::

Chứng minh của hệ quả dùng định lý đầy đủ, mà ta đã phát biểu không kèm chứng minh cho các đồ thị có đỉnh cắt. Với các đồ thị 2-liên thông, chứng minh đã đầy đủ như hiện có.

::: check chk:lcol-degree
1. Hãy cho các danh sách với $|L(v)| = d(v)$ trên đường đi $P_3$ không cho phép cách tô màu nào. Vì sao điều này phù hợp với @thm:lcol-degree-choosable?
2. Trong các đồ thị $K_4$, $K_4 - e$, $C_5$ và đồ thị Petersen, đồ thị nào chọn được theo bậc?
3. Trong trường hợp thứ nhất của chứng minh @thm:lcol-degree-choosable, vì sao $G - u$ liên thông, và vì sao điều đó quan trọng?
:::
