---
title: "Danh sách và tính chọn được"
source: content/D3-graph-theory/07-list-coloring/01-lcol-lists.md
source_hash: "a75ee8b0"
translator: agent
reviewed_by: ""
---


Một cách tô màu của D1 cho mỗi đỉnh một trong $k$ màu, và mọi đỉnh dùng cùng $k$ màu đó. Trong một cách tô màu theo danh sách, mỗi đỉnh có một tập màu được phép của riêng nó. Danh sách xuất phát từ các bài toán thời khóa biểu và tần số: một lớp học chỉ có thể gặp nhau vào một số giờ, và một đài phát thanh chỉ có thể dùng một số kênh. Trong chương này, các màu là những số nguyên dương, và các đồ thị là đồ thị đơn.

## Các cách tô màu theo danh sách

::: definition def:lcol-list-assignment (Phép gán danh sách và tô màu theo danh sách)
Cho $G$ là một đồ thị. Một **phép gán danh sách** $L$ của $G$ cho mỗi đỉnh $v$ một tập hữu hạn $L(v)$ các màu, gọi là danh sách của $v$. Một **tô màu theo danh sách** từ $L$, hay $L$-tô màu, là một cách tô màu đúng $c$ của $G$ với $c(v) \in L(v)$ với mọi đỉnh $v$. Đồ thị $G$ là [$L$-tô màu được]{.idx} nếu nó có một $L$-tô màu.
:::

::: lean def:lcol-list-assignment
:::

Nếu mọi danh sách đều là $\{1, \dots, k\}$, thì một $L$-tô màu là một cách tô màu đúng bằng $k$ màu. Nếu các danh sách khác nhau, một cách tô màu từ chúng có thể khó tìm hơn, vì hai láng giềng có thể phải chia nhau số ít màu của chúng. Ta hỏi những kích thước danh sách nào luôn đủ, bất kể các danh sách là gì.

::: definition def:lcol-choosable (Đồ thị chọn được)
Cho $k \ge 1$. Một đồ thị $G$ là **k-chọn được** nếu $G$ là $L$-tô màu được với mọi phép gán danh sách $L$ có $|L(v)| \ge k$ với mọi đỉnh $v$.
:::

::: lean def:lcol-choosable
:::

Chỉ cần kiểm tra các danh sách có kích thước đúng bằng $k$. Một danh sách dài hơn chứa một danh sách kích thước $k$, và một cách tô màu từ các danh sách ngắn hơn cũng là một cách tô màu từ các danh sách dài hơn. Một đồ thị $k$-chọn được cũng là $(k+1)$-chọn được, vì cùng lý do đó.

::: definition def:lcol-choice-number (Số chọn)
**Số chọn** $\operatorname{ch}(G)$ của một đồ thị $G$ là số $k$ nhỏ nhất sao cho $G$ là $k$-chọn được.
:::

::: lean def:lcol-choice-number
:::

Một số sách gọi $\operatorname{ch}(G)$ là sắc số danh sách và viết $\chi_\ell(G)$. Số chọn tồn tại, theo cận trên của kết quả tiếp theo. Nhắc lại từ Chương 5 rằng số tô màu $\operatorname{col}(G)$ là số $k$ nhỏ nhất sao cho các đỉnh có một thứ tự trong đó mỗi đỉnh có ít hơn $k$ láng giềng đứng trước nó.

::: proposition prop:lcol-choice-bounds (Các cận của số chọn) {lean="none: thư viện này chỉ có cận dưới bởi sắc số, chưa có hai cận trên"}
Mọi đồ thị $G$ đều thỏa mãn
$$ \chi(G) \le \operatorname{ch}(G) \le \operatorname{col}(G) \le \Delta(G) + 1 . $$
:::

::: proof
Cho $k = \operatorname{ch}(G)$. Các danh sách $L(v) = \{1, \dots, k\}$ có kích thước $k$, nên $G$ có một $L$-tô màu. Đây là một cách tô màu đúng bằng $k$ màu, và $\chi(G) \le k$.

Cho $k = \operatorname{col}(G)$, và lấy một thứ tự của các đỉnh trong đó mỗi đỉnh có ít hơn $k$ láng giềng đứng trước nó. Cho $L$ là các danh sách kích thước $k$. Tô màu các đỉnh theo thứ tự này, và cho mỗi đỉnh một màu trong danh sách của nó mà không láng giềng nào đứng trước có. Các láng giềng đứng trước dùng nhiều nhất $k - 1$ màu, nên một màu như vậy tồn tại. Kết quả là một $L$-tô màu. Cuối cùng, $\operatorname{col}(G) \le \Delta(G) + 1$ đúng với mọi thứ tự.
:::

Cận trên là tô màu tham lam, như trong @thm:greedy-bound, với các danh sách thay cho các màu $1, \dots, k$. Thuật toán tham lam không quan tâm các danh sách chứa những màu nào. Vì vậy mọi cây đều 2-chọn được, vì số tô màu của nó là 2, và mọi đồ thị phẳng đều 6-chọn được, vì mọi đồ thị con của một đồ thị phẳng đều có một đỉnh bậc nhiều nhất 5.

Với một đồ thị đầy đủ, hai cận bằng nhau: $\chi(K_n) = n = \operatorname{col}(K_n)$, nên $\operatorname{ch}(K_n) = n$. Với một chu trình lẻ, $\chi = 3 = \operatorname{col}$. Với các đồ thị hai phía, hai cận cách xa nhau, và số chọn nằm giữa chúng.

## Những danh sách đánh bại một đồ thị hai phía

@fig:lcol-opening đã cho các danh sách kích thước 2 trên $K_{3,3}$. Mỗi phía có ba danh sách $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$, là ba tập con 2 phần tử của $\{1, 2, 3\}$.

::: example ex:lcol-k33 ($K_{3,3}$ không 2-chọn được)
Giả sử $c$ là một $L$-tô màu với các danh sách này. Cho $A$ là tập các màu mà $c$ dùng ở phía trên. Nếu $A$ chỉ có một màu, chẳng hạn $1$, thì đỉnh có danh sách $\{2, 3\}$ không có màu nào trong $A$, điều này không thể xảy ra. Vậy $|A| \ge 2$, và $A$ chứa một trong ba danh sách. Đỉnh ở phía dưới có danh sách này kề với mọi đỉnh ở phía trên, nên cả hai màu của nó đều đã được các láng giềng dùng. Đây là một mâu thuẫn. @fig:lcol-k33 cho thấy hai trong tám trường hợp.
:::

::: figure fig:lcol-k33 {fig=d3-lcol-k33 width=0.8}
Hai lần thử tô màu $K_{3,3}$ từ các danh sách của @fig:lcol-opening. Một số in đậm trong một danh sách là màu được chọn. Trong mỗi lần thử, phía trên dùng hai màu, và đỉnh ở dưới có danh sách là đúng hai màu này bị bỏ lại không có màu.
:::

Vậy $\operatorname{ch}(K_{3,3}) \ge 3$, mặc dù $\chi(K_{3,3}) = 2$. Thực ra $\operatorname{ch}(K_{3,3}) = 3$ (@exr:lcol-k33). Cùng ý tưởng đó dùng được với các danh sách lớn hơn.

::: theorem thm:lcol-bipartite-not-choosable (Các đồ thị hai phía có số chọn lớn)
Cho $k \ge 2$ và $m = \binom{2k-1}{k}$. Khi đó đồ thị hai phía đầy đủ $K_{m,m}$ không $k$-chọn được.
:::

::: proof
Cho $S = \{1, \dots, 2k - 1\}$. Tập $S$ có đúng $m$ tập con kích thước $k$. Hãy gán $m$ tập con này làm danh sách cho $m$ đỉnh của phía $X$, mỗi đỉnh một tập con, và làm tương tự ở phía $Y$. Giả sử $c$ là một $L$-tô màu. Cho $A$ là tập các màu mà $c$ dùng trên $X$, và $B$ là tập các màu dùng trên $Y$.

Giả sử $|A| \le k - 1$. Khi đó $S \setminus A$ có ít nhất $k$ phần tử, nên nó chứa một tập con kích thước $k$. Tập con này là danh sách của một đỉnh $x \in X$ nào đó, và khi đó $c(x) \notin A$, điều này không thể xảy ra. Vậy $|A| \ge k$, và tương tự $|B| \ge k$. Mỗi đỉnh của $X$ kề với mỗi đỉnh của $Y$, nên $A$ và $B$ là hai tập con rời nhau của $S$. Khi đó $|S| \ge |A| + |B| \ge 2k$, mâu thuẫn với $|S| = 2k - 1$.
:::

::: lean thm:lcol-bipartite-not-choosable
:::

Với $k = 2$, định lý cho $m = 3$, và các danh sách là các danh sách của @fig:lcol-opening. Các đồ thị $K_{m,m}$ đều có sắc số 2. Vậy hiệu $\operatorname{ch}(G) - \chi(G)$ có thể lớn tùy ý, ngay cả với các đồ thị hai phía.

Kích thước $m$ tăng nhanh theo $k$. D4 Phương pháp xác suất chỉ ra bằng các cách tô màu ngẫu nhiên rằng $\operatorname{ch}(K_{n,n})$ tăng như $\log_2 n$, nên các danh sách kích thước khoảng $\log_2 n$ luôn đủ cho $K_{n,n}$ [@erdos1979]. Sự tăng này chậm, nhưng không bị chặn.

## Tìm kiếm các danh sách xấu

Với một đồ thị nhỏ, một chương trình có thể kiểm tra tính $k$-chọn được. Chỉ cần kiểm tra các danh sách kích thước $k$ lấy từ các màu $1, \dots, kn$, vì $n$ danh sách kích thước $k$ chứa tổng cộng nhiều nhất $kn$ màu, và ta có thể đặt lại tên các màu. Với mỗi cách chọn danh sách, chương trình tìm một $L$-tô màu bằng quay lui. Trong `examples/D3/listcolor`, hàm `BadLists` trả về các danh sách không cho phép cách tô màu nào, hoặc `nil`, và `ListColor` thực hiện việc tìm kiếm. Với các đồ thị lớn hơn, chương trình dùng một bảng màu gồm $p < kn$ màu. Một phép kiểm tra như vậy có thể tìm ra các danh sách xấu, nhưng không thể chứng minh rằng không có danh sách xấu nào.

::: pitfall pit:lcol-same-lists (Các danh sách đều bằng nhau)
Để chỉ ra rằng một đồ thị không $k$-chọn được, các danh sách phải khác nhau. Với các danh sách bằng nhau kích thước $k$, một $L$-tô màu là một cách tô màu bằng $k$ màu. Với một đồ thị hai phía, hai màu giống nhau luôn dùng được, và các danh sách của @fig:lcol-opening chỉ thành công vì chúng khác nhau.
:::

::: check chk:lcol-lists
1. Chứng minh rằng $\operatorname{ch}(K_n) = n$ và $\operatorname{ch}(C_{2m+1}) = 3$.
2. Chứng minh rằng một đồ thị là 1-chọn được khi và chỉ khi nó không có cạnh nào.
3. Một đồ thị $G$ có một đỉnh $v$ bậc nhỏ hơn $k$. Chứng minh rằng $G$ là $k$-chọn được khi và chỉ khi $G - v$ cũng vậy.
:::
