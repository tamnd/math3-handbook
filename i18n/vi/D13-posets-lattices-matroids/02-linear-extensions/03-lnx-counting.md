---
title: "Đếm các mở rộng tuyến tính"
source: content/D13-posets-lattices-matroids/02-linear-extensions/03-lnx-counting.md
source_hash: "00d92dcc"
translator: agent
reviewed_by: ""
---

Danh sách tất cả các mở rộng tuyến tính có thể rất dài: dàn Boole $B_4$ có $1680384$ mở rộng tuyến tính. Mục này đếm chúng mà không cần liệt kê. Cách đếm đi qua các tập dưới của tập sắp thứ tự, từng tập một, và nó nhanh khi tập sắp thứ tự có ít tập dưới. Sau đó mục này tìm $e$ cho hai cách ghép các tập sắp thứ tự, và cho tích của một xích hai phần tử với một xích $n$ phần tử.

Một tập con $D$ của một tập sắp thứ tự $P$ là một *tập dưới* khi $x \le y$ và $y \in D$ kéo theo $x \in D$. Tập rỗng và $P$ là các tập dưới. Một tập dưới là một tập sắp thứ tự với thứ tự của $P$, nên $e(D)$ có nghĩa. Nếu $x$ là một phần tử tối đại của một tập dưới $D$, thì $D \setminus \{x\}$ cũng là một tập dưới.

::: proposition prop:lnx-last (Phần tử cuối cùng) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn khác rỗng. Khi đó
$$ e(P) = \sum_{x \text{ tối đại trong } P} e(P \setminus \{x\}) . $$ {#eq:lnx-last}
Mỗi đoạn đầu $x_1, \dots, x_k$ của một mở rộng tuyến tính của $P$ là một mở rộng tuyến tính của tập dưới $\{x_1, \dots, x_k\}$.
:::

::: proof
Cho $x_1, \dots, x_n$ là một mở rộng tuyến tính của $P$. Không có phần tử $y$ nào thỏa mãn $x_n < y$, vì khi đó $y$ phải đứng sau $x_n$. Vậy phần tử cuối cùng $x_n$ là tối đại, và $x_1, \dots, x_{n-1}$ là một mở rộng tuyến tính của $P \setminus \{x_n\}$. Ngược lại, cho $x$ là một phần tử tối đại và $L$ là một mở rộng tuyến tính của $P \setminus \{x\}$. Khi đó $L$ tiếp theo bởi $x$ là một mở rộng tuyến tính của $P$, vì không có phần tử nào nằm trên $x$. Hai ánh xạ này là ngược của nhau, và chúng phân loại các mở rộng tuyến tính của $P$ theo phần tử cuối cùng. Điều này chứng minh @eq:lnx-last.

Với đoạn đầu, cho $y = x_j$ với $j \le k$, và cho $z < y$. Khi đó $z$ đứng trước $y$, nên $z = x_i$ với $i < j \le k$. Vậy đoạn đầu là một tập dưới, và danh sách của nó là một mở rộng tuyến tính của tập dưới đó.
:::

Áp dụng @eq:lnx-last cho $P$, rồi cho mỗi $P \setminus \{x\}$, và cứ thế tiếp tục. Mỗi tập xuất hiện là một tập dưới của $P$. Mỗi tập dưới xuất hiện ở nhiều chỗ, nhưng giá trị của nó chỉ cần tính một lần. Vậy ta giữ một bảng có một ô cho mỗi tập dưới.

::: algorithm alg:lnx-count (Mở rộng tuyến tính bằng một bảng theo các tập dưới)
Đầu vào: một tập sắp thứ tự hữu hạn $P$, cho bằng quan hệ $x < y$. Đầu ra: $e(P)$.

1. Ghi $e(\varnothing) = 1$ vào bảng.
2. Với một tập dưới $D$ chưa có trong bảng, tính $e(D) = \sum e(D \setminus \{x\})$ theo các phần tử tối đại $x$ của $D$. Lấy mỗi hạng tử từ bảng, hoặc tính nó bằng bước 2 nếu nó chưa có ở đó. Lưu $e(D)$.
3. Trả về $e(P)$.
:::

Thuật toán đúng theo @prop:lnx-last. Nó lưu nhiều nhất một ô cho mỗi tập dưới, và mỗi ô cần nhiều nhất $n$ hạng tử. Vậy thuật toán làm nhiều nhất $n$ phép cộng và lần tra bảng cho mỗi tập dưới, và số tập dưới nhiều nhất là $2^n$. Hàm `Count` của `examples/D13/linext` biểu diễn một tập bằng một từ gồm các bit, và bảng là một ánh xạ từ các từ này tới các số. Bước cho một tập dưới $d$ là như sau:

```go file=examples/D13/linext/linext.go region=count
sum := new(big.Int)
for rest := d; rest != 0; rest &= rest - 1 {
    x := bits.TrailingZeros64(rest)
    if p.Above[x]&d == 0 { // x is maximal in d
        sum.Add(sum, e(d&^(1<<uint(x))))
    }
}
table[d] = sum
return sum
```

Ở đây `p.Above[x]` là tập các phần tử nằm trên $x$. Vậy $x$ là tối đại trong $d$ khi tập này không giao $d$.

::: example ex:lnx-grid-table (Một bảng cho một lưới)
Cho $P$ có các phần tử $a_1 < a_2 < a_3$ và $b_1 < b_2 < b_3$, với $a_i < b_j$ khi $i \le j$. Một tập dưới chứa một số phần tử đầu $a_1, \dots, a_i$ và một số phần tử đầu $b_1, \dots, b_j$. Nó phải có $j \le i$, vì $b_j$ nằm trên $a_j$. Vậy $P$ có mười tập dưới, mỗi tập ứng với một cặp $(i, j)$ với $0 \le j \le i \le 3$. @fig:lnx-table cho thấy chúng cùng với giá trị của chúng. Chẳng hạn, tập dưới $(3, 1)$ có các phần tử tối đại $a_3$ và $b_1$, nên giá trị của nó là tổng các giá trị tại $(2, 1)$ và $(3, 0)$, tức là $2 + 1 = 3$. Giá trị ở trên cùng là $e(P) = 5$.
:::

::: figure fig:lnx-table {fig=d13-lnx-table width=0.45}
Mười tập dưới của lưới trong @ex:lnx-grid-table, từ tập rỗng ở dưới cùng đến $P$ ở trên cùng. Một đoạn thẳng có một màu thêm phần tử tiếp theo $a_i$, và một đoạn thẳng có màu kia thêm phần tử tiếp theo $b_j$. Số trong mỗi hình tròn là $e$ của tập dưới đó. Nó bằng tổng các số của các hình tròn nằm ngay dưới nó.
:::

::: example ex:lnx-boolean-three (Các tập con của một tập ba phần tử)
Cho $P = B_3$ là tập các tập con của $\{1, 2, 3\}$, sắp thứ tự theo quan hệ bao hàm. Nó có tám phần tử và hai mươi tập dưới. Mỗi mở rộng tuyến tính bắt đầu bằng $\varnothing$ và kết thúc bằng $\{1, 2, 3\}$. Ta viết $12$ cho $\{1, 2\}$, và tương tự. Bảng cho các giá trị sau, sắp theo số phần tử của tập dưới:

- $\{\varnothing\}$ và $\{\varnothing, i\}$: giá trị $1$;
- $\{\varnothing, i, j\}$: giá trị $2$, với mỗi cách chọn trong ba cách chọn $i, j$;
- $\{\varnothing, 1, 2, 3\}$: giá trị $3! = 6$, và $\{\varnothing, i, j, ij\}$: giá trị $2$;
- $\{\varnothing, 1, 2, 3, ij\}$: giá trị $6 + 2 = 8$, vì các phần tử tối đại của nó là $ij$ và tập một phần tử thứ ba;
- $\{\varnothing, 1, 2, 3, ij, ik\}$: giá trị $8 + 8 = 16$;
- $\{\varnothing, 1, 2, 3, 12, 13, 23\}$: giá trị $3 \cdot 16 = 48$, và chính $B_3$: giá trị $48$.

Vậy $e(B_3) = 48$. Chương trình cho $e(B_1) = 1$, $e(B_2) = 2$, $e(B_3) = 48$ và $e(B_4) = 1680384$.
:::

Với hai cách ghép các tập sắp thứ tự, số mở rộng tuyến tính là một tích. Tên của chúng có trong định nghĩa tiếp theo.

::: definition def:lnx-ordinal-sum (Hợp rời và tổng thứ tự) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ và $Q$ là hai tập sắp thứ tự trên hai tập rời nhau. *Hợp rời* $P + Q$ là tập sắp thứ tự trên $P \cup Q$ trong đó $x \le y$ khi $x \le y$ trong $P$ hoặc $x \le y$ trong $Q$. **Tổng thứ tự** $P \oplus Q$ là tập sắp thứ tự trên $P \cup Q$ với cùng các quan hệ đó và thêm vào đó $x < y$ với mọi $x \in P$ và mọi $y \in Q$.
:::

Trong $P + Q$, không có phần tử nào của $P$ so sánh được với phần tử nào của $Q$. Trong $P \oplus Q$, toàn bộ $P$ nằm dưới toàn bộ $Q$. Với tư cách là một tập sắp thứ tự, $1$ là ký hiệu cho một phần tử và $2$ cho một xích hai phần tử. Vậy tập sắp thứ tự của @fig:lnx-judge là $2 + 1$, và một xích ba phần tử là $1 \oplus 1 \oplus 1$. Cả hai phép toán đều có tính kết hợp.

::: proposition prop:lnx-sums (Tổng của các tập sắp thứ tự) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ và $Q$ là hai tập sắp thứ tự hữu hạn có lần lượt $k$ và $m$ phần tử. Khi đó
$$ e(P + Q) = \binom{k + m}{k} e(P) \, e(Q) \qquad \text{và} \qquad e(P \oplus Q) = e(P) \, e(Q) . $$
Mỗi mở rộng tuyến tính của $P \oplus Q$ là một mở rộng tuyến tính của $P$ tiếp theo bởi một mở rộng tuyến tính của $Q$.
:::

::: proof
Cho $L$ là một mở rộng tuyến tính của $P + Q$. Nó cho ba thứ. Thứ nhất là tập $S$ gồm $k$ vị trí của các phần tử của $P$. Hai thứ còn lại là danh sách $L_P$ các phần tử của $P$ theo thứ tự của $L$, và danh sách $L_Q$ các phần tử của $Q$. Danh sách $L_P$ là một mở rộng tuyến tính của $P$, và $L_Q$ là một mở rộng tuyến tính của $Q$. Ngược lại, lấy một tập $S$ gồm $k$ vị trí trong số $1, \dots, k + m$, một mở rộng tuyến tính $L_P$ của $P$ và một mở rộng tuyến tính $L_Q$ của $Q$. Đặt $L_P$ vào các vị trí của $S$, theo thứ tự, và đặt $L_Q$ vào các vị trí còn lại. Danh sách này là một mở rộng tuyến tính của $P + Q$, vì mỗi quan hệ của $P + Q$ là một quan hệ của $P$ hoặc của $Q$. Hai ánh xạ là ngược của nhau, và có $\binom{k + m}{k}$ tập $S$.

Trong $P \oplus Q$, mỗi phần tử của $P$ nằm dưới mỗi phần tử của $Q$. Vậy một mở rộng tuyến tính đặt toàn bộ $P$ trước toàn bộ $Q$, và $S = \{1, \dots, k\}$ là tập duy nhất có thể. Phần còn lại của lập luận không thay đổi.
:::

Chẳng hạn, $e(2 + 1) = \binom{3}{2} \cdot 1 \cdot 1 = 3$, và $e(2 + 2) = \binom{4}{2} = 6$, như trong @ex:lnx-two-plus-two. Một phản xích có $n$ phần tử là $1 + 1 + \dots + 1$, và quy tắc lại cho $n!$. Tổng thứ tự $(2 + 1) \oplus 1 \oplus (2 + 1)$ có $3 \cdot 1 \cdot 3 = 9$ mở rộng tuyến tính.

Lưới của @ex:lnx-grid-table có $5$ mở rộng tuyến tính. Đó là số Catalan $C_3$, và điều tương tự đúng với mọi độ dài.

::: proposition prop:lnx-catalan (Lưới có hai hàng) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $n \ge 1$, và cho $P_n$ là tập sắp thứ tự trên $a_1, \dots, a_n, b_1, \dots, b_n$ với $a_1 < \dots < a_n$, $b_1 < \dots < b_n$ và $a_i < b_j$ khi $i \le j$. Khi đó $e(P_n)$ là số Catalan $C_n = \frac{1}{n + 1} \binom{2n}{n}$.
:::

::: proof
Như trong @ex:lnx-grid-table, các tập dưới của $P_n$ là các tập $D_{i, j} = \{a_1, \dots, a_i, b_1, \dots, b_j\}$ với $0 \le j \le i \le n$. Cho $L$ là một mở rộng tuyến tính. Theo @prop:lnx-last, đoạn đầu có độ dài $t$ của nó là một tập dưới $D_{i, j}$ với $i + j = t$. Từ một đoạn đầu sang đoạn đầu tiếp theo, có một phần tử được thêm vào: $a_{i+1}$ đưa điểm $(i, j)$ tới $(i + 1, j)$, và $b_{j+1}$ đưa nó tới $(i, j + 1)$. Vậy $L$ cho một đường đi trên lưới từ $(0, 0)$ đến $(n, n)$ với các bước sang phải và lên trên, mà mọi điểm của nó đều có $j \le i$.

Ngược lại, một đường đi như vậy cho một danh sách các phần tử: một bước sang phải từ $(i, j)$ thêm $a_{i+1}$, và một bước lên trên thêm $b_{j+1}$. Mỗi điểm $(i, j)$ của đường đi có $j \le i$, nên $b_j$ đứng sau $a_j$, và hai xích được liệt kê theo thứ tự của chúng. Vậy danh sách là một mở rộng tuyến tính, và hai ánh xạ là ngược của nhau.

Theo @cor:bin-paths-below trong D1, với $m = n$, số các đường đi này là $\binom{2n}{n} - \binom{2n}{n - 1} = \frac{1}{n + 1} \binom{2n}{n}$. Theo @thm:catalan-formula, số này là $C_n$.
:::

Chương trình xác nhận $e(P_n) = 1, 2, 5, 14, 42, 132, 429$ với $n = 1, \dots, 7$. Tập sắp thứ tự $P_n$ là tích của một xích hai phần tử với một xích $n$ phần tử.

::: check chk:lnx-counting

1. Cho $P$ có các phần tử $a, b, c, d$ và chỉ có các quan hệ $a < c$, $b < c$ và $b < d$. Liệt kê tám tập dưới của nó và điền bảng của @alg:lnx-count. $e(P)$ bằng bao nhiêu?
2. Tính $e((2 + 1) \oplus (2 + 1))$ và $e((2 + 1) + (2 + 1))$.
3. Khi một danh sách gồm mọi phần tử không phải là một mở rộng tuyến tính, tập gồm $k$ phần tử đầu tiên của nó có là một tập dưới không? Nêu một ví dụ.
:::
