---
title: Cột mốc trong một hình
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/01-cgm-opening.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cho $A$ là một ma trận $n \times n$ đối xứng xác định dương và $x^{*}$ là nghiệm của $A x = b$. Phương pháp gradient liên hợp bắt đầu từ $x_0 = 0$ và lấy $x_k$ trong không gian con Krylov $\mathcal{K}_k(A, b)$. Sai số là $e_k = x^{*} - x_k$, và ta đo nó bằng chuẩn $\lVert e \rVert_A = (e^{\mathsf T} A e)^{1/2}$ của @def:cgm-energy-norm. Với $\kappa = \lambda_n / \lambda_1$, tỉ số giữa trị riêng lớn nhất và trị riêng nhỏ nhất, C1 đã chứng minh $\lVert e_k \rVert_A \le 2 \sigma^k \lVert e_0 \rVert_A$ với
$$ \sigma = \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} . $$ {#eq:cgm-sigma}

@fig:cgm-opening chạy CG trên ma trận 5 điểm của lưới $m \times m$ trong @sec:cit-opening, với vế phải lấy từ bộ sinh của các bài kiểm thử Go. Số điều kiện của nó là $\kappa = \cot^{2}(\pi / (2(m + 1)))$, bằng 103.1, 414.3 và 1659.4 với $m = 15$, $31$ và $63$. Các tốc độ là $\sigma = 0.8207$, $0.9063$ và $0.9521$. Giá trị 0.9063 là tốc độ của phép tăng tốc Chebyshev cho phương pháp Jacobi ở Chương 9 trên cùng lưới đó. CG đạt được tốc độ này mà không cần ai cho biết khoảng chứa các trị riêng.

Ba điều nổi bật trong hình. Sai số luôn nằm dưới chặn ở mọi bước, như phải thế. Gấp đôi $m$ thì gấp đôi $\sqrt{\kappa}$ và gần như gấp đôi số bước: 42, 83 và 166 bước đưa sai số về $10^{-6}$. Và CG chỉ cần nhiều hơn một nửa số bước của chặn một chút, trong khi chặn đòi 74, 148 và 296 bước.

Chương này giải thích từng điều đó. @sec:cgm-derivation suy ra CG từ quá trình Lanczos và chỉ ra vì sao các bước lặp của nó là tối ưu. @sec:cgm-polynomial biến tính tối ưu thành một bài toán về đa thức. @sec:cgm-chebyshev giải bài toán đó trên một khoảng và chứng minh rằng không có chặn nào tốt hơn suy ra được từ $\kappa$. @sec:cgm-superlinear cho thấy các trị riêng bên trong khoảng giúp CG vượt chặn như thế nào. @sec:cgm-finite nghiên cứu CG trong số học dấu phẩy động, và @sec:cgm-normal áp dụng CG cho bài toán bình phương tối thiểu.

::: check chk:cgm-opening
1. Chứng minh rằng $\sqrt{\kappa} \approx 2(m + 1)/\pi$ khi $m$ lớn. Vì sao số bước tăng như $m$?
2. Tìm $\sigma$ từ $\kappa = 414.3$.
3. CG làm cho chuẩn nào của sai số nhỏ nhất có thể trên $\mathcal{K}_k(A, b)$?
:::
