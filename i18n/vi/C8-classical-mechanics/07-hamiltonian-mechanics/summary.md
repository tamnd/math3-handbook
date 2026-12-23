---
title: "Tóm tắt"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/summary.md
source_hash: "0cdcc93c"
translator: agent
reviewed_by: ""
---

- Ánh xạ Legendre đưa một vận tốc $v$ tới đối vectơ $p = \partial L/\partial v$ (@def:hmec-legendre-map). Nó là một vi phôi địa phương khi $L$ chính quy, và là một vi phôi $TQ \to T^*Q$ khi $L$ siêu chính quy (@def:hmec-hyperregular). Một hệ tự nhiên có $p = Wv$ và là siêu chính quy (@prop:hmec-natural-legendre).
- Biến đổi Legendre của một hàm lồi ngặt tăng nhanh hơn các hàm tuyến tính có gradient ngược, và biến đổi của nó là hàm ban đầu (@prop:hmec-legendre-involution). Phương pháp Newton cần một khoảng quanh nghiệm để an toàn (@alg:hmec-legendre).
- Với $H = p \cdot v - L$, các phương trình Lagrange trở thành $q' = \partial H/\partial p$ và $p' = -\partial H/\partial q$ (@thm:hmec-hamilton-equations). Với một hệ tự nhiên $H = T + U$. Hàm $H$ không đổi nếu nó không chứa $t$.
- Các phương trình nói rằng $i_{X_H}\omega = dH$ với $\omega = -d\lambda$, nên chúng có một dạng trong mọi bản đồ tự nhiên (@prop:hmec-coordinates). Mặt cầu với dạng diện tích của nó cũng là một không gian pha (@prop:hmec-sphere).
- Các chuyển động giữ nguyên $\omega$ và thể tích của không gian pha, cả khi $H$ phụ thuộc $t$ (@thm:hmec-liouville). Ma sát $-cp$ làm co thể tích theo hệ số $e^{-nct}$ (@prop:hmec-damped).
- Một miền bị chặn được một ánh xạ giữ thể tích đưa vào chính nó có, trong mỗi tập mở, những trạng thái quay lại vô hạn lần (@thm:hmec-poincare-recurrence). Định lý không cho một thời gian hữu ích nào.
- Động lượng chính tắc của một điện tích là $m\mathbf{v} + e\mathbf{A}$. Một thay đổi của $\mathbf{A}$ bằng một gradient làm thay đổi $p$ và không thay đổi chuyển động nào (@prop:hmec-magnetic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{F}L$ | ánh xạ Legendre $TQ \to T^*Q$ | @sec:hmec-opening |
| $p = (p_i)$ | động lượng liên hợp, một đối vectơ | @sec:hmec-opening |
| $W$ | ma trận các đạo hàm cấp hai của $L$ theo $v$ | @sec:hmec-opening |
| $f$, $g$ | một hàm lồi và biến đổi Legendre của nó | @sec:hmec-legendre |
| $H$ | hàm Hamilton | @sec:hmec-equations |
| $J$ | ma trận với $\mathbf{x}' = J\nabla H$ | @sec:hmec-equations |
| $\nu$, $\ell$ | tần số góc của các dao động nhỏ, và độ dài của một con lắc | @sec:hmec-equations |
| $\lambda$, $\omega$ | 1-dạng chính tắc, và $\omega = -d\lambda$ | @sec:hmec-symplectic |
| $X_H$ | trường vectơ Hamilton | @sec:hmec-symplectic |
| $\Phi_{t,s}$, $P_{t,s}$ | ánh xạ của các trạng thái từ thời điểm $s$ đến thời điểm $t$, và tập mở các trạng thái mà ở đó nó xác định | @sec:hmec-liouville |
| $\Phi_t$ | dòng, khi $H$ không phụ thuộc $t$ | @sec:hmec-liouville |
| $\operatorname{vol}$ | thể tích Liouville | @sec:hmec-liouville |
| $c$ | hằng số tắt dần | @sec:hmec-liouville |
| $\Phi$, $V$, $K$ | một ánh xạ giữ nguyên thể tích, thể tích của một hình hộp, một khối lập phương hay một hình cầu | @sec:hmec-recurrence |
| $U_M$ | thế năng hiệu dụng ứng với mômen động lượng $M$ | @sec:hmec-examples |
| $\mathbf{A}$, $\phi$, $e$, $\chi$ | các thế, điện tích, và hàm làm thay đổi các thế | @sec:hmec-examples |
