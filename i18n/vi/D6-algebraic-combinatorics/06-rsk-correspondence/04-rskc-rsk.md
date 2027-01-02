---
title: "Ma trận"
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/04-rskc-rsk.md
source_hash: "f547718c"
translator: agent
reviewed_by: ""
---

Knuth đã mở rộng tương ứng này từ các từ sang các ma trận [@knuth1970]. Khi đó cả hai bảng Young đều là nửa chuẩn, và song ánh chứng minh đẳng thức Cauchy của Chương 4 bằng phép đếm. Trong mục này, một ma trận $A = (a_{ij})_{i, j \ge 1}$ có các phần tử trong $\mathbb{N}$, và chỉ có hữu hạn phần tử khác 0. Các tổng theo hàng của nó là $r_i = \sum_j a_{ij}$, và các tổng theo cột của nó là $c_j = \sum_i a_{ij}$. Chương 3 gọi một bảng như vậy, với các tổng theo hàng và các tổng theo cột cho trước, là một [[contingency-table|bảng có tổng biên cho trước]].

## Bảng hai dòng

*Bảng hai dòng* của $A$ liệt kê mỗi cặp $(i, j)$ đúng $a_{ij}$ lần, dưới dạng một cột với $i$ ở trên và $j$ ở dưới. Các cột được xếp theo thứ tự từ điển: trước hết theo số ở trên, và với các số ở trên bằng nhau thì theo số ở dưới. Ta viết bảng đó là

$$ \begin{pmatrix} i_1 & i_2 & \cdots & i_N \\ j_1 & j_2 & \cdots & j_N \end{pmatrix} , \qquad N = \sum_{i, j} a_{ij} . $$

Vậy $i_1 \le i_2 \le \dots \le i_N$, và $j_k \le j_{k+1}$ mỗi khi $i_k = i_{k+1}$. Ngược lại, mỗi bảng có hai tính chất này đến từ đúng một ma trận: $a_{ij}$ là số cột bằng $(i, j)$. Một hoán vị $w \in S_n$ cho bảng có dòng trên $1, 2, \dots, n$ và dòng dưới $w_1, \dots, w_n$. Đây là bảng của ma trận hoán vị có $a_{i, w_i} = 1$.

Bây giờ ta chèn dòng dưới và ghi lại dòng trên. Đặt $P_0 = Q_0 = \varnothing$. Với $k = 1, \dots, N$, đặt $P_k = P_{k-1} \leftarrow j_k$, và gọi $Q_k$ là $Q_{k-1}$ thêm số $i_k$ ở ô mới của $P_k$. Cặp của $A$ là $(P, Q) = (P_N, Q_N)$. Với một ma trận hoán vị, đây là cặp $(P(w), Q(w))$ của @sec:rskc-robinson-schensted.

Lấy ma trận có các hàng $1\;2$ và $1\;0$. Bảng hai dòng của nó có dòng trên $1, 1, 1, 2$ và dòng dưới $1, 2, 2, 1$. Các phép chèn cho $P = 1$, rồi $1\,2$, rồi $1\,2\,2$, và cuối cùng $1\,1\,2 \mid 2$, vì số $1$ cuối cùng đẩy một số $2$ xuống hàng $2$. Ba ô mới đầu tiên nằm ở hàng $1$ và nhận số $1$ trong $Q$. Ô mới cuối cùng là $(2, 1)$, với số $2$. Vậy $P = 1\,1\,2 \mid 2$ và $Q = 1\,1\,1 \mid 2$. Các số $1$ và $2$ mỗi số xuất hiện hai lần trong $P$, mỗi lần ứng với một đơn vị của các tổng theo cột $c_1 = c_2 = 2$. Trong $Q$, số $1$ xuất hiện ba lần và số $2$ một lần, đúng như các tổng theo hàng $r_1 = 3$ và $r_2 = 1$ cho biết. @fig:rskc-array cho một ví dụ lớn hơn.

::: figure fig:rskc-array {fig=d6-rskc-array width=0.97}
Bên trái: một ma trận $A$ có các hàng $1\;0\;1$, $1\;1\;0$ và $0\;1\;1$. Ở giữa, sau một mũi tên: bảng hai dòng của nó, với dòng trên $1\,1\,2\,2\,3\,3$ và dòng dưới $1\,3\,1\,2\,2\,3$. Bên phải, sau mũi tên thứ hai: bảng Young $P$ có các hàng $1\,1\,2\,2\,3 \mid 3$, và bên dưới nó là bảng Young $Q$ có các hàng $1\,1\,2\,3\,3 \mid 2$. Mỗi số $1, 2, 3$ xuất hiện hai lần trong $P$ và hai lần trong $Q$, vì mọi tổng theo hàng và mọi tổng theo cột của $A$ đều bằng $2$.
:::

Chương trình của chúng tôi tính cặp bằng vòng lặp sau. Đó cũng là vòng lặp cho các từ, trong đó dòng trên là $1, 2, \dots, n$.

```go file=examples/D6/rsk/rsk.go region=rsk-array
for k := range bottom {
    var r int
    p, r, _ = insert(p, bottom[k], dual)
    if r == len(q) {
        q = append(q, nil)
    }
    q[r] = append(q[r], top[k]) // Q gets the new cell of P
}
```

## Song ánh

::: theorem thm:rskc-rsk (Tương ứng RSK) {lean="none: Mathlib không có phép chèn theo hàng"}
Xét các ma trận có các phần tử trong $\mathbb{N}$ và chỉ có hữu hạn phần tử khác 0. Ánh xạ $A \mapsto (P, Q)$ là một song ánh từ tập các ma trận này lên tập các cặp $(P, Q)$ gồm hai bảng Young nửa chuẩn cùng hình dạng. Số lần xuất hiện của số $j$ trong $P$ bằng tổng theo cột $c_j$ của $A$. Số lần xuất hiện của số $i$ trong $Q$ bằng tổng theo hàng $r_i$. Nói riêng, các ma trận cỡ $m \times n$ ứng với các cặp trong đó $P$ có các số không quá $n$ và $Q$ có các số không quá $m$.

Song ánh này là **tương ứng RSK**, theo tên Robinson, Schensted và Knuth.
:::

Kế hoạch của chứng minh có bốn bước:

1. Cặp có các trọng số như đã phát biểu, và $Q$ là bảng Young nửa chuẩn, vì mỗi khối các số ở trên bằng nhau điền một dải ngang.
2. Một ánh xạ ngược bỏ các ô chứa số lớn nhất của $Q$, từ phải sang trái.
3. Ánh xạ ngược hoàn tác phép chèn, bằng quy nạp theo $N$.
4. Ánh xạ ngược luôn cho một bảng hai dòng theo thứ tự từ điển, và phép chèn bảng này cho lại cặp ban đầu.

::: proof
Bước 1. $P$ là bảng Young nửa chuẩn theo @prop:rskc-insertion, và các số của nó là các chữ $j_1, \dots, j_N$. Chữ $j$ xuất hiện $c_j$ lần trong các chữ đó. Các số của $Q$ là $i_1, \dots, i_N$, và $i$ xuất hiện $r_i$ lần. Gọi $\lambda^{(i)}$ là hình dạng của $P_k$ sau cột cuối cùng có số ở trên không quá $i$. Các cột có số ở trên bằng $i$ tạo thành một khối, và các số ở dưới của chúng không giảm. Theo nhận xét sau @lem:rskc-row-bumping, các ô mới của chúng tạo thành dải ngang $\lambda^{(i)}/\lambda^{(i-1)}$. Các ô này đúng là các ô của $Q$ chứa số $i$. Vậy $Q$ là một bảng Young nửa chuẩn theo @lem:ptab-strips.

Bước 2. Cho $(P, Q)$ là một cặp gồm hai bảng Young nửa chuẩn cùng hình dạng có $N \ge 1$ ô. Gọi $i$ là số lớn nhất của $Q$, và gọi $c$ là ô ngoài cùng bên phải của $Q$ chứa số $i$. Khi đó $c$ là một góc. Một ô ở bên phải $c$ sẽ chứa một số $\ge i$, tức là bằng $i$, trái với cách chọn $c$. Một ô ở bên dưới $c$ sẽ chứa một số lớn hơn $i$. Phép đẩy ngược từ $c$ trong $P$ cho một bảng Young $P'$ và một chữ $j$. Gọi $Q'$ là $Q$ bỏ đi ô $c$. Khi đó $(P', Q')$ vẫn là một cặp gồm hai bảng Young nửa chuẩn cùng hình dạng. Ánh xạ $\Phi(P, Q) = \bigl( (P', Q'), (i, j) \bigr)$ tách ra cột cuối cùng $(i, j)$. Lặp lại nó $N$ lần. Ta được các cột $(i_N, j_N), (i_{N-1}, j_{N-1}), \dots, (i_1, j_1)$ theo thứ tự này.

Bước 3. Cho $A$ có bảng hai dòng với các cột $(i_k, j_k)$, và gọi $(P, Q)$ là cặp của nó. Số lớn nhất của $Q$ là $i_N$. Các ô của $Q$ chứa số $i_N$ đã được khối cột cuối cùng tạo ra, từ trái sang phải theo bước 1. Vậy ô ngoài cùng bên phải trong chúng là ô mới của $P_N = P_{N-1} \leftarrow j_N$. Theo @prop:rskc-insertion, phép đẩy ngược từ ô này cho lại $P_{N-1}$ và $j_N$, và $Q'$ là $Q_{N-1}$. Vậy $\Phi(P, Q) = ((P_{N-1}, Q_{N-1}), (i_N, j_N))$, và bằng quy nạp theo $N$, ánh xạ lặp lại cho lại bảng hai dòng của $A$.

Bước 4. Cho $(P, Q)$ là một cặp bất kỳ có $N$ ô, và giả sử $\Phi$ tách ra $(i, j)$ với ô $c$. Nếu $N \ge 2$, giả sử $\Phi(P', Q')$ tách ra $(i', j')$ với ô $c'$. Trước hết, $i' \le i$, vì $i$ là số lớn nhất của $Q$. Tiếp theo, giả sử $i' = i$. Khi đó $c'$ là ô ngoài cùng bên phải chứa số $i$ trong $Q'$. Các ô của $Q$ chứa số $i$ nằm ở các cột khác nhau, và $c$ là ô ngoài cùng bên phải trong chúng. Vậy $c'$ nằm hẳn về bên trái $c$. Nó cũng nằm thấp hơn $c$ hoặc cùng hàng với $c$. Nếu không, xét ô nằm ở hàng của $c$ và cột của $c'$. Số của nó trong $Q$ sẽ lớn hơn $i$, do cột của $c'$. Số đó cũng sẽ không quá $i$, do hàng của $c$. Gọi $P''$ là thành phần thứ nhất của $\Phi(P', Q')$. Theo @prop:rskc-insertion, $P$ nhận được từ $P''$ bằng cách chèn $j'$ rồi chèn $j$, với các ô mới lần lượt là $c'$ và $c$. Nếu $j' > j$, phần 2 của @lem:rskc-row-bumping đặt $c$ thấp hơn hẳn $c'$, điều này sai. Vậy $j' \le j$. Do đó các cột được tách ra theo thứ tự từ điển, và chúng tạo thành bảng hai dòng của một ma trận $A$. Bằng quy nạp theo $N$, phép chèn $N - 1$ cột đầu tiên của bảng này cho $(P', Q')$. Sau đó phép chèn $j$ tạo ra ô $c$ theo @prop:rskc-insertion, và $Q$ nhận số $i$ ở đó. Vậy cặp của $A$ là $(P, Q)$.

Các bước 3 và 4 chỉ ra rằng phép chèn và ánh xạ lặp lại $\Phi$ là ánh xạ ngược của nhau. Với các ma trận cỡ $m \times n$, mọi số ở trên đều không quá $m$ và mọi số ở dưới đều không quá $n$, và ngược lại.
:::

Với ma trận có các hàng $1\;2$ và $1\;0$, ánh xạ ngược bắt đầu với $P = 1\,1\,2 \mid 2$ và $Q = 1\,1\,1 \mid 2$. Số lớn nhất $2$ của $Q$ nằm ở ô $(2, 1)$. Phép đẩy ngược lấy $2$ ra khỏi ô này, và $2$ chiếm chỗ của số $1$ ngoài cùng bên phải ở hàng $1$. Vậy cột cuối cùng là $(2, 1)$, và phần còn lại là $P = 1\,2\,2$, $Q = 1\,1\,1$. Sau đó ba ô của hàng $1$ cho các cột $(1, 2)$, $(1, 2)$ và $(1, 1)$, theo thứ tự này. Chương trình kiểm thử của chúng tôi đã kiểm tra song ánh theo cả hai chiều. Nó lấy mọi cặp bảng Young nửa chuẩn cùng một hình dạng có không quá $5$ ô và các số không quá $3$. Nó cũng lấy $1500$ ma trận ngẫu nhiên cỡ không quá $4 \times 4$ với các phần tử không quá $3$.

## Đẳng thức Cauchy bằng phép đếm

Với một bảng Young nửa chuẩn $T$, ta viết $x^T = \prod_i x_i^{\alpha_i}$, trong đó $\alpha_i$ là số các số $i$ của $T$. Vậy $s_\lambda(x) = \sum_T x^T$, lấy tổng theo các bảng Young nửa chuẩn có hình dạng $\lambda$ (@def:schf-schur).

::: corollary cor:rskc-cauchy (Đẳng thức Cauchy qua tương ứng RSK) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trong $\mathbb{Z}[\![x, y]\!]$,

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_{\lambda} s_\lambda(x) \, s_\lambda(y) . $$

Cho $\alpha$ và $\beta$ là các dãy trong $\mathbb{N}$ chỉ có hữu hạn số hạng khác 0. Đếm các ma trận có các tổng theo hàng $\alpha$ và các tổng theo cột $\beta$. Số các ma trận đó bằng số các cặp $(P, Q)$ gồm hai bảng Young nửa chuẩn cùng hình dạng sao cho $P$ có trọng số $\beta$ và $Q$ có trọng số $\alpha$.
:::

::: proof
Khai triển mỗi thừa số thành $1/(1 - x_i y_j) = \sum_{a \ge 0} (x_i y_j)^a$. Một số hạng của tích chọn một số mũ $a_{ij} \ge 0$ cho mỗi cặp $(i, j)$, với chỉ hữu hạn $a_{ij} \ne 0$. Số hạng đó là đơn thức $\prod_{i, j} (x_i y_j)^{a_{ij}} = x^{r} y^{c}$, trong đó $r$ và $c$ là các tổng theo hàng và các tổng theo cột của $A = (a_{ij})$. Một đơn thức $x^r y^c$ chỉ đến từ hữu hạn ma trận. Thật vậy, $a_{ij} \ne 0$ chỉ khi $r_i \ne 0$ và $c_j \ne 0$, và mọi phần tử đều không quá $\sum_i r_i$. Vậy tích bằng $\sum_A x^{r(A)} y^{c(A)}$ trong $\mathbb{Z}[\![x, y]\!]$. Theo @thm:rskc-rsk, cặp $(P, Q)$ của $A$ có $x^Q = x^{r(A)}$ và $y^P = y^{c(A)}$, và mỗi cặp cùng hình dạng đến từ đúng một $A$. Do đó

$$ \sum_A x^{r(A)} y^{c(A)} = \sum_\lambda \sum_{P, Q} x^Q y^P = \sum_\lambda s_\lambda(x) \, s_\lambda(y) , $$

trong đó $P$ và $Q$ chạy qua các bảng Young nửa chuẩn có hình dạng $\lambda$. Hệ số của $x^\alpha y^\beta$ ở hai vế cho khẳng định thứ hai.
:::

Chương 4 đã chứng minh cùng đẳng thức này (@thm:schf-cauchy) từ các định thức luân phiên, và Chương 3 đã viết vế trái thành $\sum_\lambda h_\lambda(x) m_\lambda(y)$ (@thm:hinn-cauchy-kernel). Chứng minh ở đây hoàn toàn không dùng tính toán đại số. Nó cho các số hạng của hai vế ứng với nhau từng cái một. Với ma trận của @fig:rskc-array, số hạng $x_1^2 x_2^2 x_3^2 \, y_1^2 y_2^2 y_3^2$ ở vế trái ứng với số hạng $x^Q y^P$ của cặp trong hình.

::: check chk:rskc-rsk
1. Viết ra bảng hai dòng của ma trận có các hàng $0\;2$ và $1\;1$.
2. Tính cặp $(P, Q)$ của ma trận ở câu 1, và kiểm tra các trọng số.
3. Đếm các ma trận cỡ $2 \times 2$ có các tổng theo hàng $(1, 1)$ và các tổng theo cột $(1, 1)$. Sau đó đếm các cặp bảng Young nửa chuẩn cùng hình dạng sao cho cả $P$ và $Q$ đều có trọng số $(1, 1)$.
:::
