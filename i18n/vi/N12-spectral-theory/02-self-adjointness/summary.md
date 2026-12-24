---
title: "Tóm tắt"
source: content/N12-spectral-theory/02-self-adjointness/summary.md
source_hash: "0f72df04"
translator: agent
reviewed_by: ""
---

- Công thức $-i \frac{d}{dx}$ trên $(0, 1)$ cho một toán tử đối xứng trên $C_c^\infty(0, 1)$, có bao đóng nhận toàn mặt phẳng làm phổ, và một đường tròn các toán tử tự liên hợp $A_\theta$ với các điều kiện $u(1) = e^{i\theta} u(0)$ và các trị riêng $\theta + 2\pi k$ (@sec:sadj-opening).
- Toán tử liên hợp của một toán tử có miền xác định trù mật là đóng, đồ thị của nó là $(J \Gamma(A))^\perp$ (@prop:sadj-adjoint-graph), $A$ đóng hóa được khi và chỉ khi $D(A^*)$ trù mật, và khi đó $\bar A = A^{**}$ (@thm:sadj-closable). Hơn nữa, $\ker A^* = (\operatorname{ran} A)^\perp$.
- Một toán tử đối xứng thỏa $A \subset A^*$, một toán tử tự liên hợp thỏa $A = A^*$. Các toán tử tự liên hợp là tối đại trong các toán tử đối xứng (@prop:sadj-maximal). Một toán tử đối xứng $A$ là tự liên hợp khi và chỉ khi $\operatorname{ran}(A \pm i) = \mathcal{H}$ (@thm:sadj-basic-criterion). Phổ của một toán tử tự liên hợp là thực, với $\lVert R(z) \rVert \le \frac{1}{|\operatorname{Im} z|}$.
- Các toán tử nhân thực, $-i \frac{d}{dx}$ trên $H^1(\mathbb{R})$ và $-\Delta$ trên $H^2(\mathbb{R}^n)$ là tự liên hợp, dao động tử trên $C_c^\infty(\mathbb{R})$ là tự liên hợp cốt yếu, và một điểm thực $\lambda$ với $\operatorname{ran}(A - \lambda) = \mathcal{H}$ là đủ (@prop:sadj-real-point).
- Các không gian con khuyết $K_\pm = \ker(A^* \mp i)$ đo xem một toán tử đối xứng đóng cách tính tự liên hợp bao xa, và $D(A^*) = D(A) \oplus K_+ \oplus K_-$ (@thm:sadj-von-neumann-formula). Phép biến đổi Cayley của một toán tử đối xứng là một phép đẳng cự, và là unita đúng với các toán tử tự liên hợp (@prop:sadj-cayley).
- Các mở rộng tự liên hợp của một toán tử đối xứng đóng tương ứng với các ánh xạ unita từ $K_+$ lên $K_-$, và tồn tại khi và chỉ khi $n_+ = n_-$ (@thm:sadj-extensions). Động lượng trên $(0, 1)$ có một đường tròn các mở rộng như vậy, và trên $(0, \infty)$ thì không có; $-\frac{d^2}{dx^2}$ trên $(0, 1)$ có một họ có số chiều thực $4$, với các điều kiện Dirichlet, Neumann, tuần hoàn và Robin.
- Một toán tử đối xứng giao hoán với một phép liên hợp phức có các chỉ số bằng nhau và do đó có một mở rộng tự liên hợp (@thm:sadj-von-neumann-conjugation), như mọi toán tử Sturm-Liouville thực.
- Với $\tau = -\frac{d^2}{dx^2} + q$ trên $(0, \infty)$, hoặc mọi nghiệm của $\tau u = z u$ bình phương khả tích với mọi $z$, hoặc với $\operatorname{Im} z \ne 0$ có đúng một nghiệm như vậy sai khác một nhân tử (@thm:sadj-weyl-alternative). Trong trường hợp điểm giới hạn, không cần điều kiện nào tại $\infty$ (@cor:sadj-weyl-self-adjoint). Trường hợp này xảy ra khi $q$ bị chặn dưới, không xảy ra với $q = -x^4$, và đầu mút $0$ của $\frac{c}{x^2}$ ở trường hợp điểm giới hạn đúng khi $c \ge \frac{3}{4}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J$ | ánh xạ $(x, y) \mapsto (-y, x)$ trên tổng của hai bản sao của $\mathcal{H}$ | @sec:sadj-adjoint |
| $K_+$, $K_-$ | các không gian con khuyết $\ker(A^* - i)$ và $\ker(A^* + i)$ | @sec:sadj-deficiency |
| $n_+$, $n_-$ | các chỉ số khuyết, số chiều của $K_+$ và $K_-$ | @sec:sadj-deficiency |
| $V$ | phép biến đổi Cayley của một toán tử đối xứng | @sec:sadj-deficiency |
| $C$ | một phép liên hợp phức | @sec:sadj-conjugation |
| $\tau$ | biểu thức $-u'' + q u$ | @sec:sadj-weyl |
