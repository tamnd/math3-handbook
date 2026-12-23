---
title: "Tóm tắt"
source: content/N16-ergodic-theory/06-continued-fraction-digits/summary.md
source_hash: "15943da7"
translator: agent
reviewed_by: ""
---

- Các chữ số của $x = [0; a_1, a_2, \dots]$ là $a_n = \lfloor 1 / G^{n-1}x \rfloor$.
- Các số có $n$ chữ số đầu tiên cho trước tạo thành một khoảng có độ dài $\frac{1}{q_n (q_n + q_{n-1})}$, và $G^n$ đưa nó lên $(0, 1)$ với độ méo bị chặn.
- Ánh xạ $G$ bảo toàn độ đo Gauss với mật độ $\frac{1}{(1 + x) \log 2}$. Nó là ergodic và trộn.
- Với hầu mọi $x$: chữ số $k$ có tần suất $c_k$, trung bình nhân của các chữ số dần tới $K_0 = 2.6854\dots$, trung bình cộng của chúng dần tới $\infty$, và $\frac1n \log q_n \to \frac{\pi^2}{12 \log 2}$. Tính trung bình, một chữ số thập phân xác định $0.9703$ chữ số.
- Với một $x$ ngẫu nhiên, phân phối của $G^n x$ dần tới $\mu$ với sai số nhiều nhất $\theta^n \log 2$, trong đó $\theta = 0.7592$.
- Bất đẳng thức $a_n \ge b_n$ đúng vô hạn lần với hầu mọi $x$ nếu $\sum \frac{1}{b_n}$ phân kỳ. Nếu chuỗi này hội tụ, thì tập các $x$ như vậy có độ đo không.
- Bất đẳng thức $\lvert x - \frac pq \rvert < \frac{\psi(q)}{q}$ có vô hạn nghiệm với hầu mọi $x$ nếu $\sum \psi(q) = \infty$ và $q \psi(q)$ không tăng. Nó có hữu hạn nghiệm nếu chuỗi hội tụ.
- Các số vô tỉ bậc hai và $e$ là các ngoại lệ. Các số có các chữ số bị chặn là các số xấp xỉ kém, và chúng tạo thành một tập có độ đo không.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G$ | phép biến đổi Gauss của liên phân số | @sec:gkm-opening |
| $a_n$ | chữ số thứ $n$ của liên phân số của $x$ | @sec:gkm-opening |
| $X$ | tập các số vô tỉ trong $(0, 1)$ | @sec:gkm-opening |
| $p_n/q_n$ | phân số hội tụ thứ $n$ của $x$, với tử số $p_n$ và mẫu số $q_n$ | @sec:gkm-convergents |
| $I(w)$, $I_n(x)$ | khoảng gồm các số có các chữ số đầu tiên $w$, và khoảng hạng $n$ chứa $x$ | @sec:gkm-convergents |
| $\psi_w$ | nhánh ngược của $G^n$ ứng với từ $w$ | @sec:gkm-convergents |
| $\mu$ | độ đo Gauss | @sec:gkm-gauss-measure |
| $\widehat{T}$ | với $T = G$, mở rộng tự nhiên $\widehat{G}$ của phép biến đổi Gauss trên hình vuông, với độ đo $\widehat\mu$ | @sec:gkm-gauss-measure |
| $c_k$ | độ đo Gauss của tập các điểm có chữ số đầu tiên $k$ | @sec:gkm-statistics |
| $K_0$ | hằng số Khinchin | @sec:gkm-statistics |
| $d_n$ | số các chữ số của liên phân số mà $n$ chữ số thập phân của $x$ xác định, viết là $d_n(x)$ | @sec:gkm-statistics |
| $P$ | toán tử chuyển cho các mật độ đối với $\mu$ | @sec:gkm-kuzmin |
| $\theta$ | hằng số $2 \zeta(3) - \zeta(2) = 0.7592$ | @sec:gkm-kuzmin |
