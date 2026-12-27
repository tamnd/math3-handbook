---
title: "Bài tập"
source: content/D12-algorithms/08-dynamic-programming/exercises.md
source_hash: "a7e2f78f"
translator: agent
reviewed_by: ""
---

::: exercise exr:dyp-lcs-hand {level=1}
Điền bảng $c(i, j)$ của @thm:dyp-lcs với $x = \text{STONE}$ và $y = \text{LONGEST}$. Đi ngược từ góc để tìm một dãy con chung dài nhất. Nó có duy nhất không?
:::

::: exercise exr:dyp-knapsack-hand {level=1}
Điền bảng của @thm:dyp-knapsack với sức chứa 7 và các vật $(3, 4)$, $(4, 5)$, $(2, 3)$, $(1, 1)$, viết dưới dạng (trọng lượng, giá trị). Tìm một tập tốt nhất bằng phép đi ngược của @alg:dyp-knapsack.
:::

::: exercise exr:dyp-edit-hand {level=1}
Tính $d(\text{intention}, \text{execution})$ bằng @alg:dyp-edit-distance, và viết một phép gióng hàng tối ưu.
:::

::: exercise exr:dyp-stairs {level=2}
Một đứa trẻ leo một cầu thang $n$ bậc, mỗi lần một hoặc hai bậc. Chứng minh rằng số cách leo là số Fibonacci $F_{n+1}$. Có bao nhiêu cách nếu đứa trẻ cũng có thể leo ba bậc một lần? Cho bảng với $n \le 10$.
:::

::: exercise exr:dyp-rod-cutting {level=2}
Một thanh có độ dài $n$ có thể được cắt thành các đoạn có độ dài nguyên, và một đoạn có độ dài $i$ bán được giá $p_i$. Viết một hệ thức truy hồi cho doanh thu tốt nhất $r_n$, và chứng minh rằng nó mất $O(n^2)$ bước. Tính $r_1, \dots, r_8$ với các giá $1, 5, 8, 9, 10, 17, 17, 20$.
:::

::: exercise exr:dyp-palindrome {level=2}
Một palindrome đọc từ hai đầu đều như nhau. Cho một quy hoạch động trên các khoảng $x_i \cdots x_j$ tìm một dãy con dài nhất của $x$ là một palindrome trong $O(n^2)$ bước. Áp dụng nó cho “character”. Chứng minh rằng kết quả bằng $\operatorname{lcs}(x, x^R)$, với $x^R$ là $x$ viết ngược.
:::

::: exercise exr:dyp-coin-change {level=2}
Với các đồng xu có mệnh giá $c_1, \dots, c_k$, mỗi loại với số lượng tùy ý, cho $N(W)$ là số đồng xu ít nhất để trả đúng $W$. Cho một hệ thức truy hồi cho $N(W)$ mất $O(kW)$ bước. Tính $N(6)$ với các đồng xu $1, 3, 4$ của @sec:grd-failures. Đếm thêm số cách trả $W$, trong đó thứ tự của các đồng xu không quan trọng.
:::

::: exercise exr:dyp-path-independent {level=2}
1. Tìm kích thước lớn nhất của một tập độc lập của một đường đi gồm $n$ đỉnh.
2. Các đỉnh $1, \dots, n$ của một đường đi có trọng số $w_i \ge 0$. Chứng minh rằng trọng số lớn nhất $M_j$ của một tập độc lập trong các đỉnh $1, \dots, j$ thỏa mãn $M_j = \max(M_{j-1}, w_j + M_{j-2})$.
3. Chỉ ra bằng một ví dụ rằng tập các đỉnh mang số lẻ, hoặc mang số chẵn, không nhất thiết tối ưu.
4. Mở rộng @prop:dyp-tree-independent để tìm một phủ đỉnh nhỏ nhất của một cây.
:::

::: exercise exr:dyp-longest-path {level=2}
Trong chu trình $a, b, c, d$ gồm bốn đỉnh, tìm một đường đi đơn dài nhất từ $a$ tới $b$ và từ $a$ tới $d$. Chứng minh rằng một phần của một đường đi đơn dài nhất không nhất thiết là một đường đi đơn dài nhất, và hai đường đi đơn dài nhất không nhất thiết nối thành một đường đi đơn. Điều này có nghĩa gì với một bảng có chỉ số là các đỉnh đầu mút, như trong @prop:dyp-optimality?
:::

::: exercise exr:dyp-bst-weights {level=3}
Trong bài toán của Knuth, các lần tìm kiếm thất bại cũng có trọng số. Cho một cây tìm kiếm nhị phân trên các khóa $i, \dots, j$ có $j - i + 2$ chỗ trống của nó làm lá, đánh số $i - 1, \dots, j$, trong đó lá $t$ đại diện cho các giá trị nằm giữa khóa $t$ và khóa $t + 1$. Một lần tìm kiếm thất bại cho một giá trị như vậy thực hiện $\operatorname{depth}(\text{leaf } t) - 1$ phép so sánh. Với các trọng số $q_{i-1}, \dots, q_j \ge 0$ cho các lá, cho chi phí là $\sum_k p_k \operatorname{depth}(k) + \sum_t q_t (\operatorname{depth}(\text{leaf } t) - 1)$. Chứng minh kết quả tương tự của @thm:dyp-optimal-bst với $w(i, j) = q_{i-1} + p_i + q_i + \dots + p_j + q_j$ và $e(i, i - 1) = 0$.
:::

::: exercise exr:dyp-hirschberg {level=3}
Cho $m \ge 2$ và $h = \lfloor m/2 \rfloor$. Cho $c^{+}(j) = \operatorname{lcs}(x_{\le h}, y_{\le j})$, và cho $c^{-}(j)$ là lcs của $x_{h+1} \cdots x_m$ và $y_{j+1} \cdots y_n$.

1. Chứng minh rằng $\operatorname{lcs}(x, y) = \max_{0 \le j \le n} \bigl(c^{+}(j) + c^{-}(j)\bigr)$.
2. Chứng minh rằng cả hai hàng mất $O(mn)$ bước và $O(n)$ bộ nhớ.
3. Gọi đệ quy trên hai nửa tại $j$ tốt nhất, và chứng minh rằng toàn bộ thời gian nhiều nhất là một hằng số nhân $mn$, trong khi bộ nhớ vẫn là $O(m + n)$ [@hirschberg1975].
:::

::: exercise exr:dyp-lis-fast {level=3}
Mở rộng @alg:dyp-lis để nó xuất ra một dãy con tăng dài nhất, không chỉ độ dài của nó. Với mỗi $a_j$, lưu chỉ số của mục $T[k - 1]$ tại thời điểm $a_j$ vào $T[k]$. Chứng minh rằng thời gian vẫn là $O(n \log n)$, và đi theo các chỉ số này ngược từ $T[L]$ cho một dãy con tăng có độ dài $L$.
:::

::: exercise exr:dyp-tsp-table {level=3}
1. Chứng minh rằng bảng của @thm:dyp-held-karp có $(n - 1) 2^{n-2}$ trạng thái.
2. Với 8 byte cho mỗi mục, bảng cần bao nhiêu bộ nhớ khi $n = 30$?
3. Lưu $i$ tốt nhất cho mỗi trạng thái, và chỉ ra cách khôi phục một lộ trình tốt nhất trong $O(n)$ bước.
4. So sánh $2^n n^2$ với $(n-1)!$ khi $n = 10, 20, 30$.
:::

::: exercise exr:dyp-subset-sum-pseudo {level=3}
1. Chứng minh rằng bảng tổng tập con mất $O(nt)$ bước.
2. Với các số $a_i = 2^{i-1}$, $i = 1, \dots, n$, và đích $t = 2^n - 1$, chứng minh rằng đầu vào có $O(n^2)$ bit, trong khi bảng có $n 2^n$ mục.
3. Chứng minh rằng bài toán tổng tập con giải được trong thời gian đa thức nếu mọi số đều nhiều nhất là $n^3$, và nếu các số được viết trong hệ đơn phân.
4. Giải thích vì sao bảng không chứng tỏ rằng bài toán tổng tập con thuộc P.
:::

::: exercise exr:dyp-bellman-paper {level=4 source=bellman1954}
Bài tổng quan của Bellman [@bellman1954] xét các quá trình trong đó một dãy quyết định được đưa ra, mỗi quyết định làm thay đổi trạng thái của một hệ. Tìm một phương trình hàm mà ông suy ra cho một quá trình như vậy, và nêu tên trạng thái và quyết định của nó. Sau đó viết @thm:dyp-knapsack theo cùng dạng, với sức chứa còn lại là trạng thái.
:::

::: exercise exr:dyp-wagner-paper {level=4 source=wagner1974}
Wagner và Fischer [@wagner1974] cho phép một chi phí riêng cho mỗi phép chèn, phép xóa và phép thay đổi một chữ cái, và họ định nghĩa một vết (trace) giữa hai từ. Đọc cách họ chứng minh rằng chi phí của một dãy chỉnh sửa tốt nhất bằng chi phí của một vết tốt nhất. Sau đó mở rộng @thm:dyp-edit-distance cho các chi phí này, và nêu các điều kiện trên chi phí mà chứng minh của họ dùng.
:::

::: exercise exr:dyp-needleman-paper {level=4 source=needleman1970}
Needleman và Wunsch [@needleman1970] so sánh hai protein bằng một ma trận các cặp axit amin của chúng. Đọc phương pháp của họ và viết nó thành một hệ thức truy hồi như @thm:dyp-lcs. Chứng minh rằng với điểm 1 cho một chỗ khớp, 0 cho một chỗ không khớp và không phạt khoảng trống, nó tính $\operatorname{lcs}(x, y)$.
:::

::: exercise exr:dyp-held-karp-paper {level=4 source=held1962}
Held và Karp [@held1962] và Bellman [@bellman1962] tìm ra bảng của @thm:dyp-held-karp vào khoảng cùng một thời gian. Đọc cả hai bài báo. Viết hệ thức truy hồi theo ký hiệu của mỗi bài, và nêu điều mỗi bài báo cho biết về kích thước của các bài toán mà bảng có thể giải.
:::

::: exercise exr:dyp-knuth-paper {level=4 source=knuth1971}
Knuth [@knuth1971] chứng minh rằng gốc của các cây tối ưu có thể được chọn với $\rho(i, j - 1) \le \rho(i, j) \le \rho(i + 1, j)$. Đọc chứng minh đó. Sau đó chứng minh rằng với các cận này, công việc cho một độ dài $\ell = j - i + 1$ là $\sum_i \bigl(\rho(i + 1, j) - \rho(i, j - 1) + 1\bigr)$, bằng $O(n)$ nhờ một tổng lồng nhau (telescoping), nên bảng mất $O(n^2)$ bước.
:::

::: exercise exr:dyp-edit-compute {level=2 compute=true}
Tạo 1,000 từ ngẫu nhiên trên các chữ cái từ a tới z, với độ dài từ 5 tới 12. Tính khoảng cách chỉnh sửa của mọi cặp bằng `EditDistance`, và đo thời gian. Thời gian thay đổi thế nào khi độ dài tăng gấp đôi? Lập một bảng cho biết mỗi khoảng cách xuất hiện bao nhiêu lần, và tìm các cặp có khoảng cách 1 hoặc 2.
:::
