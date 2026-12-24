---
title: Chia màu ngẫu nhiên
source: content/D4-probabilistic-method/01-first-moment/05-fmm-list.md
source_hash: "29f9a466"
translator: agent
reviewed_by: ""
---

Trong một phép [[list-coloring|tô màu theo danh sách]], mỗi đỉnh $v$ có danh sách $L(v)$ các màu được phép của riêng nó, và các đỉnh kề nhau nhận các màu khác nhau. [[choice-number|Số chọn]] $\operatorname{ch}(G)$ là số $k$ nhỏ nhất sao cho $G$ có một cách tô như vậy với mọi phép gán các danh sách kích thước $k$. Một đồ thị hai phía có sắc số không quá 2, nhưng D3 đã chỉ ra rằng số chọn của nó có thể lớn (@thm:lcol-bipartite-not-choosable). Mục này tìm $\operatorname{ch}(K_{n,n})$ sai khác một thừa số $1 + o(1)$.

## Cận trên

Trong $K_{n,n}$, mọi đỉnh bên trái kề với mọi đỉnh bên phải. Vậy một cách tô là đúng khi và chỉ khi không màu nào được dùng ở cả hai phía. Điều này gợi ý rằng trước hết ta quyết định những màu nào có thể sang trái và những màu nào có thể sang phải.

::: theorem thm:fmm-list-knn (Erdős, Rubin và Taylor) {lean="none: list colorings are not in Mathlib, and the proof needs a random split of the colors"}
Cho $k \ge 1$ và $n < 2^{k-1}$. Khi đó $K_{n,n}$ là [[k-choosable-graph|k-chọn được]]. Do đó $\operatorname{ch}(K_{n,n}) \le \log_2 n + 2$ với mọi $n \ge 1$.
:::

::: proof
Cho $L$ gán cho mỗi đỉnh một danh sách ít nhất $k$ màu. Thu nhỏ các danh sách chỉ làm cho việc tìm một cách tô khó hơn, nên ta có thể giả sử mọi danh sách có đúng $k$ màu. Gửi mỗi màu trong hợp của các danh sách sang trái hoặc sang phải bằng một đồng xu cân đối, một cách độc lập. Gọi một đỉnh bên trái là xấu nếu không màu nào trong danh sách của nó sang trái, và một đỉnh bên phải là xấu nếu không màu nào trong danh sách của nó sang phải. Mỗi đỉnh là xấu với xác suất $2^{-k}$. Cho $X$ là số đỉnh xấu. Theo @eq:fmm-mean-count,
$$
\mathbb{E} X = 2n \, 2^{-k} < 1.
$$
Theo @eq:fmm-first-moment, có một cách chia không có đỉnh xấu nào. Cho mỗi đỉnh bên trái một màu trong danh sách của nó đã sang trái, và mỗi đỉnh bên phải một màu trong danh sách của nó đã sang phải. Hai đỉnh kề nhau nằm ở hai phía khác nhau, nên màu của chúng khác nhau. Đây là một $L$-tô màu đúng.

Với khẳng định thứ hai, cho $k = \lfloor \log_2 n \rfloor + 2$. Khi đó $2^{k-1} = 2 \cdot 2^{\lfloor \log_2 n \rfloor} > n$, nên $\operatorname{ch}(K_{n,n}) \le k \le \log_2 n + 2$.
:::

Chứng minh cho một thuật toán ngẫu nhiên nhanh: rút các cách chia cho đến khi có một cách dùng được. Mỗi lần rút dùng được với xác suất ít nhất $1 - 2n 2^{-k}$. Hàm `Split` của gói `examples/D4/propertyb` làm việc này.

@fig:fmm-list cho thấy một trường hợp ở ngay biên của định lý. Với $K_{4,4}$ và các danh sách 3 màu, số đỉnh xấu trung bình là $8/8 = 1$, nên chứng minh không cho gì. Dù vậy, 19 trong 64 cách chia sáu màu không có đỉnh xấu nào.

::: figure fig:fmm-list {fig=d4-fmm-list width=0.95}
Một cách chia màu ngẫu nhiên cho $K_{4,4}$, với các danh sách 3 màu lấy từ $\{0, \dots, 5\}$. (a) Các danh sách bên trái $\{0,1,2\}$, $\{0,3,4\}$, $\{1,3,5\}$, $\{2,4,5\}$, các danh sách bên phải $\{0,1,3\}$, $\{0,2,5\}$, $\{1,4,5\}$, $\{2,3,4\}$, và cách chia gửi $0, 1, 2$ sang trái. Mỗi đỉnh tìm được một màu ở phía của nó, cho các màu $0, 0, 1, 2$ ở bên trái và $3, 5, 4, 3$ ở bên phải. (b) 64 cách chia theo số đỉnh xấu của chúng: 19, 30, 13, 0 và 2 cách chia có từ 0 đến 4 đỉnh xấu. Giá trị trung bình, nét đứt, đúng bằng 1.
:::

## Cận dưới

Một siêu đồ thị không có tính chất B cho các danh sách đánh bại mọi cách chia.

::: proposition prop:fmm-list-lower (Danh sách từ một siêu đồ thị) {lean="none: needs list colorings, which are not in Mathlib"}
Cho $H$ là một siêu đồ thị $k$-đều có $m$ cạnh và không có tính chất B. Khi đó $K_{m,m}$ không $k$-chọn được. Do đó $\operatorname{ch}(K_{n,n}) > k$ với mọi $n \ge m(k)$.
:::

::: proof
Cho $E_1, \dots, E_m$ là các cạnh của $H$, và dùng các điểm của $H$ làm màu. Đỉnh bên trái thứ $i$, ký hiệu $u_i$, và đỉnh bên phải thứ $i$, ký hiệu $w_i$, cùng nhận danh sách $E_i$. Giả sử $c$ là một cách tô đúng với $c(u_i), c(w_i) \in E_i$ với mọi $i$, và cho $R$ là tập các màu được dùng ở phía bên trái.

Mỗi cạnh $E_i$ chứa màu $c(u_i) \in R$. Mỗi đỉnh bên phải $w_j$ kề với mọi đỉnh bên trái, nên $c(w_j) \notin R$, và $E_j$ chứa một điểm nằm ngoài $R$. Vậy cách tô các điểm của $H$ tô $R$ màu đỏ và phần còn lại màu xanh không có cạnh đơn sắc nào, trái với cách chọn $H$. Do đó không tồn tại cách tô đúng nào từ các danh sách này.

Với $n \ge m(k)$, đồ thị $K_{n,n}$ chứa $K_{m(k),m(k)}$. Cho các đỉnh của đồ thị con này các danh sách ở trên và cho các đỉnh còn lại $k$ màu bất kỳ. Một cách tô đúng của $K_{n,n}$ từ các danh sách này sẽ tô được đồ thị con đó. Vậy $K_{n,n}$ không $k$-chọn được.
:::

Siêu đồ thị $k$-đều đầy đủ trên $2k - 1$ điểm cho ví dụ của D3, $K_{m,m}$ với $m = \binom{2k-1}{k}$ (@thm:lcol-bipartite-not-choosable). Mặt phẳng Fano của @prop:fmm-m3 làm tốt hơn với $k = 3$: $K_{7,7}$ không 3-chọn được, trong khi D3 cần $K_{10,10}$.

## Số chọn của $K_{n,n}$

Bây giờ ta kết hợp hai cận. Theo @thm:fmm-property-b-upper, $m(k) < k^2 2^k$. Cho trước một $n$ lớn, cho $k$ là số nguyên lớn nhất với $k^2 2^k \le n$. Khi đó $n \ge m(k)$, và @prop:fmm-list-lower cho $\operatorname{ch}(K_{n,n}) > k$. Vì $(k+1)^2 2^{k+1} > n$, ta có $k + 1 + 2\log_2(k + 1) > \log_2 n$, nên $k \ge \log_2 n - 3 \log_2 \log_2 n$ với $n$ lớn. Cùng với @thm:fmm-list-knn,
$$
\log_2 n - 3 \log_2 \log_2 n < \operatorname{ch}(K_{n,n}) \le \log_2 n + 2,
$$
và do đó $\operatorname{ch}(K_{n,n}) = (1 + o(1)) \log_2 n$. Điều này trả lời câu hỏi mà D3 để ngỏ sau @thm:lcol-bipartite-not-choosable [@erdos1979].

::: check chk:fmm-list
1. @thm:fmm-list-knn cho cận nào cho $\operatorname{ch}(K_{3,3})$?
2. Trong chứng minh của @thm:fmm-list-knn, vì sao ta có thể thu nhỏ mọi danh sách về đúng $k$ màu?
3. Những cách chia màu nào trong @fig:fmm-list có 4 đỉnh xấu?
:::
