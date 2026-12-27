---
title: Đồ thị của một ma trận
source: content/C3-numerical-linear-algebra/08-sparse-direct/03-spm-graph.md
source_hash: "8b32bded"
translator: agent
reviewed_by: ""
---

Từ đây trở đi $A$ là ma trận đối xứng xác định dương cấp $n$, với $A = LL^{\mathsf T}$ (@thm:cholesky). Một phép sắp lại thứ tự $PAP^{\mathsf T}$ lại là ma trận đối xứng xác định dương, nên ta có thể chọn thứ tự chỉ vì tính thưa. Công cụ cho lựa chọn này là một đồ thị.

::: definition def:spm-matrix-graph (Đồ thị của ma trận)
Cho $A$ là một ma trận $n \times n$ có mẫu thưa đối xứng. **Đồ thị của ma trận** $A$ là đồ thị $G(A)$ có các đỉnh $1, \dots, n$ và một cạnh $\{i, j\}$ cho mỗi cặp $i \ne j$ với $a_{ij} \ne 0$.
:::

::: lean def:spm-matrix-graph
:::

Ma trận kề của $G(A)$ (@def:adjacency-matrix) có số 1 ở chỗ $A$ có một phần tử khác không ngoài đường chéo. Một phép sắp lại thứ tự cho các đỉnh những số mới và giữ nguyên đồ thị. Vậy một thứ tự của các ẩn là một cách đánh số các đỉnh. Đồ thị của ma trận 5 điểm chính là lưới, và ma trận đó là ma trận Laplace của đồ thị (@def:graph-laplacian) cộng với một ma trận đường chéo không âm. @fig:spm-graph cho thấy một ví dụ nhỏ hơn.

::: figure fig:spm-graph {fig=c3-spm-graph width=0.85}
(a) Mẫu của một ma trận đối xứng cấp 8 với 26 phần tử khác không: đường chéo, các phần tử kề với nó, các góc $(1, 8)$ và $(8, 1)$, và cặp $(1, 5)$, $(5, 1)$. (b) Đồ thị của nó: chu trình $1, 2, \dots, 8$ với dây cung $\{1, 5\}$. Mỗi đỉnh có số đỉnh kề bằng số phần tử khác không ngoài đường chéo trên hàng của nó.
:::

## Các đồ thị khử

Hãy nhớ lại từ C1 một bước khử làm gì với mẫu (@prop:dls-graph-elimination). Đồ thị của ma trận còn lại mới là đồ thị cũ bỏ đi đỉnh $j$, với mọi đỉnh kề của $j$ được nối với nhau từng đôi một. Các cạnh mới là phần tử lấp đầy (@def:dls-fill-in).

Vậy cho $G_0 = G(A)$. Với $j = 1, \dots, n$, đồ thị khử $G_j$ trên các đỉnh $j + 1, \dots, n$ thu được từ $G_{j-1}$ bằng cách bỏ $j$ và nối các đỉnh kề của nó. Cột $j$ của $L$ có các phần tử khác không bên dưới đường chéo ở các hàng của các đỉnh kề của $j$ trong $G_{j-1}$.

Một phần tử cũng có thể trở thành 0 do triệt tiêu chính xác, điều mà mẫu không thể dự đoán. Vì vậy các chương trình làm việc với cấu trúc của $L$: đường chéo, và các $(i, j)$ với $\{i, j\}$ là một cạnh của $G_{j-1}$. Trong chương này, “$l_{ij} \ne 0$” có nghĩa là $(i, j)$ nằm trong cấu trúc.

Ví dụ: @fig:spm-elimination cho thấy ba bước đầu tiên với đồ thị của @fig:spm-graph. Bước đầu tiên tạo ra các cạnh lấp đầy $\{2, 5\}$, $\{2, 8\}$ và $\{5, 8\}$. Ở bước 4, các đỉnh kề 5 và 8 của đỉnh 4 đã được nối với nhau. Ở bước 5, các đỉnh kề 6 và 8 chưa được nối, và $\{6, 8\}$ là phần tử lấp đầy cuối cùng. Vậy $L$ có 17 phần tử của tam giác dưới của $A$ và 7 phần tử lấp đầy, tổng cộng 24.

::: figure fig:spm-elimination {fig=c3-spm-elimination width=0.95}
Các đồ thị khử của @fig:spm-graph. (a) Sau khi bỏ đỉnh 1 (rỗng), các đỉnh kề 2, 5 và 8 của nó được nối với nhau từng đôi một: ba cạnh lấp đầy (nét đứt). (b) Đỉnh 2 có các đỉnh kề 3, 5 và 8, điều này thêm $\{3, 5\}$ và $\{3, 8\}$. (c) Đỉnh 3 thêm $\{4, 8\}$. Phần tử lấp đầy thứ bảy, $(8, 6)$, đến từ bước tại đỉnh 5.
:::

## Định lý đường đi lấp đầy

Một định lý của Rose, Tarjan và Lueker đọc cấu trúc của $L$ trực tiếp từ đồ thị của $A$ [@rose1976].

::: lemma lem:spm-elimination-path (Các cạnh của các đồ thị khử) {lean="none: các đồ thị khử G_k được bài định nghĩa qua các bước của phép khử ký hiệu, mà Mathlib không mô hình hóa"}
Cho $0 \le k < u, w$. Khi đó $\{u, w\}$ là một cạnh của $G_k$ khi và chỉ khi $G(A)$ có một đường đi từ $u$ tới $w$ mà mọi đỉnh trong của nó đều không lớn hơn $k$.
:::

::: proof
Quy nạp theo $k$. Với $k = 0$, đường đi không có đỉnh trong, nên nó là một cạnh của $G_0$.

Cho $k \ge 1$, và cho $u, w > k$. Giả sử $\{u, w\}$ là một cạnh của $G_k$. Nếu nó là một cạnh của $G_{k-1}$, giả thiết quy nạp cho đường đi. Nếu không, $u$ và $w$ đều là đỉnh kề của $k$ trong $G_{k-1}$. Giả thiết quy nạp cho một đường đi từ $u$ tới $k$ và một đường đi từ $k$ tới $w$, với các đỉnh trong không lớn hơn $k - 1$. Ghép chúng lại, và cắt bỏ mọi vòng lặp. Kết quả là một đường đi từ $u$ tới $w$ với các đỉnh trong không lớn hơn $k$.

Ngược lại, lấy một đường đi từ $u$ tới $w$ với các đỉnh trong không lớn hơn $k$. Nếu $k$ không nằm trên nó, $\{u, w\}$ là một cạnh của $G_{k-1}$ theo giả thiết quy nạp, và việc bỏ $k$ giữ nguyên cạnh này. Nếu $k$ nằm trên nó, $k$ cắt nó thành hai đường đi với các đỉnh trong không lớn hơn $k - 1$. Vậy $\{u, k\}$ và $\{k, w\}$ là các cạnh của $G_{k-1}$, và bước $k$ nối $u$ với $w$.
:::

::: theorem thm:spm-fill-path (Định lý đường đi lấp đầy) {lean="none: phát biểu giả thiết không có triệt tiêu, một giả thiết cấu trúc mà bài để ở mức không hình thức, và Mathlib không có phân tích Cholesky ký hiệu"}
Cho $i > j$. Khi đó $l_{ij} \ne 0$ khi và chỉ khi $G(A)$ có một đường đi từ $i$ tới $j$ mà mọi đỉnh trong của nó đều nhỏ hơn $j$.
:::

::: proof
Theo định nghĩa, $l_{ij} \ne 0$ có nghĩa là $\{i, j\}$ là một cạnh của $G_{j-1}$. Áp dụng @lem:spm-elimination-path với $k = j - 1$.
:::

Ta gọi một đường đi như vậy là một đường đi lấp đầy. Một cạnh của $G(A)$ là một đường đi lấp đầy, nên mọi phần tử khác không của $A$ vẫn là một phần tử khác không của $L$. @fig:spm-fill-path cho thấy một ví dụ.

::: figure fig:spm-fill-path {fig=c3-spm-fill-path width=0.85}
(a) Trong đồ thị của @fig:spm-graph, đường đi $8, 1, 2, 3, 4$ (màu nhấn) có các đỉnh trong 1, 2 và 3, đều nhỏ hơn 4. Vậy $l_{84} \ne 0$, dù $a_{84} = 0$. (b) Cấu trúc của $L$, với các phần tử của $A$ màu đen và 7 phần tử lấp đầy màu nhấn; phần tử $(8, 4)$ có khung. Không có đường đi nào nối 7 và 5 qua các đỉnh nhỏ hơn 5, và $l_{75} = 0$.
:::

## Chi phí của một phép phân tích thưa

Cho $c_j$ là số phần tử khác không trong cột $j$ của $L$, kể cả đường chéo. Bước $j$ cần một phép khai căn, $c_j - 1$ phép chia, và một lần cập nhật $(c_j - 1)c_j/2$ phần tử, mỗi phần tử hai flop. Tổng cộng là

$$1 + (c_j - 1) + (c_j - 1)c_j = c_j^{2}$$

flop, và phép phân tích tốn $W = \sum_j c_j^{2}$ flop, khoảng $n^{3}/3$ với một ma trận dày đặc.

::: proposition prop:spm-band-grid (Thứ tự băng của lưới) {lean="none: phép đếm dựa trên định lý đường lấp đầy, thm:spm-fill-path, cũng chưa được phát biểu, và trên một phép đếm đường đi trong lưới"}
Cho $A$ là ma trận 5 điểm của lưới $k \times k$ theo thứ tự tự nhiên, $k \ge 2$, nên $n = k^{2}$. Với $i > j$, $l_{ij} \ne 0$ khi và chỉ khi $i - j \le k$ và cặp đó không phải là hai điểm của hàng đầu tiên của lưới cách nhau ít nhất 2. Vậy

$$\operatorname{nnz}(L) = k^{3} + k - 1,$$ {#eq:spm-band-count}

và khối lượng công việc $W$ thỏa mãn $(k^{2} - 1)^{2} < W \le k^{2}(k + 1)^{2}$.
:::

::: proof
Cho $j$ là điểm $(r, c)$. Nếu $i - j > k$, thì $l_{ij} = 0$ theo @prop:dls-band-lu. Cho $1 \le d = i - j \le k$. Nếu $i$ ở hàng $r + 1$, đường đi từ $j$ sang trái dọc theo hàng $r$ rồi xuống tới $i$ là một đường đi lấp đầy. Nếu $i$ ở hàng $r \ge 2$, đường đi từ $j$ lên trên, dọc theo hàng $r - 1$ rồi xuống tới $i$ là một đường đi lấp đầy. Nếu $i$ ở hàng 1, các đỉnh kề $i - 1$, $i + 1$ và $i + k$ của nó không nhỏ hơn $j$, nên chỉ $d = 1$ cho một đường đi lấp đầy.

Dải băng chứa $\sum_{d=1}^{k} (n - d) = k^{3} - k(k + 1)/2$ cặp, và hàng đầu tiên có $(k - 1)(k - 2)/2$ cặp bị loại. Cùng với $k^{2}$ phần tử đường chéo, ta được $k^{3} + k - 1$. Mỗi $c_j \le k + 1$, và $(k - 1)^{2}$ cột của các hàng $2, \dots, k - 1$ và điểm cuối của hàng 1 có $c_j = k + 1$.
:::

Vậy dải băng gần như bị lấp đầy hoàn toàn: khoảng $n^{3/2}$ số và $n^{2}$ flop. Với $k = 100$, nhân tử có 1,000,099 phần tử khác không, và khối lượng công việc là 100,666,897 flop.

::: check chk:spm-graph
1. Vẽ đồ thị của ma trận ba đường chéo cấp 5. Nó có những đường đi lấp đầy nào?
2. Trong @fig:spm-graph, tìm một đường đi lấp đầy cho thấy $l_{83} \ne 0$.
3. $l_{64} \ne 0$ trong @fig:spm-fill-path hay không? Tìm một đường đi lấp đầy hoặc chứng minh rằng không có đường đi nào như vậy.
:::
