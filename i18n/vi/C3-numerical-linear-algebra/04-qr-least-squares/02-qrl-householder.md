---
title: Các phép phản xạ Householder
source: content/C3-numerical-linear-algebra/04-qr-least-squares/02-qrl-householder.md
source_hash: "9377a0a7"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa [[householder-reflection|phép phản xạ Householder]] $H = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$ với pháp tuyến $v$ (@def:householder-reflection). Nó đối xứng và trực giao (@prop:orth-householder), và với $v = x - \alpha e_1$ và $\alpha = \pm \lVert x \rVert_2$ nó đưa $x$ tới $\alpha e_1$. A1 cũng đã đưa ra QR Householder (@alg:householder-qr). Mục này thêm cách chuẩn hóa $v$, chi phí, và một dạng khối.

## Dấu và cách chuẩn hóa

Phần tử đầu tiên của $v = x - \alpha e_1$ là $x_1 - \alpha$. Nếu $\alpha$ cùng dấu với $x_1$ và $x$ gần hướng của $e_1$, hiệu này bị triệt tiêu. Vậy ta lấy $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$, và $v_1 = x_1 - \alpha$ là tổng của hai số cùng dấu. @fig:qrl-reflection cho thấy hai lựa chọn.

::: figure fig:qrl-reflection {fig=c3-qrl-reflection width=0.9}
Hai phép phản xạ đưa $x = (3, 1)$ tới trục thứ nhất. Gương cho $+\lVert x \rVert e_1$ (màu xám) có pháp tuyến $x - \lVert x \rVert e_1 = (3 - \sqrt{10}, 1)$, với phần tử đầu là hiệu của hai số gần bằng nhau. Gương cho $-\lVert x \rVert e_1$ (màu nhấn) có pháp tuyến $x + \lVert x \rVert e_1 = (3 + \sqrt{10}, 1)$, được lập bằng một phép cộng. Các đường nét đứt là các gương, và cung tròn bán kính $\lVert x \rVert = \sqrt{10}$ nối $x$ với hai ảnh của nó.
:::

Chỉ hướng của $v$ là quan trọng, nên một thư viện chuẩn hóa nó về $v_1 = 1$. Khi đó vectơ vừa chỗ bên dưới đường chéo, ở vị trí các phần tử mà nó làm bằng 0, và chỉ có số
$$ \beta = \frac{2}{v^{\mathsf T} v} = \frac{x_1 - \alpha}{-\alpha} $$ {#eq:qrl-beta}
được lưu riêng. Dạng thứ hai đúng vì $\lVert x - \alpha e_1 \rVert^{2} = 2 \alpha (\alpha - x_1)$ trước khi chuẩn hóa bằng $1/(x_1 - \alpha)$. Vì $\alpha$ trái dấu với $x_1$, $\beta = 1 + \lvert x_1 \rvert / \lVert x \rVert_2$, nên $1 \le \beta \le 2$. Hàm `House` tính $v$, $\beta$ và $\alpha$ theo cách này. Với $x = (3, 4)$ nó trả về $\alpha = -5$, $v = (1, \tfrac12)$ và $\beta = \tfrac85$.

Một phép phản xạ được áp dụng mà không lập nó ra. Với một vectơ $y$,
$$ H y = y - \beta v (v^{\mathsf T} y) , $$
một tích vô hướng và một phép cập nhật, $4m$ flop cho các vectơ độ dài $m$. Với một ma trận $C$ có $p$ cột, $H C = C - \beta v (v^{\mathsf T} C)$ tốn $4mp$ flop.

## QR Householder và chi phí của nó

::: algorithm alg:qrl-householder-qr (QR Householder)
1. với $k = 1, \dots, n$:
2. | $(v_k, \beta_k, \alpha_k) \leftarrow \operatorname{House}(A(k{:}m, k))$
3. | $A(k{:}m, k{+}1{:}n) \leftarrow A(k{:}m, k{+}1{:}n) - \beta_k v_k (v_k^{\mathsf T} A(k{:}m, k{+}1{:}n))$
4. | $a_{kk} \leftarrow \alpha_k$, và $A(k{+}1{:}m, k) \leftarrow$ các phần tử $2, \dots, m - k + 1$ của $v_k$
:::

Sau vòng lặp, tam giác trên của $A$ chứa $R$, và phần bên dưới đường chéo chứa các vectơ $v_k$ không có số 1 đứng đầu. Ma trận $Q = H_1 H_2 \cdots H_n$ không được lập ra: $Q^{\mathsf T} b = H_n \cdots H_1 b$ và $Q y$ áp dụng lần lượt các phép phản xạ. Hàm `HouseholderQR` giữ các vectơ trong một danh sách. @fig:qrl-householder-steps cho thấy các phần tử mà mỗi phép phản xạ thay đổi.

::: figure fig:qrl-householder-steps {fig=c3-qrl-householder-steps width=0.95}
QR Householder của một ma trận $6 \times 4$. Mỗi ô cho thấy ma trận sau thêm một phép phản xạ. Các phần tử mà phép phản xạ thay đổi được tô (màu nhấn), các số 0 mà nó tạo ra để rỗng và ghi 0, các số 0 tạo ra trước đó để rỗng, và các phần tử mà nó không chạm tới có màu xám. Phép phản xạ $k$ thay đổi các hàng $k$ tới 6 của các cột $k$ tới 4.
:::

::: proposition prop:qrl-householder-cost (Chi phí của QR Householder) {lean="none: một phép đếm flop tới bậc đầu, và cuốn sách không có mô hình chi phí của thuật toán trong Lean"}
QR Householder của một ma trận $m \times n$, $m \ge n$, tốn $2 m n^{2} - \tfrac{2}{3} n^{3}$ flop tính tới bậc cao nhất. Lập $n$ cột đầu của $Q$ từ các vectơ đã lưu tốn thêm $2 m n^{2} - \tfrac{2}{3} n^{3}$ flop.
:::

::: proof
Bước $k$ áp dụng một phép phản xạ độ dài $m - k + 1$ cho $n - k$ cột, với $4 (m - k + 1)$ flop mỗi cột. Bản thân vectơ tốn $O(m)$ flop. Đặt $j = k - 1$; tới bậc cao nhất, tổng là
$$ \sum_{j = 0}^{n - 1} 4 (m - j)(n - j) = 4 \sum_{j = 0}^{n - 1} \bigl( m n - (m + n) j + j^{2} \bigr) \approx 4 \Bigl( m n^{2} - (m + n) \frac{n^{2}}{2} + \frac{n^{3}}{3} \Bigr) = 2 m n^{2} - \frac{2}{3} n^{3} . $$
Để lập $Q(:, 1{:}n)$, bắt đầu từ $n$ cột đầu của $I_m$ và áp dụng $H_n, \dots, H_1$ theo thứ tự này. Khi $H_k$ được áp dụng, các cột $1, \dots, k - 1$ vẫn là các cột của $I_m$ ở các hàng $k, \dots, m$, nơi chúng bằng 0, và $H_k$ không thay đổi chúng. Vậy $H_k$ tác động lên $n - k + 1$ cột độ dài $m - k + 1$, và ta được cùng tổng đó.
:::

Với một ma trận vuông, $R$ tốn $\tfrac43 n^{3}$ flop, gấp đôi chi phí của LU. Gram-Schmidt tốn $2 m n^{2}$ flop cho cả $Q$ và $R$. Khi $m \gg n$, QR Householder tốn khoảng chừng đó cho $R$ mà không có $Q$.

## Dạng WY

Mỗi phép phản xạ là một phép toán cấp 2, với 4 flop cho mỗi phần tử mà nó đọc, và Chương 3 đã giải thích vì sao các phép toán như vậy chạy chậm hơn nhiều so với tốc độ đỉnh (@prop:luc-blas-ratio). Như với LU, cách chữa là gom $b$ phép phản xạ lại và áp dụng chúng cùng nhau dưới dạng các tích ma trận.

::: definition def:qrl-wy (Dạng WY)
Cho $Q = H_1 H_2 \cdots H_b$ là một tích các phép phản xạ Householder $H_k = I - \beta_k v_k v_k^{\mathsf T}$ cấp $m$. Một **biểu diễn WY** của $Q$ là một cặp ma trận $m \times b$ là $W$ và $Y$ với $Q = I - W Y^{\mathsf T}$. Dạng WY gọn là $Q = I - Y T Y^{\mathsf T}$ với $Y = [v_1 \; \cdots \; v_b]$ và $T$ tam giác trên cấp $b$.
:::

::: lean def:qrl-wy
:::

::: proposition prop:qrl-wy (Dạng WY gọn)
Cho $Y_1 = [v_1]$ và $T_1 = [\beta_1]$. Với $k = 2, \dots, b$ cho $Y_k = [Y_{k - 1} \; v_k]$ và
$$ T_k = \begin{pmatrix} T_{k - 1} & -\beta_k T_{k - 1} Y_{k - 1}^{\mathsf T} v_k \\ 0 & \beta_k \end{pmatrix} . $$ {#eq:qrl-wy}
Khi đó $H_1 \cdots H_k = I - Y_k T_k Y_k^{\mathsf T}$ với mọi $k$. Nếu $v_k$ có các số 0 ở $k - 1$ phần tử đầu và số 1 ở phần tử $k$, như trong QR Householder, thì $Y_b$ là hình thang dưới đơn vị.
:::

::: proof
Với $k = 1$, $I - Y_1 T_1 Y_1^{\mathsf T} = I - \beta_1 v_1 v_1^{\mathsf T} = H_1$. Giả sử khẳng định đúng với $k - 1$, và viết $Q_{k - 1} = I - Y T Y^{\mathsf T}$ với $Y = Y_{k - 1}$ và $T = T_{k - 1}$. Khi đó
$$ Q_{k - 1} H_k = (I - Y T Y^{\mathsf T})(I - \beta_k v_k v_k^{\mathsf T}) = I - Y T Y^{\mathsf T} - \beta_k v_k v_k^{\mathsf T} + \beta_k Y T Y^{\mathsf T} v_k v_k^{\mathsf T} . $$
Đặt $z = -\beta_k T Y^{\mathsf T} v_k$. Tích khối
$$ \begin{pmatrix} Y & v_k \end{pmatrix} \begin{pmatrix} T & z \\ 0 & \beta_k \end{pmatrix} \begin{pmatrix} Y^{\mathsf T} \\ v_k^{\mathsf T} \end{pmatrix} = Y T Y^{\mathsf T} + Y z v_k^{\mathsf T} + \beta_k v_k v_k^{\mathsf T} $$
có $Y z v_k^{\mathsf T} = -\beta_k Y T Y^{\mathsf T} v_k v_k^{\mathsf T}$. Vậy $I$ trừ tích này là $Q_{k - 1} H_k$. Mẫu số 0 của $Y_b$ là mẫu của các cột của nó.
:::

::: lean prop:qrl-wy
:::

Để áp dụng $Q^{\mathsf T} = I - Y T^{\mathsf T} Y^{\mathsf T}$ cho khối còn lại $C$ cỡ $m \times p$, tính $Y^{\mathsf T} C$, rồi $T^{\mathsf T}$ nhân với kết quả, rồi $C - Y(\cdot)$. Đây là ba tích ma trận với khoảng $4 m b p$ flop, đúng số flop của $b$ phép phản xạ riêng rẽ. QR khối trong LAPACK phân tích một dải cột gồm $b$ cột, dựng $T$ theo @eq:qrl-wy, và cập nhật phần còn lại bằng các tích này. Với $b = 4$ phép phản xạ cấp 12, $Y$ và $T$ chứa $38 + 10 = 48$ số thay cho 144 phần tử của $Q$.

Với một ma trận ngẫu nhiên $12 \times 4$, phép kiểm thử `TestWY` thấy $I - Y T Y^{\mathsf T}$ sai khác không quá $1.5 \cdot 10^{-16}$ so với $Q$.

::: check chk:qrl-householder
1. Tính $v$, $\beta$ và $\alpha$ của `House` với $x = (-3, 4)$.
2. Vì sao $1 \le \beta \le 2$?
3. QR Householder của một ma trận $1000 \times 1000$ tốn bao nhiêu flop, và LU tốn bao nhiêu?
:::
