---
title: "Phổ Lebesgue"
source: content/N16-ergodic-theory/07-spectral-theory/08-kpm-lebesgue.md
source_hash: "c76200a5"
translator: agent
reviewed_by: ""
---

Ở đầu bên kia là các hệ có toán tử đưa mỗi hàm của một cơ sở thích hợp tới một hàm trực giao với nó. Đặt $L^2_0(\mu) = \{ f \in L^2(\mu) : \int f \, d\mu = 0 \}$.

::: definition def:kpm-lebesgue (Phổ Lebesgue đếm được)
Một hệ khả nghịch có **phổ Lebesgue đếm được** nếu có vô hạn hàm $f_1, f_2, \dots$ trong $L^2_0(\mu)$ sao cho các hàm $U^n f_j$ với $n \in \mathbb{Z}$ và $j \ge 1$ tạo thành một cơ sở trực chuẩn của $L^2_0(\mu)$.
:::

Khi đó $\sigma_{f_j} = m$ và $L^2_0(\mu) = Z(f_1) \oplus Z(f_2) \oplus \cdots$. Vậy trên $L^2_0(\mu)$ toán tử $U$ là phép nhân với $e_1$ trên vô hạn đếm được bản sao của $L^2(\mathbb{T}, m)$.

::: theorem thm:kpm-lebesgue (Các hệ có phổ Lebesgue đếm được)
1. Hai hệ bất kỳ có phổ Lebesgue đếm được thì đẳng cấu phổ với nhau. Mỗi hệ như vậy là trộn.
2. Mỗi phép dịch Bernoulli hai phía có ít nhất hai ký hiệu với xác suất dương đều có phổ Lebesgue đếm được. Các ký hiệu có thể lấy từ một không gian xác suất chuẩn bất kỳ, nếu không có ký hiệu nào có xác suất $1$.
3. Mỗi tự đẳng cấu ergodic của xuyến có phổ Lebesgue đếm được.
:::

::: proof
1. Cho $f_j$ và $f_j'$ là các hàm của hai hệ. Ánh xạ unita với $U^n f_j \mapsto (U')^n f_j'$ và $1 \mapsto 1$ là một đẳng cấu phổ. Khi $n \to \infty$, tích $\langle U^n h, h' \rangle$ bằng $0$ kể từ một $n$ nào đó nếu $h$ và $h'$ là các phần tử của cơ sở của $L^2_0(\mu)$. Vậy hệ là trộn theo @prop:wmx-dense-family.
2. Gọi $p$ là độ đo trên tập $S$ các ký hiệu. Không gian $L^2(S, p)$ khả li. Cho $u_0 = 1, u_1, u_2, \dots$ là một cơ sở trực chuẩn của nó, hữu hạn hoặc vô hạn. Cơ sở này có ít nhất phần tử $u_1$. Với một hàm $\kappa$ từ $\mathbb{Z}$ vào tập các chỉ số, bằng $0$ ở ngoài một tập hữu hạn, đặt
$$ u_\kappa(x) = \prod_{i \in \mathbb{Z}} u_{\kappa(i)}(x_i) . $$ {#eq:kpm-products}
Các tọa độ độc lập, nên tích trong của $u_\kappa$ và $u_\iota$ là $\prod_i \langle u_{\kappa(i)}, u_{\iota(i)} \rangle$. Vậy các $u_\kappa$ là trực chuẩn. Hàm chỉ thị của một tập trụ là một tích của các hàm của từng tọa độ, và mỗi hàm này là một giới hạn trong $L^2(S, p)$ của các tổ hợp của các $u_j$. Vậy các $u_\kappa$ sinh ra một không gian con trù mật. Chúng là một cơ sở trực chuẩn của $L^2(\mu)$, và các hàm với $\kappa \ne 0$ là một cơ sở trực chuẩn của $L^2_0(\mu)$.

   Toán tử $U$ đưa $u_\kappa$ tới $u_{\kappa'}$ với $\kappa'(i) = \kappa(i - 1)$. Vậy nó hoán vị cơ sở này, và với $\kappa \ne 0$ mọi $U^n u_\kappa$ đôi một khác nhau. Ta lấy một $f_j$ từ mỗi quỹ đạo. Có vô hạn quỹ đạo: với $s = 1, 2, 3, \dots$ các hàm $\kappa$ bằng $1$ tại $0$ và tại $s$, và bằng $0$ ở các chỗ khác, nằm trong các quỹ đạo khác nhau.
3. Gọi $A$ là ma trận và đặt $B = A^{\mathsf T}$. Theo @eq:mps-wave-toral, $U e_k = e_{Bk}$ với $k \in \mathbb{Z}^d$, và $B$ là một song ánh của $\mathbb{Z}^d$. Theo chứng minh của @thm:wmx-toral, các vectơ $B^n k$ với $n \in \mathbb{Z}$ đôi một khác nhau nếu $k \ne 0$. Vậy các sóng $e_k$ với $k \ne 0$ chia thành các quỹ đạo vô hạn, và ta lấy một sóng từ mỗi quỹ đạo. Các ma trận $B$ và $B^{-1}$ có các phần tử nguyên, nên các tọa độ của $k$ và các tọa độ của $Bk$ có cùng ước chung lớn nhất. Vậy các vectơ $(j, 0, \dots, 0)$ với $j = 1, 2, 3, \dots$ nằm trong các quỹ đạo khác nhau, và có vô hạn quỹ đạo.
:::

Trong @fig:kpm-orbits có một số quỹ đạo của phần 3 cho ánh xạ con mèo.

::: figure fig:kpm-orbits {fig=n16-kpm-orbits width=0.8}
Các vectơ nguyên khác không $k$ với $\lvert k_1 \rvert, \lvert k_2 \rvert \le 8$ dưới tác động của chuyển vị của ma trận con mèo. Các đường cong nối các điểm của năm quỹ đạo. Một vòng tròn nhỏ đánh dấu điểm gần gốc tọa độ nhất của mỗi quỹ đạo.
:::

Vậy mọi phép dịch Bernoulli và mọi tự đẳng cấu của xuyến trong định lý này có cùng một toán tử. Một con số phân biệt được chúng không thể chỉ đến từ $U$. Chương 8 tìm ra một con số như vậy, đó là entropy.

::: example ex:kpm-doubling (Ánh xạ nhân đôi)
Ở đây $U e_k = e_{2k}$. Các sóng $e_j$ với $j$ lẻ và các ảnh $U^i e_j = e_{2^i j}$ của chúng với $i \ge 0$ tạo thành cơ sở trực chuẩn của $L^2_0(m)$. Các quỹ đạo bắt đầu tại $e_j$ và không có quá khứ, nên $U$ không phải là unita. Với $f = \sum_{j,i} c_{j,i} \, U^i e_j$ độ đo $\sigma_f$ có mật độ $\sum_j \big\lvert \sum_i c_{j,i} e_i \big\rvert^2$. Với $f = e_1 + e_2$ mật độ này là $\lvert 1 + e_1 \rvert^2 = 2 + 2 \cos 2\pi x$.
:::

Không gian $H_c$ của tích lệch trong @ex:kpm-skew cũng có một cơ sở như vậy. Vậy một hệ có thể có một phần với phổ rời rạc và một phần với phổ Lebesgue.

::: check chk:kpm-lebesgue
1. Những độ đo nào là các $\sigma_{f_n}$ của @thm:kpm-spectral-theorem cho ánh xạ con mèo trên $L^2_0(m)$?
2. Cho $T$ có phổ Lebesgue đếm được. Ánh xạ $T^2$ có tính chất này không?
3. Cho $d \ge 1$. Xét tập các $k \in \mathbb{Z}^2$ có ước chung lớn nhất của các tọa độ bằng $d$. Chứng minh rằng tập này là một hợp của các quỹ đạo của ma trận con mèo.
:::
