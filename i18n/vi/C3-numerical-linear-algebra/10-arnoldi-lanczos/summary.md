---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/summary.md
source_hash: "1a9987a0"
translator: agent
reviewed_by: ""
---

- Quá trình Arnoldi (@alg:arn-arnoldi) dựng một cơ sở trực chuẩn $V_k$ của $\mathcal{K}_k(A, v)$ với $A V_k = V_{k + 1} \tilde{H}_k$ và $H_k = V_k^{\mathsf T} A V_k$ là ma trận Hessenberg trên (@thm:arn-arnoldi-relation). Nó dừng khi và chỉ khi $\mathcal{K}_k$ bất biến, và khi đó các trị riêng của $H_k$ là trị riêng của $A$ (@prop:arn-breakdown).
- Thủ tục Rayleigh-Ritz (@def:arn-ritz) lấy các cặp riêng của $H_k$ làm xấp xỉ. Phần dư của một cặp Ritz là $\lvert h_{k + 1, k} \rvert \lvert e_k^{\mathsf T} s \rvert$, biết được mà không cần vectơ Ritz (@prop:arn-residual). Đa thức đặc trưng của $H_k$ là đa thức monic nhỏ nhất trên $v_1$ (@thm:arn-minimal).
- Với $A$ đối xứng, $H_k$ là ma trận ba đường chéo $T_k$, và hệ thức truy hồi ba số hạng của quá trình Lanczos (@def:arn-lanczos) tốn một lượng cố định mỗi bước. Các vectơ Lanczos là các đa thức trực giao theo $A$, và $T_k$ cho công thức Gauss của độ đo phổ (@thm:arn-gauss-quadrature). Các giá trị Ritz đan xen nhau (@prop:arn-ritz-interlace).
- Giá trị Ritz lớn nhất hội tụ với tốc độ xác định bởi $\gamma = (\lambda_1 - \lambda_2)/(\lambda_2 - \lambda_n)$ (@thm:arn-kaniel-paige). Với $\gamma$ nhỏ, thừa số mỗi bước vào khoảng $1 - 4 \sqrt{\gamma}$, trong khi phương pháp lũy thừa có $(\lambda_2 / \lambda_1)^{2}$ với $A$ xác định dương.
- Trong dấu phẩy động, các vectơ Lanczos mất tính trực giao ngay khi một cặp Ritz hội tụ, theo hệ thức Paige @eq:arn-paige (@thm:arn-paige). Kết quả là các trị riêng ma, mà phép trực giao hóa lại đầy đủ, chọn lọc hoặc một phần loại bỏ được.
- Một lần khởi động lại ẩn áp dụng bộ lọc $\psi(A)$ có các giá trị Ritz không cần làm nghiệm bằng các bước QR có dịch trên $H_m$, không cần phép nhân nào (@thm:arn-implicit-restart). Phép dịch và nghịch đảo biến các trị riêng gần $\sigma$ thành các đầu mút của phổ của $(A - \sigma I)^{-1}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{K}_k(A, v)$ | không gian con Krylov sinh bởi $v, A v, \dots, A^{k - 1} v$ | @sec:arn-arnoldi |
| $V_k$ | ma trận của các vectơ trực chuẩn $v_1, \dots, v_k$ | @sec:arn-arnoldi |
| $\tilde{H}_k$ | ma trận Hessenberg trên cỡ $(k + 1) \times k$ của @eq:arn-arnoldi | @sec:arn-arnoldi |
| $H_k$ | ma trận Hessenberg trên cỡ $k \times k$ $V_k^{\mathsf T} A V_k$ | @sec:arn-arnoldi |
| $\theta_i$ | một giá trị Ritz, một trị riêng của $H_k$ hoặc $T_k$ | @sec:arn-ritz |
| $T_k$ | ma trận Lanczos, ba đường chéo đối xứng với các $\alpha_j$ và $\beta_j$ | @sec:arn-lanczos |
| $C_k$ | đa thức Chebyshev bậc $k$, được viết là $T_k$ trong C1 | @sec:arn-convergence |
