---
title: "Bài tập"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/exercises.md
source_hash: "78456d60"
translator: agent
reviewed_by: ""
---

::: exercise exr:hinn-n-three {level=1}
Liệt kê các bảng cho $N_{\lambda\mu}$ với mọi $\lambda, \mu \vdash 3$, và so sánh với @ex:hinn-matrices-three. Sau đó tính $N_{(2,2),\mu}$ với năm phân hoạch $\mu$ của $4$.
:::

::: exercise exr:hinn-h21-p21 {level=1}
Tính $\langle h_{21}, p_{21} \rangle$ theo hai cách: bằng các tổng lũy thừa, và như một hệ số của $p_{21}$ trong cơ sở $m_\mu$.
:::

::: exercise exr:hinn-e3-h3 {level=1}
Tính $\langle e_3, h_3 \rangle$ và $\langle e_{21}, h_{21} \rangle$.
:::

::: exercise exr:hinn-p21-m {level=1}
Viết $p_{21}$ theo cơ sở $m_\mu$ của $\Lambda^3$ bằng các số $R_{\lambda\mu}$.
:::

::: exercise exr:hinn-skew-small {level=1}
Tính $e_1^\perp h_n$ và $h_2^\perp e_n$ với mọi $n \ge 0$.
:::

::: exercise exr:hinn-hh-tables {level=2}
Chỉ ra rằng $\langle h_\lambda, h_\mu \rangle = N_{\lambda\mu}$, số bảng có tổng biên cho trước với tổng theo hàng $\lambda$ và tổng theo cột $\mu$.
:::

::: exercise exr:hinn-eh-matrices {level=2}
Chỉ ra rằng $\langle e_\lambda, h_\mu \rangle = M_{\lambda\mu}$, số ma trận $0$-$1$ có tổng theo hàng $\lambda$ và tổng theo cột $\mu$.
:::

::: exercise exr:hinn-h1n {level=2}
Cho $f \in \Lambda^n$. Chỉ ra rằng $\langle f, h_1^n \rangle$ là hệ số của $x_1 x_2 \cdots x_n$ trong $f$. Suy ra $\langle h_1^n, h_1^n \rangle = n!$.
:::

::: exercise exr:hinn-kernel-finite {level=2}
Cho $a, b \ge 1$. Chỉ ra rằng $\prod_{i \le a, \, j \le b} 1/(1 - x_i y_j) = \sum_\lambda h_\lambda(x_1, \dots, x_a) \, m_\lambda(y_1, \dots, y_b)$, trong đó $\lambda$ chạy qua các phân hoạch với $\ell(\lambda) \le b$.
:::

::: exercise exr:hinn-omega-skew {level=2}
Chỉ ra rằng $\omega(f^\perp g) = (\omega f)^\perp (\omega g)$ với mọi $f, g \in \Lambda$. Dùng điều đó để suy ra quy tắc cho $e_k^\perp$ trong @prop:hinn-skewing từ quy tắc cho $h_k^\perp$.
:::

::: exercise exr:hinn-tables-333 {level=2 compute=true}
Đếm các bảng có tổng biên cho trước với tổng theo hàng $(3, 3, 3)$ và tổng theo cột $(3, 3, 3)$ theo hai cách: đếm trực tiếp, và tính $\langle h_3^3, h_3^3 \rangle$ bằng gói `symfun`.
:::

::: exercise exr:hinn-no-monomial-orthonormal {level=2}
Chỉ ra rằng không có cơ sở trực chuẩn nào của $\Lambda^2_{\mathbb{Q}}$ gồm một bội của $m_2$ và một bội của $m_{11}$.
:::

::: exercise exr:hinn-lean-transpose {level=2}
Trong Lean với Mathlib, cho `A : Matrix (Fin m) (Fin n) ℕ` là một bảng. Chứng minh rằng tổng của mọi phần tử của `Aᵀ` bằng tổng của mọi phần tử của `A`. Dùng `Matrix.transpose_apply` và `Finset.sum_comm`.
:::

::: exercise exr:hinn-gram-det {level=3}
Chỉ ra rằng ma trận Gram $(\langle h_\lambda, h_\mu \rangle)_{\lambda, \mu \vdash n}$ có định thức bằng $1$ với mỗi $n$.
:::

::: exercise exr:hinn-cycle-recursion {level=3}
Đặt $a_n = r_2(n)$, nên $a_0 = 1$ và $a_1 = a_2 = 0$. Dùng các chu trình để chỉ ra rằng $a_n = (n - 1) a_{n-1} + \binom{n-1}{2} a_{n-3}$ với $n \ge 3$.
:::

::: exercise exr:hinn-multigraphs {level=3}
Bây giờ cho phép có cạnh bội, nhưng không có khuyên. Chỉ ra rằng số đồ thị $k$-chính quy như vậy trên $1, \dots, n$ là hệ số của $x_1^k \cdots x_n^k$ trong $\prod_{i < j} 1/(1 - x_i x_j) = \exp \sum_{m \ge 1} (p_m^2 - p_{2m})/(2m)$. Tìm các số này với $k = 2$ và $n \le 5$.
:::

::: exercise exr:hinn-lattice-norm-one {level=3}
Cho $V$ là một nhóm abel tự do có hạng hữu hạn, với một dạng song tuyến tính đối xứng $V \times V \to \mathbb{Z}$ xác định dương. Chỉ ra rằng $V$ có một $\mathbb{Z}$-cơ sở trực chuẩn khi và chỉ khi $V$ là bao tuyến tính của các vectơ có chuẩn $1$.
:::
