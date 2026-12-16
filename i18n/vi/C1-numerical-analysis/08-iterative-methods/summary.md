---
title: "Tóm tắt"
source: content/C1-numerical-analysis/08-iterative-methods/summary.md
source_hash: "886e94e3"
translator: agent
reviewed_by: ""
---

- Bài toán mẫu là toán tử Laplace rời rạc năm điểm trên một lưới $m \times m$ (@def:itm-discrete-laplacian). Các giá trị riêng của nó là $\frac{4}{h^{2}} (\sin^{2} \frac{k\pi h}{2} + \sin^{2} \frac{l\pi h}{2})$ với các vectơ riêng dạng sin, và $\kappa_2 \approx 4/(\pi^{2} h^{2})$ (@prop:itm-laplacian-eigen).
- Một phép tách $A = M - N$ (@def:itm-splitting) cho phép lặp $x_{k + 1} = x_k + M^{-1}(b - A x_k)$, với sai số $e_k = G^{k} e_0$, $G = M^{-1} N$. Nó hội tụ với mọi điểm xuất phát đúng khi $\rho(G) < 1$ (@thm:itm-splitting-converges).
- Phép lặp Jacobi ($M = D$, @def:itm-jacobi) hội tụ với các ma trận chéo trội ngặt (@thm:itm-jacobi-dominant). Phép lặp Gauss-Seidel ($M = D - L$, @def:itm-gauss-seidel) hội tụ với các ma trận đối xứng xác định dương (@prop:itm-gauss-seidel-spd). Trên bài toán mẫu, bán kính phổ của chúng là $\cos \pi h$ và $\cos^{2} \pi h$ (@prop:itm-model-rates), nên cả hai cần $O(h^{-2})$ bước.
- SOR (@def:itm-sor) đi $\omega$ lần lượng hiệu chỉnh Gauss-Seidel. Nó chỉ có thể hội tụ khi $0 < \omega < 2$ (@prop:itm-kahan-bound), và nó hội tụ với các ma trận đối xứng xác định dương (@thm:itm-ostrowski-reich). Với bài toán mẫu, $\omega_{\mathrm{opt}} = 2/(1 + \sin \pi h)$ cho $\rho \approx 1 - 2\pi h$ (@prop:itm-optimal-omega), nên cần $O(h^{-1})$ bước.
- Với $A$ đối xứng xác định dương, giải $Ax = b$ tức là cực tiểu hóa $f(x) = \frac{1}{2} x^{\mathsf T} A x - b^{\mathsf T} x$, và $f(y) - f(x^{*}) = \frac{1}{2} \lVert y - x^{*} \rVert_A^{2}$ (@prop:itm-quadratic). Phương pháp đường dốc nhất (@def:itm-steepest-descent) giảm sai số theo chuẩn A với hệ số $(\kappa - 1)/(\kappa + 1)$ mỗi bước (@thm:itm-descent-rate), và nó đi zíc zắc.
- Phương pháp gradient liên hợp cực tiểu hóa sai số theo chuẩn A trên không gian Krylov, nên $\lVert e_k \rVert_A \le \min_{p(0) = 1} \max_i \lvert p(\lambda_i) \rvert \, \lVert e_0 \rVert_A$ (@prop:itm-cg-polynomial). Nó kết thúc sau $d$ bước khi có $d$ giá trị riêng phân biệt (@cor:itm-cg-distinct), và chặn Chebyshev $2((\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1))^{k}$ (@thm:itm-cg-chebyshev) cho khoảng $\frac{1}{2} \sqrt{\kappa} \ln(2/\varepsilon)$ bước.
- Một bộ tiền điều kiện $M$ (@def:itm-preconditioner) là một ma trận đối xứng xác định dương nghịch đảo được với chi phí thấp và làm cho các giá trị riêng của $M^{-1} A$ tụ thành cụm. Phương pháp gradient liên hợp có tiền điều kiện chỉ cần các lần giải với $M$ và thỏa mãn chặn với $\kappa(M^{-1} A)$ (@prop:itm-pcg). GMRES (@def:itm-gmres) cực tiểu hóa phần dư trên không gian Krylov cho các hệ không đối xứng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h$ | bước lưới $1/(m + 1)$ của bài toán mẫu | @sec:itm-model |
| $\rho(G)$ | bán kính phổ của một ma trận lặp | @sec:itm-splitting |
| $\omega$ | tham số giảm dư của SOR | @sec:itm-sor |
| $\lVert v \rVert_A$ | chuẩn A $(v^{\mathsf T} A v)^{1/2}$ | @sec:itm-descent |
| $\mathcal{P}_k$ | các đa thức bậc không quá $k$ với $p(0) = 1$ | @sec:itm-cg |
