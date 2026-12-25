---
title: Tóm tắt
source: content/G1-topology/12-function-spaces/summary.md
source_hash: "0a2d3650"
translator: agent
reviewed_by: ""
---

- Tôpô hội tụ điểm trên $Y^X$ là tôpô tích, và một lưới hội tụ theo tôpô này khi và chỉ khi nó hội tụ tại mỗi điểm (@def:fsp-pointwise, @prop:fsp-pointwise-product). Giới hạn từng điểm của các ánh xạ liên tục có thể không liên tục, và $C([0, 1], \mathbb{R})$ trù mật trong $\mathbb{R}^{[0, 1]}$.
- Khi không gian đích là không gian mêtric, mêtric đều và tôpô hội tụ compact đo các ánh xạ trên toàn bộ $X$ và trên mỗi tập compact (@def:fsp-compact-convergence). Tôpô hội tụ điểm thô nhất trong ba tôpô, còn tôpô hội tụ đều mịn nhất (@prop:fsp-comparison).
- Tôpô compact-mở trên $C(X, Y)$ có các tập $V(K, U)$ làm một tiền cơ sở (@def:fsp-compact-open). Khi không gian đích là không gian mêtric, nó là tôpô hội tụ compact (@thm:fsp-compact-open-metric), và nó Hausdorff khi $Y$ Hausdorff (@prop:fsp-hausdorff).
- Khi $X$ là không gian Hausdorff compact địa phương, phép lấy giá trị $C(X, Y) \times X \to Y$ liên tục (@def:fsp-evaluation, @thm:fsp-evaluation). Một ánh xạ liên tục $f$ hai biến cho một ánh xạ liên tục $\hat{f}$ vào một không gian ánh xạ, và chiều ngược lại đúng khi thừa số thứ hai là không gian Hausdorff compact địa phương (@thm:fsp-exponential-law).
- Một đồng luân biến dạng một ánh xạ thành một ánh xạ khác (@def:fsp-homotopy). Khi $X$ là không gian Hausdorff compact địa phương, hai ánh xạ đồng luân với nhau khi và chỉ khi có một đường đi trong $C(X, Y)$ nối chúng (@prop:fsp-homotopy-paths).
- Trên một họ đồng liên tục, tôpô hội tụ điểm và tôpô compact-mở trùng nhau (@lem:fsp-equicontinuous-topologies). Khi $X$ là không gian Hausdorff compact địa phương, một họ trong $C(X, \mathbb{R}^n)$ có bao đóng compact khi và chỉ khi nó đồng liên tục và bị chặn từng điểm (@thm:fsp-ascoli).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C(X, Y)$ | không gian các ánh xạ liên tục từ $X$ vào $Y$, với tôpô compact-mở | @sec:fsp-compact-open |
| $V(K, U)$ | tập các ánh xạ liên tục $f$ với $f(K)$ nằm trong $U$, một tập tiền cơ sở của tôpô compact-mở | @sec:fsp-compact-open |
| $B_K(f, \varepsilon)$ | các ánh xạ $g$ có sup trên $K$ của $d(f, g)$ nhỏ hơn $\varepsilon$, một tập cơ sở của tôpô hội tụ compact | @sec:fsp-uniform |
| $\operatorname{ev}$ | ánh xạ lấy giá trị, $\operatorname{ev}(f, x) = f(x)$ | @sec:fsp-evaluation |
| $\hat{f}$ | ánh xạ của luật mũ, gửi $x$ thành ánh xạ $y \mapsto f(x, y)$ | @sec:fsp-evaluation |
