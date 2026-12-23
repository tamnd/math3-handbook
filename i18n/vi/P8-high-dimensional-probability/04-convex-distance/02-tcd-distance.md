---
title: "Khoảng cách lồi"
source: content/P8-high-dimensional-probability/04-convex-distance/02-tcd-distance.md
source_hash: "bf8ac7ad"
translator: agent
reviewed_by: ""
---

Trong một không gian tích, điểm $x$ cách tập $A$ bao xa? Khoảng cách Hamming đếm số tọa độ mà ta phải đổi để đi từ $x$ đến $A$. Mỗi lần đổi có giá $1$. Bây giờ một đối thủ đặt các giá $\alpha_1, \ldots, \alpha_n \ge 0$. Người đó nhìn thấy $x$ và $A$, và muốn làm cho chuyến đi thật đắt. Sau đó ta chọn điểm $y$ rẻ nhất của $A$. Để các giá không lớn tùy ý, ta đòi hỏi $\sum \alpha_i^2 = 1$.

::: definition def:tcd-convex-distance (Khoảng cách lồi trên không gian tích) {lean="none: một định nghĩa mới của bộ sách này, không có trong Mathlib"}
Cho $x \in S$ và cho $A \subseteq S$ khác rỗng. **Khoảng cách lồi trên không gian tích** từ $x$ đến $A$ là
$$ d_T(x, A) = \sup \Big\{ \min_{y \in A} \sum_{i=1}^n \alpha_i \mathbf{1}_{x_i \ne y_i} : \alpha \in \mathbb{R}^n, \ \alpha_i \ge 0, \ \lvert \alpha \rvert = 1 \Big\} . $$ {#eq:tcd-convex-distance}
:::

Giá trị nhỏ nhất tồn tại, vì với một $\alpha$ cố định, tổng chỉ nhận hữu hạn giá trị. Định nghĩa không dùng khoảng cách giữa $x_i$ và $y_i$ trong $S_i$. Nó chỉ hỏi hai tọa độ này có bằng nhau hay không.

Lấy $\alpha_i = 1/\sqrt n$ với mọi $i$. Khi đó giá trị nhỏ nhất là $d_H(x, A)/\sqrt n$. Để có một cận trên, lấy $y \in A$ sao cho $d_H(x, y) = d_H(x, A)$. Theo bất đẳng thức Cauchy-Schwarz, tổng ứng với $y$ không vượt quá $\sqrt{d_H(x, y)}$ với mỗi $\alpha$. Vậy
$$ \frac{d_H(x, A)}{\sqrt n} \le d_T(x, A) \le \sqrt{d_H(x, A)} . $$ {#eq:tcd-compare}
Từ định nghĩa còn suy ra hai điều nữa. Khoảng cách bằng $0$ khi và chỉ khi $x \in A$. Tập lớn hơn có khoảng cách nhỏ hơn hoặc bằng: nếu $A \subseteq B$ thì $d_T(x, B) \le d_T(x, A)$.

::: example ex:tcd-one-point (Tập chỉ có một điểm)
Cho $A = \{y\}$ với $y \ne x$. Các giá tốt nhất bằng nhau trên các tọa độ mà tại đó $x$ và $y$ khác nhau, và bằng $0$ trên các tọa độ khác. Với các giá này, cận trên của @eq:tcd-compare đạt được, nên $d_T(x, \{y\})^2 = d_H(x, y)$ là số tọa độ khác nhau. Khi $y = x$, cả hai vế bằng $0$.
:::

## Điểm gần gốc tọa độ nhất

Cận trên đúng trong định nghĩa có vẻ khó tính. Một cách mô tả thứ hai biến nó thành một giá trị nhỏ nhất. *Vectơ sai khác* $h(x, y) \in \{0, 1\}^n$ có các tọa độ $\mathbf{1}_{x_i \ne y_i}$, và ta đặt
$$ U(x, A) = \{ h(x, y) : y \in A \} , \qquad V(x, A) = \Big\{ \sum_j \lambda_j u_j : u_j \in U(x, A), \ \lambda_j \ge 0, \ \sum_j \lambda_j = 1 \Big\} . $$ {#eq:tcd-patterns}
Tập $U(x, A)$ có không quá $2^n$ điểm, và $V(x, A)$ là bao lồi của nó, tức là tập lồi nhỏ nhất chứa nó. @fig:tcd-hull cho thấy hai ví dụ.

::: figure fig:tcd-hull {fig=p8-tcd-hull width=1.0 panels=2}
Các vectơ sai khác (chấm), bao lồi $V$ của chúng (tô màu hoặc nét đậm) và vectơ ngắn nhất từ $0$ đến $V$ (mũi tên). Các đường mảnh là các cạnh của hình vuông đơn vị và của hình lập phương đơn vị. Bên trái: $n = 2$ với các vectơ sai khác $(1, 0)$, $(0, 1)$ và $(1, 1)$. Điểm gần nhất là $(\frac12, \frac12)$, và khoảng cách lồi là $0.707$. Bên phải: $n = 3$ với các vectơ sai khác $(1, 1, 0)$ và $(0, 0, 1)$. Điểm gần nhất là $(\frac13, \frac13, \frac23)$, và khoảng cách lồi là $0.816$.
:::

::: proposition prop:tcd-hull (Điểm gần nhất của bao lồi) {lean="none: một liên kết mới, dự định cho chương này"}
Với $x \in S$ và $A \subseteq S$ khác rỗng,
$$ d_T(x, A) = \min \{ \lvert v \rvert : v \in V(x, A) \} . $$ {#eq:tcd-hull}
Nếu $v$ là điểm gần $0$ nhất và $v \ne 0$ thì cận trên đúng trong @eq:tcd-convex-distance đạt được tại $\alpha = v/\lvert v \rvert$.
:::

Giá trị nhỏ nhất theo $A$ cũng là giá trị nhỏ nhất của $\langle \alpha, u \rangle$ trên $U(x, A)$, hoặc trên $V(x, A)$. Bất đẳng thức Cauchy-Schwarz cho một chiều. Với chiều còn lại, ta dùng siêu phẳng đi qua $v$ và vuông góc với $v$: bao lồi và gốc tọa độ nằm ở hai phía của siêu phẳng này. @exr:tcd-hull trình bày các bước.

::: example ex:tcd-two-points (Một điểm và một tập có hai điểm)
Cho $x = (1, 1, 1)$ và $A = \{(0, 0, 1), (1, 1, 0)\}$. Các vectơ sai khác là $(1, 1, 0)$ và $(0, 0, 1)$, nên $d_H(x, A) = 1$. Mỗi điểm của bao lồi có dạng $v = (\lambda, \lambda, 1 - \lambda)$, và $\lvert v \rvert^2 = 2\lambda^2 + (1 - \lambda)^2$ nhỏ nhất khi $\lambda = \frac13$. Vậy $d_T(x, A) = \sqrt{\frac23} = 0.816$, với $\alpha = \frac1{\sqrt6} (1, 1, 2)$.
:::

::: example ex:tcd-levels (Các mức của hình lập phương)
Cho $S = \{0, 1\}^n$, cho $0 \le m < j \le n$, và gọi $A$ là tập các điểm có không quá $m$ tọa độ bằng $1$. Cho $x$ có $j$ tọa độ bằng $1$. Ta chứng minh rằng
$$ d_T(x, A) = \frac{j - m}{\sqrt j} . $$ {#eq:tcd-levels}
Đặt $\alpha_i = 1/\sqrt j$ tại các tọa độ bằng $1$ của $x$ và $0$ tại các tọa độ khác. Mỗi $y \in A$ có ít nhất $j - m$ tọa độ bằng $0$ trong số các vị trí đó, nên $d_T(x, A)$ ít nhất bằng vế phải. Với chiều ngược lại, đổi $j - m$ trong số các tọa độ bằng $1$ của $x$ thành $0$. Trung bình của các vectơ sai khác theo mọi cách chọn là vectơ có giá trị $\frac{j-m}j$ tại các tọa độ bằng $1$ của $x$, và độ dài của nó là vế phải. Với $m = \frac n2$, đây là khoảng cách từ $x$ đến tập lồi $K$ trong @eq:tcd-hull-distance.
:::

::: check chk:tcd-distance
1. Cho $x = (0, 0)$ trong $\{0, 1\}^2$. Hãy tìm $d_T(x, A)$ với $A = \{(1, 0)\}$, với $A = \{(1, 1)\}$ và với $A = \{(1, 0), (0, 1)\}$.
2. Cho $A = \{ y : y_1 = 0 \} \subseteq \{0, 1\}^n$ và $x_1 = 1$. Hãy tìm $d_T(x, A)$ và các giá tốt nhất.
:::
