---
title: "Tóm tắt"
source: content/D5-coding-theory/08-berlekamp-welch/summary.md
source_hash: "751ced38"
translator: agent
reviewed_by: ""
---

- Phép giải mã khoảng cách giới hạn một mã Reed-Solomon trả về từ mã duy nhất ở khoảng cách không quá $t = \lfloor (n - k)/2 \rfloor$, hoặc báo thất bại.
- Thuật toán Berlekamp-Welch: giải $N(\alpha_i) = y_i E(\alpha_i)$ với $E$ monic bậc $t$ và $\deg N < t + k$. Khi có nhiều nhất $t$ lỗi, mọi nghiệm đều có $N/E = f$, và $E$ bằng 0 tại các điểm bị sai.
- Các hội chứng là $S_j = \sum_l Y_l X_l^j$. Đa thức định vị lỗi và đa thức tính giá trị lỗi thỏa mãn $\Lambda S \equiv \Omega \pmod{x^{2t}}$.
- Có ba cách dẫn tới $\Lambda$: ma trận Hankel khả nghịch lớn nhất, thuật toán Euclid áp dụng cho $x^{2t}$ và $S$, và thanh ghi ngắn nhất cho các hội chứng.
- Công thức Forney: $Y_l = -\Omega(X_l^{-1})/\Lambda'(X_l^{-1})$.
- Một thanh ghi độ dài $L$ thất bại tại số hạng $s_M$ buộc độ dài phải từ $M + 1 - L$ trở lên. Một dãy có độ phức tạp tuyến tính không quá $L$ được xác định bởi $2L$ số hạng đầu tiên của nó.
- Một mã Reed-Solomon sửa được $e$ lỗi và $s$ lỗi xóa nếu $2e + s \le n - k$. Cùng các bộ giải mã đó dùng được cho mã BCH với tối đa $\lfloor (\delta - 1)/2 \rfloor$ lỗi.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $t$, $w$ | bán kính giải mã duy nhất và số lỗi | @sec:bwd-opening |
| $E$, $N$ | các đa thức ẩn của thuật toán Berlekamp-Welch | @sec:bwd-welch |
| $X_l$, $Y_l$ | số định vị và giá trị của một lỗi | @sec:bwd-syndromes |
| $S_j$, $S(x)$ | một hội chứng và đa thức của các hội chứng | @sec:bwd-syndromes |
| $\Lambda$, $\Omega$ | đa thức định vị lỗi và đa thức tính giá trị lỗi | @sec:bwd-syndromes |
| $H_\nu$ | ma trận Hankel của các hội chứng $S_1, \dots, S_{2\nu-1}$ | @sec:bwd-pgz |
| $C(x)$, $L$ | đa thức kết nối và độ dài của một thanh ghi | @sec:bwd-massey |
