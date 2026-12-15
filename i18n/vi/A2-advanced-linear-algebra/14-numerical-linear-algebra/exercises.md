---
title: Bài tập
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/exercises.md
source_hash: "3618513e"
translator: agent
reviewed_by: ""
---

::: exercise exr:nla-epsilon {level=1}
1. Định dạng `float32` giữ 24 chữ số nhị phân và `bfloat16` giữ 8 chữ số. Tìm $\varepsilon_{\mathrm{mach}}$ và $u$ cho mỗi định dạng, và số chữ số thập phân đúng mà chúng bảo đảm.
2. Trong `float64`, $\operatorname{fl}(1 + u)$ bằng bao nhiêu? Dùng quy tắc của @rem:num-ieee cho trường hợp hòa.
3. $\varepsilon_{\mathrm{mach}}$ có phải là $x > 0$ nhỏ nhất với $\operatorname{fl}(1 + x) > 1$ không?
:::

::: exercise exr:nla-hessenberg-3 {level=1}
Cho $A = \begin{bmatrix} 1 & 2 & 1 \\ 3 & 1 & 1 \\ 4 & 0 & 2 \end{bmatrix}$. Tìm phép phản xạ $P$ trên các tọa độ 2 và 3 biến $(3, 4)$ thành $(-5, 0)$, và tính $H = Q^{\mathsf T} A Q$ với $Q = \operatorname{diag}(1, P)$. Kiểm tra rằng $H$ là ma trận Hessenberg trên và có cùng vết với $A$.
:::

::: exercise exr:nla-wilkinson-matrix {level=1}
Thực hiện bằng tay phép khử với chọn trụ một phần trên $W_4$ của @prop:nla-growth. Viết ma trận sau mỗi bước, và tìm $U$ và $\rho_4$.
:::

::: exercise exr:nla-krylov-dim {level=1}
Cho $A = \operatorname{diag}(1, 2, 3)$ và $b = (1, 1, 0)$. Tìm $\mathcal{K}_k(A, b)$ với $k = 1, 2, 3$. Giải thích vì sao số chiều dừng lại ở 2, và vì sao phương pháp gradient liên hợp cho $Ax = b$ kết thúc sau hai bước.
:::

::: exercise exr:nla-qr-by-hand {level=2}
Cho $H = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$, với các trị riêng $3$ và $-1$.

1. Thực hiện một bước QR với $s = 0$. Phần tử $(2, 1)$ đã thay đổi thế nào?
2. Chứng minh rằng phép dịch Rayleigh $s = h_{22} = 1$ cho $H' = H$, nên bước đó không làm gì cả.
3. Thực hiện một bước với phép dịch $s = 3$, một trị riêng. $h'_{21}$ và $h'_{22}$ bằng bao nhiêu?
:::

::: exercise exr:nla-cg-two-steps {level=2}
Thực hiện bằng tay phương pháp gradient liên hợp cho $Ax = b$ với $A = \begin{bmatrix} 4 & 1 \\ 1 & 3 \end{bmatrix}$ và $b = (1, 2)$. Kiểm tra rằng $r_1 \perp r_0$, $p_1^{\mathsf T} A p_0 = 0$, và $x_2 = A^{-1} b$.
:::

::: exercise exr:nla-outer-product {level=2}
Trong `float64` cho $\varepsilon = 2^{-52}$ và $x = y = (1, 1 + \varepsilon)$. Tính $\operatorname{fl}(x y^{\mathsf T})$ từng phần tử một, và chứng minh rằng nó có hạng 2. Giải thích vì sao tích ngoài được tính với một sai số tương đối nhỏ ở mỗi phần tử nhưng lại không ổn định ngược.
:::

::: exercise exr:nla-ritz-bounds {level=2}
Cho $A$ đối xứng và $\theta^{(k)}_{\max}$ là trị riêng lớn nhất của $T_k$ sau $k$ bước Lanczos trong số học chính xác. Chứng minh rằng $\theta^{(k)}_{\max} \le \theta^{(k + 1)}_{\max} \le \lambda_{\max}(A)$.
:::

::: exercise exr:nla-qr-power {level=2}
Cho $H_0 = A$, $H_{k - 1} = Q_k R_k$ và $H_k = R_k Q_k$. Chứng minh bằng quy nạp rằng $H_k = \bar{Q}_k^{\mathsf T} A \bar{Q}_k$ và $A^k = \bar{Q}_k \bar{R}_k$, trong đó $\bar{Q}_k = Q_1 \cdots Q_k$ và $\bar{R}_k = R_k \cdots R_1$.
:::

::: exercise exr:nla-rsvd-exact {level=2 compute=true}
Với `Test` trong `examples/A2/rsvd`, hãy dựng một ma trận cỡ $300 \times 200$ có hạng 5 với các giá trị kỳ dị $1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}, \frac{1}{16}$. Chạy `RangeFinder` với $\ell = 4, 5, 8$ và in ra `Error`. Giải thích ba con số đó.
:::

::: exercise exr:nla-tridiagonal {level=3}
Cho $A$ là ma trận đối xứng thực. Chứng minh rằng dạng Hessenberg của nó là đối xứng và ba đường chéo, và một bước QR giữ nó đối xứng và ba đường chéo. Kết luận rằng một bước tốn $O(n)$ phép toán.
:::

::: exercise exr:nla-shift-exact {level=3}
Cho $H$ là một ma trận Hessenberg trên không rút gọn và $s$ là một trị riêng của $H$. Chứng minh rằng trong bước QR của @thm:nla-qr-step với phép dịch này, $h'_{n, n - 1} = 0$ và $h'_{nn} = s$.
:::

::: exercise exr:nla-lanczos-from-arnoldi {level=3}
Suy ra @eq:nla-lanczos từ phương pháp Arnoldi cho một $A$ đối xứng, và chứng minh rằng $\alpha_j = q_j^{\mathsf T} A q_j$ và $\beta_j = \lVert A q_j - \alpha_j q_j - \beta_{j - 1} q_{j - 1} \rVert_2$.
:::

::: exercise exr:nla-cg-chebyshev {level=3}
Cho $T_k$ là đa thức Chebyshev với $T_k(\cos t) = \cos kt$. Dùng $p(\lambda) = T_k\bigl((\lambda_{\max} + \lambda_{\min} - 2\lambda)/(\lambda_{\max} - \lambda_{\min})\bigr) / T_k\bigl((\kappa + 1)/(\kappa - 1)\bigr)$ để chứng minh bất đẳng thức thứ hai của @eq:nla-cg-bound.
:::

::: exercise exr:nla-francis {level=4 source=francis1962}
Một ma trận thực có một cặp trị riêng phức cần các phép dịch phức $s$ và $\bar{s}$. Chứng minh rằng hai bước QR với các phép dịch này cho một ma trận thực, và rằng cột đầu tiên của $(H - sI)(H - \bar{s}I)$ chỉ có ba phần tử khác không. Sau đó hãy đọc cách Francis thực hiện bước kép trong số học thực bằng cách đuổi một chỗ phình nhỏ dọc xuống ma trận Hessenberg.
:::

::: exercise exr:nla-wilkinson-analysis {level=4 source=wilkinson1961}
Chứng minh rằng các nhân tử tính được của phép khử thỏa $\hat{L} \hat{U} = A + \Delta A$ với $\lvert \Delta A \rvert \le \gamma_n \lvert \hat{L} \rvert \lvert \hat{U} \rvert$, dùng @eq:nla-model và @lem:nla-gamma. Sau đó so sánh chứng minh của bạn với phân tích của Wilkinson, phân tích đã trao cho hệ số tăng trưởng vai trò của nó.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn sự khác nhau giữa sai số tiến và sai số ngược, với @fig:nla-backward-error và một cái cân sức khỏe lệch 100 gam.
- @fig:nla-growth-factor cho thấy trường hợp xấu nhất của chọn trụ một phần hiếm gặp trong thực tế. Hãy thảo luận xem một thư viện có nên tin vào một phương pháp có trường hợp xấu nhất tệ đến vậy không.
- Dự án nhỏ: chạy `Eigenvalues` của `examples/A2/qralg` trên các ma trận cấp từ 10 đến 200, đếm số bước, và vẽ đồ thị số bước trên mỗi trị riêng.
