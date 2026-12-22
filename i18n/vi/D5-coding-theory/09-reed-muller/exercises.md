---
title: "Bài tập"
source: content/D5-coding-theory/09-reed-muller/exercises.md
source_hash: "042f554d"
translator: agent
reviewed_by: ""
---

::: exercise exr:rmc-dim-24 {level=1}
Tìm các tham số của $\operatorname{RM}(2, 4)$ và của mã đối ngẫu của nó. Mỗi mã sửa được bao nhiêu lỗi?
:::

::: exercise exr:rmc-extended-743 {level=1}
Viết một ma trận sinh của $\operatorname{RM}(1, 3)$. Chứng minh rằng mã $[8, 4, 4]$ này tương đương với mã mở rộng của @ex:lcod-extended.
:::

::: exercise exr:rmc-transform-and {level=1}
Tính biến đổi của $F(x) = (-1)^{x_1 x_2}$ trên $\mathbb{F}_2^2$ bằng @alg:rmc-fht. Tìm mọi từ của $\operatorname{RM}(1, 2)$ gần nhất với từ của $x_1 x_2$.
:::

::: exercise exr:rmc-hadamard-12 {level=1}
Lấy một ma trận Hadamard cấp 12 có cột đầu tiên toàn số 1. Các hàng của nó và các hàng đối của chúng cho 24 từ nhị phân độ dài 12. Những khoảng cách nào xuất hiện? Dùng 12 hàng của ma trận và xóa chữ cái đầu tiên. Chứng minh rằng cả hai mã đều có số từ lớn nhất có thể với độ dài và khoảng cách của chúng.
:::

::: exercise exr:rmc-dim-q {level=2}
Chứng minh rằng hai đa thức khác nhau trên $\mathbb{F}_q$ theo $m$ biến, có bậc nhiều nhất là $q - 1$ theo mỗi biến, là hai hàm khác nhau trên $\mathbb{F}_q^m$. Suy ra số chiều của mã Reed-Muller tổng quát bậc $r$, và tính nó với $q = 3$, $m = 2$ và $r = 2, 3$.
:::

::: exercise exr:rmc-uuv-dual {level=2}
Cho $C_1$ và $C_2$ là các mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$. Chứng minh rằng mã đối ngẫu của mã @eq:rmc-uuv là $\{(a - b, b) : a \in C_1^{\perp}, \ b \in C_2^{\perp}\}$. Dùng điều này và @prop:rmc-recursion để cho một chứng minh thứ hai của @thm:rmc-dual bằng quy nạp theo $m$.
:::

::: exercise exr:rmc-flats {level=2}
Cho $V$ là một không gian con của $\mathbb{F}_2^m$ có số chiều $m - r$, và cho $b \in \mathbb{F}_2^m$. Chứng minh rằng từ có chữ số 1 đúng trên $b + V$ là một từ có trọng số nhỏ nhất trong $\operatorname{RM}(r, m)$. Đếm các từ này với $\operatorname{RM}(2, 4)$ và $\operatorname{RM}(2, 5)$. Chứng minh rằng với $r = 1$ và với $r = m - 1$, trong đó $m \ge 2$, không có từ nào khác có trọng số nhỏ nhất.
:::

::: exercise exr:rmc-grid {level=2}
Cho $A_1, \dots, A_m$ là các tập con hữu hạn khác rỗng của một trường, và cho $f \ne 0$ là một đa thức có bậc nhiều nhất là $d_i < |A_i|$ theo $x_i$ với mỗi $i$. Chứng minh rằng $f$ khác không tại ít nhất $\prod_i (|A_i| - d_i)$ điểm của $A_1 \times \dots \times A_m$. So sánh kết quả này với @prop:rmc-zeros-q cho $x_1^2 x_2^2$ trên $\mathbb{F}_5$.
:::

::: exercise exr:rmc-bent {level=2}
Chứng minh rằng mọi từ nhị phân độ dài $2^m$ có khoảng cách nhiều nhất là $2^{m-1} - 2^{m/2 - 1}$ tới $\operatorname{RM}(1, m)$. Chỉ ra rằng $x_1 x_2 + x_3 x_4$ đạt dấu bằng với $m = 4$.
:::

::: exercise exr:rmc-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho $F$ là một trường hữu hạn, và cho $f \ne 0$ là một đa thức theo các biến `Fin m`. Chứng minh rằng số nghiệm của $f$ nhân với $|F|$ nhiều nhất là `f.totalDegree` nhân với $|F|^m$. Dùng `MvPolynomial.schwartz_zippel_totalDegree`. Vì sao dạng này cũng tốt với $m = 0$?
:::

::: exercise exr:rmc-cyclic {level=3}
1. Cho $M$ là một ma trận khả nghịch cỡ $m \times m$ trên $\mathbb{F}_2$, và cho $b \in \mathbb{F}_2^m$. Chứng minh rằng nếu $c \in \operatorname{RM}(r, m)$ thì từ $x \mapsto c(Mx + b)$ thuộc $\operatorname{RM}(r, m)$.
2. Cho $m \ge 2$, và cho $\alpha$ sinh ra $\mathbb{F}_{2^m}^\times$. Đồng nhất $\mathbb{F}_{2^m}$ với $\mathbb{F}_2^m$ qua một cơ sở. Chứng minh rằng các từ $(c(1), c(\alpha), \dots, c(\alpha^{2^m - 2}))$ với $c \in \operatorname{RM}(r, m)$ tạo thành một mã cyclic.
3. Tìm các không điểm của mã này khi $r = m - 2$.
:::

::: exercise exr:rmc-vote-erasures {level=3}
Cho $0 \le r < m$. Một từ của $\operatorname{RM}(r, m)$ đến nơi với $e$ chữ cái sai và $s$ chữ cái bị xóa, trong đó $2e + s < 2^{m-r}$. Một phiếu bầu cần đến một chữ cái bị xóa thì không được bỏ. Chứng minh rằng đa số của các phiếu bầu được bỏ cho mọi hệ số.
:::

::: exercise exr:rmc-beyond {level=3}
Cho $0 \le r < m$. Chứng minh rằng không bộ giải mã nào sửa được mọi mẫu gồm $2^{m-r-1}$ lỗi trong $\operatorname{RM}(r, m)$. Sau đó tìm một từ $y$ và hai từ mã có khoảng cách $2^{m-r-1}$ tới nó, và cho biết @alg:rmc-majority trả về gì với từ đó khi $r = 0$.
:::

::: exercise exr:rmc-local-r {level=3}
Cho $c \in \operatorname{RM}(r, m)$ với $r \ge 1$, và cho $y$ khác $c$ tại nhiều nhất $\delta 2^m$ vị trí. Hãy đưa ra một thủ tục ngẫu nhiên đọc $2^r$ chữ cái của $y$ và trả về hệ số $a_S$ với một $S$ cho trước có $|S| = r$, với xác suất ít nhất là $1 - 2^r \delta$. Với những $\delta$ nào thì cách này tốt hơn tung đồng xu? So sánh với số lỗi trong @thm:rmc-majority.
:::

::: exercise exr:rmc-compute {level=2 compute=true}
Viết một bộ giải mã cho $\operatorname{RM}(1, 5)$ bằng @alg:rmc-fht. Lấy 10,000 từ mã ngẫu nhiên với hạt giống 1, và thay đổi 7 vị trí ngẫu nhiên trong mỗi từ. Kiểm tra rằng bộ giải mã trả về mọi từ mã. Vì sao đây là một phép thử cho chương trình chứ không phải cho định lý? Sau đó thay đổi 8, 9 và 10 vị trí, và đếm số kết quả sai và số trường hợp hòa.
:::

::: exercise exr:rmc-paper {level=4 source=reed1954}
Reed đưa ra bộ giải mã của ông năm 1954 cho lớp mã mà Muller đã tìm ra.

1. Cho $r < m$, cho $y$ là một từ bất kỳ, và cho $g$ là từ mà @alg:rmc-majority trả về. Chứng minh: nếu $d(y, g) \le 2^{m-r-1} - 1$ thì $g$ là từ mã gần nhất duy nhất. Nếu không thì đã xảy ra hơn $2^{m-r-1} - 1$ lỗi.
2. Đếm số phép cộng cho mọi phiếu bầu về các hệ số bậc 2 và bậc 1 trong $\operatorname{RM}(2, 5)$.
3. Trong bài báo, hãy tìm xem các vị trí được mô tả như thế nào, những tổng nào được dùng cho một hệ số, và bộ giải mã làm gì khi hòa phiếu.
:::
