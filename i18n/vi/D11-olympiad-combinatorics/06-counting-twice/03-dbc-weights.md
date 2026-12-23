---
title: "Trọng số và giá trị trung bình"
source: content/D11-olympiad-combinatorics/06-counting-twice/03-dbc-weights.md
source_hash: "44b97a32"
translator: agent
reviewed_by: ""
---

Một bảng các số 0 và 1 là một trường hợp đặc biệt. Đặt các số bất kỳ $w(a, b)$ vào các ô của một bảng có các hàng $a \in A$ và các cột $b \in B$. Tổng của mọi ô là tổng của các tổng hàng, và nó cũng là tổng của các tổng cột:
$$ \sum_{a \in A} \sum_{b \in B} w(a, b) = \sum_{b \in B} \sum_{a \in A} w(a, b) . $$ {#eq:dbc-swap}
Đây không gì hơn là một phép đổi thứ tự của một tổng hữu hạn. Nó hữu ích khi các hàng khó cộng còn các cột dễ cộng. Các điểm bất động của các hoán vị là ví dụ tiêu biểu.

## Điểm bất động

Một điểm bất động của một hoán vị $\sigma$ của $\{1, \dots, n\}$ là một số $i$ với $\sigma(i) = i$. Gọi $p_n(k)$ là số hoán vị của $\{1, \dots, n\}$ có đúng $k$ điểm bất động. Với $n = 3$, sáu hoán vị, viết dưới dạng các danh sách $\sigma(1), \sigma(2), \sigma(3)$, có trong @fig:dbc-fixed-points. Hoán vị đồng nhất có 3 điểm bất động, ba phép chuyển vị có mỗi phép 1 điểm, và hai chu trình độ dài 3 không có điểm nào. Vậy $p_3(0), p_3(1), p_3(2), p_3(3)$ là $2, 3, 0, 1$.

::: figure fig:dbc-fixed-points {fig=d11-dbc-fixed-points}
Sáu hoán vị của $1, 2, 3$, mỗi hàng một hoán vị, với một ô tô bóng ở cột $i$ khi $\sigma(i) = i$. Các tổng hàng là số điểm bất động, $3, 1, 1, 1, 0, 0$. Mỗi tổng cột là $2! = 2$, số hoán vị giữ cố định $i$. Cả hai cách đều cho $6 = 3!$ ô tô bóng.
:::

Không có công thức đơn giản cho $p_n(k)$. Trường hợp $k = 0$ là số $D_n$ các hoán vị không điểm bất động của D1 Chương 5, và một hoán vị có $k$ điểm bất động là một cách chọn $k$ điểm đó cùng một hoán vị không điểm bất động của các điểm còn lại, nên $p_n(k) = \binom{n}{k} D_{n-k}$. Thế nhưng một tổng có trọng số của các $p_n(k)$ lại có một giá trị gọn gàng.

::: proposition prop:dbc-fixed-points (IMO 1987, Bài 1)
Với $n \ge 1$,
$$ \sum_{k=0}^{n} k \, p_n(k) = n! $$
[@imo1987].
:::

::: proof
Đếm các cặp $(\sigma, i)$, trong đó $\sigma$ là một hoán vị của $\{1, \dots, n\}$ và $i$ là một điểm bất động của $\sigma$. Các cặp này là các ô tô bóng của một bảng giống @fig:dbc-fixed-points, với $n!$ hàng và $n$ cột.

Theo hàng: một hoán vị có $k$ điểm bất động cho $k$ cặp, và có $p_n(k)$ hoán vị có $k$ điểm bất động. Vậy số cặp là $\sum_k k \, p_n(k)$.

Theo cột: các hoán vị giữ cố định $i$ là các hoán vị của $n - 1$ số còn lại, với $i$ giữ nguyên chỗ. Có $(n - 1)!$ hoán vị như vậy. Vậy số cặp là $n \cdot (n - 1)! = n!$.
:::

::: lean prop:dbc-fixed-points
:::

Với $p_n(k) = \binom{n}{k} D_{n-k}$, mệnh đề là đẳng thức $\sum_k k \binom{n}{k} D_{n-k} = n!$. Một chứng minh từ một công thức cho $D_n$ là có thể, nhưng nó dài hơn, và nó che giấu lý do vì sao đáp số là $n!$.

## Cùng phép đếm như một kỳ vọng

Chọn ngẫu nhiên một hoán vị $\sigma$ của $\{1, \dots, n\}$, mỗi hoán vị với xác suất $1/n!$, và gọi $X(\sigma)$ là số điểm bất động của nó. Chia mệnh đề cho $n!$:
$$ \mathbb{E}[X] = \sum_{k=0}^{n} k \, \frac{p_n(k)}{n!} = 1 . $$
Tính trung bình, một hoán vị ngẫu nhiên có đúng một điểm bất động, với mọi $n$. Với $n = 3$, sáu hoán vị có $3 + 1 + 1 + 1 + 0 + 0 = 6$ điểm bất động, trung bình mỗi hoán vị một điểm.

Chứng minh là tính tuyến tính của kỳ vọng ở D1 Chương 15 (@thm:linearity-expectation-finite). Gọi $I_i$ là biến chỉ thị của biến cố $\sigma(i) = i$ (@def:indicator-variable). Khi đó $X = I_1 + \dots + I_n$, và
$$ \mathbb{E}[X] = \sum_{i=1}^{n} \mathbb{E}[I_i] = \sum_{i=1}^{n} \frac{(n - 1)!}{n!} = n \cdot \frac{1}{n} = 1 . $$
Tổng $\sum_\sigma X(\sigma)$ cộng các hàng của bảng, và tổng $\sum_i \mathbb{E}[I_i]$ cộng các cột. Vậy tính tuyến tính của kỳ vọng cho một lựa chọn đều là @eq:dbc-swap, chia cho số hàng. Nhiều bài toán Olympic đòi một tổng trên mọi hoán vị, mọi tập con hay mọi cách tô màu trở nên ngắn gọn khi bạn đọc tổng đó như một kỳ vọng và tách đại lượng thành các biến chỉ thị.

Cùng ý tưởng đó đếm các cặp điểm bất động. Số $X(X - 1)$ đếm các cặp có thứ tự $(i, j)$ gồm hai điểm bất động khác nhau, và một cặp cột cho các hoán vị giữ cố định cả $i$ lẫn $j$. @exr:dbc-second-moment thực hiện điều này, và tìm ra rằng $X$ có phương sai 1 với mọi $n \ge 2$.

## Chu trình

Các trọng số có thể thú vị hơn điểm bất động. Một hoán vị chia $\{1, \dots, n\}$ thành các chu trình, theo [[cycle-decomposition|phân tích chu trình]] của D1 Chương 8. Chẳng hạn, hoán vị $2, 3, 1, 5, 4$ của $\{1, \dots, 5\}$ có các chu trình $(1\,2\,3)$ và $(4\,5)$.

::: example ex:dbc-cycles (Số chu trình trung bình)
Gọi $c(\sigma)$ là số chu trình của $\sigma$. Ta đếm các cặp $(\sigma, C)$ trong đó $C$ là một chu trình của $\sigma$. Cố định một tập $S$ gồm $k$ số. Các hoán vị có $S$ là một chu trình gồm một thứ tự vòng của $S$, theo $(k - 1)!$ cách, và một hoán vị bất kỳ của $n - k$ số còn lại. Vậy $S$ là một chu trình của đúng $(k - 1)! \, (n - k)!$ hoán vị. Lấy tổng trên $\binom{n}{k}$ tập kích thước $k$, rồi trên $k$:
$$ \sum_{\sigma} c(\sigma) = \sum_{k=1}^{n} \binom{n}{k} (k - 1)! \, (n - k)! = \sum_{k=1}^{n} \frac{n!}{k} = n! \Bigl( 1 + \frac12 + \dots + \frac1n \Bigr) . $$
Vậy tính trung bình, một hoán vị ngẫu nhiên có $1 + \frac12 + \dots + \frac1n$ chu trình, khoảng $\ln n$. Với $n = 3$, số chu trình là $3 + 2 + 2 + 2 + 1 + 1 = 11 = 6 \cdot \frac{11}{6}$.
:::

Theo ngôn ngữ của @eq:dbc-swap, các hàng là các hoán vị và các cột là các tập con khác rỗng $S$, với trọng số 1 khi $S$ là một chu trình của $\sigma$. Các hàng khó cộng, còn mỗi cột chỉ là một tích.

::: check chk:dbc-weights
1. Liệt kê 24 hoán vị của $\{1, 2, 3, 4\}$ theo số điểm bất động của chúng, và kiểm tra rằng $p_4(0), \dots, p_4(4)$ là $9, 8, 6, 0, 1$. Rồi kiểm tra @prop:dbc-fixed-points với $n = 4$.
2. Dùng $p_n(k) = \binom{n}{k} D_{n-k}$ để tính lại $p_4(2)$.
3. Có bao nhiêu hoán vị của $\{1, \dots, 6\}$ có tập $\{1, 2, 3\}$ là một trong các chu trình của chúng?
:::
