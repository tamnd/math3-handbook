---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/summary.md
source_hash: "69d4efc2"
translator: agent
reviewed_by: ""
---

- CG lấy vectơ của $\mathcal{K}_k(A, b)$ có sai số nhỏ nhất theo chuẩn năng lượng $\lVert x \rVert_A$. Nó là quá trình Lanczos kèm một phân tích $L D L^{\mathsf T}$ của $J_k$, và các hướng của nó liên hợp (@thm:cgm-lanczos-cg, @prop:cgm-conjugate-directions).
- Sai số là $p_k(A) e_0$ với $p_k \in \mathcal{P}_k^0$ tốt nhất theo chuẩn có trọng số của @eq:cgm-weighted, nên bài toán trên các trị riêng chặn được nó (@eq:cgm-minmax).
- Trên $[a, b]$, đa thức Chebyshev dịch chuyển giải bài toán min-max với giá trị $1/T_k(\gamma) = 2/(\sigma^{k} + \sigma^{-k})$ (@thm:cgm-chebyshev-minmax, @prop:cgm-cosh-form). Điều này cho chặn $2\sigma^{k}$ và khoảng $\tfrac12 \sqrt{\kappa} \ln(2/\varepsilon)$ bước (@cor:cgm-kappa-bound, @prop:cgm-steps).
- Một giá trị ngoại lai lớn tốn một bước, và một giá trị ngoại lai nhỏ tốn thêm vài bước (@thm:cgm-outlier). Các cụm và các giá trị Ritz hội tụ về các trị riêng biên làm cho CG nhanh hơn chặn (@prop:cgm-cluster).
- Trong số học dấu phẩy động, các vectơ Lanczos mất tính trực giao và CG cần nhiều bước hơn. Nó hoạt động như CG chính xác trên một ma trận lớn hơn có các trị riêng gần các trị riêng của $A$ (@thm:cgm-greenbaum).
- Tổng của $\alpha_j \lVert r_j \rVert^{2}$ qua $d$ bước tiếp theo ước lượng từ dưới chuẩn năng lượng của sai số (@thm:cgm-error-estimate). Riêng phần dư có thể đánh lừa ta tới một thừa số $\sqrt{\kappa}$ (@eq:cgm-stop).
- CGNR, hay CGLS, chạy CG trên hệ phương trình chuẩn mà không lập $A^{\mathsf T} A$, với tốc độ của $\kappa(A)^{2}$. LSQR dùng phép đưa về dạng hai đường chéo Golub-Kahan và cho cùng các bước lặp trong số học chính xác (@thm:cgm-lsqr-cgls).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert x \rVert_A$ | chuẩn năng lượng $\sqrt{x^{\mathsf T} A x}$ | @sec:cgm-derivation |
| $e_k$ | sai số $x^{*} - x_k$ của bước $k$ | @sec:cgm-derivation |
| $r_k$ | phần dư $b - A x_k$ của bước $k$ | @sec:cgm-derivation |
| $p_k$ | hướng tìm kiếm của bước $k$ | @sec:cgm-derivation |
| $\mathcal{P}_k^0$ | các đa thức bậc không quá $k$ với $p(0) = 1$ | @sec:cgm-polynomial |
| $T_k$ | đa thức Chebyshev bậc $k$ | @sec:cgm-chebyshev |
| $\gamma$ | điểm $(b + a)/(b - a)$ nằm ngoài khoảng | @sec:cgm-chebyshev |
| $\sigma$ | tốc độ $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ | @sec:cgm-chebyshev |
| $\kappa$ | số điều kiện $\lambda_n/\lambda_1$ | @sec:cgm-chebyshev |
