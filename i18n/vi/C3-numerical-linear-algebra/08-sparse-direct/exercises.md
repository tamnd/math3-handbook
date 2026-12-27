---
title: Bài tập
source: content/C3-numerical-linear-algebra/08-sparse-direct/exercises.md
source_hash: "8deed159"
translator: agent
reviewed_by: ""
---

::: exercise exr:spm-csr-4x4 {level=1}
Cho $A = \begin{pmatrix} 5 & 0 & 1 & 0 \\ 0 & 2 & 0 & 0 \\ 3 & 0 & 4 & 7 \\ 0 & 6 & 0 & 8 \end{pmatrix}$.

1. Viết các mảng CSR của $A$, đếm từ 0.
2. Làm theo @alg:spm-csr-matvec với $x = (1, 1, 1, 1)^{\mathsf T}$ và so sánh với tổng các hàng của $A$.
:::

::: exercise exr:spm-five-point-count {level=1}
1. Chứng minh rằng ma trận 5 điểm của lưới $k \times k$ có $k^{2} + 4k(k - 1)$ phần tử khác không.
2. Chứng minh rằng tam giác dưới của nó, kể cả đường chéo, có $3k^{2} - 2k$ phần tử khác không, 21 với $k = 3$ và 2,640 với $k = 30$.
3. Với $k$ nào thì tỉ lệ phần tử khác không của $A$ dưới 1%?
:::

::: exercise exr:spm-arrow-orders {level=1}
Cho $A$ là ma trận đối xứng cấp 4 với $a_{jj} = 4$ với mọi $j$, $a_{1j} = a_{j1} = 1$ với $j = 2, 3, 4$, và các số không ở chỗ khác.

1. Tìm cấu trúc của $L$ theo thứ tự này và theo thứ tự $2, 3, 4, 1$, và đếm phần lấp đầy.
2. Tính $L$ theo thứ tự $2, 3, 4, 1$.
:::

::: exercise exr:spm-etree-tridiagonal {level=2}
Cho $A$ là một ma trận ba đường chéo đối xứng xác định dương cấp $n$ với $a_{i,i+1} \ne 0$ với mọi $i$.

1. Chứng minh rằng $L$ không có phần tử lấp đầy và cây khử là đường đi $1, 2, \dots, n$.
2. Với $n = 7$, đánh số các điểm của đường đi theo thứ tự $1, 3, 5, 7, 2, 4, 6$. Tìm phần lấp đầy, số phần tử khác không của $L$ và cây khử. Cây có bao nhiêu tầng?
3. Vì sao thứ tự này tốt hơn khi có nhiều bộ xử lý, dù nó có nhiều phần tử khác không hơn?
:::

::: exercise exr:spm-etree-arrow-star {level=2}
Cho $A$ là ma trận mũi tên cấp $n$ (@prop:spm-arrow).

1. Khi hàng dày đặc đứng cuối, chứng minh rằng cây khử là một hình sao có gốc $n$.
2. Khi hàng dày đặc đứng đầu, chứng minh rằng cây là đường đi $1, 2, \dots, n$.
3. Kiểm tra @thm:spm-etree-rows cho hàng $n$ theo cả hai thứ tự.
:::

::: exercise exr:spm-half-bandwidth {level=2}
1. Chứng minh rằng ma trận 5 điểm của lưới $k \times k$ theo thứ tự tự nhiên có nửa độ rộng băng $\beta = k$.
2. Lưới có hai điểm cách nhau $2k - 2$ trong đồ thị. Chứng minh rằng mọi thứ tự của lưới đều có nửa độ rộng băng $\beta \ge (k + 1)/2$.
3. Đánh số lưới theo các đường chéo, trước hết các điểm có $i + j = 2$, rồi $i + j = 3$, và cứ thế. Nửa độ rộng băng là bao nhiêu?
:::

::: exercise exr:spm-rcm-hand {level=2}
Lấy đồ thị của @fig:spm-graph: chu trình $1, 2, \dots, 8$ với dây cung $\{1, 5\}$.

1. Chạy Cuthill-McKee bằng tay, phá thế hòa bằng số nhỏ nhất. Viết các tầng của phép tìm kiếm.
2. Đảo ngược thứ tự. Tìm nửa độ rộng băng, bao và $\operatorname{nnz}(L)$.
3. So sánh với thứ tự tự nhiên, và kiểm tra @thm:spm-envelope-fill theo cả hai thứ tự.
:::

::: exercise exr:spm-min-degree-grid {level=2}
Chạy @alg:spm-min-degree bằng tay trên lưới $3 \times 3$, với các điểm được đánh số theo từng hàng và thế hòa được phá bằng số nhỏ nhất.

1. Viết thứ tự và các phần tử lấp đầy.
2. So sánh $\operatorname{nnz}(L)$ với hai thứ tự của @fig:spm-etree.
:::

::: exercise exr:spm-transpose {level=2}
1. Viết một thuật toán tính dạng CSC từ dạng CSR trong $O(n + \operatorname{nnz}(A))$ phép toán. Chứng minh rằng các chỉ số hàng trong mỗi cột ra theo thứ tự tăng dần.
2. Áp dụng nó cho ma trận của @exr:spm-csr-4x4.
:::

::: exercise exr:spm-tree-order {level=2}
Cho $G(A)$ là một cây $T$, và chọn một gốc $r$ của $T$.

1. Đánh số các đỉnh sao cho mỗi đỉnh đứng trước cha của nó trong $T$. Chứng minh rằng $L$ không có phần tử lấp đầy và cây khử là $T$.
2. Với một đồ thị có một chu trình, có luôn tồn tại một thứ tự không có phần tử lấp đầy không?
:::

::: exercise exr:spm-prove-fill-path {level=3}
Chứng minh @thm:spm-fill-path theo một cách thứ hai, không dùng các đồ thị khử. Dùng công thức

$$l_{ij} = \frac{1}{l_{jj}} \Big( a_{ij} - \sum_{t < j} l_{it} l_{jt} \Big), \quad i > j,$$

và quy nạp theo $j$. Giả sử, như trong chương, rằng không có triệt tiêu nào xảy ra.
:::

::: exercise exr:spm-prove-etree-rows {level=3}
Cho $S$ là tập ở dòng 2 của @alg:spm-sparse-cholesky với hàng $k$.

1. Chứng minh rằng $S$ là tập các cột $j < k$ với $l_{kj} \ne 0$.
2. Cho $j \in S$ và $l_{ij} \ne 0$ với $j < i < k$. Chứng minh rằng $i \in S$. Đây là sự kiện mà dòng 7 cần.
3. Chứng minh rằng thời gian của dòng 2 là $O(\lvert S \rvert)$.
:::

::: exercise exr:spm-prove-envelope {level=3}
Chứng minh @thm:spm-envelope-fill theo một cách thứ hai, từ hệ $L_{11} \ell_{12} = a_{12}$ cho hàng $i$ của $L$ trong phép phân tích nhìn lên.
:::

::: exercise exr:spm-prove-nd-grid {level=3}
Cho $A$ là ma trận 7 điểm của lưới $k \times k \times k$, với $k = 2^{p} - 1$ và $n = k^{3}$. Chia cắt lồng nhau cắt mỗi hộp bằng mặt phẳng giữa vuông góc với cạnh dài nhất của nó.

1. Chứng minh rằng một tập tách của một hộp cạnh khoảng $m$ có khoảng $m^{2}$ điểm và một biên gồm nhiều nhất $6m^{2}$ điểm.
2. Chứng minh rằng $\operatorname{nnz}(L) = O(n^{4/3})$ và $W = O(n^{2})$.
3. Chứng minh rằng tập tách đầu tiên cho một khối dày đặc cấp $k^{2}$, nên các cận này là chặt với thứ tự này.
:::

::: exercise exr:spm-hmr {level=4 source=hoffmanmartinrose1973}
Chứng minh @thm:spm-hmr-lower. Xét bước đầu tiên mà tại đó một hàng hoặc một cột nào đó của lưới bị khử hoàn toàn. Chứng minh rằng khoảng $k$ điểm còn lại được nối với tập đã bị khử và tạo thành một clique. Kết luận rằng khối lượng công việc ít nhất là $c k^{3}$.
:::

::: exercise exr:spm-planar {level=4 source=lipton1979}
Chứng minh @prop:spm-planar-separator với một hằng số yếu hơn. Lấy các tầng của một cây tìm kiếm theo chiều rộng của một đồ thị phẳng liên thông. Tìm hai tầng có kích thước không quá $\sqrt{n}$ gần chính giữa. Tách phần giữa chúng bằng một chu trình cơ bản của một phép tam giác phân.
:::

::: exercise exr:spm-compute-orders {level=2 compute=true}
Dùng gói `examples/C3/sparse` hoặc chương trình của riêng bạn.

1. Với lưới $k \times k$ với $k = 10, 30, 50, 100$, tính $\operatorname{nnz}(L)$ và $W$ theo bốn thứ tự của chương.
2. Khớp $\operatorname{nnz}(L) \approx c k^{\alpha}$ trên $k = 50$ và $100$, và so sánh $\alpha$ với lý thuyết.
3. Thứ tự nào tốt nhất với $k$ nào? Câu trả lời có thay đổi với khối lượng công việc không?
:::

::: exercise exr:spm-lean-count {level=2 lean=true}
Trong Lean với Mathlib, định nghĩa ma trận 5 điểm của lưới $3 \times 3$ là `gridA : Matrix (Fin 9) (Fin 9) ℤ`, với các điểm được đánh số theo từng hàng bắt đầu từ 0. Chứng minh rằng nó có đúng 33 phần tử khác không và nó đối xứng.
:::

::: lean exr:spm-lean-count
:::

## Cùng trao đổi

- Một đồng nghiệp lưu một ma trận cấp $10^{6}$ với 5 phần tử khác không mỗi hàng thành một mảng dày đặc “để giữ cho mã đơn giản”. Bạn sẽ nói gì?
- Bậc nhỏ nhất thường cho ít phần tử khác không hơn, nhưng chia cắt lồng nhau có một cận được chứng minh và một cây thấp. Bạn sẽ chọn cái nào cho một thư viện?
- Định lý đường đi lấp đầy bỏ qua sự triệt tiêu. Tìm một ma trận nhỏ mà ở đó sự triệt tiêu làm một phần tử lấp đầy được dự đoán bằng không. Một chương trình có nên dùng số không này không?
- Dự án nhỏ: đọc một ma trận ở định dạng Matrix Market, sắp lại thứ tự của nó bằng Cuthill-McKee ngược và bằng bậc nhỏ nhất, và vẽ biểu đồ mẫu thưa của $A$ và $L$.
