---
title: Bài tập
source: content/C3-numerical-linear-algebra/09-classical-iteration/exercises.md
source_hash: "2a85ef3d"
translator: agent
reviewed_by: ""
---

::: exercise exr:cit-omega-08 {level=1}
Một ma trận sắp thứ tự nhất quán có $G_J$ với các trị riêng thực và $\rho_J = 0.8$.

1. Tìm $\rho(G_{GS})$, $\omega_{\mathrm{opt}}$ và $\rho(G_{\omega_{\mathrm{opt}}})$.
2. Ước lượng số bước để có sáu chữ số với Jacobi, Gauss-Seidel và SOR tốt nhất.
:::

::: exercise exr:cit-m-2x2 {level=1}
1. Chứng tỏ rằng $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ là một ma trận M theo ba cách của @thm:cit-m-matrix.
2. Với $a \ge 0$ nào thì $\begin{pmatrix} 2 & -a \\ -a & 2 \end{pmatrix}$ là một ma trận M?
:::

::: exercise exr:cit-richardson-19 {level=1}
Các trị riêng của một ma trận đối xứng $A$ nằm trong $[1, 9]$ và có cả 1 và 9.

1. Tìm bước Richardson tốt nhất, bán kính phổ và số bước để có sáu chữ số.
2. Điều gì xảy ra với $\alpha = 0.25$?
:::

::: exercise exr:cit-line-numbers {level=1}
Với bài toán mẫu khi $m = 15$, tính các bán kính phổ của Jacobi điểm, Gauss-Seidel điểm, Jacobi theo dòng và Gauss-Seidel theo dòng, và số bước của mỗi phương pháp để có sáu chữ số.
:::

::: exercise exr:cit-gs-square-2x2 {level=2}
Cho $A = \begin{pmatrix} 1 & a \\ b & 1 \end{pmatrix}$.

1. Tính $G_J$ và $G_{GS}$, và chứng tỏ rằng $\rho(G_{GS}) = \rho(G_J)^{2}$ với mọi $a, b$ thực.
2. Chứng tỏ rằng mọi ma trận cấp 2 có đường chéo khác không đều được sắp thứ tự nhất quán.
:::

::: exercise exr:cit-tridiagonal {level=2}
Cho $A$ là ma trận ba đường chéo với đường chéo khác không. Chứng tỏ rằng $J(\alpha) = S G_J S^{-1}$ với $S = \operatorname{diag}(1, \alpha, \alpha^{2}, \dots, \alpha^{n-1})$, nên $A$ được sắp thứ tự nhất quán. Suy ra rằng một ma trận ba đường chéo khối với các khối đường chéo khả nghịch được sắp thứ tự nhất quán theo nghĩa khối của @exr:cit-block-young.
:::

::: exercise exr:cit-property-a {level=2}
1. Chứng tỏ rằng ma trận 7 điểm của lưới $m \times m \times m$ có tính chất A.
2. Ma trận 9 điểm của lưới vuông còn nối mỗi điểm với bốn điểm kề chéo của nó. Chứng tỏ rằng nó không có tính chất A.
:::

::: exercise exr:cit-dominant-m {level=2}
Cho $A$ là một ma trận Z với $a_{ii} > \sum_{j \ne i} \lvert a_{ij} \rvert$ với mọi $i$. Chứng tỏ rằng $A$ là một ma trận M, và rằng Jacobi và Gauss-Seidel hội tụ với $A$.
:::

::: exercise exr:cit-chebyshev-omegas {level=2}
Cho $\sigma > 1$ và cho $\omega_k$ là các tham số của @def:cit-chebyshev-iteration.

1. Với $\sigma = 5/4$, tính $\omega_2$, $\omega_3$ và $\omega_4$ dưới dạng phân số.
2. Chứng tỏ rằng $\omega_2 > \omega_3 > \dots$ và giới hạn là $2/(1 + \sqrt{1 - \sigma^{-2}})$.
:::

::: exercise exr:cit-ssor-2x2 {level=2}
Cho $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ và $\omega = 1$.

1. Tính $M$ và $N$ của @prop:cit-ssor-split.
2. Tìm các trị riêng của $M^{-1} A$ và của ma trận lặp SSOR, và so sánh với $\rho(G_{GS})$.
:::

::: exercise exr:cit-block-young {level=3}
Cho $A$ là ma trận ba đường chéo khối với các khối đường chéo $D_i$ khả nghịch, và cho $D$, $L$ và $U$ là phần đường chéo khối, phần dưới khối và phần trên khối của nó.

1. Chứng minh @thm:cit-young cho SOR khối, với $G_J = D^{-1}(L + U)$ là ma trận Jacobi khối.
2. Với bài toán mẫu lấy các hàng của lưới làm khối, tìm $\omega_{\mathrm{opt}}$ và $\rho$ của SOR theo dòng khi $m = 15$, và so sánh với SOR điểm.
:::

::: exercise exr:cit-stein-rosenberg-pf {level=3}
Dưới các điều kiện của @thm:cit-stein-rosenberg, chứng tỏ rằng $\rho(G_J) \ge 1$ kéo theo $\rho(G_{GS}) \ge \rho(G_J)$.
:::

::: exercise exr:cit-m-real-eigenvalues {level=3}
Chứng tỏ rằng một ma trận Z là một ma trận M khi và chỉ khi mọi trị riêng thực của nó đều dương.
:::

::: exercise exr:cit-chebyshev-optimal {level=3}
Cho $0 < \lambda_{\mathrm{lo}} < \lambda_{\mathrm{hi}}$. Chứng tỏ rằng $p_k$ của @eq:cit-chebyshev-p là đa thức duy nhất bậc không quá $k$ với $p(0) = 1$ có giá trị lớn nhất của $\lvert p \rvert$ trên $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ nhỏ nhất.
:::

::: exercise exr:cit-ordering-vector {level=4 source=young1954}
Young gọi một vectơ số nguyên $\gamma$ là một vectơ thứ tự của $A$ nếu $a_{ij} \ne 0$ với $i \ne j$ kéo theo $\lvert \gamma_i - \gamma_j \rvert = 1$, và $\gamma_j = \gamma_i - 1$ khi $j < i$, $\gamma_j = \gamma_i + 1$ khi $j > i$. Chứng tỏ rằng một ma trận có một vectơ thứ tự thì được sắp thứ tự nhất quán. Tìm một vectơ thứ tự cho ma trận 5 điểm của một miền hình chữ L gồm các ô lưới theo thứ tự tự nhiên, và tính $\omega_{\mathrm{opt}}$ cho một miền như vậy bằng một chương trình.
:::

::: exercise exr:cit-strict-comparison {level=4 source=varga2000}
Cho $A = M_1 - N_1 = M_2 - N_2$ là các phép tách chính quy với $A^{-1} > 0$, $N_1 \ne 0$, $N_1 \le N_2$ và $N_1 \ne N_2$. Chứng minh phép so sánh ngặt của Varga $0 < \rho(M_1^{-1} N_1) < \rho(M_2^{-1} N_2) < 1$. Suy ra rằng Jacobi theo dòng nhanh hơn hẳn Jacobi điểm với ma trận 5 điểm.
:::

::: exercise exr:cit-compute-omega {level=2 compute=true}
Dùng gói `examples/C3/classical` hoặc chương trình của riêng bạn. Với bài toán mẫu khi $m = 31$, $b$ là vectơ toàn số một và $x_0 = 0$, chạy SOR với $\omega = 1.70, 1.71, \dots, 1.95$ cho đến khi phần dư tương đối không quá $10^{-6}$. $\omega$ nào cần ít bước nhất? So sánh với $\omega_{\mathrm{opt}}$ của @eq:cit-omega-opt và giải thích sự khác nhau.
:::

::: exercise exr:cit-lean-omega {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng $1 \le 2/(1 + \sqrt{1 - \rho^{2}}) < 2$ với mọi số thực $\rho$ với $0 \le \rho < 1$. Vậy $\omega_{\mathrm{opt}}$ nằm trong miền mà SOR có thể hội tụ.
:::

::: lean exr:cit-lean-omega
:::

## Cùng trao đổi

- SOR với $\omega_{\mathrm{opt}}$ cần 94 bước trên lưới $31 \times 31$, còn gradient liên hợp cần ít bước hơn mà không cần tham số nào. Còn lý do nào để dạy các phương pháp cổ điển không?
- $\omega$ tốt nhất phụ thuộc vào $\rho_J$, mà ta hiếm khi biết. Bạn sẽ ước lượng nó thế nào trong khi phép lặp đang chạy?
- Gauss-Seidel đỏ đen có cùng tốc độ với thứ tự tự nhiên nhưng chạy song song. Thứ tự đó tốn gì trên một máy tính có nhiều lõi?
- Dự án nhỏ: viết một chu trình V đa lưới cho bài toán mẫu với hai lượt Gauss-Seidel đỏ đen làm bộ làm trơn, và đếm số bước của nó với $m = 15, 31, 63$.
