---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/07-matrix-concentration/summary.md
source_hash: "8815000a"
translator: agent
reviewed_by: ""
---

- $A \preceq B$ có nghĩa là $B - A$ nửa xác định dương. Lôgarit và $-A^{-1}$ giữ nguyên thứ tự này (@thm:mci-log-monotone), còn phép bình phương và hàm mũ thì không. Vết của $f(A)$ giữ nguyên thứ tự với mọi hàm tăng $f$ (@prop:mci-trace-monotone).
- Ta có $\operatorname{tr} e^{A+B} \le \operatorname{tr}(e^A e^B)$ với các ma trận đối xứng (@thm:mci-golden-thompson), nhưng điều tương tự không đúng với ba nhân tử.
- Vết $\operatorname{tr} e^{H + \log A}$ là một hàm lõm của $A$ (@thm:mci-lieb). Vậy có thể đưa các kỳ vọng của $e^{X_i}$ vào bên trong vết, cho mọi số hạng cùng một lúc (@thm:mci-master).
- Các bất đẳng thức Bernstein (@thm:mci-bernstein), Khinchin (@thm:mci-khinchin) và Chernoff (@thm:mci-chernoff) đúng cho ma trận, với số chiều là một nhân tử. Phương sai là chuẩn của $\sum_i \mathbb{E} X_i^2$.
- Kỳ vọng của chuẩn không vượt quá $\sigma \sqrt{2 \log(2n)} + \frac M3 \log(2n)$ (@cor:mci-expectation). Với các ma trận đường chéo, lôgarit có thể là cần thiết, còn với ma trận Gauss đầy thì không. Trong cận đuôi, có thể thay $n$ bằng hạng hữu hiệu (@thm:mci-intrinsic).
- Ứng dụng: ma trận kề của một đồ thị ngẫu nhiên (@prop:mci-graph), một tích được tính từ một mẫu các số hạng (@prop:mci-product), và một ma trận hạng thấp được tìm từ một số phần tử của nó (@prop:mci-completion).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f(A)$ | ma trận có các vectơ riêng của $A$ và các giá trị riêng $f(\lambda_i)$ | @sec:mci-opening |
| $A \preceq B$ | $B - A$ nửa xác định dương | @sec:mci-order |
| $D(A \Vert B)$ | entropy tương đối của các ma trận | @sec:mci-lieb |
| $\sigma$ | căn bậc hai của chuẩn của $\sum_i \mathbb{E} X_i^2$, hoặc của $\sum_i A_i^2$ với các dấu | @sec:mci-bernstein |
| $M$ | một cận của mọi chuẩn $\lVert X_i \rVert$ | @sec:mci-bernstein |
| $\mu_+$, $\mu_-$ | giá trị riêng lớn nhất và giá trị riêng nhỏ nhất của $\mathbb{E} S$ | @sec:mci-bernstein |
| $r(V)$ | hạng hữu hiệu $\operatorname{tr} V/\lVert V \rVert$ | @sec:mci-logarithm |
