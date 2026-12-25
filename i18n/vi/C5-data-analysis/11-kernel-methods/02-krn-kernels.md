---
title: "Các hạch xác định dương"
source: content/C5-data-analysis/11-kernel-methods/02-krn-kernels.md
source_hash: "5af3131c"
translator: agent
reviewed_by: ""
---

Tích trong của các đặc trưng cho các ma trận Gram nửa xác định dương. Mục này lấy tính chất đó làm định nghĩa, tìm các quy tắc tạo hạch mới từ hạch cũ, và chứng minh rằng hạch Gauss có tính chất này. @sec:krn-rkhs chứng minh rằng tính chất này là đủ: mỗi hàm như vậy là tích trong của một ánh xạ đặc trưng.

## Định nghĩa

Xuyên suốt mục này, $\mathcal{X}$ là một tập khác rỗng, tập các điểm dữ liệu có thể có. Thường thì $\mathcal{X} = \mathbb{R}^p$, nhưng nó cũng có thể là một tập các chuỗi ký tự hoặc các đồ thị.

::: definition def:krn-kernel (Hạch xác định dương)
Một hàm $k \colon \mathcal{X} \times \mathcal{X} \to \mathbb{R}$ là một **hạch xác định dương** trên $\mathcal{X}$ nếu $k(x, y) = k(y, x)$ với mọi $x, y$, và nếu với mọi $n \ge 1$ và mọi điểm $x_1, \dots, x_n \in \mathcal{X}$, ma trận Gram $K \in \mathbb{R}^{n \times n}$ với $K_{ij} = k(x_i, x_j)$ là nửa xác định dương (@def:positive-semidefinite). Tức là, với mọi $c \in \mathbb{R}^n$,
$$ c^{\mathsf T} K c = \sum_{i = 1}^n \sum_{j = 1}^n c_i c_j \, k(x_i, x_j) \ge 0 . $$ {#eq:krn-psd}
:::

::: lean def:krn-kernel
:::

Tên gọi này là một truyền thống. Các ma trận Gram chỉ cần nửa xác định dương, và một số tác giả nói hạch nửa xác định dương cho cùng khái niệm này. Với $n = 1$, định nghĩa cho $k(x, x) \ge 0$. Với $n = 2$, ma trận có định thức không âm, nên $k(x, y)^2 \le k(x, x) \, k(y, y)$, bất đẳng thức Cauchy-Schwarz của hạch.

Không phải mọi hàm đối xứng đều là hạch. Bình phương khoảng cách $k(x, y) = \lVert x - y \rVert^2$ có ma trận Gram $\begin{pmatrix} 0 & d \\ d & 0 \end{pmatrix}$ tại hai điểm với $d = \lVert x - y \rVert^2 > 0$. Định thức của nó là $-d^2 < 0$, nên nó có một trị riêng âm.

## Hạch mới từ hạch cũ

Ví dụ cơ bản là một tích trong của các đặc trưng. Các ví dụ còn lại đến từ nó qua tổng, tích và giới hạn. Tích cần một định lý của Schur về tích theo từng phần tử $(A \circ B)_{ij} = A_{ij} B_{ij}$ của hai ma trận cùng cỡ.

::: theorem thm:krn-schur (Định lý tích Schur)
Nếu $A, B \in \mathbb{R}^{n \times n}$ nửa xác định dương thì $A \circ B$ cũng vậy.
:::

::: proof
Theo định lý phổ (@thm:spectral-real), $B = \sum_{l = 1}^n \mu_l v_l v_l^{\mathsf T}$ với các trị riêng $\mu_l \ge 0$ và các vectơ riêng trực chuẩn $v_l$. Khi đó $B_{ij} = \sum_l \mu_l v_{li} v_{lj}$, và với $c \in \mathbb{R}^n$
$$ c^{\mathsf T} (A \circ B) c = \sum_{l = 1}^n \mu_l \sum_{i, j} (c_i v_{li}) A_{ij} (c_j v_{lj}) = \sum_{l = 1}^n \mu_l \, (c \circ v_l)^{\mathsf T} A \, (c \circ v_l) \ge 0 , $$
vì mỗi $\mu_l \ge 0$ và mỗi dạng toàn phương của $A$ đều không âm.
:::

::: lean thm:krn-schur
:::

::: proposition prop:krn-closure (Các quy tắc cho hạch)
Cho $k_1$ và $k_2$ là các hạch xác định dương trên $\mathcal{X}$.

1. Nếu $\varphi$ ánh xạ $\mathcal{X}$ vào một không gian tích trong $V$, thì $k(x, y) = \langle \varphi(x), \varphi(y) \rangle$ là một hạch xác định dương.
2. Với $a, b \ge 0$, hàm $a k_1 + b k_2$ là một hạch xác định dương.
3. Tích $k_1(x, y) \, k_2(x, y)$ là một hạch xác định dương.
4. Nếu các hạch xác định dương $k_m$ hội tụ về $k(x, y)$ tại mỗi cặp $(x, y)$, thì $k$ là một hạch xác định dương.
5. Nếu $q(t) = \sum_m a_m t^m$ là một đa thức với mọi $a_m \ge 0$, thì $q(k_1(x, y))$ là một hạch xác định dương, và $\exp(k_1(x, y))$ cũng vậy.
6. Với mỗi hàm $f \colon \mathcal{X} \to \mathbb{R}$, hàm $f(x) \, k_1(x, y) \, f(y)$ là một hạch xác định dương.
:::

::: proof
Tính đối xứng là rõ ràng trong mỗi phần. Cố định các điểm $x_1, \dots, x_n$, một vectơ $c \in \mathbb{R}^n$, và gọi $K_1$ và $K_2$ là các ma trận Gram của $k_1$ và $k_2$.

1. $\sum_{i, j} c_i c_j \langle \varphi(x_i), \varphi(x_j) \rangle = \big\lVert \sum_i c_i \varphi(x_i) \big\rVert^2 \ge 0$, theo tính tuyến tính của tích trong theo từng đối số.
2. $c^{\mathsf T} (a K_1 + b K_2) c = a \, c^{\mathsf T} K_1 c + b \, c^{\mathsf T} K_2 c \ge 0$.
3. Ma trận Gram của tích là $K_1 \circ K_2$, ma trận này nửa xác định dương theo @thm:krn-schur.
4. Mỗi dạng toàn phương $\sum_{i, j} c_i c_j k_m(x_i, x_j)$ đều ít nhất bằng 0, và giới hạn của các số ít nhất bằng 0 thì cũng ít nhất bằng 0.
5. Hàm hằng 1 là một hạch theo phần 1, với $\varphi(x) = 1 \in \mathbb{R}$. Theo phần 3 và quy nạp, mỗi lũy thừa $k_1^m$ là một hạch, và theo phần 2 thì $q(k_1)$ cũng vậy. Các tổng riêng của $\exp(t) = \sum_m t^m / m!$ có hệ số không âm và hội tụ tại mỗi $t$, nên phần 4 cho $\exp(k_1)$.
6. Gọi $F$ là ma trận đường chéo với các phần tử $f(x_i)$. Ma trận Gram là $F K_1 F$, và $c^{\mathsf T} F K_1 F c = (F c)^{\mathsf T} K_1 (F c) \ge 0$.
:::

::: lean prop:krn-closure
:::

Phần 1 với $\varphi(x) = x$ cho thấy hạch tuyến tính $\langle x, y \rangle$ trên $\mathbb{R}^p$ là xác định dương. Ma trận Gram của nó là ma trận Gram $X X^{\mathsf T}$ của Chương 1 (@def:dmx-gram). Cùng với các phần 2 và 5, hạch đa thức $(\langle x, y \rangle + r)^d$ là xác định dương với $r \ge 0$ và mỗi bậc $d$. Với $r = 0$ và $d = 2$ trong mặt phẳng, nó là tích trong của các đặc trưng $(x_1^2, \sqrt2 \, x_1 x_2, x_2^2)$, như @exr:krn-square-features cho thấy.

## Hạch Gauss

Với một độ rộng $\sigma > 0$, **hạch Gauss** trên $\mathbb{R}^p$ là
$$ k(x, y) = \exp\Big( -\frac{\lVert x - y \rVert^2}{2 \sigma^2} \Big) . $$ {#eq:krn-gaussian}
Nó chỉ phụ thuộc vào khoảng cách giữa hai điểm. Nó bằng 1 khi $x = y$ và giảm về 0 khi các điểm rời xa nhau, theo thang $\sigma$.

::: proposition prop:krn-gaussian (Hạch Gauss là xác định dương)
Với mỗi $\sigma > 0$, hạch Gauss @eq:krn-gaussian là một hạch xác định dương trên $\mathbb{R}^p$.
:::

::: proof
Khai triển bình phương, $\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2 \langle x, y \rangle + \lVert y \rVert^2$. Khi đó
$$ k(x, y) = f(x) \, \exp\Big( \frac{\langle x, y \rangle}{\sigma^2} \Big) \, f(y) , \qquad f(x) = \exp\Big( -\frac{\lVert x \rVert^2}{2 \sigma^2} \Big) . $$
Hàm $\langle x, y \rangle / \sigma^2$ là một bội dương của hạch tuyến tính, nên nó là một hạch theo các phần 1 và 2 của @prop:krn-closure. Hàm mũ của nó là một hạch theo phần 5, và các thừa số $f(x)$ và $f(y)$ giữ nguyên tính chất này theo phần 6.
:::

::: lean prop:krn-gaussian
:::

Chứng minh cho một ánh xạ đặc trưng có số chiều vô hạn. Chuỗi của hàm mũ có số hạng $\langle x, y \rangle^m / (\sigma^{2m} m!)$ với mỗi bậc $m$, một tích trong của các đơn thức bậc $m$, với các trọng số giảm nhanh theo bậc.

@fig:krn-kernels vẽ các hàm $k(\cdot, y)$ của ba hạch trên đường thẳng. Một tổng $\sum_i \alpha_i k(\cdot, x_i)$ của các hàm tuyến tính vẫn là tuyến tính, trong khi một tổng các hàm dạng bướu có thể có gần như bất kỳ hình dạng nào. Đây là lý do hạch Gauss có thể khớp các biên cong và các xu hướng cong.

::: figure fig:krn-kernels {fig=c5-krn-kernels width=0.95}
Các hàm $x \mapsto k(x, y)$ trên $[-2, 2]$ với $y = -1$, $0.5$ và $1$. (a) Hạch tuyến tính $xy$. (b) Hạch đa thức $(1 + xy)^2$, bằng 1 tại $x = 0$. Các đường cong với $y = -1$ và $y = 1$ đạt 9 ở một đầu. (c) Hạch Gauss có độ rộng 1, một hàm dạng bướu cao 1 có tâm tại $y$.
:::

## Độ rộng

Độ rộng quyết định thế nào là gần. Với một ánh xạ đặc trưng $\varphi$ của hạch Gauss, $k(x, x) = 1$ đặt các đặc trưng lên mặt cầu đơn vị, và
$$ \lVert \varphi(x) - \varphi(y) \rVert^2 = k(x, x) + k(y, y) - 2 k(x, y) = 2 - 2 k(x, y) . $$
Hai điểm có khoảng cách nhỏ hơn nhiều so với $\sigma$ có các đặc trưng gần nhau. Hai điểm có khoảng cách lớn hơn nhiều so với $\sigma$ có các đặc trưng gần như trực giao.

@fig:krn-gram cho thấy ma trận Gram của 40 điểm của các vành với ba độ rộng. Khi $\sigma \to 0$ nó tiến về ma trận đơn vị, và khi $\sigma \to \infty$ nó tiến về ma trận toàn số 1. Không giới hạn nào chứa thông tin về dữ liệu. Một độ rộng hữu ích nằm giữa các khoảng cách bên trong một nhóm và các khoảng cách giữa các nhóm.

::: figure fig:krn-gram {fig=c5-krn-gram width=0.95}
Ma trận Gram Gauss của 40 điểm của các vành mô phỏng, 20 điểm từ mỗi vành, sắp xếp theo góc, với các độ rộng $\sigma = 0.3$, 1 và 3. Một ô có màu đậm khi phần tử gần 1 và màu trắng khi phần tử gần 0. (a) $\sigma = 0.3$: một dải dọc theo đường chéo, với mọi phần tử giữa hai vành nhỏ hơn $10^{-4}$. (b) $\sigma = 1$: vành trong tạo thành một khối đậm hơn các phần tử giữa hai vành, và phần tử lớn nhất giữa hai vành là 0.285. (c) $\sigma = 3$: mọi phần tử giữa hai vành đều ít nhất là 0.377.
:::

::: check chk:krn-kernels
1. Chứng tỏ rằng $k(x, y) = \min(x, y)$ trên $\{1, 2\}$ có ma trận Gram nửa xác định dương tại các điểm 1 và 2.
2. $k(x, y) = \langle x, y \rangle - 1$ có phải là một hạch xác định dương trên $\mathbb{R}^p$ không? Hãy thử với một điểm.
3. Với hạch Gauss có độ rộng $\sigma$, ở khoảng cách nào thì $k(x, y) = 1/2$?
:::
