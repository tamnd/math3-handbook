---
title: Bài tập
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/exercises.md
source_hash: "909bb3ce"
translator: agent
reviewed_by: ""
---

::: exercise exr:arn-ritz-2x2 {level=1}
Cho $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ và $v = e_1$.

1. Chạy hai bước của @alg:arn-lanczos bằng tay, và tìm $\alpha_1$, $\beta_1$, $v_2$, $\alpha_2$ và $\beta_2$.
2. Tìm giá trị Ritz của một bước và phần dư của nó theo @eq:arn-residual. @prop:arn-residual đặt những trị riêng nào trong khoảng cách này?
3. Tìm các giá trị Ritz của $T_2$.
:::

::: exercise exr:arn-arnoldi-cost {level=1}
Ma trận 5 điểm của một lưới $1000 \times 1000$ có $n = 10^{6}$ và khoảng $5 n$ phần tử khác không, nên một phép nhân tốn khoảng $10 n$ flop.

1. Tìm số flop cho các phép nhân, số flop cho Gram-Schmidt và bộ nhớ tính bằng megabyte của 300 bước Arnoldi.
2. Tìm số flop và bộ nhớ của 300 bước Lanczos không trực giao hóa lại, khi chỉ cần tìm các trị riêng.
3. Một phương pháp khởi động lại với $m = 30$ cần bao nhiêu bộ nhớ?
:::

::: exercise exr:arn-breakdown {level=2}
Chứng minh @prop:arn-breakdown. Trước hết chứng tỏ rằng $h_{j + 1, j} = 0$ khi và chỉ khi $A v_j \in \mathcal{K}_j(A, v)$, rồi rằng điều này đúng khi và chỉ khi $A^{j} v$ là một tổ hợp của $v, A v, \dots, A^{j - 1} v$.
:::

::: exercise exr:arn-field-of-values {level=2}
Miền giá trị số của một ma trận phức $n \times n$ $A$ là $W(A) = \{ x^{*} A x : x \in \mathbb{C}^{n}, \lVert x \rVert = 1 \}$.

1. Chứng tỏ rằng mọi giá trị Ritz của quá trình Arnoldi nằm trong $W(A)$.
2. Cho $A = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$ và $v = (1, 1)^{\mathsf T}$. Tìm giá trị Ritz và phần dư $h_{21}$ của một bước Arnoldi.
3. Chứng tỏ rằng $W(A)$ là hình tròn đóng tâm 1 bán kính 2, và so sánh nó với giá trị Ritz và trị riêng.
:::

::: exercise exr:arn-ritz-interlace {level=2}
Chứng minh @prop:arn-ritz-interlace bằng @cor:man-interlacing. Vì sao các bất đẳng thức là ngặt khi $\beta_k > 0$?
:::

::: exercise exr:arn-gauss-degree {level=2}
1. Cho $\pi_k$ là đa thức đặc trưng của $T_k$. Chứng tỏ rằng vế trái của @eq:arn-gauss với $p = \pi_k^{2}$ là $(\beta_1 \cdots \beta_k)^{2}$ và vế phải bằng 0. Vậy công thức Gauss của $k$ bước Lanczos không chính xác với bậc $2 k$ trừ khi $\beta_k = 0$.
2. Kiểm tra điều này với $A = \operatorname{diag}(1, 2, 3)$, $v_1 = (1, 1, 1)^{\mathsf T} / \sqrt{3}$ và $k = 1$.
:::

::: exercise exr:arn-kaniel-paige-vector {level=3}
Trong bối cảnh của @thm:arn-kaniel-paige, cho $y = p(A) v_1$ với đa thức $p$ của chứng minh.

1. Chứng tỏ rằng $\tan \angle(y, u_1) \le \tan \phi_1 / C_{k - 1}(1 + 2 \gamma)$. Vậy $\mathcal{K}_k(A, v_1)$ chứa một vectơ gần $u_1$ đến mức này.
2. Tính giá trị của cận với $A = \operatorname{diag}(1, \dots, 100)$, $v_1$ có các phần tử bằng nhau và $k = 30$.
3. Chứng tỏ rằng $\lambda_1 - y^{\mathsf T} A y / y^{\mathsf T} y \le (\lambda_1 - \lambda_n) \tan^{2} \angle(y, u_1)$, và suy lại @eq:arn-kaniel-paige.
:::

::: exercise exr:arn-restart-exact-shift {level=3}
Trong bối cảnh của @def:arn-implicit-restart, cho $H_m$ có các trị riêng phân biệt, và cho các phép dịch $\mu_1, \dots, \mu_p$ là $p$ trong số chúng. Làm việc trong số học chính xác, với các bước QR của @thm:nla-qr-step.

1. Chứng tỏ rằng một bước QR với một phép dịch chính xác $\mu$ cho một ma trận có hàng cuối là $\mu e_m^{\mathsf T}$.
2. Suy ra rằng sau $p$ bước, $h^{+}_{k + 1, k} = 0$, nên $f_k^{+} = q_{mk} f_m$.
3. Suy ra rằng các trị riêng của $H_k^{+}$ là $k$ trị riêng của $H_m$ không phải là phép dịch.
:::

::: exercise exr:arn-paige-identity {level=3}
Cho $T$ là một ma trận ba đường chéo đối xứng $k \times k$ với đường chéo $\alpha_j$ và các phần tử $\beta_j$ bên cạnh nó, và cho $R$ là ma trận tam giác trên ngặt.

1. Chứng tỏ rằng $X = T R - R T$ là ma trận tam giác trên với $x_{jj} = \beta_{j - 1} r_{j - 1, j} - \beta_j r_{j, j + 1}$, trong đó các số hạng có chỉ số nằm ngoài $1, \dots, k$ bằng 0.
2. Chứng tỏ rằng $T R^{\mathsf T} - R^{\mathsf T} T = -X^{\mathsf T}$.
3. Chứng tỏ rằng $s^{\mathsf T} X s = 0$ với mọi vectơ riêng $s$ của $T$.
:::

::: exercise exr:arn-lanczos-paper {level=4 source=lanczos1950}
Lanczos gọi phương pháp của ông là phương pháp các phép lặp cực tiểu hóa và đưa ra nó cho các ma trận không đối xứng, với hai dãy vectơ từ $A$ và $A^{\mathsf T}$. Hãy đọc bài báo của ông. Viết hệ thức truy hồi hai phía theo ký hiệu của chương này. Chứng tỏ rằng nó cho một ma trận ba đường chéo nói chung không đối xứng, và giải thích vì sao nó có thể dừng với $w_j^{\mathsf T} \tilde{w}_j = 0$ trước khi tìm được một không gian con bất biến. Chạy chương trình của bạn trên một ví dụ $2 \times 2$ mà điều này xảy ra.
:::

::: exercise exr:arn-compute-laplacian {level=2 compute=true}
Dùng gói `examples/C3/krylov` hoặc chương trình của riêng bạn. Cho $A$ là ma trận 5 điểm của lưới $30 \times 30$, với 4 trên đường chéo, và cho vectơ ban đầu là ngẫu nhiên.

1. Dùng @prop:itm-laplacian-eigen để liệt kê mười trị riêng phân biệt lớn nhất của $A$.
2. Chạy $k = 80, 100, 120, 150$ bước Lanczos không trực giao hóa lại và với trực giao hóa lại đầy đủ. Với mỗi $k$, đếm số trị riêng trong mười trị riêng đó có một giá trị Ritz cách nó không quá $10^{-8}$.
3. Tại $k = 200$, đếm số giá trị Ritz cách mỗi trị riêng trong hai trị riêng lớn nhất không quá $10^{-8}$ ở cả hai chế độ. Những bản sao nào là ma?
:::

::: exercise exr:arn-lean-det {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng $\det(T - \theta I) = 0$ với $T = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ và $\theta \in \{1, 3\}$. Đây là các giá trị Ritz của hai bước Lanczos trong @exr:arn-ritz-2x2.
:::

::: lean exr:arn-lean-det
:::

## Cùng trao đổi

- Trong hai mươi năm, quá trình Lanczos bị coi là không đáng tin cậy vì các vectơ của nó mất tính trực giao. Paige chỉ ra rằng sự mất mát đó báo hiệu sự hội tụ. Khi nào một khuyết điểm của một phương pháp cũng là một nguồn thông tin?
- Một trị riêng ma và một trị riêng kép thật trông giống nhau trong các giá trị Ritz. Bạn sẽ quyết định mình đang thấy cái nào như thế nào, khi có và khi không có các vectơ Lanczos?
