---
title: "Phép dựng (u | u + v)"
source: content/D5-coding-theory/09-reed-muller/03-rmc-plotkin.md
source_hash: "554cc88c"
translator: agent
reviewed_by: ""
---

Mã $\operatorname{RM}(r, m)$ có thể được cắt thành hai nửa: các điểm có $x_m = 0$ và các điểm có $x_m = 1$. Quan hệ giữa hai nửa này có nghĩa với mọi mã.

::: definition def:rmc-uuv (Phép dựng (u | u + v))
Cho $C_1$ và $C_2$ là các mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$. **Phép dựng (u | u + v)** tạo từ chúng mã độ dài $2n$
$$ \{ (u, u + v) : u \in C_1, \ v \in C_2 \} . $$ {#eq:rmc-uuv}
:::

::: lean def:rmc-uuv
:::

::: theorem thm:rmc-uuv (Tham số của phép dựng (u | u + v))
Cho $C_1$ là một mã $[n, k_1, d_1]_q$ và $C_2$ là một mã $[n, k_2, d_2]_q$ với $k_1, k_2 \ge 1$. Khi đó mã @eq:rmc-uuv là một mã $[2n, \, k_1 + k_2, \, \min(2 d_1, d_2)]_q$.
:::

::: proof
Ánh xạ $(u, v) \mapsto (u, u + v)$ là tuyến tính. Nó là đơn ánh, vì nửa đầu cho $u$ và sau đó nửa sau cho $v$. Vậy số chiều là $k_1 + k_2$.

Lấy một từ khác không $(u, u + v)$. Nếu $v = 0$ thì $u \ne 0$ và trọng số là $2 \operatorname{wt}(u) \ge 2 d_1$. Giả sử $v \ne 0$. Tại một vị trí có $v_i \ne 0$, hai chữ cái $u_i$ và $u_i + v_i$ khác nhau, nên ít nhất một trong hai khác không. Vậy trọng số ít nhất là $\operatorname{wt}(v) \ge d_2$.

Cả hai cận đều đạt được: bởi $(u, u)$ với $\operatorname{wt}(u) = d_1$, và bởi $(0, v)$ với $\operatorname{wt}(v) = d_2$.
:::

::: lean thm:rmc-uuv
:::

Nếu một trong hai mã là $\{0\}$ thì khoảng cách của nó không có nghĩa. Với $C_2 = \{0\}$ và $C_1 \ne \{0\}$, mã mới có khoảng cách $2 d_1$, còn với $C_1 = \{0\}$ và $C_2 \ne \{0\}$, nó có khoảng cách $d_2$.

## Công thức đệ quy

::: proposition prop:rmc-recursion (Mã Reed-Muller từ các mã ngắn hơn) {lean="none: chứng minh cần tách một đa thức Boole theo biến cuối và đánh số lại các điểm của hình lập phương; chứng minh dài"}
Cho $1 \le r \le m - 1$. Khi đó $\operatorname{RM}(r, m)$ là mã @eq:rmc-uuv với $C_1 = \operatorname{RM}(r, m - 1)$ và $C_2 = \operatorname{RM}(r - 1, m - 1)$.
:::

::: proof
Gom các số hạng chứa $x_m$ trong một đa thức rút gọn bậc nhiều nhất là $r$:
$$ f = g + x_m h , $$ {#eq:rmc-split}
với $g$ và $h$ là đa thức theo các biến $x_1, \dots, x_{m-1}$. Khi đó $\deg g \le r$ và $\deg h \le r - 1$, và mọi cặp $g$, $h$ như vậy đều xuất hiện. Theo thứ tự của ta, nửa đầu của các điểm có $x_m = 0$, và ở đó $f = g$. Nửa sau có $x_m = 1$, và ở đó $f = g + h$. Vậy từ của $f$ là $(u, u + v)$, trong đó $u$ là từ của $g$ và $v$ là từ của $h$.
:::

@fig:rmc-recursion cho thấy mọi mã mọc ra từ hai cạnh của một tam giác như thế nào.

::: figure fig:rmc-recursion {fig=d5-rmc-recursion width=1}
Các mã $\operatorname{RM}(r, m)$ với $m \le 5$. Mỗi mã bên trong tam giác là mã $(u \mid u + v)$ của hai mã ở phía trên nó, $u$ lấy từ bên phải và $v$ lấy từ bên trái. Cạnh trái gồm các mã lặp, còn cạnh phải gồm các toàn không gian.
:::

::: theorem thm:rmc-distance (Khoảng cách tối thiểu) {lean="none: dựa trên prop:rmc-recursion"}
Với $0 \le r \le m$, khoảng cách tối thiểu của $\operatorname{RM}(r, m)$ là $2^{m-r}$.
:::

::: proof
Ta quy nạp theo $m$. Với $r = 0$, mã là mã lặp độ dài $2^m$, có khoảng cách $2^m$. Với $r = m$, mã là $\mathbb{F}_2^{2^m}$, có khoảng cách 1. Bây giờ cho $1 \le r \le m - 1$. Theo giả thiết quy nạp, hai mã ngắn hơn trong @prop:rmc-recursion có các khoảng cách $2^{m-1-r}$ và $2^{m-r}$. Vậy $d = \min(2 \cdot 2^{m-1-r}, 2^{m-r}) = 2^{m-r}$ theo @thm:rmc-uuv.
:::

Vậy $\operatorname{RM}(1, 5)$ là một mã $[32, 6, 16]$ và sửa được 7 lỗi theo @thm:chan-correct-detect. Mã $\operatorname{RM}(2, 5)$ là một mã $[32, 16, 8]$ và sửa được 3 lỗi. Từ của đơn thức $x_1 x_2 \cdots x_r$ có trọng số $2^{m-r}$, và các số 1 của nó tạo thành một khối lập phương con như trong @fig:rmc-cube.

## Mã đối ngẫu

::: theorem thm:rmc-dual (Mã đối ngẫu là một mã Reed-Muller)
Với $0 \le r \le m$, mã đối ngẫu của $\operatorname{RM}(r, m)$ là $\operatorname{RM}(m - r - 1, m)$.
:::

::: proof
Cho $f$ và $g$ là các đa thức rút gọn với $\deg f \le r$ và $\deg g \le m - r - 1$. Nhân chúng với nhau và thay mọi $x_i^2$ bằng $x_i$. Việc này không làm thay đổi các giá trị và không làm tăng bậc. Vậy hàm $fg$ có bậc nhiều nhất là $m - 1$. Theo @lem:rmc-sum, tổng mọi giá trị của nó bằng 0. Tổng này là tích vô hướng của các từ của $f$ và $g$. Vậy $\operatorname{RM}(m - r - 1, m)$ nằm trong mã đối ngẫu.

Mã đối ngẫu có số chiều $2^m - \sum_{i \le r} \binom{m}{i} = \sum_{i \ge r+1} \binom{m}{i}$ theo @thm:lcod-dual-dimension. Thay $i$ bằng $m - i$, ta được $\sum_{i \le m - r - 1} \binom{m}{i}$, là số chiều của $\operatorname{RM}(m - r - 1, m)$. Vậy hai mã bằng nhau.
:::

::: lean thm:rmc-dual
:::

Với $m = 2r + 1$ ta có $m - r - 1 = r$, nên mã $\operatorname{RM}(r, 2r + 1)$ là tự đối ngẫu (@def:lcod-self-dual). Ví dụ là $\operatorname{RM}(1, 3)$ và $\operatorname{RM}(2, 5)$.

::: proposition prop:rmc-extended-hamming (Các mã Hamming mở rộng) {lean="none: dựa trên prop:hgol-modify"}
Cho $m \ge 2$. Khi đó $\operatorname{RM}(m - 2, m)$ là mã mở rộng của mã Hamming nhị phân $\operatorname{Ham}(m, 2)$. Bit chẵn lẻ là chữ cái tại điểm 0.
:::

::: proof
Theo @thm:rmc-dual, một từ $c$ thuộc $\operatorname{RM}(m - 2, m)$ khi và chỉ khi nó trực giao với các từ của $1, x_1, \dots, x_m$. Với các từ $x_1, \dots, x_m$, điều này nói rằng vectơ $\sum_{x \ne 0} c(x) \, x$ bằng 0. Chữ cái tại điểm 0 không xuất hiện ở đây. Vậy $2^m - 1$ chữ cái còn lại tạo thành một từ của mã có ma trận kiểm tra với các cột là mọi vectơ khác không. Đó là $\operatorname{Ham}(m, 2)$ (@def:hgol-hamming). Từ 1 nói rằng tổng mọi chữ cái bằng 0, nên $c(0)$ là bit chẵn lẻ của các chữ cái còn lại.
:::

Với $m = 2$, đây là mã lặp độ dài 4, mã mở rộng của $\operatorname{Ham}(2, 2)$.

::: check chk:rmc-plotkin
1. Cho các tham số của $\operatorname{RM}(3, 7)$ và của mã đối ngẫu của nó.
2. Cho $C_1$ là một mã $[24, 12, 8]$ và $C_2$ là một mã $[24, 1, 24]$. Tìm các tham số của mã @eq:rmc-uuv.
3. Những mã $\operatorname{RM}(r, 4)$ nào nằm trong mã đối ngẫu của chính nó?
:::
