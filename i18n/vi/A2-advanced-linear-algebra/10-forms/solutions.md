---
title: Lời giải
source: content/A2-advanced-linear-algebra/10-forms/solutions.md
source_hash: "9c36a3bd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:form-bilinear
Ma trận là $A = \begin{pmatrix} 0 & 1 \\ 1 & 3 \end{pmatrix}$. Nó đối xứng, nên $B$ đối xứng. Vì $\det A = -1 \neq 0$, dạng không suy biến. Với $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, ma trận mới là $P^{\mathsf T}AP = \begin{pmatrix} 0 & 1 \\ 1 & 5 \end{pmatrix}$.
:::

::: answer chk:form-orthogonal-bases
Ma trận là $\begin{pmatrix} 1 & 3 \\ 3 & 5 \end{pmatrix}$. Giữ $v_1 = (1, 0)$ và thay $e_2$ bằng $v_2 = e_2 - 3e_1 = (-3, 1)$. Khi đó $Q(v_2) = 9 - 18 + 5 = -4$, và ma trận trong cơ sở $v_1$, $v_2$ là $\operatorname{diag}(1, -4)$. Nói cách khác, $Q = (x_1 + 3x_2)^2 - 4x_2^2$.
:::

::: answer chk:form-quadratic
Ma trận là $\begin{pmatrix} 3 & -2 & 0 \\ -2 & 0 & \frac12 \\ 0 & \frac12 & 0 \end{pmatrix}$. Theo @eq:form-polarization, $B(e_1, e_2) = \frac12(Q(e_1 + e_2) - Q(e_1) - Q(e_2)) = \frac12(-1 - 3 - 0) = -2$, là phần tử ở hàng 1 và cột 2.
:::

::: answer chk:form-inertia
Ma trận là $\begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix}$. Các phần tử trụ là $1$, $1 - 4 = -3$ và $2$, nên ký số là $(2, 1)$. Các trị riêng là $3$, $-1$ và $2$, với cùng các dấu.
:::

::: answer chk:form-quadrics
Ma trận của $3x^2 + 2xy + 3y^2$ là $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$, với các trị riêng 4 và 2. Ký số là $(2, 0)$, nên đường cônic là một elip. Dạng $x^2 - y^2 - z^2$ có ký số $(1, 2)$. Dạng đối của nó có ký số $(2, 1)$ và giá trị $-1$, nên mặt này là một hyperboloid hai tầng.
:::

::: answer chk:form-alternating
Ma trận có $a_{13} = 1$, $a_{23} = 2$, các số đối của chúng ở dưới đường chéo, và các số không ở mọi chỗ khác. Lấy $e_1 = (1, 0, 0)$ và $f_1 = (0, 0, 1)$, vì $B(e_1, f_1) = 1$. Bước 5 của @alg:form-symplectic-basis thay $(0, 1, 0)$ bằng $(0, 1, 0) - 2e_1 = (-2, 1, 0)$, và $B$ bằng không trên vectơ này với mọi vectơ. Vậy $z_1 = (-2, 1, 0)$ sinh ra căn, và hạng bằng 2.
:::

::: answer chk:form-hermitian
Giữ $v_1 = (1, 0)$ với $H(v_1, v_1) = 1$. Để khử $a_{12} = 2i$, đặt $v_2 = e_2 - 2ie_1 = (-2i, 1)$. Khi đó $H(v_1, v_2) = -2i + 2i = 0$ và $H(v_2, v_2) = -3$. Ký số là $(1, 1)$. Các trị riêng 3 và $-1$ cho cùng câu trả lời.
:::

## Bài tập

::: solution exr:form-matrix-change
Ma trận là $A = \begin{pmatrix} 1 & 3 \\ 1 & 2 \end{pmatrix}$, và nó không đối xứng. Với $P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$,
$$ P^{\mathsf T}AP = \begin{pmatrix} 7 & -3 \\ 1 & -1 \end{pmatrix} . $$
Ví dụ $B(w_1, w_2) = 1 - 3 + 1 - 2 = -3$. Vì $\det A = -1 \neq 0$, dạng không suy biến. Kiểm tra: $\det P^{\mathsf T}AP = -4 = (\det P)^2\det A$. Phần đối xứng có ma trận $\frac12(A + A^{\mathsf T}) = \begin{pmatrix} 1 & 2 \\ 2 & 2 \end{pmatrix}$, và phần thay phiên có ma trận $\frac12(A - A^{\mathsf T}) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Vậy $B(x, y) = (x_1y_1 + 2x_1y_2 + 2x_2y_1 + 2x_2y_2) + (x_1y_2 - x_2y_1)$.
:::

::: solution exr:form-diagonalize
1. Phần tử trụ $a_{11} = 1$ cho $v_2 = e_2 - e_1$ và để lại khối $\begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$. Phần tử trụ tiếp theo là 1, nó cho $v_3 = e_3 - 2v_2 = (2, -2, 1)$, và phần tử trụ cuối là $5 - 4 = 1$. Vậy cơ sở $(1, 0, 0)$, $(-1, 1, 0)$, $(2, -2, 1)$ là trực giao, ma trận là $I$, và $Q = (x_1 + x_2)^2 + (x_2 + 2x_3)^2 + x_3^2$. Ký số là $(3, 0)$.
2. Ma trận có đường chéo bằng không và $\frac12$ ở mọi chỗ khác. Cách sửa $v_1 = e_1 + e_2$ cho phần tử trụ $Q(v_1) = 1$. Khử cho $v_2 = e_2 - \frac12v_1 = (-\frac12, \frac12, 0)$ với $Q(v_2) = -\frac14$, và $v_3 = e_3 - v_1 = (-1, -1, 1)$ với $Q(v_3) = 1 - 1 - 1 = -1$. Ta kiểm tra được $B(v_2, v_3) = 0$. Ma trận chéo là $\operatorname{diag}(1, -\frac14, -1)$, và ký số là $(1, 2)$.
:::

::: solution exr:form-classify
1. Vế trái là $(x - 2y)^2$, có ký số $(1, 0)$. Đường cong là cặp đường thẳng song song $x - 2y = 1$ và $x - 2y = -1$.
2. Ma trận $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ có định thức $-3$, nên ký số là $(1, 1)$ và đường cong là một hyperbol.
3. Vế trái là $(x + y)^2 + z^2$, có ký số $(2, 0)$ với căn được sinh bởi $(1, -1, 0)$. Mặt này là một mặt trụ trên một elip, với trục dọc theo $(1, -1, 0)$.
4. Theo @exr:form-diagonalize ký số là $(1, 2)$. Dạng đối có ký số $(2, 1)$ và giá trị $-1$, nên mặt này là một hyperboloid hai tầng.
:::

::: solution exr:form-mixed-hessian
Với $f$, ma trận Hesse là $\begin{pmatrix} 2 & 3 \\ 3 & 2 \end{pmatrix}$, với định thức $-5$. Ký số là $(1, 1)$, nên gốc tọa độ là một điểm yên ngựa. Dọc theo đường thẳng $y = -x$, $f = -x^2 < 0$. Với $g$, ma trận Hesse là $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, với các phần tử trụ 2 và $\frac32$. Ký số là $(2, 0)$, nên gốc tọa độ là một cực tiểu ngặt. Các phần tử đường chéo chỉ cho giá trị của dạng trên hai trục, và số hạng $3xy$ làm cho $f$ âm ở giữa hai trục.
:::

::: solution exr:form-hermitian-2
Với ma trận thứ nhất, định thức là $2 - |1 + i|^2 = 0$ và vết là 3, nên các trị riêng là 3 và 0. Ký số là $(1, 0)$, và dạng suy biến, với căn được sinh bởi $(1 + i, -2)$. Với ma trận thứ hai, định thức là $-1$, nên các trị riêng trái dấu. Chúng là 1 và $-1$, ký số là $(1, 1)$, và dạng không suy biến.
:::

::: solution exr:form-perp-dim
Cho $n = \dim V$ và $k = \dim W$. Gửi mỗi $v$ trong $V$ tới dạng tuyến tính $w \mapsto B(w, v)$ trên $W$. Ánh xạ $V \to W^*$ này là toàn ánh: ánh xạ $v \mapsto B(\cdot, v)$ từ $V$ vào $V^*$ là một đẳng cấu vì $B$ không suy biến, và mỗi dạng tuyến tính trên $W$ mở rộng được thành một dạng tuyến tính trên $V$. Hạt nhân của nó là $W^\perp$, nên $\dim W^\perp = n - k$. Mọi $w$ trong $W$ có $B(v, w) = \pm B(w, v) = 0$ với $v$ trong $W^\perp$, nên $W \subseteq (W^\perp)^\perp$. Cả hai có số chiều $n - (n - k) = k$, nên chúng bằng nhau. Cuối cùng $W \cap W^\perp$ là căn của $B$ thu hẹp trên $W$. Nếu nó bằng 0, phép đếm số chiều cho $V = W \oplus W^\perp$, và nếu nó khác 0, tổng không phải là tổng trực tiếp.
:::

::: solution exr:form-quadratic-polynomial
Giả sử $Q$ là một dạng toàn phương. Theo định nghĩa của $B_Q$, $Q(u + v) = Q(u) + Q(v) + B_Q(u, v)$. Áp dụng điều này cho $u = x_1e_1$ và $v = x_2e_2 + \dots + x_ne_n$, rồi lặp lại với $v$:
$$ Q(x) = \sum_i x_i^2Q(e_i) + \sum_{i < j} x_ix_jB_Q(e_i, e_j) . $$
Vậy $c_{ii} = Q(e_i)$ và $c_{ij} = B_Q(e_i, e_j)$ với $i < j$. Không có phép chia nào xuất hiện, nên điều này đúng cả trong đặc số 2. Ngược lại, một đa thức $Q$ có dạng này có $Q(ax) = a^2Q(x)$, và $Q(x + y) - Q(x) - Q(y) = \sum_{i \le j} c_{ij}(x_iy_j + y_ix_j)$, là song tuyến tính.
:::

::: solution exr:form-two-squares
Nếu $a^2 = b^2$, thì $(a - b)(a + b) = 0$, nên $b = \pm a$. Với $a \neq 0$ các số $a$ và $-a$ khác nhau, vì $p$ lẻ. Vậy $p - 1$ số khác không cho $(p - 1)/2$ bình phương khác không, và cùng với 0 có $(p + 1)/2$ bình phương. Tập $\{a^2\}$ và tập $\{c - b^2\}$ mỗi tập có $(p + 1)/2$ phần tử của $\mathbb{F}_p$. Gộp lại chúng có $p + 1 > p$ phần tử, nên chúng giao nhau: $a^2 = c - b^2$ với $a$ và $b$ nào đó. Trong $\mathbb{F}_2$ điều này cũng đúng, vì $0 = 0^2 + 0^2$ và $1 = 1^2 + 0^2$.
:::

::: solution exr:form-jacobi-minors
Giả sử $k - 1$ bước đầu không cần sửa. Chúng cộng các bội của các hàng trước vào các hàng sau, và tương tự với các cột. Các bước như vậy giữ nguyên mọi định thức con chính góc, và chúng đưa khối $k \times k$ ở góc về ma trận chéo $\operatorname{diag}(d_1, \dots, d_k)$. Vậy $D_k = d_1 \cdots d_k$, và $d_k = D_k/D_{k-1} \neq 0$. Do đó bước $k$ cũng không cần sửa. Bây giờ $d_k < 0$ đúng khi $D_k$ và $D_{k-1}$ trái dấu, nên $n_-$ là số lần đổi dấu. Với ví dụ, $D_1 = 2$, $D_2 = -3$ và $D_3 = -11$. Dãy $1, 2, -3, -11$ có một lần đổi dấu, và các phần tử trụ là $2$, $-\frac32$ và $\frac{11}{3}$. Ký số là $(2, 1)$.
:::

::: solution exr:form-parabola
Ở đây $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, $b = (-1, -1)$ và $c = 0$. Hệ $Ax_0 = -b$ là $x_0 - y_0 = 1$ và $-x_0 + y_0 = 1$, không có nghiệm chung. Trong các tọa độ mới $(x - y)^2 = 2u^2$ và $-2x - 2y = -2\sqrt2\,v$, nên phương trình là $v = u^2/\sqrt2$, một parabol. Trong trường hợp tổng quát, quay các trục theo @thm:spectral-real sao cho $A = \operatorname{diag}(\lambda, 0)$ với $\lambda > 0$. Phương trình là $\lambda x^2 + 2b_1x + 2b_2y + c = 0$. Tâm tồn tại đúng khi $b_2 = 0$, nên ở đây $b_2 \neq 0$. Bổ sung thành bình phương cho $\lambda(x + b_1/\lambda)^2 = -2b_2y + c'$, là một parabol.
:::

::: solution exr:form-symplectic-4
Vì $B(e_1, e_2) = 1$, cặp đầu tiên là $e_1 = (1, 0, 0, 0)$, $f_1 = (0, 1, 0, 0)$. Bước 5 cho $v_3 + e_1 = (1, 0, 1, 0)$ và $v_4 - f_1 = (0, -1, 0, 1)$, và $B$ của hai vectơ này bằng 2. Trên $\mathbb{Q}$, cặp thứ hai là $e_2 = (1, 0, 1, 0)$ và $f_2 = (0, -\frac12, 0, \frac12)$, và hạng bằng 4. Trên $\mathbb{F}_2$ số 2 bằng 0, nên hai vectơ $(1, 0, 1, 0)$ và $(0, 1, 0, 1)$ sinh ra căn, và hạng bằng 2. Pfaffian là $a_{12}a_{34} - a_{13}a_{24} + a_{14}a_{23} = 1 - 0 + 1 = 2$, và $\det A = 4$. Hạng bằng 4 đúng khi $\det A \neq 0$ trong trường, và $4 = 0$ trong $\mathbb{F}_2$. Trong Go, `SymplecticBasis(field.Q{}, a)` trả về $m = 2$, và cùng lời gọi đó với trường của `field.NewFp(2)` trả về $m = 1$.
:::

::: solution exr:form-count-conic
Chương trình duyệt qua tất cả $p^2$ cặp. Số đếm thứ nhất là $p + 1$ với $p = 3, 7, 11, 19, \dots$ và $p - 1$ với $p = 5, 13, 17, 29, \dots$, tức là $p - (-1)^{(p-1)/2}$. Số đếm thứ hai là 1 khi $p$ chia cho 4 dư 3, và $2p - 1$ khi nó chia cho 4 dư 1. Trong trường hợp thứ hai $-1 = s^2$, và $x^2 + y^2 = (x - sy)(x + sy)$ bằng không trên hai đường thẳng qua 0, có chung một điểm. Một đường thẳng qua $(-1, 0)$ với hệ số góc $t$ cắt đường cong tại thêm một điểm nữa, trừ khi $1 + t^2 = 0$. Vậy đường cong có một điểm với mỗi hệ số góc trong $p$ hệ số góc, cộng với chính $(-1, 0)$, trừ đi một điểm với mỗi hệ số góc đẳng hướng.
:::

::: hint exr:form-signature-stable
Cho $(p, q)$ là ký số của $A$, với $p + q = n$. Lấy một không gian con $U$ có số chiều $p$ trên đó $x^{\mathsf T}Ax > 0$, và cho $m > 0$ là giá trị nhỏ nhất của $x^{\mathsf T}Ax$ trên các vectơ đơn vị của $U$. Với $\lVert A' - A \rVert < m$, dạng của $A'$ vẫn dương trên $U$. Làm tương tự với $q$, và dùng $n'_+ + n'_- \le n$. Với ví dụ, so sánh $\operatorname{diag}(1, \varepsilon)$ và $\operatorname{diag}(1, -\varepsilon)$ gần $\operatorname{diag}(1, 0)$.
:::

::: hint exr:form-odd-skew
So sánh $\det A$, $\det A^{\mathsf T}$ và $\det(-A) = (-1)^n\det A$, rồi chia cho 2. Trên $\mathbb{F}_2$, xét ma trận $1 \times 1$ $(1)$. Một ma trận thay phiên có hạng chẵn, và một số chẵn thì nhỏ hơn một $n$ lẻ.
:::

::: hint exr:form-trace-signature
Tách $X = S + K$ thành một phần đối xứng và một phần phản đối xứng. Chứng tỏ rằng $\operatorname{tr}(SK) = 0$, rằng $\operatorname{tr}(S^2) = \sum_{i,j} s_{ij}^2$, và rằng $\operatorname{tr}(K^2) = -\sum_{i,j} k_{ij}^2$. Sau đó đếm số chiều của hai phần. Dạng $\operatorname{tr}(X^{\mathsf T}Y) = \sum_{i,j} x_{ij}y_{ij}$ xác định dương.
:::

::: hint exr:form-hermitian-real-part
Lấy một cơ sở $v_1, \dots, v_n$ như trong @thm:form-hermitian-inertia. Chứng tỏ rằng $v_1, iv_1, \dots, v_n, iv_n$ là một cơ sở thực trực giao đối với $S$, với $S(iv_k, iv_k) = S(v_k, v_k) = H(v_k, v_k)$. Với $\omega$, dùng $\omega(u, v) = S(iu, v)$: một vectơ trong căn của $\omega$ thì nằm trong căn của $S$.
:::

::: hint exr:form-witt-cancellation
Nhờ một cơ sở trực giao của $Q$, chỉ cần giản ước một dạng $ax^2$ một chiều với $a \neq 0$. Khi đó toàn bộ không gian có một dạng $\Phi$ và hai vectơ $u$ và $w$ với $\Phi(u) = \Phi(w) = a$, và $Q_1$ và $Q_2$ là $\Phi$ trên $u^\perp$ và trên $w^\perp$. Vì $\Phi(u + w) + \Phi(u - w) = 4a \neq 0$, một trong hai số khác 0. Chứng tỏ rằng $s_{u-w}$ đưa $u$ tới $w$ trong trường hợp thứ nhất, và $s_ws_{u+w}$ làm điều đó trong trường hợp thứ hai. Ánh xạ này giữ nguyên $\Phi$, nên nó đưa $u^\perp$ tới $w^\perp$.
:::

::: hint exr:form-finite-field
Lặp lại phép đếm của @exr:form-two-squares trong trường có $q$ phần tử để chứng tỏ rằng $ax^2 + by^2 = c$ có nghiệm với mọi $a$ và $b$ khác không. Vậy một dạng không suy biến có hạng ít nhất 2 nhận giá trị 1. Tách ra đường thẳng của một vectơ $v$ với $Q(v) = 1$ và dùng quy nạp, để đi tới $x_1^2 + \dots + x_{n-1}^2 + dx_n^2$. Lớp của $d$ theo modulo các bình phương khác không là lớp của định thức, và có hai lớp như vậy.
:::
