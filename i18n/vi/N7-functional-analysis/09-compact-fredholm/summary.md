---
title: Tóm tắt
source: content/N7-functional-analysis/09-compact-fredholm/summary.md
source_hash: "c85556a8"
translator: agent
reviewed_by: ""
---

- Một phương trình tích phân với nhân có hạng hữu hạn là một hệ tuyến tính (@alg:fred-degenerate). Nó có đúng một nghiệm trừ khi $\det(I - \lambda B) = 0$ (@sec:fred-examples).
- Các toán tử hạng hữu hạn là compact (@def:fred-finite-rank). Các toán tử compact tạo thành một iđêan hai phía đóng (@prop:fred-ideal), và chúng biến các dãy hội tụ yếu thành các dãy hội tụ theo chuẩn (@prop:fred-weak-to-norm). Các toán tử $V$, $K$ và $A$ compact, còn $S$ và $M$ thì không. Trên một không gian Hilbert, mỗi toán tử compact là một giới hạn của các toán tử hạng hữu hạn (@prop:fred-finite-rank-limit).
- Toán tử $T$ compact khi và chỉ khi $T'$ compact (@thm:fred-schauder).
- Với $T$ compact và $z \ne 0$, $z - T$ có hạt nhân hữu hạn chiều và ảnh đóng (@thm:fred-riesz), và các xích hạt nhân và ảnh của các lũy thừa của nó đều dừng (@prop:fred-chains).
- Toán tử $z - T$ là đơn ánh khi và chỉ khi nó là toàn ánh, và $\dim \ker(z - T) = \dim \ker(z - T')$ (@thm:fred-alternative). Phương trình $(z - T) x = y$ giải được đúng khi $f(y) = 0$ với mọi $f$ thỏa $T' f = z f$ (@prop:fred-solvability). Phương pháp Nyström giải các phương trình này bằng số (@alg:fred-nystrom).
- Phổ của một toán tử compact đếm được, và các điểm khác không của nó là các trị riêng với không gian riêng hữu hạn chiều. Điểm $0$ là điểm giới hạn duy nhất có thể có của phổ (@thm:fred-spectrum). Ta có $\sigma(A) = \{0, \frac13\}$ (@prop:fred-kernel-xy), $\sigma(V) = \{0\}$, và các trị riêng của $K$ là $1/(n^2 \pi^2)$.
- Một toán tử Fredholm có hạt nhân và đối hạt nhân hữu hạn chiều (@def:fred-operator), và chỉ số của nó là hiệu số chiều của chúng (@def:fred-index). Ta có $\operatorname{ind} S = -1$ (@prop:fred-shift-index). Chỉ số của một tích là tổng các chỉ số (@prop:fred-index-product). Các nhiễu nhỏ và các nhiễu compact không làm đổi chỉ số (@prop:fred-open, @thm:fred-index-stable).
- Một ánh xạ liên tục từ một tập lồi compact vào chính nó có một điểm bất động (@thm:fred-schauder-fixed-point). Điều này cho định lý Peano (@cor:fred-peano) và nghiệm của các phương trình tích phân phi tuyến (@cor:fred-nonlinear).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{coker} F$ | đối hạt nhân $Y / \operatorname{ran} F$ của $F \in B(X, Y)$ | @sec:fred-index |
| $\operatorname{ind} F$ | chỉ số của một toán tử Fredholm $F$ | @sec:fred-index |
