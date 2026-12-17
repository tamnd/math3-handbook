---
title: Lời giải
source: content/C3-numerical-linear-algebra/08-sparse-direct/solutions.md
source_hash: "8c51ebc2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spm-opening
1. $n = 10^{6}$ và $\operatorname{nnz}(A) = k^{2} + 4k(k - 1) = 10^{6} + 3{,}996{,}000 = 4{,}996{,}000$.
2. $8 \cdot (2 \cdot 4{,}996{,}000 + 10^{6} + 1) = 87{,}936{,}008$ byte, so với $8 \cdot 10^{12}$ byte ở dạng dày đặc.
3. Các phần tử khác không ngoài đường chéo đi theo cặp $(i, j)$, $(j, i)$, và đường chéo khác không. Vậy tam giác dưới có $(\operatorname{nnz}(A) + n)/2$ phần tử khác không.
:::

::: answer chk:spm-storage
1. `Val` $= (1, 2, 3)$, `Col` $= (0, 1, 2)$, `RowPtr` $= (0, 1, 2, 3)$.
2. $8 \cdot (2 \cdot 7 \cdot 10^{6} + 10^{6} + 1) = 120{,}000{,}008$ byte.
3. CSC cho cột 5 trực tiếp. Dạng bộ ba nhận một phần tử mới ở cuối các mảng của nó.
:::

::: answer chk:spm-graph
1. Đồ thị là đường đi $1, \dots, 5$. Một đường đi giữa $i < j$ với $j - i \ge 2$ đi qua $i + 1 > i$. Vậy các đường đi lấp đầy duy nhất là các cạnh, và không có phần tử lấp đầy.
2. Đường đi $8, 1, 2, 3$ có các đỉnh trong 1 và 2, đều nhỏ hơn 3.
3. Không. Các đỉnh kề 5 và 7 của 6 lớn hơn 4, nên $l_{64} = 0$.
:::

::: answer chk:spm-etree
1. $L$ là ma trận đường chéo, nên cây là một rừng gồm $n$ gốc và không có cạnh nào.
2. Hàng 8 của $A$ có các phần tử khác không ở các cột 3, 6 và 7 bên trái đường chéo. Các đường đi $3, 7, 8$ và $6, 7, 8$ cho hàng 8 của $L$ các cột 3, 6, 7 và 8.
3. Ít nhất 12, vì các cột trên một đường đi từ một lá tới gốc phải được làm lần lượt cái này sau cái kia.
:::

::: answer chk:spm-rcm
1. $f_i = i - 1$ với $i \ge 2$, và bao là đường chéo phụ dưới, với $n - 1$ phần tử.
2. Đứng đầu: $f_i = 1$, và bao có $n(n - 1)/2$ phần tử. Đứng cuối: bao là $n - 1$ phần tử của hàng cuối.
3. Nó biến $i$ và $j$ thành $n + 1 - i$ và $n + 1 - j$, với cùng hiệu số.
:::

::: answer chk:spm-min-degree
1. Góc 1, có bậc 2, với cạnh lấp đầy $\{2, 4\}$.
2. Bước đó chỉ thay đổi các phần tử $(s, t)$ với $a_{sj} \ne 0$, $a_{it} \ne 0$, $s \ne i$ và $t \ne j$. Có nhiều nhất $c_j - 1$ hàng như vậy và $r_i - 1$ cột như vậy.
3. Ba cạnh lấp đầy $\{2, 5\}$, $\{2, 8\}$ và $\{5, 8\}$ của @fig:spm-elimination.
:::

::: answer chk:spm-nested-dissection
1. Khối $(1, 1)$ của $LL^{\mathsf T}$ cho $A_{11} = L_{11} L_{11}^{\mathsf T}$, và nhân tử Cholesky là duy nhất. Điều tương tự đúng với $A_{22}$, vì $L_{21} = 0$.
2. Trước tiên là cột giữa, các điểm 2, 5 và 8. Sau đó hai cột bên bị cắt bởi các điểm giữa 4 và 6 của chúng.
3. $20 \cdot 21/2 + 20 \cdot 30 = 810$ số và một danh sách gồm 50 chỉ số hàng.
:::

## Bài tập

::: solution exr:spm-csr-4x4
1. `Val` $= (5, 1, 2, 3, 4, 7, 6, 8)$, `Col` $= (0, 2, 1, 0, 2, 3, 1, 3)$, `RowPtr` $= (0, 2, 3, 6, 8)$.
2. $y = (6, 2, 14, 14)$, tổng các hàng của $A$.
:::

::: solution exr:spm-five-point-count
1. $(k - 2)^{2}$ điểm trong có 4 điểm lân cận, $4(k - 2)$ điểm còn lại trên các cạnh có 3, và các góc có 2. Tổng là $4k(k - 1)$, và đường chéo thêm $k^{2}$.
2. Theo @chk:spm-opening, tam giác dưới có $(2k^{2} + 4k(k - 1))/2 = 3k^{2} - 2k$ phần tử khác không.
3. Tỉ lệ $(5k^{2} - 4k)/k^{4}$ giảm theo $k$. Nó khoảng $1.09\%$ với $k = 21$ và $0.995\%$ với $k = 22$, nên $k \ge 22$.
:::

::: solution exr:spm-arrow-orders
1. Theo thứ tự đã cho, bước đầu tiên nối 2, 3 và 4 với nhau từng đôi một: $L$ đầy, với 10 phần tử khác không và 3 phần tử lấp đầy. Theo thứ tự $2, 3, 4, 1$, không có phần tử lấp đầy, và $L$ có 7 phần tử khác không.
2. $l_{11} = l_{22} = l_{33} = 2$, $l_{41} = l_{42} = l_{43} = 1/2$, và $l_{44} = \sqrt{4 - 3/4} = \sqrt{13}/2$.
:::

::: solution exr:spm-etree-tridiagonal
1. Đồ thị là một đường đi, không có phần tử lấp đầy theo @chk:spm-graph. Vậy $\operatorname{parent}(j) = j + 1$.
2. Việc khử các điểm lẻ nối các điểm kề chẵn của chúng, cho phần lấp đầy $\{2, 4\}$ và $\{4, 6\}$ theo tên cũ. Vậy $L$ có $7 + 6 + 2 = 15$ phần tử khác không. Cha là 2 với 1 và 3, là 4 với 5 và 2, và là 6 với 7 và 4. Cây có 4 tầng.
3. Các cột lẻ độc lập với nhau, nên 4 bước song song là đủ thay vì 7. Lặp lại trên các điểm chẵn, đây là phép rút gọn tuần hoàn: với $n = 2^{p} - 1$, cây có $p$ tầng.
:::

::: solution exr:spm-etree-arrow-star
1. Mỗi $j < n$ có một đỉnh kề duy nhất là $n$, nên không có phần tử lấp đầy và $\operatorname{parent}(j) = n$.
2. Bước đầu tiên làm $L$ đầy, nên $\operatorname{parent}(j) = j + 1$.
3. Đứng cuối: các cạnh $j, n$ phủ hàng $n$. Đứng đầu: đường đi từ 1 lên tới $n$ phủ nó.
:::

::: solution exr:spm-half-bandwidth
1. Các điểm lân cận của điểm mang số $v$ có các số $v \pm 1$ và $v \pm k$, và $v + k$ có xuất hiện.
2. Một đường đi gồm nhiều nhất $2k - 2$ cạnh nối các điểm mang số 1 và $k^{2}$. Mỗi cạnh thay đổi số nhiều nhất $\beta$. Vậy $k^{2} - 1 \le (2k - 2)\beta$, và $\beta \ge (k + 1)/2$.
3. Một điểm lân cận của một điểm trên đường chéo $s$ nằm trên đường chéo $s \pm 1$. Hiệu số lớn nhất của các số là $\min(s, 2k + 1 - s) \le k$, nên $\beta = k$. Với $k = 10$, thứ tự này cho 805 phần tử khác không, so với 1,009.
:::

::: solution exr:spm-rcm-hand
1. Phép tìm kiếm bắt đầu tại 2. Các tầng là $\{2\}$, $\{3, 1\}$, $\{4, 8, 5\}$ và $\{7, 6\}$, và thứ tự là $2, 3, 1, 4, 8, 5, 7, 6$.
2. Thứ tự ngược $6, 7, 5, 8, 4, 1, 3, 2$ có nửa độ rộng băng 3, bao 14, và $\operatorname{nnz}(L) = 22$.
3. Thứ tự tự nhiên có nửa độ rộng băng 7, bao 16 và 24 phần tử khác không. Theo cả hai thứ tự, $\operatorname{nnz}(L) = \lvert \operatorname{Env}(A) \rvert + 8$: $L$ lấp đầy bao của nó.
:::

::: solution exr:spm-min-degree-grid
1. Các góc 1, 3, 7, 9 đi trước, với phần lấp đầy $\{2, 4\}$, $\{2, 6\}$, $\{4, 8\}$, $\{6, 8\}$. Sau đó 2 thêm $\{4, 6\}$, và các đỉnh còn lại không thêm gì. Thứ tự là $1, 3, 7, 9, 2, 4, 5, 6, 8$.
2. $21 + 5 = 26$ phần tử khác không, so với 29 của thứ tự tự nhiên và 26 của chia cắt lồng nhau.
:::

::: solution exr:spm-transpose
1. Đếm các phần tử của mỗi cột, và đặt `ColPtr` bằng các tổng tích lũy. Sau đó đi qua các hàng theo thứ tự tăng dần và đặt mỗi phần tử vào vị trí trống tiếp theo của cột của nó. Các lượt đi tốn $O(n + \operatorname{nnz}(A))$, và các hàng ra theo thứ tự tăng dần.
2. `ColPtr` $= (0, 2, 4, 6, 8)$, `Row` $= (0, 2, 1, 3, 0, 2, 2, 3)$, `Val` $= (5, 3, 2, 6, 1, 4, 7, 8)$.
:::

::: solution exr:spm-tree-order
1. Khi $v$ bị khử, các con của nó đã bị bỏ, nên $v$ còn lại nhiều nhất một đỉnh kề, là cha của nó. Vậy không có phần tử lấp đầy, và $\operatorname{parent}(v)$ là cha trong $T$.
2. Chỉ khi chu trình là một tam giác. Khử các phần cây trước. Nếu chu trình dài hơn, đỉnh bị khử đầu tiên $v$ của nó có hai đỉnh kề trên chu trình đứng sau và không được nối với nhau. Đường đi qua $v$ là một đường đi lấp đầy.
:::

::: solution exr:spm-prove-fill-path
Quy nạp theo $j$. Cho $l_{ij} \ne 0$. Khi đó $a_{ij} \ne 0$, hoặc $l_{it} l_{jt} \ne 0$ với một $t < j$ nào đó. Trong trường hợp thứ hai, giả thiết quy nạp cho các đường đi lấp đầy từ $i$ và $j$ tới $t$, với các đỉnh trong nhỏ hơn $t$. Chúng chứa một đường đi từ $i$ tới $j$ với các đỉnh trong nhỏ hơn $j$.

Ngược lại, cho $i, v_1, \dots, v_r, j$ có mọi $v_s < j$, với $r \ge 1$. Cho $t$ là $v_s$ lớn nhất. Hai phần của đường đi tại $t$ cho $l_{it} \ne 0$ và $l_{jt} \ne 0$ theo giả thiết quy nạp. Khi không có triệt tiêu, $l_{ij} \ne 0$.
:::

::: solution exr:spm-prove-etree-rows
1. Đây là @thm:spm-etree-rows.
2. Đường đi từ $j$ lên tới $k$ nằm trong $S \cup \{k\}$. Theo @cor:spm-etree-ancestor, $i$ là một tổ tiên của $j$, và $i < k$. Các tổ tiên của $j$ tạo thành một chuỗi, nên $i$ nằm trên đường đi này.
3. Một lần leo dừng lại tại một đỉnh đã đánh dấu, nên mỗi đỉnh của $S$ được đánh dấu một lần. Mỗi phần tử khác không của hàng $k$ của $A$ thêm một phép thử nữa, và có nhiều nhất $\lvert S \rvert$ phần tử như vậy.
:::

::: solution exr:spm-prove-envelope
Phép thế tiến cho $x_r = (a_r - \sum_{s < r} l_{rs} x_s)/l_{rr}$. Với $r < f_i$, $a_r = 0$, và bằng quy nạp $x_r = 0$. Với $r = f_i$, tổng triệt tiêu, và $x_{f_i} = a_{i f_i}/l_{f_i f_i} \ne 0$.
:::

::: solution exr:spm-prove-nd-grid
1. Một hộp có các cạnh $a \le b \le c$ bị cắt bởi một mặt phẳng gồm $ab \le m^{2}$ điểm. Biên của nó không vượt quá bề mặt của nó, $2(ab + bc + ca) \le 6m^{2}$.
2. Một hình lập phương cạnh $m$ bị cắt ba lần trước khi 8 hình lập phương nhỏ hơn của nó xuất hiện. Một tập tách gồm $s$ điểm với biên $b$ cho nhiều nhất $s(s + b)$ phần tử khác không và $s(s + b)^{2}$ flop. Vậy một hình lập phương cho nhiều nhất $21m^{4}$ phần tử khác không và $147m^{6}$ flop. Lấy tổng qua các tầng,
$$\operatorname{nnz}(L) < 42 (k + 1)^{4}, \qquad W < 168 (k + 1)^{6},$$
tức là $O(n^{4/3})$ và $O(n^{2})$.
3. Hai điểm của tập tách đầu tiên được nối qua một nửa của hình lập phương, mà các điểm của nó đứng trước. Vậy khối cuối của $L$ đầy, cấp $k^{2}$, và tốn khoảng $k^{6}/3 = n^{2}/3$ flop.
:::

::: solution exr:spm-compute-orders
1. Gói cho các số đếm sau.

| $k$ | tự nhiên | Cuthill-McKee ngược | bậc nhỏ nhất | chia cắt lồng nhau |
| --- | --- | --- | --- | --- |
| 10, nnz | 1,009 | 805 | 656 | 778 |
| 10, công việc | 10,687 | 7,075 | 5,152 | 7,146 |
| 30, nnz | 27,029 | 19,315 | 10,351 | 13,699 |
| 30, công việc | 828,067 | 459,825 | 198,771 | 316,301 |
| 50, nnz | 125,049 | 87,025 | 38,269 | 48,619 |
| 50, công việc | 6,333,447 | 3,377,375 | 1,272,379 | 1,688,887 |
| 100, nnz | 1,000,099 | 681,550 | 221,032 | 258,661 |
| 100, công việc | 100,666,897 | 52,009,750 | 15,328,720 | 15,561,079 |

2. Từ $k = 50$ tới $100$, các số mũ là $\alpha = 3.00$, $2.97$, $2.53$ và $2.41$. Các thứ tự băng theo $k^{3}$. Với $k^{2} \log k$, số mũ giữa 50 và 100 khoảng 2.24, nên chia cắt lồng nhau vẫn còn ở trên giới hạn của nó.
3. Bậc nhỏ nhất tốt nhất với cả bốn giá trị $k$. Nhưng các số mũ của khối lượng công việc là $3.99$, $3.94$, $3.59$ và $3.20$, nên chia cắt lồng nhau vượt lên với các lưới lớn hơn.
:::

::: solution exr:spm-lean-count
Cả hai mệnh đề đều nói về hữu hạn phần tử, nên `decide` kiểm tra được chúng:

```lean
/-- The 5-point matrix of the 3 by 3 grid, points numbered row by row from 0. -/
def gridA : Matrix (Fin 9) (Fin 9) ℤ := fun i j =>
  if i = j then 4
  else if (i.val / 3 = j.val / 3 ∧ (i.val + 1 = j.val ∨ j.val + 1 = i.val))
      ∨ i.val + 3 = j.val ∨ j.val + 3 = i.val then -1
  else 0

example : (Finset.univ.filter (fun p : Fin 9 × Fin 9 => gridA p.1 p.2 ≠ 0)).card = 33 := by
  decide

example : gridA.IsSymm := by
  have h : ∀ p ∈ (Finset.univ : Finset (Fin 9 × Fin 9)), gridA p.2 p.1 = gridA p.1 p.2 := by
    decide
  exact Matrix.IsSymm.ext fun i j => h (i, j) (Finset.mem_univ _)
```

Với tính đối xứng, `decide` kiểm tra 81 đẳng thức $a_{ji} = a_{ij}$ như một mệnh đề trên một tập hữu hạn, và `Matrix.IsSymm.ext` biến chúng thành `gridA.IsSymm`.
:::

::: hint exr:spm-half-bandwidth
Với phần 2, so sánh các số 1 và $n$ dọc theo một đường đi ngắn nhất.
:::

::: hint exr:spm-prove-fill-path
Lấy đỉnh trong lớn nhất của đường đi.
:::

::: hint exr:spm-hmr
Các điểm còn lại kề với tập đã bị khử được nối với nhau từng đôi một bởi các đường đi lấp đầy.
:::

::: hint exr:spm-planar
Co các tầng bên trong phần giữa thành một đỉnh, tam giác phân, và dùng một chu trình tạo bởi một cạnh không thuộc cây và hai đường đi trên cây.
:::
