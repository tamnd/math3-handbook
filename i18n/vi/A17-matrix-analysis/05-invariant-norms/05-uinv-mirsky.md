---
title: Định lý Mirsky
source: content/A17-matrix-analysis/05-invariant-norms/05-uinv-mirsky.md
source_hash: "f15bb38a"
translator: agent
reviewed_by: ""
---

Các giá trị kỳ dị có thể thay đổi bao nhiêu khi một ma trận thay đổi? Với chuẩn toán tử, các bất đẳng thức Weyl cho $|\sigma_i(A) - \sigma_i(B)| \le \lVert A - B \rVert$ với mỗi $i$. Định lý Mirsky chặn toàn bộ danh sách các thay đổi trong mọi chuẩn bất biến unita. Chứng minh của nó áp dụng định lý Lidskii cho các ma trận Hermite
$$ J(A) = \begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix} \in H_{2n} . $$
Với một danh sách $d$, danh sách $|d|$ có các phần tử $|d_i|$ như ở Mục 5.2.

::: theorem thm:uinv-mirsky (Mirsky) {lean="none: Mathlib không có tính trội và không có chuẩn bất biến unita"}
Cho $A, B \in M_n$. Khi đó
$$ |\sigma(A) - \sigma(B)| \prec_w \sigma(A - B) . $$
Do đó $\Phi(\sigma(A) - \sigma(B)) \le \lVert A - B \rVert_\Phi$ với mọi hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^n$.
:::

::: proof
Đặt $d_i = \sigma_i(A) - \sigma_i(B)$. Theo @lem:wmin-jordan-wielandt với $m = n$, các trị riêng của $J(A)$ là $\pm\sigma_i(A)$ với các $i$ mà $\sigma_i(A) > 0$, và $0$ với các $i$ còn lại. Theo thứ tự giảm dần,
$$ \lambda(J(A)) = (\sigma_1(A), \dots, \sigma_n(A), -\sigma_n(A), \dots, -\sigma_1(A)) . $$
Điều tương tự đúng cho $B$ và cho $A - B$. Vì $J(A) - J(B) = J(A - B)$, @thm:shor-lidskii cho
$$ w = (d_1, \dots, d_n, -d_n, \dots, -d_1) \prec \lambda(J(A - B)) . $$
Cho $1 \le k \le n$. $k$ phần tử lớn nhất của $\lambda(J(A - B))$ là $\sigma_1(A - B), \dots, \sigma_k(A - B)$, nên $S_k(w) \le \sum_{i \le k} \sigma_i(A - B)$.

Ta chỉ ra rằng $S_k(w) = S_k(|d|)$. Các $2n$ vị trí của $w$ tạo thành $n$ cặp: với mỗi $i$, một vị trí chứa $d_i$ và một vị trí chứa $-d_i$. Với mỗi chỉ số trong $k$ chỉ số $i$ có $|d_i|$ lớn nhất, chọn vị trí của cặp chứa $|d_i|$. Các $k$ vị trí này cho tổng $S_k(|d|)$, nên $S_k(w) \ge S_k(|d|)$ theo @eq:majz-max-form. Ngược lại, lấy $k$ vị trí bất kỳ. Nếu cả hai vị trí của một cặp đều được lấy, chúng cộng thêm $0$. Nếu một vị trí của cặp $i$ được lấy, nó cộng thêm nhiều nhất $|d_i|$. Có nhiều nhất $k$ cặp được chạm đến, nên tổng nhiều nhất bằng $S_k(|d|)$. Do đó $S_k(|d|) = S_k(w) \le \sum_{i \le k} \sigma_i(A - B)$ với mỗi $k \le n$. Đây là quan hệ trội yếu.

Cả hai danh sách có các phần tử $\ge 0$. Theo phần 2 của @lem:uinv-gauge-monotone, $\Phi(\sigma(A) - \sigma(B)) = \Phi(|d|) \le \Phi(\sigma(A - B))$.
:::

Ta gọi @thm:uinv-mirsky là **định lý Mirsky về giá trị kỳ dị**. Với $\Phi = \Phi_\infty$, nó cho lại $\max_i |\sigma_i(A) - \sigma_i(B)| \le \lVert A - B \rVert$, và với chuẩn Frobenius nó cho
$$ \sum_{i = 1}^n (\sigma_i(A) - \sigma_i(B))^2 \le \lVert A - B \rVert_F^2 . $$

Ứng dụng thứ nhất là xấp xỉ tốt nhất có hạng thấp. Theo @lem:wmin-jordan-wielandt, một ma trận $A$ có hạng $r$ có thể được viết thành $A = \sum_{i = 1}^r \sigma_i(A) f_iv_i^*$ với các vectơ trực chuẩn $f_1, \dots, f_r$ và các vectơ trực chuẩn $v_1, \dots, v_r$. Với $k \ge 0$, đặt
$$ A_k = \sum_{i = 1}^{\min(k, r)} \sigma_i(A) f_iv_i^* , $$
nên $A_0 = 0$ và $A_k = A$ với $k \ge r$. Ngoài ra $\sigma_i(B) = 0$ với $i > \operatorname{rank} B$, vì $B^*B$ có cùng hạng với $B$.

::: corollary cor:uinv-low-rank (Xấp xỉ tốt nhất có hạng thấp) {lean="none: Mathlib không có phân tích giá trị kỳ dị của một ma trận phức"}
Cho $A \in M_n$ và $k \ge 0$. Khi đó $\operatorname{rank} A_k \le k$, và với mọi $B \in M_n$ có $\operatorname{rank} B \le k$ và mọi hàm cỡ đối xứng $\Phi$,
$$ \lVert A - A_k \rVert_\Phi = \Phi(\sigma_{k + 1}(A), \dots, \sigma_n(A), 0, \dots, 0) \le \lVert A - B \rVert_\Phi , $$
trong đó danh sách có $n$ phần tử.
:::

::: proof
Ma trận $A_k$ là tổng của nhiều nhất $k$ ma trận hạng $1$, nên hạng của nó không quá $k$. Đặt $E = A - A_k = \sum_{k < i \le r} \sigma_i(A) f_iv_i^*$. Vì các $f_i$ trực chuẩn, $E^*E = \sum_{k < i \le r} \sigma_i(A)^2 v_iv_i^*$, và các $v_i$ trực chuẩn. Vậy $E^*E$ có các trị riêng $\sigma_i(A)^2$ với $k < i \le r$ và $0$ với các $i$ khác. Do đó $\sigma(E)$ là danh sách $z = (\sigma_{k + 1}(A), \dots, \sigma_n(A), 0, \dots, 0)$, và $\lVert E \rVert_\Phi = \Phi(z)$.

Bây giờ cho $\operatorname{rank} B \le k$, nên $\sigma_i(B) = 0$ với $i > k$. Cho $y$ là danh sách $z$ được dời $k$ vị trí sang phải, $y = (0, \dots, 0, \sigma_{k + 1}(A), \dots, \sigma_n(A))$. Khi đó $\Phi(y) = \Phi(z)$. Với $i \le k$ ta có $|y_i| = 0 \le |\sigma_i(A) - \sigma_i(B)|$, và với $i > k$ ta có $|y_i| = \sigma_i(A) = |\sigma_i(A) - \sigma_i(B)|$. Theo phần 1 của @lem:uinv-gauge-monotone và @thm:uinv-mirsky,
$$ \Phi(z) = \Phi(y) \le \Phi(\sigma(A) - \sigma(B)) \le \lVert A - B \rVert_\Phi . $$
Với $k \ge n$, danh sách $z$ là $0$, và khẳng định là rõ ràng.
:::

Vậy cùng một ma trận $A_k$ là một xấp xỉ tốt nhất có hạng không quá $k$ trong mọi chuẩn bất biến unita cùng một lúc. Với các ma trận thực và chuẩn toán tử hoặc chuẩn Frobenius, đây là định lý của Eckart và Young (@thm:eckart-young). Ở Mục 5.1 ta đã thấy rằng trong một số chuẩn có thể có những xấp xỉ tốt nhất khác.

::: example ex:uinv-rank-one-three (Một xấp xỉ tốt nhất hạng 1)
Cho
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
Đây là ma trận đối xứng thực với các vectơ riêng $u = (1, 1, 0)/\sqrt 2$, $u' = (1, -1, 0)/\sqrt 2$ và $e_3$, và các trị riêng $3, 1, 1$. Các trị riêng này là $\ge 0$, nên chúng cũng là các giá trị kỳ dị, và $A_1 = 3uu^T$:
$$ A_1 = \begin{pmatrix} 3/2 & 3/2 & 0 \\ 3/2 & 3/2 & 0 \\ 0 & 0 & 0 \end{pmatrix} , \qquad A - A_1 = \begin{pmatrix} 1/2 & -1/2 & 0 \\ -1/2 & 1/2 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
Sai số $A - A_1 = u'u'^T + e_3e_3^T$ có các giá trị kỳ dị $1, 1, 0$. Vậy theo chuẩn toán tử, khoảng cách nhỏ nhất từ $A$ đến một ma trận có hạng không quá $1$ là $1$. Theo chuẩn Frobenius nó là $\sqrt 2$, và theo chuẩn vết nó là $2$. Theo chuẩn toán tử, các ma trận $(3 + t)uu^T$ với $|t| \le 1$ cũng ở khoảng cách $\max(|t|, 1) = 1$.
:::

Với các ma trận Hermite, ta có thể so sánh các trị riêng, vốn mang dấu, thay cho các giá trị kỳ dị.

::: theorem thm:uinv-hermitian (Trị riêng của các ma trận Hermite) {lean="none: Mathlib không có tính trội và không có chuẩn bất biến unita"}
Cho $A, B \in H_n$, với các trị riêng theo thứ tự giảm dần. Với mọi hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^n$,
$$ \Phi(\lambda(A) - \lambda(B)) \le \lVert A - B \rVert_\Phi . $$
:::

::: proof
Theo @thm:shor-lidskii, $\lambda(A) - \lambda(B) \prec \lambda(A - B)$. Theo phần 4 của @thm:majz-hlp, $\lambda(A) - \lambda(B) = \sum_P t_PP\lambda(A - B)$ với các trọng số $t_P \ge 0$ có tổng bằng $1$. Vậy
$$ \Phi(\lambda(A) - \lambda(B)) \le \sum_P t_P\Phi(P\lambda(A - B)) = \Phi(\lambda(A - B)) . $$
Với một ma trận Hermite $C$ ta có $C^*C = C^2$, với các trị riêng $\lambda_i(C)^2$. Vậy $\sigma(C) = |\lambda(C)|^\downarrow$, và $\Phi(\lambda(C)) = \Phi(\sigma(C)) = \lVert C \rVert_\Phi$. Lấy $C = A - B$.
:::

Hai danh sách phải cùng một thứ tự. Với $A = B = \operatorname{diag}(1, 0)$, danh sách $\lambda^\downarrow(A) - \lambda^\uparrow(B) = (1, -1)$ khác $0$, mặc dù $A - B = 0$.

::: check chk:uinv-mirsky
1. Tìm $A_1$ với $A = \operatorname{diag}(1, 4, 2)$, và khoảng cách từ $A$ đến các ma trận có hạng không quá $1$ theo chuẩn vết.
2. Kiểm tra @thm:uinv-mirsky với $A = \operatorname{diag}(3, 1)$ và $B = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$; ma trận $B$ có các giá trị kỳ dị là $(\sqrt 5 \pm 1)/2$.
3. Vì sao một ma trận có hạng không quá $k$ có $\sigma_{k + 1} = 0$?
:::
