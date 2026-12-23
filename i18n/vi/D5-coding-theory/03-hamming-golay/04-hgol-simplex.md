---
title: "Mã đơn hình"
source: content/D5-coding-theory/03-hamming-golay/04-hgol-simplex.md
source_hash: "8be9c99f"
translator: agent
reviewed_by: ""
---

Mã Hamming có nhiều từ và khoảng cách nhỏ. Mã đối ngẫu của nó có ít từ và khoảng cách lớn.

::: definition def:hgol-simplex (Mã đơn hình)
Cho $r \ge 2$. **Mã đơn hình** số chiều $r$ trên $\mathbb{F}_q$ là mã đối ngẫu của $\operatorname{Ham}(r, q)$.
:::

::: lean def:hgol-simplex
:::

Theo @thm:lcod-dual-dimension, ma trận kiểm tra $H$ của mã Hamming là một ma trận sinh của mã đơn hình. Vậy các từ mã của nó là các từ $aH = (a \cdot h_1, \dots, a \cdot h_n)$ với $a \in \mathbb{F}_q^r$. Có đúng một chữ cái cho mỗi lớp các vectơ tỉ lệ với nhau.

::: theorem thm:hgol-simplex-weights (Mọi trọng số đều bằng nhau) {lean="none: chứng minh cần phép đếm các điểm xạ ảnh nằm ngoài một siêu phẳng cho không gian hàng; chứng minh dài"}
Với $r \ge 2$, mã đơn hình số chiều $r$ trên $\mathbb{F}_q$ là một mã $[n, r, q^{r-1}]_q$ với $n = (q^r - 1)/(q - 1)$. Mọi từ mã khác không đều có trọng số $q^{r-1}$, và hai từ mã khác nhau bất kỳ đều có khoảng cách $q^{r-1}$.
:::

::: proof
Cho $a \ne 0$. Trọng số của $aH$ là số cột $h_j$ có $a \cdot h_j \ne 0$. Các vectơ $v \in \mathbb{F}_q^r$ có $a \cdot v = 0$ tạo thành một không gian con số chiều $r - 1$. Vậy có $q^r - q^{r-1} = q^{r-1}(q - 1)$ vectơ $v$ có $a \cdot v \ne 0$. Không vectơ nào trong số đó bằng không, và cùng với $v$, mọi bội khác không của $v$ cũng có tính chất này. Vậy chúng tạo thành $q^{r-1}$ lớp trọn vẹn, mỗi lớp gồm $q - 1$ vectơ. Mỗi lớp có đúng một cột của $H$, nên trọng số là $q^{r-1}$.

Hạng của $H$ là $r$, nên số chiều là $r$. Khoảng cách giữa hai từ mã là trọng số của hiệu của chúng, mà hiệu này là một từ mã khác không.
:::

Một mã mà trong đó hai từ khác nhau bất kỳ đều có cùng một khoảng cách được gọi là mã cách đều.

::: example ex:hgol-simplex-seven (Mã đơn hình [7,3,4])
Với $q = 2$ và $r = 3$, các hàng của @eq:hamming-matrix sinh ra tám từ của @fig:hgol-simplex. Bảy từ trong số đó có trọng số 4, như @ex:lcod-dual-pairs đã tìm ra. Ba chữ số 0 của mỗi từ khác không nằm ở các vị trí của một bộ ba trong @fig:hgol-lines, vì các vectơ $v \ne 0$ có $a \cdot v = 0$ là ba vectơ có tổng bằng 0.
:::

::: figure fig:hgol-simplex {fig=d5-hgol-simplex width=0.9}
Tám từ của mã đơn hình $[7, 3, 4]$. Một ô tô đậm là một chữ số 1. Bên phải là bảng khoảng cách giữa chúng: 0 trên đường chéo, và 4 cho mọi cặp từ khác nhau.
:::

Cái tên này đến từ hình học. Với $q = 2$, hãy xem mỗi từ mã là một điểm của $\mathbb{R}^n$ có các tọa độ 0 và 1. Hai từ khác nhau ở $2^{r-1}$ vị trí là hai điểm cách nhau một khoảng Euclid $\sqrt{2^{r-1}}$. Vậy $2^r = n + 1$ từ mã là các điểm của $\mathbb{R}^n$ có mọi khoảng cách bằng nhau. Chúng là các đỉnh của một đơn hình đều. Với $n = 3$, các từ $000$, $110$, $101$, $011$ là bốn đỉnh của một hình lập phương, và chúng tạo thành một tứ diện đều.

## Ít từ, cách xa nhau

Khoảng cách tương đối của mã đơn hình là $q^{r-1}(q - 1)/(q^r - 1)$, lớn hơn $1 - 1/q$ một chút. Với mã nhị phân, số này lớn hơn $1/2$ một chút. Theo @exr:lcod-half-weights, một mã nhị phân $[n, k, d]$ có $d \le n 2^{k-1}/(2^k - 1)$. Các mã đơn hình nhị phân đạt dấu bằng.

Cái giá phải trả là tốc độ $r/n$, vốn tiến về 0. Với $r = 7$, mã đơn hình là một mã $[127, 7, 64]$. Nó sửa được 31 lỗi và gửi 7 bit trong 127 bit. Mã đối ngẫu của nó là mã Hamming $[127, 120, 3]$. Chương 10 chỉ ra cách các trọng số của một mã xác định các trọng số của mã đối ngẫu, và nhờ đó tìm ra các trọng số của các mã Hamming.

::: check chk:hgol-simplex
1. Cho các tham số của mã đơn hình số chiều 3 trên $\mathbb{F}_3$. Nó sửa được bao nhiêu lỗi?
2. Tìm trọng số của từ $aH$ với $a = 11$ và các cột $10$, $01$, $11$, $21$ trên $\mathbb{F}_3$, rồi so sánh với định lý.
3. Xóa một vị trí của mã đơn hình $[7, 3, 4]$. Mã mới có những tham số nào, và nó có cách đều không?
:::
