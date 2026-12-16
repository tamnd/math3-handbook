---
title: Tóm tắt
source: content/C1-numerical-analysis/02-nonlinear-equations/summary.md
source_hash: "25d7032f"
translator: agent
reviewed_by: ""
---

- Phương pháp chia đôi chia đôi một khoảng chứa nghiệm ở mỗi bước. Phương pháp dây cung lấy không điểm của dây cung, giữ cố định một đầu mút khi hàm lồi, và hội tụ tuyến tính với tốc độ @eq:nle-falsi-rate (@prop:nle-regula-falsi-linear); phương pháp Illinois loại bỏ đầu mút cố định.
- Một phép lặp điểm bất động với $g'(p) = \dots = g^{(q - 1)}(p) = 0 \ne g^{(q)}(p)$ có bậc $q$ và hằng số sai số tiệm cận $\lvert g^{(q)}(p) \rvert / q!$ (@def:nle-superlinear, @thm:nle-fixed-point-order).
- Quá trình $\Delta^2$ của Aitken làm một dãy hội tụ tuyến tính hội tụ nhanh hơn (@prop:nle-aitken), và phương pháp Steffensen có bậc 2 mà không cần đạo hàm (@thm:nle-steffensen).
- Phương pháp Newton thỏa mãn $e_{n + 1} = f''(\xi_n) e_n^2 / (2 f'(x_n))$ (@thm:nle-newton-local), hội tụ đơn điệu dưới các điều kiện dấu của Fourier (@prop:nle-newton-convex), và hội tụ tuyến tính với tốc độ $(m - 1)/m$ tại một nghiệm bội $m$ (@prop:nle-multiple-root).
- Phương pháp cát tuyến có bậc $\phi$ (@thm:nle-secant-order) và thắng phương pháp Newton khi $f'$ tốn hơn $0.44$ chi phí của $f$ (@eq:nle-cost).
- Phương pháp Brent giữ một khoảng chứa nghiệm và chọn giữa phương pháp chia đôi, phương pháp cát tuyến và nội suy bậc hai ngược (@eq:nle-iqi); nó không bao giờ chậm hơn nhiều so với phương pháp chia đôi.
- Phương pháp Newton với lược đồ Horner tìm từng nghiệm một của một đa thức; phép hạ bậc tiến là ổn định khi các nghiệm nhỏ đi trước (@eq:nle-deflate).
- Một ánh xạ co của $\mathbb{R}^n$ theo một chuẩn nào đó có một điểm bất động (@prop:nle-contraction-rn). Phương pháp Newton cho hệ giải @eq:nle-newton-system ở mỗi bước và hội tụ bậc hai gần một nghiệm có ma trận Jacobi khả nghịch (@thm:nle-newton-system).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{x}_{n}$ | giá trị Aitken của $x_n, x_{n + 1}, x_{n + 2}$ | @sec:nle-fixed-point |
| $\phi$ | tỉ số vàng $(1 + \sqrt{5})/2$, bậc của phương pháp cát tuyến | @sec:nle-secant |
| $J_{\mathbf{f}}(\mathbf{x})$ | ma trận Jacobi của $\mathbf{f}$ tại $\mathbf{x}$ | @sec:nle-systems |
