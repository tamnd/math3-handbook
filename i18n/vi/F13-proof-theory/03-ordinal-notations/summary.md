---
title: "Tóm tắt"
source: content/F13-proof-theory/03-ordinal-notations/summary.md
source_hash: "fafcaa30"
translator: agent
reviewed_by: ""
---

- Một mã là $0$ hoặc một tổng hữu hạn các lũy thừa của $\omega$ có các số mũ là những mã không tăng (@def:onot-code). Hai mã được so sánh ở vị trí đầu tiên mà các số mũ của chúng khác nhau (@alg:onot-compare). Thứ tự của các mã có kiểu $\varepsilon_0$, và mỗi số thứ tự dưới $\varepsilon_0$ có đúng một mã (@thm:onot-order-type).
- Tổng tự nhiên giữ lại mọi số hạng của cả hai mã. Nó có tính giao hoán và kết hợp, nó tăng ngặt theo mỗi đối số, và tập các số thứ tự nhỏ hơn $\omega^\gamma$ đóng đối với nó (@prop:onot-natural-sum). Muốn so sánh hai mã, hãy nhìn vào số mũ lớn nhất có số lần xuất hiện khác nhau (@lem:onot-count).
- Chuẩn đếm các ký hiệu $\omega$. Các mã có chuẩn $n$ là các cây có gốc với $n + 1$ đỉnh, nên chỉ có hữu hạn mã như vậy (@prop:onot-trees).
- Mỗi mã giới hạn $\lambda$ có một dãy cơ bản $\lambda[n]$ (@def:onot-fundamental-sequence). Đường đi từ $\alpha$ với số $n$ là hữu hạn, và nó gặp mỗi $\beta < \alpha$ có $N(\beta) \le n$ (@lem:onot-norm-step).
- Lý thuyết $\mathsf{PRA}$ tính toán được với các mã và chứng minh các luật của thứ tự và của các phép toán (@prop:onot-arithmetization). Nó không chứng minh rằng các mã được sắp thứ tự tốt.
- Một lý thuyết có thể nói điều này theo hai cách: bằng lược đồ quy nạp siêu hạn (@def:onot-ti-schema) và bằng nguyên lý giảm cho các dãy có một ký hiệu hàm (@def:onot-descent). Cách thứ nhất kéo theo cách thứ hai (@lem:onot-ti-descent).
- Nếu $\mathsf{PA}$ phi mâu thuẫn thì có một thứ tự đệ quy nguyên thủy có kiểu $\omega$ mà nguyên lý giảm cho nó kéo theo $\mathrm{Con}_{\mathsf{PA}}$ trên nền $\mathsf{PRA}$ (@prop:onot-pathological). Vậy kiểu của một thứ tự không cho biết gì về một lý thuyết nếu ta không nói thứ tự ấy được cho như thế nào.
- Nếu một quan hệ bị chặn dưới tốt thì thứ tự trên các đa tập ứng với nó cũng bị chặn dưới tốt (@thm:onot-multiset). Trên một số thứ tự $\alpha$, kiểu là $\omega^\alpha$ (@prop:onot-multiset-type). Một chương trình thay một lời gọi đang chờ bằng hữu hạn lời gọi đơn giản hơn thì dừng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a < b$ | thứ tự của các biểu thức và các mã | @sec:onot-codes |
| $o(a)$ | số thứ tự là giá trị của biểu thức $a$ | @sec:onot-codes |
| $\alpha \oplus \beta$ | tổng tự nhiên của các mã $\alpha$ và $\beta$ | @sec:onot-natural-sum |
| $m_\alpha(\xi)$ | số các số hạng $\omega^\xi$ trong mã $\alpha$ | @sec:onot-natural-sum |
| $N(\alpha)$ | chuẩn của $\alpha$, tức là số các ký hiệu $\omega$ của nó | @sec:onot-norm |
| $\lambda[n]$ | phần tử ở vị trí $n$ của dãy cơ bản của $\lambda$ | @sec:onot-fundamental |
| $\# a$ | số của biểu thức $a$ | @sec:onot-arithmetic |
| $x \prec y$ | thứ tự của các mã có các số $x$ và $y$ | @sec:onot-arithmetic |
| $\mathrm{Prog}(A)$ | công thức nói rằng $A$ là lũy tiến | @sec:onot-arithmetic |
| $\mathrm{TI}(\alpha, A)$ | quy nạp siêu hạn đến $\alpha$ cho công thức $A$ | @sec:onot-arithmetic |
| $<_{\mathrm{m}}$ | thứ tự trên các đa tập: một hay nhiều nước đi dẫn từ vế phải tới vế trái | @sec:onot-multisets |
