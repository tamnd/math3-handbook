---
title: Dạng Hermite
source: content/A2-advanced-linear-algebra/10-forms/07-form-hermitian.md
source_hash: "fd4d3b80"
translator: agent
reviewed_by: ""
---

## Các dạng đối xứng liên hợp

Một dạng song tuyến tính trên một không gian phức không thể đo độ dài. Nó có $B(cv, cv) = c^2B(v, v)$, và với một số $c$ có $c^2 = i$, cả hai vế đều thực chỉ khi $B(v, v) = 0$. Vậy trên $\mathbb{C}$, các dạng dùng cho độ dài và năng lượng là các dạng của Chương 8: tuyến tính ở vị trí thứ hai và tuyến tính liên hợp ở vị trí thứ nhất.

::: definition def:form-hermitian (Dạng Hermite)
Cho $V$ là một không gian vectơ phức. Một **dạng Hermite** trên $V$ là một ánh xạ $H : V \times V \to \mathbb{C}$ tuyến tính ở vị trí thứ hai và có $H(v, u) = \overline{H(u, v)}$ với mọi $u$ và $v$.
:::

::: lean def:form-hermitian
:::

Hai điều kiện này cùng nhau làm cho $H$ tuyến tính liên hợp ở vị trí thứ nhất, $H(cu, v) = \overline{c}H(u, v)$. Chúng cũng làm cho $H(v, v)$ là số thực với mọi $v$. Một tích trong Hermite (@def:cip-hermitian-inner-product) là một dạng Hermite với $H(v, v) > 0$ với mọi $v \neq 0$. Dạng $H(z, w) = \overline{z_1}w_1 - \overline{z_2}w_2$ trên $\mathbb{C}^2$ là Hermite, và $H(z, z) = |z_1|^2 - |z_2|^2$ nhận cả hai dấu.

Trong một cơ sở $v_1, \dots, v_n$, ma trận $A$ với các phần tử $a_{jk} = H(v_j, v_k)$ là ma trận Hermite, $A^* = A$, và $H(u, v) = x^*Ay$ với các vectơ tọa độ $x$ và $y$. Nếu các cột của $P$ cho một cơ sở thứ hai, ma trận mới là $P^*AP$. Phép liên hợp xuất hiện vì vị trí thứ nhất là tuyến tính liên hợp. Khi $V$ có một tích trong và cơ sở là trực chuẩn, $H(u, v) = \langle u, Tv \rangle$ với toán tử $T$ có ma trận $A$, và $T$ tự liên hợp.

## Quán tính

::: theorem thm:form-hermitian-inertia (Luật Sylvester cho dạng Hermite) {lean="none: Mathlib có chỉ số quán tính của một dạng toàn phương thực, nhưng không có luật quán tính cho dạng Hermite"}
Cho $H$ là một dạng Hermite trên một không gian phức $V$ có số chiều $n$. Khi đó $V$ có một cơ sở $v_1, \dots, v_n$ với $H(v_j, v_k) = 0$ với $j \neq k$ và mỗi $H(v_k, v_k)$ bằng $1$, $-1$ hoặc $0$. Các số $n_+$, $n_-$ và $n_0$ đếm mỗi giá trị không phụ thuộc vào cơ sở. Với mỗi ma trận $A$ của $H$, $n_+$ và $n_-$ đếm các trị riêng dương và âm của $A$, tính cả bội.
:::

::: proof
Ma trận $A$ chuẩn tắc, nên @thm:spec-complex cho $A = UDU^*$ với $U$ unita và $D$ chéo, và các phần tử đường chéo của $D$ là số thực theo @thm:cip-self-adjoint-real. Vì $U^* = U^{-1}$, ma trận $D = U^*AU$ là ma trận của $H$ trong cơ sở gồm các cột của $U$. Chia mỗi vectơ cơ sở có $d_k \neq 0$ cho $\sqrt{|d_k|}$. Điều này cho cơ sở của định lý, và các số đếm của nó là các số đếm dấu của các trị riêng. Chứng minh của @thm:form-sylvester áp dụng nguyên văn cho các không gian con phức, vì $H(u, u)$ là số thực. Vậy $n_+$ là số chiều lớn nhất của một không gian con trên đó $H(u, u) > 0$ với mọi $u \neq 0$, và điều tương tự đúng với $n_-$.
:::

Vậy hai ma trận Hermite tương đẳng theo nghĩa $A' = P^*AP$ đúng khi chúng có cùng ký số. Phép khử đối xứng vẫn dùng được với một thay đổi. Để khử phần tử $a_{ki}$, thay $v_i$ bằng $v_i - (a_{ki}/a_{kk})v_k$, và phép biến đổi cột là liên hợp của phép biến đổi hàng. Cách sửa cho một phần tử trụ bằng không cần cẩn thận, vì $H(v_k + v_j, v_k + v_j) = a_{kk} + a_{jj} + 2\operatorname{Re}a_{kj}$, và $\operatorname{Re}a_{kj}$ có thể bằng 0. Khi đó $v_k + iv_j$ dùng được thay thế.

Một dạng Hermite được xác định bởi các giá trị thực $q(v) = H(v, v)$ của nó. Chứng minh của @eq:cip-operator-polarization cho
$$ H(u, v) = \frac14\sum_{k=0}^{3} i^k\,q(i^ku + v) . $$ {#eq:form-hermitian-polarization}
Đẳng thức này đóng vai trò của @eq:form-polarization, và nó không cần điều kiện gì về trường.

## Cách nhìn thực

Một không gian phức $V$ có số chiều $n$ cũng là một không gian thực có số chiều $2n$. Một dạng Hermite tách thành $H = S + i\,\omega$, gồm hai dạng thực trên không gian đó. Phần thực $S(u, v) = \operatorname{Re}H(u, v)$ là một dạng song tuyến tính đối xứng trên $\mathbb{R}$. Phần ảo $\omega(u, v) = \operatorname{Im}H(u, v)$ là thay phiên, vì $H(v, v)$ là số thực. Hai phần liên hệ với nhau bởi $\omega(u, v) = S(iu, v)$. Lấy tích trong chuẩn của $\mathbb{C}^n$ và viết $z_k = x_k + iy_k$. Khi đó phần thực là tích vô hướng của $\mathbb{R}^{2n}$, và phần ảo là dạng chuẩn $\omega$ của @sec:form-alternating, với $x_k$ là các vị trí và $y_k$ là các động lượng. Vậy ba cấu trúc của phần này của cuốn sách khớp với nhau: một tích trong, một dạng đối xứng và một dạng symplectic. @exr:form-hermitian-real-part tính ký số của $S$.

Các ma trận Hermite $2 \times 2$ cho một mối liên hệ thứ hai. Chúng tạo thành một không gian thực có số chiều 4, với các tọa độ $t$, $x$, $y$ và $z$ trong
$$ X = \begin{pmatrix} t + x & y - iz \\ y + iz & t - x \end{pmatrix}, \qquad \det X = t^2 - x^2 - y^2 - z^2 . $$ {#eq:form-hermitian-det}
Vậy định thức là một dạng toàn phương thực có ký số $(1, 3)$, dạng của không gian và thời gian. Theo @thm:form-hermitian-inertia, ký số của $X$ như một dạng Hermite là $(2, 0)$ khi $\det X > 0$ và $t > 0$, $(0, 2)$ khi $\det X > 0$ và $t < 0$, và $(1, 1)$ khi $\det X < 0$. @fig:form-hermitian-cone vẽ trường hợp $z = 0$, tức là các ma trận đối xứng thực.

::: figure fig:form-hermitian-cone {fig=a2-form-hermitian-cone width=0.75}
Các ma trận đối xứng thực $2 \times 2$ $\begin{pmatrix} t + x & y \\ y & t - x \end{pmatrix}$ được xem là các điểm $(x, y, t)$. Mặt nón $t^2 = x^2 + y^2$ là tập các ma trận suy biến. Bên trong nửa trên của nó (tô màu) ma trận xác định dương, bên trong nửa dưới (màu xám) nó xác định âm, và bên ngoài mặt nón ký số của nó là $(1, 1)$. Các toán tử dương của Chương 9 lấp đầy nửa trên đóng.
:::

::: check chk:form-hermitian
Tìm một cơ sở của $\mathbb{C}^2$ trực giao đối với dạng Hermite có ma trận $\begin{pmatrix} 1 & 2i \\ -2i & 1 \end{pmatrix}$, và ký số của dạng.
:::
