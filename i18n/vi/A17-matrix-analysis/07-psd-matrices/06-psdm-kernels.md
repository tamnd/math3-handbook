---
title: Ma trận từ các hàm và các khoảng cách
source: content/A17-matrix-analysis/07-psd-matrices/06-psdm-kernels.md
source_hash: "be4b25ea"
translator: agent
reviewed_by: ""
---

Nhiều ma trận nửa xác định dương đến từ một hàm hai biến, được tính tại $n$ điểm. Mục này đưa ra ba họ như vậy, rồi trả lời một câu hỏi về khoảng cách. Những ma trận nào chứa các bình phương khoảng cách của $n$ điểm trong một không gian Euclid?

## Ma trận Gram

Cho $v_1, \dots, v_n \in \mathbb{C}^k$, và cho $V$ là ma trận cỡ $k \times n$ có các cột này. Ma trận Gram $G = [v_i^*v_j]$ bằng $V^*V$. Vậy $G \succeq 0$ theo @lem:psdm-basics, và $G \succ 0$ khi và chỉ khi $V$ có hạng $n$, tức là các vectơ độc lập tuyến tính. Ngược lại, mỗi ma trận nửa xác định dương $A$ là một ma trận Gram, vì $A = X^*X$ với các cột của $X$ là các vectơ.

Điều tương tự đúng với các hàm. Với các hàm thực liên tục $f_1, \dots, f_n$ trên $[0, 1]$, ma trận $[\int_0^1 f_if_j]$ là nửa xác định dương, vì với $c \in \mathbb{C}^n$
$$ \sum_{i, j} \bar c_ic_j \int_0^1 f_if_j = \int_0^1 \Bigl\lvert \sum_j c_jf_j \Bigr\rvert^2 \ge 0 . $$

::: example ex:psdm-min-matrix (Ma trận của các giá trị nhỏ nhất)
Cho $0 = x_0 \le x_1 \le x_2 \le \dots \le x_n$. Với $k = 1, \dots, n$, cho $f_k \in \mathbb{R}^n$ có các phần tử $0$ ở các vị trí $1, \dots, k - 1$ và $1$ ở các vị trí $k, \dots, n$. Phần tử $(i, j)$ của $f_kf_k^{\mathsf T}$ bằng $1$ khi $k \le \min(i, j)$ và bằng $0$ trong trường hợp còn lại. Vậy
$$ [\min(x_i, x_j)] = \sum_{k = 1}^n (x_k - x_{k - 1}) f_kf_k^{\mathsf T} , $$
vì tổng của $x_k - x_{k - 1}$ trên $k \le \min(i, j)$ là $x_{\min(i, j)} = \min(x_i, x_j)$. Các hệ số ít nhất bằng $0$, nên ma trận của các giá trị nhỏ nhất là nửa xác định dương. Nếu $0 < x_1 < \dots < x_n$, mọi hệ số đều dương và các $f_k$ độc lập tuyến tính, nên ma trận này xác định dương theo @lem:psdm-basics.
:::

## Ma trận Cauchy

::: definition def:psdm-cauchy-matrix (Ma trận Cauchy) {lean="none: Mathlib không có ma trận Cauchy"}
Cho $x_1, \dots, x_n$ và $y_1, \dots, y_n$ là các số phức với $x_i + y_j \neq 0$ với mọi $i, j$. **Ma trận Cauchy** của các số này là $C = [1/(x_i + y_j)]$.
:::

::: proposition prop:psdm-cauchy (Định thức Cauchy) {lean="none: Mathlib không có ma trận Cauchy"}
1. Ma trận Cauchy $C$ có định thức
$$ \det C = \frac{\prod_{i < j} (x_j - x_i)(y_j - y_i)}{\prod_{i, j} (x_i + y_j)} . $$ {#eq:psdm-cauchy-det}
2. Nếu $x_1, \dots, x_n$ là các số dương đôi một khác nhau, thì $[1/(x_i + x_j)]$ là xác định dương.
:::

::: proof
Phần 1. Ta dùng quy nạp theo $n$, và trường hợp $n = 1$ là rõ ràng. Với $j < n$, trừ cột cuối khỏi cột $j$. Phần tử mới là
$$ \frac{1}{x_i + y_j} - \frac{1}{x_i + y_n} = \frac{y_n - y_j}{(x_i + y_j)(x_i + y_n)} . $$
Đưa thừa số $y_n - y_j$ ra khỏi cột $j$ với $j < n$, và thừa số $1/(x_i + y_n)$ ra khỏi hàng $i$ với mọi $i$. Bây giờ cột cuối có mọi phần tử bằng $1$, và phần tử $(i, j)$ với $j < n$ là $1/(x_i + y_j)$. Tiếp theo, với $i < n$, trừ hàng cuối khỏi hàng $i$. Cột cuối nhận các phần tử $0$ ở các hàng $i < n$, và với $j < n$
$$ \frac{1}{x_i + y_j} - \frac{1}{x_n + y_j} = \frac{x_n - x_i}{(x_i + y_j)(x_n + y_j)} . $$
Đưa thừa số $x_n - x_i$ ra khỏi hàng $i$ với $i < n$, và thừa số $1/(x_n + y_j)$ ra khỏi cột $j$ với $j < n$. Bây giờ các hàng $1, \dots, n - 1$ chứa ma trận Cauchy $C'$ của $x_1, \dots, x_{n - 1}$ và $y_1, \dots, y_{n - 1}$, tiếp theo là $0$. Hàng cuối có mọi phần tử bằng $1$. Khai triển theo cột cuối cho
$$ \det C = \frac{\prod_{j < n} (y_n - y_j) \prod_{i < n} (x_n - x_i)}{\prod_{i \le n} (x_i + y_n) \prod_{j < n} (x_n + y_j)} \det C' . $$
Giả thiết quy nạp cho $C'$ cho @eq:psdm-cauchy-det. Nếu hai trong các số $x_i$ bằng nhau, thì $C$ có hai hàng bằng nhau, và cả hai vế đều bằng $0$. Điều tương tự đúng với hai số $y_j$ bằng nhau và hai cột.

Phần 2. Ma trận này là ma trận đối xứng thực. Ma trận con chính ở góc trên bên trái cỡ $k$ của nó là ma trận Cauchy của $x_1, \dots, x_k$ và lại chính các số đó. Theo phần 1, định thức của nó là $\prod_{i < j \le k} (x_j - x_i)^2$ chia cho một tích các số dương, và số này dương. Vậy ma trận là xác định dương theo phép kiểm tra bằng các định thức con trong @thm:positive-definite-tests. Với $z = u + iv$ với $u$ và $v$ thực, một ma trận đối xứng thực $C$ cho $z^*Cz = u^{\mathsf T}Cu + v^{\mathsf T}Cv$. Vậy ma trận cũng xác định dương khi xem như một ma trận phức.
:::

Cũng có một chứng minh tính dương bằng tích phân. Với $x_i > 0$ ta có $1/(x_i + x_j) = \int_0^1 t^{x_i + x_j - 1} \, dt$, nên với $c \in \mathbb{C}^n$
$$ \sum_{i, j} \bar c_ic_j \frac{1}{x_i + x_j} = \int_0^1 \Bigl\lvert \sum_j c_jt^{x_j - 1/2} \Bigr\rvert^2 dt \ge 0 . $$

::: example ex:psdm-hilbert (Ma trận Hilbert)
Lấy $x_i = i - \tfrac12$. Khi đó $1/(x_i + x_j) = 1/(i + j - 1)$, và ma trận Cauchy là ma trận $[1/(i + j - 1)]$ của D. Hilbert. Nó xác định dương theo @prop:psdm-cauchy. Với $n = 3$, các số $x_j - x_i$ với $i < j$ là $1$, $2$ và $1$. Chín số $x_i + x_j = i + j - 1$ có tích $1 \cdot 2 \cdot 3 \cdot 2 \cdot 3 \cdot 4 \cdot 3 \cdot 4 \cdot 5 = 8640$. Vậy định thức là $(1 \cdot 2 \cdot 1)^2/8640 = 1/2160$. Khi $n$ tăng, trị riêng nhỏ nhất của ma trận Hilbert dần đến $0$ rất nhanh. Vậy số điều kiện, tức trị riêng lớn nhất chia cho trị riêng nhỏ nhất, tăng rất nhanh. Điều này làm cho các hệ tuyến tính với ma trận Hilbert khó giải trong số học dấu phẩy động.
:::

## Ma trận xác định âm có điều kiện

::: definition def:psdm-cnd (Ma trận xác định âm có điều kiện) {lean="none: Mathlib không có ma trận xác định âm có điều kiện"}
Ta gọi $D \in H_n$ là một **ma trận xác định âm có điều kiện** khi $x^*Dx \le 0$ với mọi $x \in \mathbb{C}^n$ có $x_1 + \dots + x_n = 0$.
:::

Tên gọi này đã cũ, và bất đẳng thức không ngặt, tức là $x^*Dx$ có thể bằng $0$. Chẳng hạn, $-A$ là xác định âm có điều kiện với mọi $A \succeq 0$. Ma trận $[a_i + \bar a_j]$ là xác định âm có điều kiện với mọi $a \in \mathbb{C}^n$. Thật vậy,
$$ x^*[a_i + \bar a_j]x = \Bigl(\sum_i \bar x_ia_i\Bigr)\Bigl(\sum_j x_j\Bigr) + \Bigl(\sum_i \bar x_i\Bigr)\Bigl(\sum_j \bar a_jx_j\Bigr) , $$
và cả hai số hạng bằng $0$ khi $\sum_i x_i = 0$.

::: theorem thm:psdm-schoenberg (Định lý Schoenberg về các hàm mũ) {lean="none: Mathlib không có ma trận xác định âm có điều kiện"}
Cho $D \in H_n$. Ma trận $E_t = [e^{-td_{ij}}]$ là nửa xác định dương với mọi $t > 0$ khi và chỉ khi $D$ là xác định âm có điều kiện.
:::

::: proof
Cho mọi $E_t$ là nửa xác định dương, và cho $\sum_i x_i = 0$. Ma trận $J$ có mọi phần tử bằng $1$ thỏa mãn $x^*Jx = |\sum_i x_i|^2 = 0$. Vậy
$$ 0 \le \frac{x^*E_tx}{t} = x^*\Bigl(\frac{E_t - J}{t}\Bigr)x . $$
Khi $t \to 0$, phần tử $(e^{-td_{ij}} - 1)/t$ dần đến $-d_{ij}$, đạo hàm của $t \mapsto e^{-td_{ij}}$ tại $0$. Vậy $x^*(-D)x \ge 0$, và $D$ là xác định âm có điều kiện.

Ngược lại, cho $D$ là xác định âm có điều kiện. Định nghĩa $F \in M_n$ bởi
$$ f_{ij} = d_{in} + d_{nj} - d_{ij} - d_{nn} . $$ {#eq:psdm-f-matrix}
Vì $D$ là ma trận Hermite và $d_{nn}$ là số thực, $F$ là ma trận Hermite. Ta chỉ ra rằng $F \succeq 0$. Cho $y \in \mathbb{C}^n$, đặt $s = \sum_i y_i$, và cho $x = y - se_n$, để $\sum_i x_i = 0$. Khai triển cả hai dạng:
$$ \begin{aligned} y^*Fy &= s\,(y^*De_n) + \bar s\,(e_n^*Dy) - y^*Dy - |s|^2d_{nn} , \\ x^*Dx &= y^*Dy - s\,(y^*De_n) - \bar s\,(e_n^*Dy) + |s|^2d_{nn} . \end{aligned} $$
Vậy $y^*Fy = -x^*Dx \ge 0$. Bây giờ cố định $t > 0$ và đặt $w_i = e^{-td_{in}}$. Vì $d_{nj} = \bar d_{jn}$, ta được $e^{-td_{nj}} = \bar w_j$. Theo @eq:psdm-f-matrix, $-td_{ij} = tf_{ij} - td_{in} - td_{nj} + td_{nn}$, nên
$$ E_t = e^{td_{nn}} D_w \bigl[e^{tf_{ij}}\bigr] D_w^* . $$
Ma trận $[e^{tf_{ij}}]$ là nửa xác định dương theo @prop:psdm-power-series, áp dụng cho $tF \succeq 0$ và chuỗi của hàm mũ. Vậy $E_t \succeq 0$ theo @lem:psdm-basics.
:::

## Bình phương khoảng cách

::: corollary cor:psdm-distances (Phép kiểm tra Schoenberg cho khoảng cách) {lean="none: Mathlib không có ma trận xác định âm có điều kiện"}
Cho $D$ là một ma trận đối xứng thực cỡ $n \times n$ có đường chéo bằng không. Có các điểm $p_1, \dots, p_n$ trong một không gian Euclid $\mathbb{R}^k$ với $d_{ij} = \lvert p_i - p_j \rvert^2$ với mọi $i, j$ khi và chỉ khi $D$ là xác định âm có điều kiện. Có thể chọn các điểm trong $\mathbb{R}^{n - 1}$ với $p_n = 0$.
:::

::: proof
Cho $d_{ij} = \lvert p_i - p_j \rvert^2 = \lvert p_i \rvert^2 + \lvert p_j \rvert^2 - 2p_i^{\mathsf T}p_j$, và cho $\sum_i x_i = 0$. Hai số hạng đầu có dạng $a_i + \bar a_j$ với các số thực $a_i = \lvert p_i \rvert^2$, nên chúng cho $0$, như đã chỉ ra sau @def:psdm-cnd. Vậy
$$ x^*Dx = -2\sum_{i, j} \bar x_ix_j\,p_i^{\mathsf T}p_j = -2 \Bigl\lvert \sum_j x_jp_j \Bigr\rvert^2 \le 0 , $$
trong đó $\sum_j x_jp_j \in \mathbb{C}^k$.

Ngược lại, cho $D$ là xác định âm có điều kiện, và cho $F$ là ma trận @eq:psdm-f-matrix. Ở đây $d_{nn} = 0$, nên $f_{ij} = d_{in} + d_{jn} - d_{ij}$, và $F$ là ma trận đối xứng thực và nửa xác định dương theo chứng minh của @thm:psdm-schoenberg. Hàng cuối và cột cuối của $F$ bằng $0$, vì $f_{nj} = d_{nn} + d_{jn} - d_{nj} = 0$. Cho $G$ là khối trên bên trái cỡ $n - 1$ của $\tfrac12F$. Nó là ma trận đối xứng thực với các trị riêng ít nhất bằng $0$. Theo định lý phổ (@thm:spectral-real), $G = Q\Lambda Q^{\mathsf T}$ với một ma trận trực giao $Q$. Đặt $R = \Lambda^{1/2}Q^{\mathsf T}$, để $G = R^{\mathsf T}R$. Cho $p_1, \dots, p_{n - 1} \in \mathbb{R}^{n - 1}$ là các cột của $R$, và $p_n = 0$. Khi đó $p_i^{\mathsf T}p_j = \tfrac12 f_{ij}$ với mọi $i, j \le n$, cả khi $i = n$ hoặc $j = n$. Vậy
$$ \lvert p_i - p_j \rvert^2 = \tfrac12(f_{ii} + f_{jj} - 2f_{ij}) = \tfrac12(2d_{in} + 2d_{jn} - 2d_{in} - 2d_{jn} + 2d_{ij}) = d_{ij} , $$
trong đó ta đã dùng $f_{ii} = 2d_{in}$, vì $d_{ii} = 0$.
:::

Với một ma trận đối xứng thực $D$, phép kiểm tra chỉ cần các vectơ thực $x$. Với $x = u + iv$ có $\sum_i x_i = 0$ ta có $\sum_i u_i = \sum_i v_i = 0$ và $x^*Dx = u^{\mathsf T}Du + v^{\mathsf T}Dv$.

::: example ex:psdm-square (Hình vuông và chu trình có bốn điểm)
Đặt các đỉnh của hình vuông đơn vị theo thứ tự $p_1 = (1, 0)$, $p_2 = (1, 1)$, $p_3 = (0, 1)$ và $p_4 = (0, 0)$. Các bình phương khoảng cách bằng $1$ giữa hai đỉnh kề nhau và bằng $2$ theo một đường chéo, nên
$$ D = \begin{pmatrix} 0 & 1 & 2 & 1 \\ 1 & 0 & 1 & 2 \\ 2 & 1 & 0 & 1 \\ 1 & 2 & 1 & 0 \end{pmatrix} . $$
Theo @cor:psdm-distances, $D$ là xác định âm có điều kiện. Chứng minh của hệ quả cho lại các điểm. Ma trận @eq:psdm-f-matrix là
$$ F = \begin{pmatrix} 2 & 2 & 0 & 0 \\ 2 & 4 & 2 & 0 \\ 0 & 2 & 2 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} , $$
với các trị riêng $6$, $2$, $0$ và $0$. Vậy $\frac12F$ có hạng $2$, và các điểm nằm trong một mặt phẳng. Thật vậy, $\frac12F$ là ma trận Gram của $p_1, \dots, p_4$, chẳng hạn $p_1^{\mathsf T}p_2 = 1$ và $p_1^{\mathsf T}p_3 = 0$.

Cùng ma trận $D$ đó chứa các khoảng cách trên chu trình có bốn đỉnh, trong đó khoảng cách của hai đỉnh là số cạnh ít nhất giữa chúng. Khoảng cách này có phải là khoảng cách Euclid của bốn điểm không? Nếu phải, thì ma trận $D^{\circ 2}$ của các bình phương của nó sẽ là xác định âm có điều kiện. Nhưng nó không như vậy. Trong $D^{\circ 2}$, các phần tử $1$ của $D$ vẫn là $1$ và các phần tử $2$ trở thành $4$. Với $x = (1, -1, 1, -1)$ ta được
$$ x^{\mathsf T}D^{\circ 2}x = 2\bigl(-1 + 4 - 1 - 1 + 4 - 1\bigr) = 8 > 0 . $$
Vậy không có bốn điểm nào của bất kỳ $\mathbb{R}^k$ nào có các khoảng cách này. @fig:psdm-square cho thấy hai hình.
:::

::: figure fig:psdm-square {fig=a17-psdm-square width=0.9}
Bên trái: hình vuông đơn vị. Các bình phương khoảng cách bằng $1$ dọc theo các cạnh và bằng $2$ dọc theo các đường chéo, và chúng tạo thành ma trận $D$ của @ex:psdm-square. Bên phải: chu trình có bốn đỉnh. Các khoảng cách $1$ và $2$ của nó tạo thành cùng ma trận $D$. Bên trái, $D$ chứa các bình phương khoảng cách, và các điểm tồn tại. Bên phải, $D$ sẽ phải chứa chính các khoảng cách, và không có bốn điểm nào của một không gian Euclid thực hiện được chúng.
:::

::: check chk:psdm-kernels
1. Viết ma trận $[\min(x_i, x_j)]$ với $x = (1, 2, 3)$ thành tổng của ba ma trận hạng một.
2. Chỉ ra rằng $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ là xác định âm có điều kiện, và tìm hai điểm có các bình phương khoảng cách này.
3. Tìm ba điểm trên một đường thẳng có các bình phương khoảng cách tạo thành $\begin{pmatrix} 0 & 1 & 4 \\ 1 & 0 & 1 \\ 4 & 1 & 0 \end{pmatrix}$. @cor:psdm-distances nói gì về ma trận này?
:::
