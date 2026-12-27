---
title: "Tóm tắt"
source: content/P5-information-theory/05-source-coding/summary.md
source_hash: "da616214"
translator: agent
reviewed_by: ""
---

- Một mã hữu hạn giải mã được duy nhất khi và chỉ khi không phần dư nào là từ mã (@thm:srcd-sardinas-patterson).
- Các độ dài của một mã tiền tố thỏa mãn $\sum_x D^{-\ell_x} \le 1$, và mỗi danh sách như vậy thuộc về một mã tiền tố (@thm:srcd-kraft). Mọi mã giải mã được duy nhất thỏa mãn cùng bất đẳng thức đó (@thm:srcd-mcmillan).
- Độ dài trung bình ít nhất là $H_D(X)$, và một mã có độ dài trung bình nhỏ hơn $H_D(X) + 1$ tồn tại nếu hai chữ cái có xác suất dương (@thm:srcd-entropy-bound). Một phân phối sai tốn bằng độ phân kỳ của nó, sai khác không quá một bit (@prop:srcd-wrong-law).
- Các mã cho các khối của một nguồn dừng đạt tới tốc độ entropy (@cor:srcd-blocks).
- Không mã nào ngắn hơn $\log(1/p(x)) - c$ với xác suất lớn hơn $2^{-c}$ (@thm:srcd-competitive).
- Thuật toán Huffman gộp $D$ chữ cái có xác suất nhỏ nhất, lặp đi lặp lại, và mã thu được có độ dài trung bình nhỏ nhất (@thm:srcd-huffman). Với $D > 2$, trước hết các chữ cái có xác suất 0 được bổ sung vào bảng chữ cái.
- Một đoạn có độ dài $p$ trong $[0, 1)$ chứa khoảng của một từ gồm $\lceil \log(1/p) \rceil + 1$ bit. Từ đó ta được mã Shannon-Fano-Elias (@thm:srcd-elias) và mã số học của cả một văn bản (@thm:srcd-arithmetic).
- Khi tính bằng các số nguyên $w$ bit, ta mất thêm không quá $\log \frac1{1 - T_0 \, 2^{1-w}}$ bit cho mỗi chữ cái, nếu tổng các số đếm luôn không vượt quá $T_0$ (@thm:srcd-finite-precision). Đầu mút trái là chính xác, với một số nhớ đi qua một dãy các chữ số 1 liên tiếp.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c(x)$, $\ell_x$ | từ mã của chữ cái $x$ và độ dài của nó | @sec:srcd-codes |
| $D$ | số các chữ số khác nhau mà mã dùng | @sec:srcd-codes |
| $J(u)$ | khoảng gồm các số trong $[0, 1)$ có các chữ số bắt đầu bằng từ $u$ | @sec:srcd-kraft |
| $H_D(X)$ | entropy cơ số $D$, bằng $H(X)/\log D$ | @sec:srcd-bounds |
| $L$, $L_n$ | độ dài trung bình của một mã, và độ dài trung bình nhỏ nhất cho các khối gồm $n$ chữ cái | @sec:srcd-bounds |
| $F(x)$, $I(x)$ | tổng các xác suất trước $x$, và đoạn của $x$ trong $[0, 1)$ | @sec:srcd-elias |
| $w$, $A$ | số bit của thanh ghi, và độ rộng trong thanh ghi | @sec:srcd-precision |
| $c_a$, $C_a$, $T$ | số đếm của chữ cái $a$, tổng các số đếm trước $a$, và tổng của tất cả các số đếm | @sec:srcd-precision |
