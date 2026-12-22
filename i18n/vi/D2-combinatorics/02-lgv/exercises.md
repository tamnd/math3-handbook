---
title: Bài tập
source: content/D2-combinatorics/02-lgv/exercises.md
source_hash: "5ca69fe3"
translator: agent
reviewed_by: ""
---

::: exercise exr:lgv-small-matrices {level=1}
1. Tìm ma trận đường đi và định thức của nó với các nguồn $A_1 = (0, 1)$, $A_2 = (1, 0)$ và các đích $B_1 = (2, 3)$, $B_2 = (3, 2)$ trong lưới.
2. Gán cho mỗi bước E tại độ cao $y$ trọng số $q^y$ và mỗi bước N trọng số 1. Liệt kê sáu đường đi từ $(0, 0)$ tới $(2, 2)$ cùng với trọng số của chúng, và tìm $m\bigl((0, 0), (2, 2)\bigr)$.
:::

::: exercise exr:lgv-bareiss-run {level=1}
Chạy @alg:lgv-bareiss bằng tay trên ma trận đường đi $M$ của @fig:lgv-path-matrix. Viết ra ma trận sau mỗi bước và kiểm tra rằng kết quả là 6.
:::

::: exercise exr:lgv-pascal-matrix {level=1}
Tính $\det \bigl(\binom{i+j}{i}\bigr)_{i,j=0}^{2}$. Sau đó lấy các nguồn $(-i, 0)$ và các đích $(0, j)$ với $i, j = 0, 1, 2$, kiểm tra rằng ma trận đường đi là ma trận này, và vẽ một họ không giao nhau.
:::

::: exercise exr:lgv-hexagon-count {level=1}
1. Vẽ hai cách lát hình thoi của $H(1, 1, 1)$, cùng các khối lập phương và các phân hoạch phẳng mà chúng biểu diễn.
2. Đếm các phân hoạch phẳng trong hộp $2 \times 2 \times 2$ theo giá trị của $\pi_{11} + \pi_{12} + \pi_{21} + \pi_{22}$, và kiểm tra rằng có 20 phân hoạch.
:::

::: exercise exr:lgv-tableau-small {level=1}
Liệt kê các bảng Young nửa chuẩn có hình dạng $(2, 2)$ với các phần tử nhiều nhất là 3, và so sánh số của chúng với @eq:lgv-tableau-det.
:::

::: exercise exr:lgv-one-row {level=2}
Chứng tỏ rằng $\operatorname{PP}(1, b, c) = \binom{b + c}{b}$ theo hai cách: bằng đường đi của @prop:lgv-plane-partition-tiling, và bằng các cách lát hình thoi của $H(1, b, c)$.
:::

::: exercise exr:lgv-swap-involution {level=2}
1. Chứng tỏ rằng một họ đường đi và ảnh của nó qua phép tráo đuôi trong chứng minh của @thm:lgv-lemma có cùng tập các đỉnh nằm trên hai đường đi trở lên.
2. Thay đổi quy tắc: cho $i$ như trong chứng minh, cho $j$ là chỉ số nhỏ nhất sao cho $P_j$ gặp $P_i$, và tráo tại đỉnh chung cuối cùng của $P_i$ và $P_j$. Chứng tỏ rằng đây không phải là một phép đối hợp, bằng ba đường đi trên lưới.
:::

::: exercise exr:lgv-log-concave {level=2}
1. Chứng tỏ rằng $\binom{m}{k}^2 \ge \binom{m-1}{k} \binom{m+1}{k}$ với $m > k \ge 0$, nên một cột của tam giác Pascal là lõm lôgarit. Dùng các nguồn $(0, 1)$, $(0, 0)$ và các đích $(k, m - k + 1)$, $(k, m - k)$.
2. Chứng tỏ rằng $\binom{n}{k} \binom{n}{l} \ge \binom{n}{k-1} \binom{n}{l+1}$ với $1 \le k \le l < n$.
:::

::: exercise exr:lgv-hankel-shifted {level=2 compute=true}
Chứng minh $\det(C_{i+j+1})_{i,j=0}^{n-1} = 1$ với các nguồn $A_i = (-2i, 0)$ và các đích $B_j = (2j + 2, 0)$. Sau đó kiểm tra $\det(C_{i+j+2})_{i,j=0}^{n-1} = n + 1$ với $n \le 4$ bằng máy tính.
:::

::: exercise exr:lgv-other-involution {level=3 lean=true}
Chứng minh @thm:lgv-lemma bằng một phép đối hợp khác. Cố định một thứ tự tôpô. Trong một họ có hai đường đi gặp nhau, gọi $v$ là đỉnh đầu tiên theo thứ tự này nằm trên hai đường đi trở lên. Gọi $i < j$ là hai chỉ số nhỏ nhất của các đường đi qua $v$, và tráo các phần đuôi của $P_i$ và $P_j$ tại $v$. Chứng tỏ rằng ánh xạ này là một phép đối hợp giữ nguyên trọng số và đổi dấu.
:::

::: lean exr:lgv-other-involution
:::

::: exercise exr:lgv-macmahon-two {level=3 compute=true}
Chứng tỏ rằng với $a = 2$ cả hai vế của @eq:lgv-macmahon đều bằng
$$ \binom{b + c}{b} \frac{(b + c + 1)!}{(b + 1)!\,(c + 1)!} . $$
Kiểm tra kết quả với `PlanePartitions` khi $b, c \le 6$.
:::

::: exercise exr:lgv-motzkin-hankel {level=3 compute=true}
1. Tính $\det(M_{i+j+1})_{i,j=0}^{n-1}$ với $n \le 12$, và tìm quy luật.
2. Với $n = 2$, tìm mọi họ không giao nhau với các nguồn $(0, 0)$, $(-1, 0)$ và các đích $(1, 0)$, $(2, 0)$ trong đồ thị Motzkin, cùng với dấu của chúng.
:::

::: exercise exr:lgv-shape-two-one {level=3}
Chứng tỏ rằng có $n(n^2 - 1)/3$ bảng Young nửa chuẩn có hình dạng $(2, 1)$ với các phần tử nhiều nhất là $n$, bằng @thm:lgv-tableau-count và bằng một phép đếm trực tiếp.
:::

::: exercise exr:lgv-binomial-determinants {level=4 source=gessel1985}
Cho $0 \le a_1 < \dots < a_k$ và $0 \le b_1 < \dots < b_k$ là các số nguyên. Chứng tỏ rằng $\det\bigl(\binom{a_i}{b_j}\bigr)_{i,j=1}^{k} \ge 0$, và nó dương khi và chỉ khi $b_i \le a_i$ với mọi $i$.
:::

::: exercise exr:lgv-calissons {level=4 source=david1989}
Chứng tỏ rằng mọi cách lát hình thoi của $H(a, b, c)$ có $ab$, $bc$ và $ca$ hình thoi thuộc ba loại. Sau đó chứng tỏ rằng hai cách lát bất kỳ được nối với nhau bằng một dãy các bước, mỗi bước xoay ba hình thoi của một lục giác nhỏ cạnh 1 đi $180°$.
:::

::: exercise exr:lgv-karlin-mcgregor {level=4 source=karlin1959}
Cho $k$ người đi bộ xuất phát tại các số nguyên chẵn $x_1 < \dots < x_k$. Tại mỗi bước thời gian, mỗi người đi một bước $+1$ hay $-1$, mỗi khả năng với xác suất $\frac{1}{2}$, một cách độc lập. Gọi $p_t(x, y)$ là xác suất để một người đi từ $x$ tới $y$ trong $t$ bước. Chứng tỏ rằng xác suất để những người đi bộ kết thúc tại $y_1 < \dots < y_k$ ở thời điểm $t$ và không có hai người nào từng ở cùng một chỗ tại cùng một thời điểm là $\det\bigl(p_t(x_i, y_j)\bigr)$.
:::
