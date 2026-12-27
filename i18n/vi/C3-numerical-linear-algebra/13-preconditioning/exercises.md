---
title: Bài tập
source: content/C3-numerical-linear-algebra/13-preconditioning/exercises.md
source_hash: "e27d8756"
translator: agent
reviewed_by: ""
---

::: exercise exr:pcd-pcg-hand {level=1}
Cho $A = \begin{pmatrix} 4 & 1 \\ 1 & 3 \end{pmatrix}$, $b = (1, 2)^{\mathsf T}$ và $M = \operatorname{diag}(A)$.

1. Chạy hai bước của @alg:pcd-pcg bằng tay. Chứng tỏ rằng $\alpha_0 = 19/23$ và $x_2 = (1/11, 7/11)^{\mathsf T}$.
2. Kiểm tra rằng $r_0^{\mathsf T} M^{-1} r_1 = 0$, như @prop:pcd-pcg khẳng định.
:::

::: exercise exr:pcd-scaling-2x2 {level=1}
Cho $A = \begin{pmatrix} 100 & 1 \\ 1 & 1 \end{pmatrix}$. Chứng tỏ rằng $\kappa(A) \approx 101.03$ và $\kappa(D^{-1/2} A D^{-1/2}) = 11/9 \approx 1.2222$ với $D = \operatorname{diag}(A)$. @thm:pcd-van-der-sluis nói gì về mọi phép chia tỉ lệ đường chéo khác của $A$?
:::

::: exercise exr:pcd-ic0-tridiagonal {level=1}
Chứng tỏ rằng IC(0) của một ma trận ba đường chéo đối xứng xác định dương chính là phân tích Cholesky của nó. Những vị trí nào của nhân tử có thể bị lấp đầy?
:::

::: exercise exr:pcd-breakdown {level=1}
Tính IC(0) của ma trận @eq:pcd-breakdown bằng @alg:pcd-ic0 và xác nhận các phần tử trụ $3$, $5/3$, $3/5$ và $-5$. Kiểm tra rằng $(1, \sqrt{2}, 1, 0)^{\mathsf T}$ là một vectơ riêng của $A$ với trị riêng $3 - 2\sqrt{2} > 0$.
:::

::: exercise exr:pcd-three-eigenvalues {level=2}
Cho $n = 2$, $m = 1$, $A = I$ và $B = (1, 0)$. Viết ra $K$, $S$ và $P$ của @thm:pcd-saddle-three, và tìm trực tiếp các trị riêng của $P^{-1} K$. Vectơ riêng nào ứng với trị riêng 1?
:::

::: exercise exr:pcd-left-right {level=2}
1. Chứng tỏ rằng nếu $\lVert M^{-1} r_k \rVert \le \epsilon \lVert M^{-1} b \rVert$ thì $\lVert r_k \rVert \le \kappa(M) \, \epsilon \lVert b \rVert$.
2. Cho $A = I$, $M = \operatorname{diag}(1, 2)$ và $b = (1, 1)^{\mathsf T}$. Tìm bước lặp GMRES đầu tiên với tiền điều kiện trái và với tiền điều kiện phải, và chứng tỏ rằng chúng khác nhau.
:::

::: exercise exr:pcd-neumann {level=2}
Cho $A$ chéo trội ngặt theo hàng với đường chéo dương $D$, và $D^{-1/2} A D^{-1/2} = I - B$. Chứng tỏ rằng $\rho(B) < 1$, nên @prop:pcd-neumann áp dụng được. Với $p_2$, bộ tiền điều kiện được biểu diễn theo $A$ và $D$ như thế nào?
:::

::: exercise exr:pcd-spai-columns {level=2}
Chứng minh @prop:pcd-spai-columns bằng lời của riêng bạn. Với $A = \operatorname{tridiag}(-1, 2, -1)$ và cấu trúc thưa của $A$, tìm $\lvert J_j \rvert$ và $\lvert I_j \rvert$ cho một cột trong.
:::

::: exercise exr:pcd-split-symmetric {level=2}
Cho $A$ và $M = C C^{\mathsf T}$ đối xứng xác định dương. Chứng tỏ rằng $C^{-1} A C^{-\mathsf T}$ đối xứng xác định dương, trong khi $M^{-1} A$ nói chung không đối xứng. Chứng tỏ rằng $M^{-1} A$ tự liên hợp đối với tích trong $\langle x, y \rangle_M = x^{\mathsf T} M y$.
:::

::: exercise exr:pcd-ilu1-diagonal {level=2}
Với ma trận 5 điểm của lưới $m \times m$ theo thứ tự tự nhiên, chứng tỏ rằng ILU(1) thêm vào $L$ một đường chéo ở độ lệch $m - 1$, với $(m - 1)^{2}$ phần tử. Kiểm tra số đếm $225 - 176 = 49$ của @fig:pcd-ilu-pattern.
:::

::: exercise exr:pcd-equivalence-proof {level=3}
Chứng minh @thm:pcd-equivalence mà không dùng một phân tích của $M$: dùng bài toán trị riêng suy rộng $A x = \lambda M x$ và một cơ sở gồm các vectơ riêng trực chuẩn theo $M$.
:::

::: exercise exr:pcd-van-der-sluis {level=3}
Chứng minh @thm:pcd-van-der-sluis. Chứng minh dùng tính xác định dương của $A$ ở đâu, và dùng việc mỗi hàng có nhiều nhất $q$ phần tử khác không ở đâu?
:::

::: exercise exr:pcd-meijerink {level=3}
Chứng minh @thm:pcd-meijerink cho ILU(0) của một ma trận Z chéo trội ngặt có đường chéo dương, bằng cách chứng tỏ rằng mọi ma trận rút gọn vẫn chéo trội ngặt.
:::

::: exercise exr:pcd-saddle-three {level=3}
Chứng minh @thm:pcd-saddle-three. Sau đó lấy $P = \operatorname{diag}(A, -S)$ và chứng tỏ rằng $P^{-1} K$ có các trị riêng 1 và $(1 \pm \sqrt{3} i)/2$.
:::

::: exercise exr:pcd-mic-order {level=4 source=gustafsson1978}
Đọc phân tích của Gustafsson về các phân tích không đầy đủ cải biên và phác thảo vì sao nhiễu $c h^{2} \operatorname{diag}(A)$ trong @thm:pcd-mic cho $\kappa(M^{-1} A) = O(h^{-1})$. Điều kiện tổng hàng $L U e = A e$ đi vào ở đâu?
:::

::: exercise exr:pcd-survey {level=4 source=benzi2002}
Đọc bài tổng quan của Benzi về các kỹ thuật tiền điều kiện. Chọn hai bộ tiền điều kiện mà chương này không xét, chẳng hạn các nghịch đảo xấp xỉ dạng phân tích hoặc ILU đa mức, và nói mỗi bộ được dành cho những ma trận nào.
:::

::: exercise exr:pcd-compute {level=2 compute=true}
Dùng `examples/C3/precond` hoặc chương trình của riêng bạn. Với bài toán mẫu với $m = 15, 31, 63, 127$ và $b$ là vectơ gồm toàn số 1, đếm số bước PCG để đạt $10^{-8}$ khi không có bộ tiền điều kiện, với Jacobi, SSOR tại $\omega_{\mathrm{opt}}$, IC(0) và MIC. Khớp sự tăng của mỗi số đếm theo $h^{-1}$ và so sánh với @fig:pcd-kappa-h và @prop:cgm-steps.
:::

::: exercise exr:pcd-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng $\varphi = (1 + \sqrt{5})/2$ thỏa mãn $\varphi^{2} - \varphi - 1 = 0$, nên nó là một trị riêng trong @thm:pcd-saddle-three. Dùng `Real.sq_sqrt` và `ring`.
:::

::: lean exr:pcd-lean
:::

## Cùng trao đổi

- Một bộ tiền điều kiện giảm một nửa số bước nhưng nhân đôi chi phí của một bước thì không được lợi gì. Bạn sẽ đo mức lợi trên máy của chính mình như thế nào, và bạn sẽ báo cáo gì với một đồng nghiệp?
- @thm:pcd-saddle-three cần phần bù Schur chính xác, thứ không ai lập ra. Vì sao một kết quả lý tưởng như thế này vẫn đáng biết?
