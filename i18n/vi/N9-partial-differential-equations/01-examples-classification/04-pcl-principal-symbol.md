---
title: Nhiều biến hơn
source: content/N9-partial-differential-equations/01-examples-classification/04-pcl-principal-symbol.md
source_hash: "e1b96fd0"
translator: agent
reviewed_by: ""
---

Với $n$ biến, một phương trình tuyến tính cấp $2$ có dạng
$$ Lu = \sum_{i,j=1}^{n} a_{ij}(x) u_{x_i x_j} + \sum_{i=1}^{n} b_i(x) u_{x_i} + c(x) u = f(x) , \qquad x \in U \subseteq \mathbb{R}^n . $$ {#eq:pcl-linear-n}
Với $u \in C^2$, thứ tự lấy đạo hàm không quan trọng, nên ta có thể thay $a_{ij}$ bằng $\frac12 (a_{ij} + a_{ji})$. Từ đây trở đi $a_{ij} = a_{ji}$. Thời gian có thể là một trong các biến.

## Ký hiệu chính

::: definition def:pcl-symbol (Ký hiệu chính)
Cho $L = \sum_{|\alpha| \le m} a_\alpha(x) D^\alpha$ là một toán tử tuyến tính cấp $m$ trên $U$. **Ký hiệu chính** của nó là hàm
$$ \sigma(x, \xi) = \sum_{|\alpha| = m} a_\alpha(x) \xi^\alpha , \qquad x \in U , \ \xi \in \mathbb{R}^n , \quad \xi^\alpha = \xi_1^{\alpha_1} \cdots \xi_n^{\alpha_n} . $$
:::

::: lean def:pcl-symbol
:::

Ký hiệu thay $\partial_{x_j}$ bằng số $\xi_j$ trong các số hạng cấp cao nhất. Một số sách dùng $i \xi_j$, điều này nhân $\sigma$ với $i^m$. Với @eq:pcl-linear-n, ký hiệu là dạng toàn phương $\sigma(x, \xi) = \sum a_{ij}(x) \xi_i \xi_j$ với ma trận $M(x) = (a_{ij}(x))$. Vì $M(x)$ là ma trận thực đối xứng, các trị riêng của nó là thực.

::: definition def:pcl-types-n (Các loại khi có $n$ biến)
Cho $n \ge 2$. Tại một điểm $x$, gọi $n_+$, $n_-$ và $n_0$ là số các trị riêng dương, âm và bằng không của $M(x)$, đếm cả bội. Phương trình @eq:pcl-linear-n là

1. eliptic tại $x$ nếu $n_+ = n$ hoặc $n_- = n$;
2. hyperbolic tại $x$ nếu $n_0 = 0$ và một trong hai số $n_+$, $n_-$ bằng $1$ còn số kia bằng $n - 1$;
3. parabolic tại $x$ nếu $n_0 = 1$ và $n - 1$ trị riêng còn lại cùng dấu.
:::

::: lean def:pcl-types-n
:::

Với $n = 2$, tích của hai trị riêng là $\det M = ac - b^2$, nên định nghĩa này khớp với @def:pcl-types. Với $n \ge 3$, có những phương trình không thuộc loại nào trong ba loại, chẳng hạn với các dấu $(+, +, -, -)$. Một toán tử cấp $m$ bất kỳ được gọi là eliptic tại $x$ nếu $\sigma(x, \xi) \ne 0$ với mọi $\xi \ne 0$ thực. Với $m = 2$ và $n \ge 2$, đây lại là phần 1, vì một dạng toàn phương không có không điểm thực nào ngoài $0$ thì có một dấu.

::: remark rem:pcl-parabolic (Số hạng cấp 1 trong trường hợp parabolic)
Phương trình truyền nhiệt $k \Delta u - u_t = 0$ có các trị riêng $k, \dots, k, 0$. Phương trình $u_{xx} = 0$ theo các biến $(x, t)$ cũng có các dấu $(+, 0)$. Để loại trừ nó, nhiều sách đòi hỏi thêm rằng đạo hàm cấp $1$ theo hướng của trị riêng bằng không phải có mặt.
:::

::: proposition prop:pcl-sylvester (Số các dấu, và các dạng chuẩn tắc) {lean="none: Mathlib has no Sylvester law of inertia for real quadratic forms with the numbers of positive and negative eigenvalues"}
1. Một phép đổi biến $y = y(x)$ thuộc lớp $C^2$ với ma trận Jacobi khả nghịch không làm thay đổi $n_+$, $n_-$ và $n_0$ tại một điểm.
2. Nếu các $a_{ij}$ là hằng, có một phép đổi biến tuyến tính khả nghịch đưa @eq:pcl-linear-n về dạng
$$ v_{y_1 y_1} + \dots + v_{y_p y_p} - v_{y_{p+1} y_{p+1}} - \dots - v_{y_{p+q} y_{p+q}} + \text{các số hạng cấp không quá } 1 = f , $$
với $p = n_+$ và $q = n_-$.
:::

::: proof
Phần 1. Như ở Mục 1.3, quy tắc dây chuyền cho ma trận mới $J M J^{\mathsf T}$, trong đó $J = (\partial y_k / \partial x_i)$. Đây là ma trận của cùng dạng toàn phương đó trong một cơ sở khác. Theo luật quán tính Sylvester (@thm:form-sylvester), số các bình phương dương, âm và bằng không không phụ thuộc vào cơ sở. Trong một cơ sở trực chuẩn gồm các vectơ riêng, các số đó là $n_+$, $n_-$ và $n_0$.

Phần 2. Theo @thm:spectral-real, $M = O \Lambda O^{\mathsf T}$ với một ma trận trực giao $O$ và $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Sắp xếp các trị riêng sao cho các trị riêng dương đứng đầu và các trị riêng bằng không đứng cuối. Đặt $s_k = |\lambda_k|^{-1/2}$ nếu $\lambda_k \ne 0$ và $s_k = 1$ nếu $\lambda_k = 0$. Với $S = \operatorname{diag}(s_k)$ và $y = S O^{\mathsf T} x$, ma trận mới là $S O^{\mathsf T} M O S = S \Lambda S$, có các phần tử $1$, $-1$ và $0$ trên đường chéo. Các đạo hàm cấp hai của $y$ bằng $0$.
:::

Khi các hệ số phụ thuộc vào $x$, phần 2 chỉ có tác dụng tại một điểm. Với $n \ge 3$, nói chung không có phép đổi biến nào cho dạng chuẩn tắc trên cả một lân cận của một điểm.

::: example ex:pcl-three (Một ký hiệu theo ba biến)
Nhân $u_{xy} + u_{yz} + u_{zx} = 0$ trong $\mathbb{R}^3$ với $2$. Khi đó
$$ M = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix} . $$
Ma trận $M + I$ có mọi phần tử bằng $1$, nên nó có trị riêng $3$ với vectơ $(1, 1, 1)$ và trị riêng $0$ với bội $2$. Vậy $M$ có các trị riêng $2, -1, -1$, và phương trình là hyperbolic. Trong các tọa độ $(\tau, y_2, y_3)$ của một cơ sở trực chuẩn bắt đầu bằng $\frac{1}{\sqrt 3}(1, 1, 1)$, phương trình là $2 v_{\tau\tau} - v_{y_2 y_2} - v_{y_3 y_3} = 0$. Đó là một phương trình sóng với thời gian $\tau$ và tốc độ $1/\sqrt 2$.
:::

## Mặt đặc trưng

Cho $S = \{ x \in U : \varphi(x) = 0 \}$ với $\varphi \in C^2(U)$ và $\nabla \varphi \ne 0$ trên $S$. Pháp tuyến của $S$ tại một điểm $x$ là $\nu = \nabla \varphi(x) / |\nabla \varphi(x)|$.

::: definition def:pcl-characteristic-surface (Mặt đặc trưng)
Cho $L$ là một toán tử tuyến tính cấp $m$ với ký hiệu chính $\sigma$. Mặt $S$ là đặc trưng đối với $L$ tại một điểm $x \in S$ nếu $\sigma(x, \nabla \varphi(x)) = 0$. Nó là một **mặt đặc trưng** nếu điều này đúng tại mọi điểm của $S$, và là không đặc trưng nếu điều này không đúng tại điểm nào.
:::

::: lean def:pcl-characteristic-surface
:::

Vì $\sigma(x, s\xi) = s^m \sigma(x, \xi)$, chỉ có hướng của pháp tuyến là quan trọng, chứ không phải hàm $\varphi$.

::: example ex:pcl-characteristic-models (Các phương trình mẫu)
Theo định nghĩa, một toán tử eliptic không có mặt đặc trưng nào. Với toán tử truyền nhiệt $\partial_t - k\Delta$, ký hiệu là $-k |\xi|^2$ với $\xi$ là phần của pháp tuyến theo các hướng không gian. Nó bằng $0$ chỉ khi $\xi = 0$, nên các mặt đặc trưng là các mảnh của các mặt phẳng $t = \text{hằng số}$. Với toán tử sóng $\partial_t^2 - c^2 \Delta$, điều kiện là $\varphi_t^2 = c^2 |\nabla \varphi|^2$. Các mặt phẳng $\omega \cdot x - ct = \text{hằng số}$ với $|\omega| = 1$ thỏa mãn điều kiện này, và các mặt nón $|x - x_0| = \pm c(t - t_0)$ bỏ đi đỉnh cũng vậy.
:::

Dữ kiện Cauchy của $u$ trên $S$ là $u$ và đạo hàm theo pháp tuyến $\partial_\nu u = \nabla u \cdot \nu$ của nó trên $S$. Chúng cùng với phương trình có xác định các đạo hàm cấp hai của $u$ trên $S$ không?

::: proposition prop:pcl-cauchy-data (Dữ kiện Cauchy và đạo hàm cấp hai) {lean="none: Mathlib has no Cauchy data on a hypersurface and no computation of second derivatives from them"}
Cho các hệ số của @eq:pcl-linear-n và $f$ liên tục gần một điểm $P$ của $S$.

1. Cho $S$ không đặc trưng tại $P$, và cho $u$ và $w$ là các nghiệm thuộc lớp $C^2$ gần $P$ có cùng dữ kiện Cauchy trên $S$. Khi đó mọi đạo hàm cấp hai của chúng tại $P$ bằng nhau.
2. Nếu $S$ là đặc trưng tại $P$, có một hàm $z$ thuộc lớp $C^2$ với dữ kiện Cauchy bằng không trên $S$ và $(Lz)(P) = 0$. Hơn nữa, các đạo hàm cấp hai của hàm này tại $P$ không đồng thời bằng $0$. Vậy dữ kiện và phương trình tại $P$ không xác định các đạo hàm cấp hai tại đó.
:::

::: proof
Ta chứng minh cho mặt phẳng $S = \{ x_n = 0 \}$. @exr:pcl-cauchy-data xét một mặt cong.

Phần 1. Đặt $z = u - w$. Khi đó $z = 0$ và $z_{x_n} = 0$ trên $S$. Các đạo hàm dọc theo $S$ của hai hàm này bằng $0$, nên $z_{x_i} = 0$ trên $S$ với mọi $i$. Ngoài ra $z_{x_i x_j} = 0$ trên $S$ với mọi cặp $(i, j)$ trừ $(n, n)$. Phương trình $Lz = 0$ tại $P$ trở thành $a_{nn}(P) z_{x_n x_n}(P) = 0$. Ở đây $a_{nn}(P) = \sigma(P, e_n) \ne 0$, trong đó $e_n$ là pháp tuyến của $S$. Vậy $z_{x_n x_n}(P) = 0$.

Phần 2. Đặt $z = x_n^2$. Khi đó $z = z_{x_n} = 0$ trên $S$, và $(Lz)(P) = 2 a_{nn}(P) = 2\sigma(P, e_n) = 0$, nhưng $z_{x_n x_n} = 2$.
:::

Trong phần 2, phương trình là một điều kiện đặt lên dữ kiện. Với phương trình truyền nhiệt trên $t = 0$, dữ kiện $u(x, 0) = g(x)$ và $u_t(x, 0) = h(x)$ phải thỏa mãn $h = k \Delta g$. Với phương trình sóng trên $t = 0$, cả hai dữ kiện đều tự do.

::: check chk:pcl-symbol
1. Tìm loại của $u_{xx} + u_{yy} + 2 u_{zz} + 4 u_{xy} = 0$ trong $\mathbb{R}^3$.
2. Đường thẳng $y = 0$ có là đặc trưng đối với phương trình Tricomi $y u_{xx} + u_{yy} = 0$ không?
3. Ký hiệu chính của toán tử tấm $\partial_t^2 + \Delta^2$ là gì? Những mặt phẳng nào là đặc trưng?
:::
